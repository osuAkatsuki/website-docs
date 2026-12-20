---
title: "Aikas kommandon"
reference_version: d1336ea03d0d21a2a691c3e191a7bd7d
---

Det här är kommandona som stöds av Aika, vår chattbot.  

### Allmänna kommandon
- `!roll` - Ger ett slumpmässigt tal från 0 till 100  
- `!roll <num>` - Ger ett slumpmässigt tal från 0 till num  
- `!help` - Visar hjälpmeddelandet  

### FAQ-kommandon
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

### Tillerino-liknande kommandon
Aika har några kommandon som liknar Tillerinos. De fungerar bara om du skickar dem till Aika i ett PM. Kom ihåg att PP-systemet bara finns för osu!standard och osu!mania. Botten kan inte rekommendera beatmaps just nu, men den funktionen kommer förhoppningsvis senare.

- `/np` - Visar PP för låten som spelas just nu (bara om det är en osu!standard-låt)  
- `!last` - Visar info om den senast inskickade scoren (och hur mycket PP den gav, om det var en osu!standard-score)  
- `!with <mods>` - Visar PP för den senast efterfrågade beatmapen med de mods du anger. Mods som stöds är `NF, EZ, HD, HR, DT, HT, NC, FL, SO, RX, AP.`. Använd inte mellanslag mellan flera mods (t.ex. `!with HDHR`)

### Adminkommandon
- `!system restart` - Startar om servern. Alla kopplas från och ansluts igen automatiskt  
- `!system status` - Visar serverns status  
- `!system reload` - Laddar om Banchos inställningar (de som kan ändras från RAP)  
- `!system maintenance on/off` - Slår på/av Banchos underhållsläge  
- `!moderated on/off` - Slår på/av modererat läge för den aktuella kanalen  
- `!silence <username> <count> <unit (s/m/h/d)> <reason>` - Tystar en användare  
- `!unsilence <target>` - Häver tystningen av en användare   
- `!kick <username>` - Kickar en användare från servern  
- `!ban <username>` - Bannar och kickar någon  
- `!unban <username>` - Häver någons ban  
- `!restrict <username>` - Gör någon restricted  
- `!unrestrict <username>` - Häver någons restriction  
- `!alert <message>` - Skickar en avisering till alla användare som är anslutna till Bancho  
- `!alertu  <username> <message>` - Skickar en avisering till en viss användare
