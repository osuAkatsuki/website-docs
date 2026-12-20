---
title: "Aikan komennot"
reference_version: d1336ea03d0d21a2a691c3e191a7bd7d
---

Nämä ovat komennot, joita chattibottimme Aika tukee.  

### Yleiset komennot
- `!roll` - Antaa satunnaisen luvun väliltä 0–100  
- `!roll <num>` - Antaa satunnaisen luvun nollan ja annetun luvun (num) väliltä  
- `!help` - Näyttää ohjeviestin  

### FAQ-komennot
- `!faq rules`  
- `!faq swearing`  
- `!faq spam`  
- `!faq offend`  
- `!faq english`  
- `!faq github`  
- `!faq discord`  
- `!faq blog`  
- `!faq changelog`  
- `!faq status`  

### Tillerinon kaltaiset komennot
Aikalla on joitakin samanlaisia komentoja kuin Tillerinolla. Ne toimivat vain, jos lähetät ne Aikalle yksityisviestillä. Muista, että PP-järjestelmä on käytössä vain pelimuodoissa osu!standard ja osu!mania. Botti ei tällä hetkellä tue beatmap-suosituksia, mutta toivottavasti sekin ominaisuus tulee myöhemmin.

- `/np` - Näyttää parhaillaan soivan kappaleen PP:t (vain jos se on osu!standard-kappale)  
- `!last` - Näyttää tiedot viimeksi lähetetystä tuloksesta (ja siitä saadut PP:t, jos se oli osu!standard-tulos)  
- `!with <mods>` - Näyttää edellisen pyydetyn beatmapin PP:t valituilla modeilla. Tuetut modit ovat `NF, EZ, HD, HR, DT, HT, NC, FL, SO, RX, AP.`. Älä käytä välilyöntejä, jos valitset useita modeja (esim. `!with HDHR`)

### Ylläpitäjien komennot
- `!system restart` - Käynnistää palvelimen uudelleen. Kaikkien yhteys katkeaa ja muodostuu automaattisesti uudelleen  
- `!system status` - Näyttää palvelimen tilan  
- `!system reload` - Lataa uudelleen Bancho-asetukset (ne, joita voi muokata RAP:ssa)  
- `!system maintenance on/off` - Ottaa Banchon huoltotilan käyttöön tai pois käytöstä  
- `!moderated on/off` - Ottaa nykyisen kanavan moderoidun tilan käyttöön tai pois käytöstä  
- `!silence <username> <count> <unit (s/m/h/d)> <reason>` - Hiljentää käyttäjän  
- `!unsilence <target>` - Poistaa kohteen hiljennyksen   
- `!kick <username>` - Potkii käyttäjän pois palvelimelta  
- `!ban <username>` - Bannaa käyttäjän ja potkii hänet pois  
- `!unban <username>` - Poistaa käyttäjän bannin  
- `!restrict <username>` - Rajoittaa käyttäjää  
- `!unrestrict <username>` - Poistaa käyttäjän rajoituksen  
- `!alert <message>` - Lähettää ilmoituksen kaikille Banchoon yhdistäneille käyttäjille  
- `!alertu  <username> <message>` - Lähettää ilmoituksen tietylle käyttäjälle
