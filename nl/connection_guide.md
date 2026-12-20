---
title: "Hoe je verbinding maakt"
reference_version: 97d1b88975a17b794a7e547469227598
---

## Verbinding maken met Akatsuki: patcher

- Download de Akatsuki Patcher. Je vindt hem [hier](https://akatsuki.gg/patcher).
- Start de Akatsuki Patcher.
- Veel plezier met osu! op Akatsuki!

De patcher stuurt ons technische informatie, zoals beschreven in ons [privacybeleid](https://akatsuki.gg/doc/privacy).

## Verbinding maken met Akatsuki: Windows-snelkoppeling

- Zoek het programma `osu!.exe` op je computer.
- Klik met de rechtermuisknop op het bestand `osu!.exe` en kies **Snelkoppeling maken**.
- Klik met de rechtermuisknop op de nieuwe snelkoppeling en kies **Eigenschappen**.
- Voeg in **Eigenschappen** `-devserver akatsuki.gg` toe aan het veld **Doel**.
- Klik op de knop **Toepassen** om de wijzigingen op te slaan.
- Sluit het venster **Eigenschappen**.
- Start het spel via de snelkoppeling.
- Veel plezier met osu! op Akatsuki!

Je vindt [hier](https://youtu.be/vN8zqgmN_kI) ook een video met uitleg!

## Verbinding maken met Akatsuki: Linux 

- Open je startscript voor osu!.
- Staat `"$@"` nog niet achter `osu!.exe`? Voeg het dan toe. Verander bijvoorbeeld `wine osu\!.exe` in `wine osu\!.exe "$@"`.
- Voeg `-devserver akatsuki.gg` toe wanneer je het script start. Als je osu! normaal gesproken start met `./osu.sh`, voer dan `./osu.sh -devserver akatsuki.gg` uit.

Speel je alleen op Akatsuki, dan kun je `"$@"` vervangen door `-devserver akatsuki.gg`. Zo hoef je het serveradres niet elke keer in te typen als je wilt spelen!

## Verbinding maken met Akatsuki: macOS

### Als je `osu!.exe` rechtstreeks start: 
- Zoek **EXE Flags** in de bestandseigenschappen.
- Voeg `-devserver akatsuki.gg` toe aan het argumentenveld.
- Sla de wijzigingen op en start het spel zoals je gewend bent.
- Veel plezier met osu! op Akatsuki!

### Als je `osu!.exe` via een bat-bestand (`execute.bat`) start:
- Open het **bat-bestand** in een teksteditor.
- Voeg `-devserver akatsuki.gg` toe op dezelfde regel als start `C:\osu!\osu!.exe`.
- Sla de wijzigingen op en start het bestand zoals je gewend bent.
- Veel plezier met osu! op Akatsuki!

## Teruggaan naar Bancho:

- Verwijder `-devserver akatsuki.gg` uit de snelkoppeling waarmee je osu! start.

We raden je aan om minstens twee snelkoppelingen te hebben: één voor de [officiële server](https://osu.ppy.sh) en één voor Akatsuki. Om veiligheidsredenen moet je je inloggegevens opnieuw invoeren, elke keer dat je van server wisselt.

## Problemen oplossen:

- Als je ergens problemen mee hebt, neem dan gerust contact met ons op via onze [Discord](https://akatsuki.gg/discord)!
