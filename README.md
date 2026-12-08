<p align="center">
  <img src="assets/kolay-logo.svg" alt="Kolay" width="132">
</p>

<h1 align="center">Kolay Projeleri</h1>

<p align="center">
  Kişisel kullanım için geliştirilmiş; hafif, bağımlılıkları minimumda tutulan <b>Android</b>, <b>macOS</b> ve <b>tarayıcı</b> uygulamaları.<br>
  Tüm projelerde <b>gizli bilgi barındırmayan temiz kaynak kod</b> ve <b>doğrulanabilir sürüm akışı</b> esas alınır.
</p>

---

## 📱 Android Uygulamaları

| Proje | Platform | Son Sürüm | Açıklama | İndir |
|---|---|---|---|---|
| **[Kolay-Android-Toolkit](https://github.com/makolay322/Kolay-Android-Toolkit)** | Android 10+ | [![Kolay](https://img.shields.io/github/v/release/makolay322/Kolay-Android-Toolkit?label=&color=1596B0)](https://github.com/makolay322/Kolay-Android-Toolkit/releases/latest) | Belge tarayıcı (kamera & Wi-Fi eSCL), çevrimdışı OCR, PDF düzenleyici & okuyucu, Dosyalar & Samba, medya oynatıcı, Namaz, Kıble ve dahası. | [Kolay.apk](https://github.com/makolay322/Kolay-Android-Toolkit/releases/latest) |
| **[Kolay-Fit](https://github.com/makolay322/Kolay-Fit)** | Android 8+ (TR/EN) | [![Fit](https://img.shields.io/github/v/release/makolay322/Kolay-Fit?label=&color=2E9E6B)](https://github.com/makolay322/Kolay-Fit/releases/latest) | Tamamen çevrimdışı çalışan adaptif fitness uygulaması: 77 hareket, kademeli zorluk artışı, kalori/protein & kilo takibi ve seri motivasyonu. | [Kolay-Fit.apk](https://github.com/makolay322/Kolay-Fit/releases/latest) |
| **[Kolay-Portal](https://github.com/makolay322/Kolay-Portal)** | Android 7+ | [![Portal](https://img.shields.io/github/v/release/makolay322/Kolay-Portal?label=&color=D97757)](https://github.com/makolay322/Kolay-Portal/releases/latest) | Kişisel ev sunucusu paneli için tam ekran 0-bar WebWrapper, LAN/Tailscale otomatik geçiş ve arka plan `ntfy` bildirim istemcisi. | [Portal.apk](https://github.com/makolay322/Kolay-Portal/releases/latest) |
| **[Kolay-Antigravity](https://github.com/makolay322/Kolay-Antigravity)** | Android 7+ | [![Antigravity](https://img.shields.io/github/v/release/makolay322/Kolay-Antigravity?label=&color=B86BFF)](https://github.com/makolay322/Kolay-Antigravity/releases/latest) | Antigravity Remote Control için adres çubuğu olmayan, tema uyumlu tam ekran hafif WebView istemcisi. | [Antigravity.apk](https://github.com/makolay322/Kolay-Antigravity/releases/latest) |

## 🖥️ macOS

| Proje | Platform | Sürüm | Açıklama | Bağlantı |
|---|---|---|---|---|
| **[kolay-eq-for-mac](https://github.com/makolay322/kolay-eq-for-mac)** | macOS 14.4+ (EN/TR) | Kaynaktan derleme | Yalnızca seçilen ses çıkışına uygulanan, sanal sürücü ve harici bağımlılık gerektirmeyen (Core Audio process taps) menü çubuğu parametrik ekolayzırı. | [Kurulum](https://github.com/makolay322/kolay-eq-for-mac#install) |

## 🌐 Tarayıcı Uzantıları

| Proje | Platform | Son Sürüm | Açıklama | Bağlantı |
|---|---|---|---|---|
| **[Kolay-for-Youtube](https://github.com/makolay322/Kolay-for-Youtube)** | Chrome · Edge · Brave · Firefox 140+ | [![KYT](https://img.shields.io/github/v/release/makolay322/Kolay-for-Youtube?label=&color=EF4444)](https://github.com/makolay322/Kolay-for-Youtube/releases/latest) | YouTube arayüzünü sadeleştiren, site geneli video hız kısayolları ve tek tık Gemini özeti ekleyen Manifest V3 uzantısı. | [Web Sitesi](https://makolay322.github.io/Kolay-for-Youtube/) · [Sürümler](https://github.com/makolay322/Kolay-for-Youtube/releases/latest) |

---

## 🔒 Ortak Mimari ve Güvenlik İlkeleri

- **Açılışta Kendini Güncelleme:** Dört Android uygulamasının tamamı açılışta GitHub Releases `manifest.json` dosyasını denetler.
- **Kriptografik Doğrulama:** İndirilen her APK; **SHA-256**, gömülü açık anahtara karşı **ECDSA P-256** imza ve yüklü uygulamayla aynı **APK sertifikası** doğrulanmadan kurulmaz.
- **Sıfır Gömülü Sır & Gizlilik:** Depolarda ve dağıtılan paketlerde yerel IP, özel sunucu adresi, parola veya API anahtarı bulunmaz; hassas ayarlar cihazda Android Keystore (`AES-256-GCM`) ile saklanır, macOS aracı ve tarayıcı uzantısı izleme/telemetri barındırmaz.
