---
title: "Nasıl Bağlanılır"
reference_version: 97d1b88975a17b794a7e547469227598
---

## Akatsuki'ye Nasıl Bağlanılır: Patcher

- Akatsuki Patcher'ı [buradan](https://akatsuki.gg/patcher) indir.
- Akatsuki Patcher'ı çalıştır.
- Akatsuki'de osu! oynamanın keyfini çıkar!

Patcher, [gizlilik politikamızda](https://akatsuki.gg/doc/privacy) açıklandığı şekilde bize teknik bilgiler gönderir.

## Akatsuki'ye Nasıl Bağlanılır: Windows Kısayolu

- Bilgisayarında `osu!.exe` uygulamasını bul.
- `osu!.exe` dosyasına sağ tıkla ve **Kısayol oluştur** seçeneğini seç.
- Yeni oluşturulan kısayola sağ tıkla ve **Özellikler** seçeneğini seç.
- **Özellikler** penceresinde, **Hedef** alanına `-devserver akatsuki.gg` ekle.
- Değişiklikleri kaydetmek için **Uygula** düğmesine tıkla.
- **Özellikler** penceresini kapat.
- Oyunu bu kısayoldan çalıştır.
- Akatsuki'de osu! oynamanın keyfini çıkar!

Videolu anlatıma da [buradan](https://youtu.be/vN8zqgmN_kI) ulaşabilirsin!

## Akatsuki'ye Nasıl Bağlanılır: Linux 

- osu! başlatma betiğini aç.
- `osu!.exe` ifadesinden sonra `"$@"` yoksa ekle. Örneğin, `wine osu\!.exe` satırını `wine osu\!.exe "$@"` olarak değiştir.
- Betiği başlatırken `-devserver akatsuki.gg` ekle. Örneğin, osu!'yu genelde `./osu.sh` ile başlatıyorsan `./osu.sh -devserver akatsuki.gg` komutunu çalıştır.

Yalnızca Akatsuki'de oynuyorsan `"$@"` yerine `-devserver akatsuki.gg` yazabilirsin. Böylece her oynamak istediğinde sunucu adresini yazman gerekmez!

## Akatsuki'ye Nasıl Bağlanılır: macOS

### `osu!.exe` dosyasını doğrudan çalıştırıyorsan: 
- Dosya özelliklerinde **EXE Flags** alanını bul.
- Argüman kutusuna `-devserver akatsuki.gg` ekle.
- Değişiklikleri kaydet, ardından oyunu normal şekilde çalıştır.
- Akatsuki'de osu! oynamanın keyfini çıkar!

### `osu!.exe` dosyasını bir bat dosyasıyla (`execute.bat`) çalıştırıyorsan:
- **bat dosyasını** bir dosya düzenleyicide aç.
- start `C:\osu!\osu!.exe` ile aynı satıra `-devserver akatsuki.gg` ekle.
- Değişiklikleri kaydet, ardından dosyayı normal şekilde çalıştır.
- Akatsuki'de osu! oynamanın keyfini çıkar!

## Bancho'ya Nasıl Dönülür:

- osu!'yu başlatmak için kullandığın kısayoldan `-devserver akatsuki.gg` komutunu kaldır.

En az iki kısayol bulundurman önerilir: biri [resmî sunucu](https://osu.ppy.sh), diğeri Akatsuki için. Güvenlik nedeniyle, her sunucu değiştirdiğinde giriş bilgilerini yeniden girmen gerekir.

## Sorun Giderme:

- Herhangi bir sorun yaşarsan [Discord](https://akatsuki.gg/discord) sunucumuzdan bize ulaşabilirsin!
