---
title: "Csatlakozási útmutató"
reference_version: 97d1b88975a17b794a7e547469227598
---

## Csatlakozás az Akatsukihoz: Patcher

- Töltsd le az Akatsuki Patchert, amelyet [itt](https://akatsuki.gg/patcher) találsz.
- Futtasd az Akatsuki Patchert.
- Jó játékot az Akatsukin!

A patcher technikai információkat küld nekünk az [adatvédelmi szabályzatunkban](https://akatsuki.gg/doc/privacy) leírtak szerint.

## Csatlakozás az Akatsukihoz: Windows-parancsikon

- Keresd meg a számítógépeden az `osu!.exe` alkalmazást.
- Kattints jobb gombbal az `osu!.exe` fájlra, és válaszd a **Parancsikon létrehozása** lehetőséget.
- Kattints jobb gombbal az újonnan létrehozott parancsikonra, és válaszd a **Tulajdonságok** lehetőséget.
- A **Tulajdonságok** ablakban írd be a `-devserver akatsuki.gg` kapcsolót a **Cél** mező végére.
- A módosítások mentéséhez kattints az **Alkalmaz** gombra.
- Zárd be a **Tulajdonságok** ablakot.
- Indítsd el a játékot a parancsikonról.
- Jó játékot az Akatsukin!

Videós útmutatót is találsz [itt](https://youtu.be/vN8zqgmN_kI)!

## Csatlakozás az Akatsukihoz: Linux 

- Nyisd meg az osu! indítószkriptjét.
- Ha az `osu!.exe` után még nem szerepel a `"$@"`, írd oda. Például a `wine osu\!.exe` sort módosítsd erre: `wine osu\!.exe "$@"`.
- A szkript indításakor add hozzá a `-devserver akatsuki.gg` kapcsolót. Ha például általában az `./osu.sh` paranccsal indítod az osu!-t, futtasd ezt: `./osu.sh -devserver akatsuki.gg`.

Ha kizárólag az Akatsukin játszol, a `"$@"` helyére beírhatod a `-devserver akatsuki.gg` kapcsolót. Így nem kell minden alkalommal begépelned a szerver címét, amikor játszani szeretnél!

## Csatlakozás az Akatsukihoz: macOS

### Ha közvetlenül az `osu!.exe` fájlt futtatod: 
- Keresd meg az **EXE Flags** mezőt a fájl tulajdonságai között.
- Írd be a `-devserver akatsuki.gg` kapcsolót az argumentumok mezőjébe.
- Mentsd a módosításokat, majd indítsd el a szokásos módon.
- Jó játékot az Akatsukin!

### Ha az `osu!.exe` fájlt egy bat fájlon (`execute.bat`) keresztül futtatod:
- Nyisd meg a **bat fájlt** egy szövegszerkesztőben.
- Írd be a `-devserver akatsuki.gg` kapcsolót ugyanabba a sorba, ahol a start `C:\osu!\osu!.exe` szerepel.
- Mentsd a módosításokat, majd indítsd el a szokásos módon.
- Jó játékot az Akatsukin!

## Visszatérés a Banchóra:

- Töröld a `-devserver akatsuki.gg` parancsot abból a parancsikonból, amellyel az osu!-t indítod.

Érdemes legalább két parancsikont tartanod: egyet a [hivatalos szerverhez](https://osu.ppy.sh), egy másikat pedig az Akatsukihoz. Biztonsági okokból minden szerverváltáskor újra meg kell adnod a bejelentkezési adataidat.

## Hibaelhárítás:

- Ha bármilyen problémád van, keress minket bátran a [Discordunkon](https://akatsuki.gg/discord)!
