---
title: "Comandos de Aika"
reference_version: d1336ea03d0d21a2a691c3e191a7bd7d
---

Estos son los comandos que admite Aika, nuestro bot del chat.  

### Comandos generales
- `!roll` - Devuelve un número aleatorio del 0 al 100  
- `!roll <num>` - Devuelve un número aleatorio del 0 a num  
- `!help` - Muestra el mensaje de ayuda  

### Comandos de preguntas frecuentes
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

### Comandos al estilo de Tillerino
Aika tiene algunos comandos parecidos a los de Tillerino. Solo funcionan si se los envías a Aika por mensaje privado. Recuerda que el sistema de PP solo está implementado en osu!standard y osu!mania. Por ahora, el bot no puede recomendar beatmaps; esperamos añadir esa función más adelante.

- `/np` - Muestra los PP de la canción que está sonando (solo si es una canción de osu!standard)  
- `!last` - Muestra información sobre la última puntuación enviada (y los PP obtenidos, si fue una puntuación de osu!standard)  
- `!with <mods>` - Muestra los PP del último beatmap solicitado con los mods que indiques. Los mods compatibles son `NF, EZ, HD, HR, DT, HT, NC, FL, SO, RX, AP.`. No uses espacios para poner varios mods (p. ej., `!with HDHR`)

### Comandos de administración
- `!system restart` - Reinicia el servidor. Todos los usuarios se desconectarán y se volverán a conectar automáticamente  
- `!system status` - Muestra el estado del servidor  
- `!system reload` - Recarga los ajustes de Bancho (los que se pueden editar desde RAP)  
- `!system maintenance on/off` - Activa o desactiva el modo de mantenimiento de Bancho  
- `!moderated on/off` - Activa o desactiva el modo moderado en el canal actual  
- `!silence <username> <count> <unit (s/m/h/d)> <reason>` - Silencia a un usuario  
- `!unsilence <target>` - Quita el silencio al usuario indicado   
- `!kick <username>` - Expulsa a un usuario del servidor  
- `!ban <username>` - Banea y expulsa a alguien  
- `!unban <username>` - Desbanea a alguien  
- `!restrict <username>` - Restringe a alguien  
- `!unrestrict <username>` - Quita la restricción a alguien  
- `!alert <message>` - Envía una notificación a todos los usuarios conectados a Bancho  
- `!alertu  <username> <message>` - Envía una notificación a un usuario concreto
