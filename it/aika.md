---
title: "Comandi di Aika"
reference_version: d1336ea03d0d21a2a691c3e191a7bd7d
---

Questi sono i comandi supportati da Aika, il nostro bot della chat.  

### Comandi generali
- `!roll` - Restituisce un numero casuale da 0 a 100  
- `!roll <num>` - Restituisce un numero casuale da 0 a num  
- `!help` - Mostra il messaggio di aiuto  

### Comandi FAQ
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

### Comandi in stile Tillerino
Aika ha alcuni comandi simili a quelli di Tillerino. Funzionano solo se li invii ad Aika in un messaggio privato. Ricorda che il sistema dei PP è stato implementato solo per osu!standard e osu!mania. Al momento il bot non supporta i consigli sulle beatmap: questa funzionalità arriverà più avanti, si spera.

- `/np` - Mostra i PP della canzone in riproduzione (solo se è una canzone di osu!standard)  
- `!last` - Mostra le informazioni sull'ultimo punteggio inviato (e i PP ottenuti, se era un punteggio di osu!standard)  
- `!with <mods>` - Mostra i PP dell'ultima beatmap richiesta con le mod indicate. Le mod supportate sono `NF, EZ, HD, HR, DT, HT, NC, FL, SO, RX, AP.`. Non usare spazi per indicare più mod (es: `!with HDHR`)

### Comandi per admin
- `!system restart` - Riavvia il server. Tutti verranno disconnessi e riconnessi automaticamente  
- `!system status` - Mostra lo stato del server  
- `!system reload` - Ricarica le impostazioni di Bancho (quelle modificabili da RAP)  
- `!system maintenance on/off` - Attiva/disattiva la modalità manutenzione di Bancho  
- `!moderated on/off` - Attiva/disattiva la modalità moderata nel canale attuale  
- `!silence <username> <count> <unit (s/m/h/d)> <reason>` - Silenzia un utente  
- `!unsilence <target>` - Rimuove il silenziamento dell'utente indicato   
- `!kick <username>` - Espelle un utente dal server  
- `!ban <username>` - Banna ed espelle qualcuno  
- `!unban <username>` - Rimuove il ban a qualcuno  
- `!restrict <username>` - Mette qualcuno in modalità limitata  
- `!unrestrict <username>` - Toglie qualcuno dalla modalità limitata  
- `!alert <message>` - Invia una notifica a tutti gli utenti connessi a Bancho  
- `!alertu  <username> <message>` - Invia una notifica a un utente specifico
