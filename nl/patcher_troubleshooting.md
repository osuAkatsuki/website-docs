---
title: "Problemen met de patcher oplossen"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## Ik kan relax-misses/failen met Relax niet inschakelen als ik de patcher gebruik!
Als je de twee "Akatsuki"-opties bovenaan het optiemenu niet ziet, is de patcher niet echt in de game geladen. Meestal komt dit doordat Windows Defender de bestanden van de patcher onterecht als schadelijk aanmerkt. Omdat wij hier weinig aan kunnen doen, is de enige oplossing om Windows Defender **tijdelijk** uit te schakelen:

- Open de instellingen van **Windows-beveiliging** door het **Startmenu** te openen en "Windows-beveiliging" te typen.
- Selecteer **Virus- en bedreigingsbeveiliging**.
- Selecteer onder **Instellingen voor virus- en bedreigingsbeveiliging** de optie **Instellingen beheren**.
- Schakel **Realtime-beveiliging** uit.
- Download de patcher opnieuw van de [officiële downloadpagina](https://akatsuki.gg/patcher).

Let op: realtime-beveiliging wordt na een tijdje automatisch weer ingeschakeld. Om te voorkomen dat dit probleem terugkomt, raden we je daarom aan om het patcherbestand uit te sluiten van Windows Defender:

- Scrol in hetzelfde menu **Instellingen voor virus- en bedreigingsbeveiliging** omlaag tot je **Uitsluitingen** ziet.
- Selecteer **Uitsluitingen toevoegen of verwijderen** (mogelijk moet je de app administratorrechten geven).
- Selecteer **Een uitsluiting toevoegen** > **Bestand** en selecteer het uitvoerbare bestand van de patcher.
- Mogelijk moet je ook de tijdelijke map (temp) uitsluiten, want daar staan ook bestanden in die de patcher nodig heeft:
- Selecteer **Een uitsluiting toevoegen** > **Map** en typ `%temp%` in de adresbalk bovenaan.
- Klik op **Map selecteren**.

## Ik kan geen beatmaps spelen als ik de patcher gebruik! ("Beatmap could not be loaded successfully")
Om dit probleem op te lossen, moet je je osu!-map opnieuw aanwijzen in de patcher:

- Open het uitvoerbare bestand van de patcher.
- Klik op de optie **Locate** (zoeken) en ga naar je osu!-map.
- Klik op **Map selecteren**.
- Start osu! met de patcher.

## Ik kan de patcher niet starten! (OS Error 10061)
Je probeert een oude versie van de patcher te starten die niet meer wordt ondersteund. Download de nieuwste versie van de patcher van de [officiële downloadpagina](https://akatsuki.gg/patcher).

## Ik heb nog steeds problemen!
Heb je na het volgen van deze handleiding nog steeds problemen? Open dan een ticket in onze [Discord](https://akatsuki.gg/discord) en beschrijf het probleem. We doen ons best om je te helpen!
