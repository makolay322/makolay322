#!/usr/bin/env python3
"""Builds catalog.json and the README app table from GitHub.

Selection: public, non-fork, non-archived repos of OWNER with topic `kolay-app` and `android`,
without topic `archived`, that publish a release asset `manifest.json`.

App metadata (package, name, pinned update key) comes from `kolay-app.json` in the repo root,
else from this repo's `catalog-meta.json`. Needs `gh` (authenticated) on PATH.
"""
import base64
import hashlib
import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

OWNER = "makolay322"
ROOT = Path(__file__).resolve().parent.parent
SCHEMA = 1
ICON_BASE = f"https://raw.githubusercontent.com/{OWNER}/{OWNER}/main/assets/icons"
PACKAGE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*(\.[A-Za-z][A-Za-z0-9_]*)+$")
ID = re.compile(r"^[a-z0-9][a-z0-9-]*$")
ANDROID_NAMES = {24: "7", 26: "8", 27: "8.1", 28: "9", 29: "10", 30: "11", 31: "12", 33: "13", 34: "14", 35: "15", 36: "16"}


def gh(path, raw=False):
    cmd = ["gh", "api", path]
    if raw:
        cmd = ["gh", "api", "-H", "Accept: application/vnd.github.raw+json", path]
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        return None
    return p.stdout if raw else json.loads(p.stdout)


def fetch_manifest(asset):
    # The -latest URL is reused. Each upload gets a fresh asset ID.
    url = asset["browser_download_url"] + "?asset=" + str(asset["id"])
    req = urllib.request.Request(url, headers={"User-Agent": "kolay-catalog"})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read(256 * 1024)
    if asset.get("digest") and asset["digest"] != "sha256:" + hashlib.sha256(raw).hexdigest():
        raise ValueError("manifest digest mismatch")
    return json.loads(raw)


def key_ok(b64):
    try:
        der = base64.b64decode(b64, validate=True)
    except Exception:
        return False
    return len(der) == 91 and der[0] == 0x30


def pem_to_b64(text):
    return "".join(l.strip() for l in text.splitlines() if l.strip() and not l.startswith("-----"))


def repos():
    out = []
    page = 1
    while True:
        batch = gh(f"users/{OWNER}/repos?per_page=100&page={page}&type=owner")
        if not batch:
            break
        out += batch
        page += 1
    return out


def app_meta(repo, fallback):
    raw = gh(f"repos/{OWNER}/{repo['name']}/contents/kolay-app.json", raw=True)
    if raw:
        return json.loads(raw).get("apps", [])
    active = fallback.get("active", {}) if ("active" in fallback or "historical" in fallback) else fallback
    return active.get(repo["name"], [])


def build():
    fallback = json.loads((ROOT / "catalog-meta.json").read_text())
    apps, notes = [], []
    archived = set(fallback.get("archived", []))  # app ids no longer offered, even if releases remain
    for repo in sorted(repos(), key=lambda r: r["name"].lower()):
        topics = set(repo.get("topics") or [])
        if repo["fork"] or repo["archived"] or "kolay-app" not in topics or "archived" in topics or "android" not in topics:
            continue
        full = repo["full_name"]
        metas = app_meta(repo, fallback)
        if not metas:
            notes.append(f"skip {full}: no app metadata")
            continue
        for m in metas:
            if m.get("id") in archived:
                continue
            try:
                apps.append(build_entry(repo, full, m))
            except Exception as e:  # keep the catalog usable when one repo is broken
                notes.append(f"skip {full}/{m.get('id')}: {e}")
    apps = dedupe(apps, notes)
    apps.sort(key=lambda a: a["id"])
    ids = [a["id"] for a in apps]
    pkgs = [a["package"] for a in apps]
    if len(set(ids)) != len(ids) or len(set(pkgs)) != len(pkgs):
        raise SystemExit("duplicate id or package in catalog")
    return {"schema": SCHEMA, "apps": apps}, notes


def dedupe(apps, notes):
    """An app can briefly live in two repos (e.g. moved into kolay-apps): keep the entry with the highest
    versionCode, preferring the monorepo on a tie, so Hub never sees a lower versionCode than it already had."""
    best = {}
    for a in apps:
        key = (a["versionCode"], a["repo"] == f"{OWNER}/kolay-apps")
        cur = best.get(a["id"])
        if cur is None or key > cur[0]:
            if cur is not None:
                notes.append(f"duplicate {a['id']}: using {a['repo']} over {cur[1]['repo']}")
            best[a["id"]] = (key, a)
        else:
            notes.append(f"duplicate {a['id']}: using {cur[1]['repo']} over {a['repo']}")
    return [v[1] for v in best.values()]


