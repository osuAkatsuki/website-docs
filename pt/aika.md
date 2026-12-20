---
title: "Comandos da Aika"
reference_version: d1336ea03d0d21a2a691c3e191a7bd7d
---

Estes são os comandos que a Aika, nosso bot do chat, aceita.  

### Comandos gerais
- `!roll` - Retorna um número aleatório de 0 a 100  
- `!roll <num>` - Retorna um número aleatório de 0 a num  
- `!help` - Mostra a mensagem de ajuda  

### Comandos de FAQ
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

### Comandos no estilo do Tillerino
A Aika tem alguns comandos parecidos com os do Tillerino. Eles só funcionam se você os enviar para a Aika por mensagem privada. Lembre-se de que o sistema de PP só foi implementado no osu!standard e no osu!mania. No momento, o bot não recomenda beatmaps; essa função deve chegar mais para a frente, se tudo der certo.

- `/np` - Mostra o PP da música que está tocando (só se for uma música do osu!standard)  
- `!last` - Mostra informações sobre o último score enviado (e o PP ganho, se for um score do osu!standard)  
- `!with <mods>` - Mostra o PP do último beatmap solicitado com os mods que você escolher. Os mods aceitos são `NF, EZ, HD, HR, DT, HT, NC, FL, SO, RX, AP.`. Não use espaços para combinar vários mods (ex.: `!with HDHR`)

### Comandos de admin
- `!system restart` - Reinicia o servidor. Todos serão desconectados e reconectados automaticamente  
- `!system status` - Mostra o status do servidor  
- `!system reload` - Recarrega as configurações do Bancho (as que podem ser editadas pelo RAP)  
- `!system maintenance on/off` - Ativa/desativa o modo de manutenção do Bancho  
- `!moderated on/off` - Ativa/desativa o modo moderado no canal atual  
- `!silence <username> <count> <unit (s/m/h/d)> <reason>` - Silencia um usuário  
- `!unsilence <target>` - Remove o silenciamento do usuário indicado   
- `!kick <username>` - Expulsa um usuário do servidor  
- `!ban <username>` - Bane e expulsa alguém  
- `!unban <username>` - Remove o banimento de alguém  
- `!restrict <username>` - Restringe alguém  
- `!unrestrict <username>` - Remove a restrição de alguém  
- `!alert <message>` - Envia uma notificação a todos os usuários conectados ao Bancho  
- `!alertu  <username> <message>` - Envia uma notificação a um usuário específico
