---
title: "Cara Menyambung"
reference_version: 97d1b88975a17b794a7e547469227598
---

## Cara Menyambung ke Akatsuki: Patcher

- Muat turun Akatsuki Patcher [di sini](https://akatsuki.gg/patcher).
- Jalankan Akatsuki Patcher.
- Selamat bermain osu! di Akatsuki!

Patcher ini menghantar maklumat teknikal kepada kami, seperti yang diterangkan dalam [dasar privasi](https://akatsuki.gg/doc/privacy) kami.

## Cara Menyambung ke Akatsuki: Shortcut Windows

- Cari aplikasi `osu!.exe` pada komputer anda.
- Klik kanan pada fail `osu!.exe` dan pilih **Cipta pintasan (Create Shortcut)**.
- Klik kanan pada shortcut yang baru dicipta itu dan pilih **Sifat (Properties)**.
- Dalam **Sifat (Properties)**, tambah `-devserver akatsuki.gg` pada medan **Sasaran (Target)**.
- Klik butang **Guna (Apply)** untuk menyimpan perubahan.
- Tutup tetingkap **Sifat (Properties)**.
- Jalankan game melalui shortcut itu.
- Selamat bermain osu! di Akatsuki!

Tutorial video juga boleh ditonton [di sini](https://youtu.be/vN8zqgmN_kI)!

## Cara Menyambung ke Akatsuki: Linux 

- Buka skrip pelancaran osu! anda.
- Jika `"$@"` belum ada selepas `osu!.exe`, tambahkannya. Contohnya, ubah `wine osu\!.exe` kepada `wine osu\!.exe "$@"`.
- Semasa melancarkan skrip itu, tambah `-devserver akatsuki.gg`. Contohnya, jika anda biasanya menggunakan `./osu.sh` untuk melancarkan osu!, jalankan `./osu.sh -devserver akatsuki.gg`.

Jika anda hanya bermain di Akatsuki, anda boleh menggantikan `"$@"` dengan `-devserver akatsuki.gg`. Dengan cara ini, anda tak perlu menaip alamat server setiap kali mahu bermain!

## Cara Menyambung ke Akatsuki: macOS

### Jika anda menjalankan `osu!.exe` secara terus: 
- Cari **EXE Flags** dalam sifat fail (properties).
- Tambah `-devserver akatsuki.gg` pada kotak argumen.
- Simpan perubahan, kemudian jalankannya seperti biasa.
- Selamat bermain osu! di Akatsuki!

### Jika anda menjalankan `osu!.exe` melalui fail bat (`execute.bat`):
- Buka **fail bat** itu dalam editor fail.
- Tambah `-devserver akatsuki.gg` pada baris yang sama dengan start `C:\osu!\osu!.exe`.
- Simpan perubahan, kemudian jalankannya seperti biasa.
- Selamat bermain osu! di Akatsuki!

## Cara Kembali ke Bancho:

- Buang command `-devserver akatsuki.gg` daripada shortcut yang anda gunakan untuk melancarkan osu!.

Anda disyorkan menyimpan sekurang-kurangnya dua shortcut: satu untuk [server rasmi](https://osu.ppy.sh) dan satu lagi untuk Akatsuki. Atas sebab keselamatan, anda perlu memasukkan semula maklumat log masuk anda setiap kali bertukar server.

## Penyelesaian masalah:

- Jika anda menghadapi sebarang masalah, jangan segan untuk menghubungi kami melalui [Discord](https://akatsuki.gg/discord) kami!
