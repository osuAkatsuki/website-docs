---
title: "Så ansluter du"
reference_version: 97d1b88975a17b794a7e547469227598
---

## Så ansluter du till Akatsuki: Patcher

- Ladda ner Akatsuki Patcher, som du hittar [här](https://akatsuki.gg/patcher).
- Kör Akatsuki Patcher.
- Ha så kul med osu! på Akatsuki!

Patchern skickar teknisk information till oss, enligt beskrivningen i vår [integritetspolicy](https://akatsuki.gg/doc/privacy).

## Så ansluter du till Akatsuki: Genväg i Windows

- Leta upp programmet `osu!.exe` på din dator.
- Högerklicka på filen `osu!.exe` och välj **Skapa genväg**.
- Högerklicka på den nya genvägen och välj **Egenskaper**.
- I **Egenskaper** lägger du till `-devserver akatsuki.gg` i fältet **Mål**.
- Klicka på knappen **Verkställ** för att spara ändringarna.
- Stäng fönstret **Egenskaper**.
- Starta spelet från genvägen.
- Ha så kul med osu! på Akatsuki!

Det finns också en videoguide [här](https://youtu.be/vN8zqgmN_kI)!

## Så ansluter du till Akatsuki: Linux 

- Öppna ditt startskript för osu!.
- Om `"$@"` inte redan står efter `osu!.exe` lägger du till det. Ändra till exempel `wine osu\!.exe` till `wine osu\!.exe "$@"`.
- Lägg till `-devserver akatsuki.gg` när du startar skriptet. Om du till exempel brukar starta osu! med `./osu.sh` kör du `./osu.sh -devserver akatsuki.gg`.

Om du bara spelar på Akatsuki kan du ersätta `"$@"` med `-devserver akatsuki.gg`. Då slipper du skriva in serveradressen varje gång du vill spela!

## Så ansluter du till Akatsuki: macOS

### Om du kör `osu!.exe` direkt: 
- Leta efter **EXE Flags** i filens egenskaper.
- Lägg till `-devserver akatsuki.gg` i rutan för argument.
- Spara ändringarna och starta sedan som vanligt.
- Ha så kul med osu! på Akatsuki!

### Om du kör `osu!.exe` via en bat-fil (`execute.bat`):
- Öppna **bat-filen** i en textredigerare.
- Lägg till `-devserver akatsuki.gg` på samma rad som start `C:\osu!\osu!.exe`.
- Spara ändringarna och kör sedan filen som vanligt.
- Ha så kul med osu! på Akatsuki!

## Så går du tillbaka till Bancho:

- Ta bort kommandot `-devserver akatsuki.gg` från genvägen som du startar osu! med.

Vi rekommenderar att du har minst två genvägar: en för den [officiella servern](https://osu.ppy.sh) och en för Akatsuki. Av säkerhetsskäl måste du ange dina inloggningsuppgifter på nytt varje gång du byter server.

## Felsökning:

- Om du får problem är du välkommen att kontakta oss på vår [Discord](https://akatsuki.gg/discord)!
