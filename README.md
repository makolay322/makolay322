<p align="center">
  <img src="assets/kolay-logo.svg" alt="Kolay" width="132">
</p>

<h1 align="center">Kolay Projects</h1>

<p align="center">
  Lightweight, minimal-dependency <b>Android</b>, <b>macOS</b>, and <b>browser</b> apps built for personal use.<br>
  All projects are built around <b>clean source code with no embedded secrets</b> and a <b>verifiable release pipeline</b>.
</p>

---

## 📱 Android Apps

| Project | Platform | Latest Release | Description | Download |
|---|---|---|---|---|
| **[Kolay-Android-Toolkit](https://github.com/makolay322/Kolay-Android-Toolkit)** | Android 10+ | [![Kolay](https://img.shields.io/github/v/release/makolay322/Kolay-Android-Toolkit?label=&color=1596B0)](https://github.com/makolay322/Kolay-Android-Toolkit/releases/latest) | Document scanner (camera & Wi-Fi eSCL), offline OCR, PDF editor & reader, Files & Samba, media player, Prayer Times, Qibla, and more. | [Kolay.apk](https://github.com/makolay322/Kolay-Android-Toolkit/releases/latest) |
| **[Kolay-Fit](https://github.com/makolay322/Kolay-Fit)** | Android 8+ (TR/EN) | [![Fit](https://img.shields.io/github/v/release/makolay322/Kolay-Fit?label=&color=2E9E6B)](https://github.com/makolay322/Kolay-Fit/releases/latest) | Fully offline adaptive fitness app: 77 exercises, progressive overload, calorie/protein & weight tracking, and streak motivation. | [Kolay-Fit.apk](https://github.com/makolay322/Kolay-Fit/releases/latest) |
| **[Kolay-Portal](https://github.com/makolay322/Kolay-Portal)** | Android 7+ | [![Portal](https://img.shields.io/github/v/release/makolay322/Kolay-Portal?label=&color=D97757)](https://github.com/makolay322/Kolay-Portal/releases/latest) | Fullscreen 0-bar WebWrapper for a personal home server dashboard, with automatic LAN/Tailscale switching and a background `ntfy` notification client. | [Portal.apk](https://github.com/makolay322/Kolay-Portal/releases/latest) |
| **[Kolay-Antigravity](https://github.com/makolay322/Kolay-Antigravity)** | Android 7+ | [![Antigravity](https://img.shields.io/github/v/release/makolay322/Kolay-Antigravity?label=&color=B86BFF)](https://github.com/makolay322/Kolay-Antigravity/releases/latest) | Lightweight, theme-aware fullscreen WebView client without an address bar for Antigravity Remote Control. | [Antigravity.apk](https://github.com/makolay322/Kolay-Antigravity/releases/latest) |

## 🖥️ macOS

| Project | Platform | Release | Description | Link |
|---|---|---|---|---|
| **[kolay-eq-for-mac](https://github.com/makolay322/kolay-eq-for-mac)** | macOS 14.4+ (EN/TR) | Build from source | Menu bar parametric equalizer applied only to the selected audio output, with no virtual driver or external dependencies (Core Audio process taps). | [Install](https://github.com/makolay322/kolay-eq-for-mac#install) |

## 🌐 Browser Extensions

| Project | Platform | Latest Release | Description | Link |
|---|---|---|---|---|
| **[Kolay-for-Youtube](https://github.com/makolay322/Kolay-for-Youtube)** | Chrome · Edge · Brave · Firefox 140+ | [![KYT](https://img.shields.io/github/v/release/makolay322/Kolay-for-Youtube?label=&color=EF4444)](https://github.com/makolay322/Kolay-for-Youtube/releases/latest) | Manifest V3 extension that declutters YouTube, adds site-wide video speed hotkeys, and provides one-click Gemini summaries. | [Website](https://makolay322.github.io/Kolay-for-Youtube/) · [Releases](https://github.com/makolay322/Kolay-for-Youtube/releases/latest) |

---

## 🔒 Shared Architecture & Security Principles

- **Self-Update on Launch:** All four Android apps check `manifest.json` on GitHub Releases at launch.
- **Cryptographic Verification:** Every downloaded APK is verified for **SHA-256**, an **ECDSA P-256** signature against the embedded public key, and matching **APK signing certificate** before installation.
- **Zero Embedded Secrets & Privacy:** Repositories and release packages contain no local IPs, private server addresses, passwords, or API keys; sensitive settings are stored on-device in Android Keystore (`AES-256-GCM`), and the macOS tool and browser extension contain no tracking or telemetry.
