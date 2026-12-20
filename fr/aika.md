---
title: "Commandes d'Aika"
reference_version: d1336ea03d0d21a2a691c3e191a7bd7d
---

Voici les commandes prises en charge par Aika, notre bot de chat.  

### Commandes générales
- `!roll` - Renvoie un nombre aléatoire entre 0 et 100  
- `!roll <num>` - Renvoie un nombre aléatoire entre 0 et num  
- `!help` - Affiche le message d'aide  

### Commandes de FAQ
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

### Commandes à la Tillerino
Aika a quelques commandes semblables à celles de Tillerino. Elles ne fonctionnent que si tu les envoies à Aika en MP. N'oublie pas que le système de PP n'est en place que pour osu!standard et osu!mania. Pour l'instant, le bot ne peut pas recommander de beatmaps ; cette fonctionnalité arrivera plus tard, on l'espère.

- `/np` - Affiche les PP de la map en cours (uniquement si c'est une map osu!standard)  
- `!last` - Affiche les infos du dernier score envoyé (et les PP gagnés, si c'était un score osu!standard)  
- `!with <mods>` - Affiche les PP de la dernière beatmap demandée avec les mods de ton choix. Les mods pris en charge sont `NF, EZ, HD, HR, DT, HT, NC, FL, SO, RX, AP.`. Ne mets pas d'espaces entre les mods si tu en indiques plusieurs (ex. : `!with HDHR`)

### Commandes d'admin
- `!system restart` - Redémarre le serveur. Tout le monde sera déconnecté puis reconnecté automatiquement  
- `!system status` - Affiche l'état du serveur  
- `!system reload` - Recharge les paramètres de bancho (ceux qui sont modifiables depuis RAP)  
- `!system maintenance on/off` - Active/désactive le mode maintenance de bancho  
- `!moderated on/off` - Active/désactive le mode modéré dans le canal actuel  
- `!silence <username> <count> <unit (s/m/h/d)> <reason>` - Réduit un utilisateur au silence  
- `!unsilence <target>` - Lève le silence de la cible   
- `!kick <username>` - Expulse un utilisateur du serveur  
- `!ban <username>` - Bannit et expulse quelqu'un  
- `!unban <username>` - Débannit quelqu'un  
- `!restrict <username>` - Restreint quelqu'un  
- `!unrestrict <username>` - Lève la restriction de quelqu'un  
- `!alert <message>` - Envoie une notification à tous les utilisateurs connectés à bancho  
- `!alertu  <username> <message>` - Envoie une notification à un utilisateur précis
