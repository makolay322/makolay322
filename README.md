# Merhaba 👋 — Kolay Projeleri

Kişisel kullanım için geliştirilmiş, hafif, bağımlılıkları minimumda tutulan Android ve tarayıcı uygulamaları. Tüm projelerde **gizli bilgi barındırmayan temiz kaynak kod** ve **imzalı/doğrulanabilir sürüm akışı** esas alınır.

## 📦 Uygulamalar

| Proje | Platform | Son Sürüm | Açıklama | İndir / Bağlantı |
|---|---|---|---|---|
| **[Kolay-Android-Toolkit](https://github.com/makolay322/Kolay-Android-Toolkit)** | Android 10+ | [![Kolay](https://img.shields.io/github/v/release/makolay322/Kolay-Android-Toolkit?label=&color=1596B0)](https://github.com/makolay322/Kolay-Android-Toolkit/releases/latest) | Belge tarayıcı (kamera & Wi-Fi eSCL), OCR, PDF düzenleyici & okuyucu, Dosyalar & Samba, medya oynatıcı, Namaz, Kıble ve dahası. | [Kolay.apk](https://github.com/makolay322/Kolay-Android-Toolkit/releases/latest) |
| **[Kolay-Portal](https://github.com/makolay322/Kolay-Portal)** | Android 7+ | [![Portal](https://img.shields.io/github/v/release/makolay322/Kolay-Portal?label=&color=D97757)](https://github.com/makolay322/Kolay-Portal/releases/latest) | Kişisel haber API, ntfy bildirim akışı, yönetim paneli, uzak portal ve bilgi tabanı için 3 temalı Android kabuğu. | [Portal.apk](https://github.com/makolay322/Kolay-Portal/releases/latest) |
| **[Kolay-Antigravity](https://github.com/makolay322/Kolay-Antigravity)** | Android 7+ | [![Antigravity](https://img.shields.io/github/v/release/makolay322/Kolay-Antigravity?label=&color=B86BFF)](https://github.com/makolay322/Kolay-Antigravity/releases/latest) | Antigravity Remote Control için adres çubuğu olmayan, tam ekran WebView istemcisi. | [Antigravity.apk](https://github.com/makolay322/Kolay-Antigravity/releases/latest) |
| **[Kolay-for-Youtube](https://github.com/makolay322/Kolay-for-Youtube)** | Chrome · Firefox | [![KYT](https://img.shields.io/github/v/release/makolay322/Kolay-for-Youtube?label=&color=EF4444)](https://github.com/makolay322/Kolay-for-Youtube/releases/latest) | YouTube arayüzünü iyileştiren, site geneli video hız kısayolları ve tek tık özet ekleyen Manifest V3 uzantısı. | [Web Sitesi](https://makolay322.github.io/Kolay-for-Youtube/) |

## 🔒 Ortak Mimari ve Güvenlik İlkeleri

- **Açılışta Kendini Güncelleme:** Üç Android uygulamasının tamamı uygulama açılışında GitHub Releases `manifest.json` dosyasını denetler.
- **Kriptografik Doğrulama:** İndirilen her APK; **SHA-256**, gömülü açık anahtara karşı **ECDSA P-256** imza ve yüklü uygulamayla aynı **APK sertifikası** doğrulanmadan kurulmaz.
- **Sıfır Gömülü Sır:** Repolarda ve dağıtılan APK'larda hiçbir yerel IP, sunucu adresi, parola veya API anahtarı bulunmaz; kullanıcı ayarları cihazda Android Keystore (`AES-256-GCM`) ile saklanır.
