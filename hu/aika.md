---
title: "Aika parancsai"
reference_version: d1336ea03d0d21a2a691c3e191a7bd7d
---

Ezeket a parancsokat ismeri Aika, a chatbotunk.  

### Általános parancsok
- `!roll` - Véletlenszerű számot ad 0 és 100 között  
- `!roll <num>` - Véletlenszerű számot ad 0 és num között  
- `!help` - Megjeleníti a súgóüzenetet  

### GYIK-parancsok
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

### Tillerino-szerű parancsok
Aikának van néhány olyan parancsa, amely Tillerino parancsaihoz hasonlít. Ezek csak akkor működnek, ha privát üzenetben küldöd el őket Aikának. Ne feledd, hogy a PP-rendszer csak osu!standard és osu!mania módban van megvalósítva. A bot jelenleg nem tud beatmapeket ajánlani, ez a funkció remélhetőleg később érkezik majd.

- `/np` - Megmutatja az éppen játszott dalért járó PP-t (csak ha osu!standard dalról van szó)  
- `!last` - Megmutatja a legutóbb beküldött pontszám adatait (és a kapott PP-t, ha osu!standard pontszám volt)  
- `!with <mods>` - Megmutatja a legutóbb lekért beatmapért járó PP-t a megadott modokkal. A támogatott modok: `NF, EZ, HD, HR, DT, HT, NC, FL, SO, RX, AP.`. Több mod megadásakor ne használj szóközt (pl.: `!with HDHR`)

### Adminparancsok
- `!system restart` - Újraindítja a szervert. Mindenkinek megszakad a kapcsolata, majd automatikusan újracsatlakozik  
- `!system status` - Megmutatja a szerver állapotát  
- `!system reload` - Újratölti a Bancho beállításait (azokat, amelyek a RAP-ból szerkeszthetők)  
- `!system maintenance on/off` - Be-/kikapcsolja a Bancho karbantartási módját  
- `!moderated on/off` - Be-/kikapcsolja a moderált módot az aktuális csatornán  
- `!silence <username> <count> <unit (s/m/h/d)> <reason>` - Elnémít egy felhasználót  
- `!unsilence <target>` - Feloldja a megadott felhasználó némítását   
- `!kick <username>` - Kirúg egy felhasználót a szerverről  
- `!ban <username>` - Kitilt és kirúg valakit  
- `!unban <username>` - Feloldja valakinek a kitiltását  
- `!restrict <username>` - Korlátoz valakit  
- `!unrestrict <username>` - Feloldja valakinek a korlátozását  
- `!alert <message>` - Értesítést küld minden felhasználónak, aki csatlakozik a Banchóhoz  
- `!alertu  <username> <message>` - Értesítést küld egy adott felhasználónak