def build_entry(repo, full, m):
    if not ID.match(m["id"]) or not PACKAGE.match(m["package"]):
        raise ValueError("bad id/package")
    if "pubkey" in m:
        key = m["pubkey"]
    else:
        pem = gh(f"repos/{full}/contents/{m['pubkeyPath']}", raw=True)
        key = pem_to_b64(pem or "")
    if not key_ok(key):
        raise ValueError("invalid pinned key")
    prefix = m.get("tagPrefix")
    if prefix:
        rel = gh(f"repos/{full}/releases/tags/{prefix}-latest")
        manifest_url = f"https://github.com/{full}/releases/download/{prefix}-latest/manifest.json"
    else:
        rel = gh(f"repos/{full}/releases/latest")
        manifest_url = f"https://github.com/{full}/releases/latest/download/manifest.json"
    if not rel:
        raise ValueError("no release")
    asset = next((a for a in rel["assets"] if a["name"] == "manifest.json"), None)
    if not asset:
        raise ValueError("release has no manifest.json")
    mf = fetch_manifest(asset)
    code, name = int(mf["versionCode"]), str(mf["versionName"])
    if code <= 0 or not name:
        raise ValueError("bad manifest version")
    if not str(mf["url"]).startswith(f"https://github.com/{full}/releases/download/"):
        raise ValueError("manifest url outside repo releases")
    release_url = rel["html_url"]
    if prefix:
        tagged = gh(f"repos/{full}/releases/tags/{prefix}-v{name}")
        if tagged:
            release_url = tagged["html_url"]
    entry = {
        "id": m["id"],
        "name": m["name"],
        "package": m["package"],
        "repo": full,
        "description": m.get("description", repo.get("description") or ""),
        "versionName": name,
        "versionCode": code,
        "manifestUrl": manifest_url,
        "pubkey": key,
        "minSdk": int(m.get("minSdk", 26)),
        "releaseUrl": release_url,
        "apkUrl": mf["url"],
    }
    # Optional 512 px PNG kept in this repo; older Hub versions ignore the field.
    icon = ROOT / "assets" / "icons" / f"{m['id']}.png"
    if icon.is_file():
        url = f"{ICON_BASE}/{icon.name}"
        if full == f"{OWNER}/kolay-apps":
            # Hub keys its memory and disk caches by URL.
            url += "?v=" + hashlib.sha256(icon.read_bytes()).hexdigest()[:12]
        entry["icon"] = url
    return entry


def table(apps):
    lines = [
        "| App and download | What it does |",
        "|---|---|",
    ]
    ordered = sorted(apps, key=lambda a: (0 if a["id"] == "hub" else 1, a["id"]))
    for a in ordered:
        android = ANDROID_NAMES.get(a["minSdk"], f"API {a['minSdk']}")
        if a["repo"] == f"{OWNER}/kolay-apps":
            app_url = f"https://github.com/{a['repo']}/tree/main/apps/{a['id']}"
        else:
            app_url = f"https://github.com/{a['repo']}"
        image = ""
        if a["repo"] == f"{OWNER}/kolay-apps" and a.get("icon"):
            image = f'<img src="assets/icons/{a["id"]}.png" width="32" alt=""> '
        lines.append(
            f"| {image}**[{a['name']}]({app_url})**<br>[**⬇ APK**]({a['apkUrl']}) | "
            f"{a['description']} {a['versionName']}, Android {android}+ |"
        )
    return "\n".join(lines)


def update_readme(apps):
    p = ROOT / "README.md"
    s = p.read_text()
    start, end = "<!-- APPS:START -->", "<!-- APPS:END -->"
    if start not in s or end not in s:
        raise SystemExit("README markers missing")
    head, rest = s.split(start, 1)
    _, tail = rest.split(end, 1)
    note = "<!-- Generated by scripts/build_catalog.py; do not edit by hand. -->"
    p.write_text(f"{head}{start}\n{note}\n{table(apps)}\n{end}{tail}")


def main():
    catalog, notes = build()
    (ROOT / "catalog.json").write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n")
    update_readme(catalog["apps"])
    for n in notes:
        print(n, file=sys.stderr)
    print(f"{len(catalog['apps'])} apps")


if __name__ == "__main__":
    main()
