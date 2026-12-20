---
title: "Patcherin vianmääritys"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## En saa Relaxin missejä tai failaamista käyttöön patcherilla!
Jos et näe asetusvalikon yläosassa kahta ”Akatsuki”-asetusta, patcher ei ole oikeasti latautunut peliin. Yleensä tämä johtuu siitä, että Windows Defender tunnistaa patcherin tiedostot virheellisesti haitallisiksi. Emme voi juurikaan vaikuttaa tähän, joten ainoa tapa korjata ongelma on poistaa Windows Defender **tilapäisesti** käytöstä:

- Avaa **Windowsin suojaus** (Windows Security) -asetusvalikko avaamalla **Käynnistä-valikko** ja kirjoittamalla ”Windowsin suojaus”.
- Valitse **Virus- ja uhkasuojaus** (Virus & threat protection).
- Valitse kohdasta **Virus- ja uhkasuojauksen asetukset** (Virus & threat protection settings) **Hallitse asetuksia** (Manage settings).
- Poista **Reaaliaikainen suojaus** (Real-time protection) käytöstä.
- Lataa patcher uudelleen [viralliselta lataussivulta](https://akatsuki.gg/patcher).

Huomaa, että reaaliaikainen suojaus menee jonkin ajan kuluttua automaattisesti takaisin päälle. Jotta ongelma ei toistuisi, patcherin tiedosto kannattaa lisätä Windows Defenderin poikkeuksiin:

- Vieritä samassa **Virus- ja uhkasuojauksen asetukset** -valikossa alaspäin, kunnes näet kohdan **Poikkeukset** (Exclusions).
- Valitse **Lisää tai poista poikkeuksia** (Add or remove exclusions). Sinun täytyy ehkä antaa sovellukselle järjestelmänvalvojan oikeudet.
- Valitse **Lisää poikkeus** (Add an exclusion) > **Tiedosto** (File) ja valitse patcherin suoritettava tiedosto.
- Sinun täytyy ehkä lisätä poikkeuksiin myös temp-kansio, jossa on niin ikään patcherin tarvitsemia tiedostoja:
- Valitse **Lisää poikkeus** (Add an exclusion) > **Kansio** (Folder) ja kirjoita yläreunan osoiteriville `%temp%`.
- Napsauta **Valitse kansio** (Select Folder).

## En voi pelata mitään beatmapeja patcherilla! (”Beatmap could not be loaded successfully”)
Korjaa ongelma määrittämällä osu!-kansiosi sijainti uudelleen patcherilla:

- Avaa patcherin suoritettava tiedosto.
- Napsauta **Locate**-painiketta ja siirry osu!-kansioosi.
- Napsauta **Valitse kansio** (Select Folder).
- Käynnistä osu! patcherilla.

## En saa patcheria käynnistymään! (OS Error 10061)
Yrität käynnistää patcherin vanhaa versiota, jota ei enää tueta. Lataa patcherin uusin versio [viralliselta lataussivulta](https://akatsuki.gg/patcher).

## Minulla on edelleen ongelmia!
Jos ongelmat jatkuvat, vaikka olet noudattanut tätä ohjetta, avaa tiketti [Discordissamme](https://akatsuki.gg/discord) ja kuvaile ongelma. Teemme parhaamme auttaaksemme!
