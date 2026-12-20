---
title: "Aika-commando's"
reference_version: d1336ea03d0d21a2a691c3e191a7bd7d
---

Dit zijn de commando's die Aika, onze chatbot, ondersteunt.  

### Algemene commando's
- `!roll` - Geeft een willekeurig getal van 0 tot en met 100  
- `!roll <num>` - Geeft een willekeurig getal van 0 tot en met num  
- `!help` - Toont het helpbericht  

### FAQ-commando's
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

### Tillerino-achtige commando's
Aika heeft een paar commando's die lijken op die van Tillerino. Ze werken alleen als je ze via een privébericht naar Aika stuurt. Let op: het pp-systeem is alleen beschikbaar voor osu!standard en osu!mania. De bot kan op dit moment nog geen beatmaps aanbevelen; die functie komt er later hopelijk wel.

- `/np` - Toont de pp voor het nummer dat nu speelt (alleen als het een osu!standard-nummer is)  
- `!last` - Toont info over de laatst ingestuurde score (en de behaalde pp, als het een osu!standard-score was)  
- `!with <mods>` - Toont de pp voor de laatst opgevraagde beatmap met de opgegeven mods. Ondersteunde mods zijn `NF, EZ, HD, HR, DT, HT, NC, FL, SO, RX, AP.`. Gebruik geen spaties tussen meerdere mods (bijv. `!with HDHR`)

### Admincommando's
- `!system restart` - Herstart de server. Iedereen wordt automatisch losgekoppeld en opnieuw verbonden  
- `!system status` - Toont de serverstatus  
- `!system reload` - Laadt de bancho-instellingen opnieuw (de instellingen die je via RAP kunt bewerken)  
- `!system maintenance on/off` - Zet de onderhoudsmodus van bancho aan/uit  
- `!moderated on/off` - Zet de gemodereerde modus voor het huidige kanaal aan/uit  
- `!silence <username> <count> <unit (s/m/h/d)> <reason>` - Legt een gebruiker het zwijgen op  
- `!unsilence <target>` - Heft de silence van de opgegeven gebruiker op   
- `!kick <username>` - Kickt een gebruiker van de server  
- `!ban <username>` - Bant en kickt iemand  
- `!unban <username>` - Maakt iemands ban ongedaan  
- `!restrict <username>` - Geeft iemand een restriction  
- `!unrestrict <username>` - Heft iemands restriction op  
- `!alert <message>` - Stuurt een melding naar elke gebruiker die met bancho verbonden is  
- `!alertu  <username> <message>` - Stuurt een melding naar een specifieke gebruiker
