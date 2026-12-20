---
title: "Näin yhdistät"
reference_version: 97d1b88975a17b794a7e547469227598
---

## Näin yhdistät Akatsukiin: Patcher

- Lataa Akatsuki Patcher [täältä](https://akatsuki.gg/patcher).
- Käynnistä Akatsuki Patcher.
- Pidä hauskaa pelatessasi osu!a Akatsukissa!

Patcher lähettää meille teknisiä tietoja [tietosuojakäytännössämme](https://akatsuki.gg/doc/privacy) kuvatulla tavalla.

## Näin yhdistät Akatsukiin: Windowsin pikakuvake

- Etsi `osu!.exe`-sovellus tietokoneeltasi.
- Napsauta `osu!.exe`-tiedostoa hiiren kakkospainikkeella ja valitse **Luo pikakuvake**.
- Napsauta juuri luotua pikakuvaketta hiiren kakkospainikkeella ja valitse **Ominaisuudet**.
- Lisää **Ominaisuudet**-ikkunassa `-devserver akatsuki.gg` **Kohde**-kentän loppuun.
- Tallenna muutokset napsauttamalla **Käytä**-painiketta.
- Sulje **Ominaisuudet**-ikkuna.
- Käynnistä peli pikakuvakkeesta.
- Pidä hauskaa pelatessasi osu!a Akatsukissa!

Löydät myös video-ohjeen [täältä](https://youtu.be/vN8zqgmN_kI)!

## Näin yhdistät Akatsukiin: Linux 

- Avaa osu!n käynnistysskripti.
- Jos tiedostonimen `osu!.exe` perässä ei vielä ole merkintää `"$@"`, lisää se. Muuta esimerkiksi `wine osu\!.exe` muotoon `wine osu\!.exe "$@"`.
- Kun käynnistät skriptin, lisää komentoon `-devserver akatsuki.gg`. Jos esimerkiksi käynnistät osu!n yleensä komennolla `./osu.sh`, suorita `./osu.sh -devserver akatsuki.gg`.

Jos pelaat ainoastaan Akatsukissa, voit korvata merkinnän `"$@"` tekstillä `-devserver akatsuki.gg`. Näin sinun ei tarvitse kirjoittaa palvelimen osoitetta joka kerta, kun haluat pelata!

## Näin yhdistät Akatsukiin: macOS

### Jos käynnistät `osu!.exe`-tiedoston suoraan: 
- Etsi tiedoston ominaisuuksista kohta **EXE Flags**.
- Lisää `-devserver akatsuki.gg` argumenttikenttään.
- Tallenna muutokset ja käynnistä peli tavalliseen tapaan.
- Pidä hauskaa pelatessasi osu!a Akatsukissa!

### Jos käynnistät `osu!.exe`-tiedoston bat-tiedostolla (`execute.bat`):
- Avaa **bat-tiedosto** tekstieditorissa.
- Lisää `-devserver akatsuki.gg` samalle riville, jolla on start `C:\osu!\osu!.exe`.
- Tallenna muutokset ja käynnistä tiedosto tavalliseen tapaan.
- Pidä hauskaa pelatessasi osu!a Akatsukissa!

## Näin palaat Banchoon:

- Poista `-devserver akatsuki.gg` -komento pikakuvakkeesta, jolla käynnistät osu!n.

Suosittelemme pitämään vähintään kahta pikakuvaketta: yhtä [viralliselle palvelimelle](https://osu.ppy.sh) ja toista Akatsukille. Turvallisuussyistä sinun täytyy antaa kirjautumistietosi uudelleen aina, kun vaihdat palvelinta.

## Vianmääritys:

- Jos kohtaat ongelmia, ota rohkeasti yhteyttä [Discordissamme](https://akatsuki.gg/discord)!
