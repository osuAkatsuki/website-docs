---
title: "Felsökning av patchern"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## Jag kan inte aktivera missar/fail med Relax när jag använder patchern!
Om du inte ser de två "Akatsuki"-alternativen högst upp i inställningsmenyn betyder det att patchern inte har laddats in i spelet. Det beror oftast på att Windows Defender felaktigt flaggar patcherns filer som skadliga. Eftersom det inte finns så mycket vi kan göra åt det är det enda sättet att lösa problemet att **tillfälligt** stänga av Windows Defender:

- Öppna inställningarna för **Windows-säkerhet** genom att öppna **Startmenyn** och skriva "Windows-säkerhet".
- Välj **Virus- och hotskydd**.
- Under **Inställningar för virus- och hotskydd** väljer du **Hantera inställningar**.
- Stäng av **Realtidsskydd**.
- Ladda ner patchern igen från den [officiella nedladdningssidan](https://akatsuki.gg/patcher).

Tänk på att realtidsskyddet slås på igen automatiskt efter ett tag. För att problemet inte ska komma tillbaka rekommenderar vi därför att du undantar patcherfilen från Windows Defender:

- I samma meny, **Inställningar för virus- och hotskydd**, scrollar du ner tills du ser **Undantag**.
- Välj **Lägg till eller ta bort undantag** (du kan behöva ge programmet administratörsbehörighet).
- Välj **Lägg till ett undantag** > **Fil** och välj patcherns körbara fil.
- Du kan även behöva undanta temp-mappen, som också innehåller filer som patchern behöver:
- Välj **Lägg till ett undantag** > **Mapp** och skriv `%temp%` i adressfältet högst upp.
- Klicka på **Välj mapp**.

## Jag kan inte spela några beatmaps när jag använder patchern! ("Beatmap could not be loaded successfully")
För att lösa problemet måste du ange var din osu!-mapp finns på nytt med hjälp av patchern:

- Öppna patcherns körbara fil.
- Klicka på alternativet **Locate** (hitta) och leta upp din osu!-mapp.
- Klicka på **Välj mapp**.
- Starta osu! med patchern.

## Jag kan inte starta patchern! (OS Error 10061)
Du försöker starta en gammal version av patchern som inte längre stöds. Ladda ner den senaste versionen av patchern från den [officiella nedladdningssidan](https://akatsuki.gg/patcher).

## Jag har fortfarande problem!
Om du fortfarande har problem efter att ha följt den här guiden kan du öppna ett ärende på vår [Discord](https://akatsuki.gg/discord) och beskriva problemet. Vi gör vårt bästa för att hjälpa dig!
