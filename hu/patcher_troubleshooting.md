---
title: "A patcher hibaelhárítása"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## Nem tudom bekapcsolni a Relax misseket/failelést a patcher használatakor!
Ha nem látod a két „Akatsuki” opciót a beállítások menü tetején, akkor a patcher valójában nem töltődött be a játékba. Ennek általában az az oka, hogy a Windows Defender tévesen kártevőnek jelöli a patcher fájljait. Mivel ez ellen mi nem sokat tehetünk, a hibát csak úgy tudod megoldani, ha **ideiglenesen** kikapcsolod a Windows Defendert:

- Nyisd meg a **Windows biztonság** (Windows Security) beállításait: nyisd meg a **Start menüt**, és írd be, hogy „Windows biztonság”.
- Válaszd a **Vírus- és veszélyforrások elleni védelem** (Virus & threat protection) lehetőséget.
- A **Vírus- és veszélyforrások elleni védelem beállításai** (Virus & threat protection settings) alatt válaszd a **Beállítások kezelése** (Manage settings) lehetőséget.
- Kapcsold ki a **Valós idejű védelmet** (Real-time protection).
- Töltsd le újra a patchert a [hivatalos letöltési oldalról](https://akatsuki.gg/patcher).

Fontos tudni, hogy a valós idejű védelem egy idő után automatikusan visszakapcsol, ezért a hiba ismétlődésének elkerülésére ajánlott kizárásként felvenni a patcher fájlját a Windows Defenderben:

- Ugyanebben a **Vírus- és veszélyforrások elleni védelem beállításai** menüben görgess lefelé, amíg meg nem látod a **Kizárások** (Exclusions) részt.
- Válaszd a **Kizárások hozzáadása vagy eltávolítása** (Add or remove exclusions) lehetőséget (lehet, hogy rendszergazdai jogosultságot kell adnod az alkalmazásnak).
- Válaszd a **Kizárás hozzáadása** (Add an exclusion) > **Fájl** (File) lehetőséget, és jelöld ki a patcher futtatható fájlját.
- Lehet, hogy a temp mappát is ki kell zárnod, mert abban is vannak a patcherhez szükséges fájlok:
- Válaszd a **Kizárás hozzáadása** (Add an exclusion) > **Mappa** (Folder) lehetőséget, és írd be a felső címsorba, hogy `%temp%`.
- Kattints a **Mappa kiválasztása** (Select Folder) gombra.

## Egyetlen beatmappel sem tudok játszani a patcher használatakor! („Beatmap could not be loaded successfully”)
A hiba megoldásához újra meg kell adnod az osu! mappád helyét a patcherben:

- Nyisd meg a patcher futtatható fájlját.
- Kattints a **Locate** opcióra, és keresd meg az osu! mappádat.
- Kattints a **Mappa kiválasztása** (Select Folder) gombra.
- Indítsd el az osu!-t a patcherrel.

## Nem tudom elindítani a patchert! (OS Error 10061)
A patcher egy régi, már nem támogatott verzióját próbálod elindítani. Töltsd le a patcher legújabb verzióját a [hivatalos letöltési oldalról](https://akatsuki.gg/patcher).

## Még mindig gondjaim vannak!
Ha az útmutató követése után is gondjaid vannak, nyiss egy ticketet a [Discordunkon](https://akatsuki.gg/discord), és írd le a problémát. Minden tőlünk telhetőt megteszünk, hogy segítsünk!
