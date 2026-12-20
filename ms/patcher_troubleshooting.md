---
title: "Penyelesaian Masalah Patcher"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## Saya tak boleh hidupkan miss/fail untuk Relax semasa menggunakan patcher!
Kalau anda tak nampak dua pilihan "Akatsuki" di bahagian atas menu pilihan, maksudnya patcher itu sebenarnya belum dimuatkan ke dalam game. Biasanya ini berlaku kerana Windows Defender tersilap mengesan fail patcher sebagai fail berniat jahat. Oleh sebab tak banyak yang dapat kami lakukan tentang hal ini, satu-satunya cara untuk menyelesaikannya ialah dengan mematikan Windows Defender buat **sementara**:

- Buka menu tetapan **Keselamatan Windows (Windows Security)** dengan membuka **Menu Mula (Start Menu)** dan menaip "Windows Security".
- Pilih **Perlindungan virus & ancaman (Virus & threat protection)**.
- Di bawah **Tetapan perlindungan virus & ancaman (Virus & threat protection settings)**, pilih **Urus tetapan (Manage settings)**.
- Matikan **Perlindungan masa nyata (Real-time protection)**.
- Muat turun semula patcher dari [halaman muat turun rasmi](https://akatsuki.gg/patcher).

Perlu diingat bahawa perlindungan masa nyata akan dihidupkan semula secara automatik selepas beberapa lama. Jadi, untuk mengelakkan masalah ini berulang, anda disyorkan supaya mengecualikan fail patcher daripada Windows Defender:

- Di menu **Tetapan perlindungan virus & ancaman (Virus & threat protection settings)** yang sama, skrol ke bawah sehingga anda nampak **Pengecualian (Exclusions)**.
- Pilih **Tambah atau alih keluar pengecualian (Add or remove exclusions)** (anda mungkin perlu memberikan keistimewaan pentadbir kepada aplikasi itu).
- Pilih **Tambah pengecualian (Add an exclusion)** > **Fail (File)** dan pilih fail boleh laku patcher.
- Anda mungkin juga perlu mengecualikan folder temp, yang turut mengandungi fail yang diperlukan oleh patcher:
- Pilih **Tambah pengecualian (Add an exclusion)** > **Folder**, dan taip `%temp%` pada bar alamat di bahagian atas.
- Klik **Pilih Folder (Select Folder)**.

## Saya tak boleh main apa-apa beatmap semasa menggunakan patcher! ("Beatmap could not be loaded successfully")
Untuk menyelesaikan masalah ini, anda mesti menetapkan semula lokasi folder osu! anda menggunakan patcher:

- Buka fail boleh laku patcher.
- Klik pilihan **Locate**, dan pergi ke folder osu! anda.
- Klik **Pilih Folder (Select Folder)**.
- Lancarkan osu! menggunakan patcher.

## Saya tak boleh lancarkan patcher! (OS Error 10061)
Anda cuba melancarkan versi lama patcher yang tidak lagi disokong. Sila muat turun versi terkini patcher dari [halaman muat turun rasmi](https://akatsuki.gg/patcher).

## Saya masih menghadapi masalah!
Kalau anda masih menghadapi masalah selepas mengikuti panduan ini, sila buka tiket di [Discord](https://akatsuki.gg/discord) kami dan terangkan masalah itu. Kami akan cuba sedaya upaya untuk membantu!
