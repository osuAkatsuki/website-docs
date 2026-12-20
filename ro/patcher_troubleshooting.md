---
title: "Rezolvarea problemelor cu patcherul"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## Nu pot activa missurile pe Relax/failul pe Relax când folosesc patcherul!
Dacă nu vezi cele două opțiuni „Akatsuki” în partea de sus a meniului de opțiuni, înseamnă că patcherul nu a fost de fapt încărcat în joc. De obicei, asta se întâmplă pentru că Windows Defender marchează din greșeală fișierele patcherului ca fiind periculoase. Cum nu prea avem ce face în privința asta, singura soluție este să dezactivezi **temporar** Windows Defender:

- Deschide setările **Securitate Windows** (Windows Security): deschide **meniul Start** și scrie „Securitate Windows”.
- Selectează **Protecție împotriva virușilor și a amenințărilor** (Virus & threat protection).
- Sub **Setări protecție împotriva virușilor și a amenințărilor** (Virus & threat protection settings), selectează **Gestionare setări** (Manage settings).
- Dezactivează **Protecție în timp real** (Real-time protection).
- Descarcă din nou patcherul de pe [pagina oficială de descărcare](https://akatsuki.gg/patcher).

Reține că protecția în timp real se va reactiva automat după un timp, așa că, pentru ca problema să nu mai apară, îți recomandăm să excluzi fișierul patcherului din Windows Defender:

- În același meniu **Setări protecție împotriva virușilor și a amenințărilor** (Virus & threat protection settings), derulează în jos până vezi **Excluderi** (Exclusions).
- Selectează **Adăugați sau eliminați excluderi** (Add or remove exclusions) (s-ar putea să fie nevoie să acorzi aplicației privilegii de administrator).
- Selectează **Adăugați o excludere** (Add an exclusion) > **Fișier** (File) și alege fișierul executabil al patcherului.
- S-ar putea să fie nevoie să excluzi și folderul temp, care conține și el fișiere necesare patcherului:
- Selectează **Adăugați o excludere** (Add an exclusion) > **Folder** și scrie `%temp%` în bara de adrese din partea de sus.
- Dă clic pe **Selectare folder** (Select Folder).

## Nu pot juca niciun beatmap când folosesc patcherul! („Beatmap could not be loaded successfully”)
Ca să rezolvi problema, trebuie să indici din nou folderul osu! cu ajutorul patcherului:

- Deschide fișierul executabil al patcherului.
- Dă clic pe opțiunea **Locate** și navighează până la folderul tău osu!.
- Dă clic pe **Selectare folder** (Select Folder).
- Lansează osu! folosind patcherul.

## Nu pot lansa patcherul! (OS Error 10061)
Încerci să lansezi o versiune veche a patcherului, care nu mai este acceptată. Descarcă cea mai recentă versiune a patcherului de pe [pagina oficială de descărcare](https://akatsuki.gg/patcher).

## Tot am probleme!
Dacă tot ai probleme după ce ai urmat acest ghid, deschide un tichet pe serverul nostru de [Discord](https://akatsuki.gg/discord) și descrie problema. Vom face tot posibilul să te ajutăm!
