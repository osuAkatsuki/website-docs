---
title: "Mengatasi Masalah Patcher"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## Aku tidak bisa mengaktifkan miss/fail untuk Relax saat memakai patcher!
Kalau kamu tidak melihat dua opsi "Akatsuki" di bagian atas menu pengaturan, artinya patcher sebenarnya belum dimuat ke dalam game. Biasanya ini terjadi karena Windows Defender salah mendeteksi file patcher sebagai file berbahaya. Karena tidak banyak yang bisa kami lakukan soal ini, satu-satunya cara untuk mengatasinya adalah menonaktifkan Windows Defender untuk **sementara**:

- Buka menu pengaturan **Keamanan Windows** dengan membuka **Menu Mulai** lalu mengetik "Keamanan Windows".
- Pilih **Perlindungan virus & ancaman**.
- Di bagian **Pengaturan perlindungan virus & ancaman**, pilih **Kelola pengaturan**.
- Nonaktifkan **Perlindungan real-time**.
- Download ulang patcher dari [halaman download resmi](https://akatsuki.gg/patcher).

Perlu diingat bahwa perlindungan real-time akan otomatis aktif kembali setelah beberapa waktu. Jadi, supaya masalah ini tidak terulang, sebaiknya kecualikan file patcher dari Windows Defender:

- Di menu **Pengaturan perlindungan virus & ancaman** yang sama, scroll ke bawah sampai kamu melihat **Pengecualian**.
- Pilih **Tambahkan atau hapus pengecualian** (kamu mungkin perlu memberikan hak administrator ke aplikasi itu).
- Pilih **Tambahkan pengecualian** > **File**, lalu pilih file executable patcher.
- Kamu mungkin juga perlu mengecualikan folder temp, yang juga berisi file yang dibutuhkan patcher:
- Pilih **Tambahkan pengecualian** > **Folder**, lalu ketik `%temp%` di bilah alamat di bagian atas.
- Klik **Pilih Folder**.

## Aku tidak bisa memainkan beatmap apa pun saat memakai patcher! ("Beatmap could not be loaded successfully")
Untuk mengatasi masalah ini, kamu harus menentukan ulang lokasi folder osu! kamu lewat patcher:

- Buka file executable patcher.
- Klik opsi **Locate**, lalu cari folder osu! kamu.
- Klik **Pilih Folder**.
- Jalankan osu! lewat patcher.

## Aku tidak bisa menjalankan patcher! (OS Error 10061)
Kamu mencoba menjalankan patcher versi lama yang sudah tidak didukung lagi. Silakan download patcher versi terbaru dari [halaman download resmi](https://akatsuki.gg/patcher).

## Masalahku masih belum teratasi!
Kalau kamu masih mengalami masalah setelah mengikuti panduan ini, silakan buka tiket di [Discord](https://akatsuki.gg/discord) kami dan jelaskan masalahnya. Kami akan berusaha sebaik mungkin untuk membantu!
