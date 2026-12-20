---
title: "Patcher Sorun Giderme"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## Patcher'ı kullanırken Relax'te miss'leri/fail olmayı açamıyorum!
Ayarlar menüsünün en üstünde iki "Akatsuki" seçeneğini görmüyorsan patcher aslında oyuna yüklenmemiş demektir. Bunun nedeni genellikle Windows Defender'ın patcher dosyalarını yanlışlıkla kötü amaçlı olarak işaretlemesidir. Bu konuda bizim yapabileceğimiz pek bir şey olmadığından, sorunu çözmenin tek yolu Windows Defender'ı **geçici olarak** kapatmaktır:

- **Başlat Menüsü**'nü açıp "Windows Güvenliği" yazarak **Windows Güvenliği** ayarlarını aç.
- **Virüs ve tehdit koruması**'nı seç.
- **Virüs ve tehdit koruması ayarları** altında **Ayarları yönet**'i seç.
- **Gerçek zamanlı koruma**'yı kapat.
- Patcher'ı [resmî indirme sayfasından](https://akatsuki.gg/patcher) yeniden indir.

Gerçek zamanlı korumanın bir süre sonra otomatik olarak yeniden açılacağını unutma. Bu yüzden sorunun tekrarlanmaması için patcher dosyasını Windows Defender'ın dışında tutmanı öneririz:

- Aynı **Virüs ve tehdit koruması ayarları** menüsünde, **Dışlamalar**'ı görene kadar aşağı kaydır.
- **Dışlama ekle veya kaldır**'ı seç (uygulamaya yönetici ayrıcalıkları vermen gerekebilir).
- **Dışlama ekle** > **Dosya**'yı seç ve patcher'ın yürütülebilir dosyasını seç.
- Patcher için gereken dosyaların bir kısmı temp klasöründe olduğundan bu klasörü de dışlaman gerekebilir:
- **Dışlama ekle** > **Klasör**'ü seç ve üstteki adres çubuğuna `%temp%` yaz.
- **Klasör Seç**'e tıkla.

## Patcher'ı kullanırken hiçbir beatmap'i oynayamıyorum! ("Beatmap could not be loaded successfully")
Bu sorunu çözmek için patcher üzerinden osu! klasörünün konumunu yeniden belirtmen gerekiyor:

- Patcher'ın yürütülebilir dosyasını aç.
- **Locate** (Konumu bul) seçeneğine tıkla ve osu! klasörüne git.
- **Klasör Seç**'e tıkla.
- osu!'yu patcher ile başlat.

## Patcher'ı başlatamıyorum! (OS Error 10061)
Patcher'ın artık desteklenmeyen eski bir sürümünü başlatmaya çalışıyorsun. Lütfen patcher'ın en son sürümünü [resmî indirme sayfasından](https://akatsuki.gg/patcher) indir.

## Hâlâ sorun yaşıyorum!
Bu rehberi uyguladıktan sonra hâlâ sorun yaşıyorsan lütfen [Discord](https://akatsuki.gg/discord) sunucumuzda bir ticket aç ve sorunu anlat. Yardımcı olmak için elimizden geleni yapacağız!
