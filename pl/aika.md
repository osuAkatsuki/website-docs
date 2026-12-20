---
title: "Komendy Aiki"
reference_version: d1336ea03d0d21a2a691c3e191a7bd7d
---

Oto komendy, które obsługuje Aika, nasz bot na czacie.  

### Komendy ogólne
- `!roll` - Zwraca losową liczbę od 0 do 100  
- `!roll <num>` - Zwraca losową liczbę od 0 do num  
- `!help` - Wyświetla pomoc  

### Komendy FAQ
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

### Komendy w stylu Tillerino
Aika ma kilka komend podobnych do tych, które zna Tillerino. Działają tylko wtedy, gdy wyślesz je do Aiki w prywatnej wiadomości. Pamiętaj, że system PP działa tylko w osu!standard i osu!mania. Bot na razie nie poleca beatmap, ale mamy nadzieję, że ta funkcja pojawi się później.

- `/np` - Pokazuje PP za aktualnie odtwarzany utwór (tylko jeśli to utwór z osu!standard)  
- `!last` - Pokazuje informacje o ostatnim przesłanym wyniku (oraz zdobyte PP, jeśli był to wynik w osu!standard)  
- `!with <mods>` - Pokazuje PP za ostatnio sprawdzaną beatmapę z wybranymi modami. Obsługiwane mody to `NF, EZ, HD, HR, DT, HT, NC, FL, SO, RX, AP.`. Jeśli podajesz kilka modów, nie oddzielaj ich spacjami (np. `!with HDHR`)

### Komendy dla adminów
- `!system restart` - Restartuje serwer. Wszyscy zostaną rozłączeni i automatycznie połączeni ponownie  
- `!system status` - Pokazuje status serwera  
- `!system reload` - Ponownie wczytuje ustawienia Bancho (te, które można edytować w RAP)  
- `!system maintenance on/off` - Włącza/wyłącza tryb konserwacji Bancho  
- `!moderated on/off` - Włącza/wyłącza tryb moderowany na bieżącym kanale  
- `!silence <username> <count> <unit (s/m/h/d)> <reason>` - Wycisza użytkownika  
- `!unsilence <target>` - Zdejmuje wyciszenie z podanego użytkownika   
- `!kick <username>` - Wyrzuca użytkownika z serwera  
- `!ban <username>` - Banuje i wyrzuca użytkownika  
- `!unban <username>` - Odbanowuje użytkownika  
- `!restrict <username>` - Ogranicza konto użytkownika  
- `!unrestrict <username>` - Zdejmuje ograniczenie z konta użytkownika  
- `!alert <message>` - Wysyła powiadomienie do wszystkich użytkowników połączonych z Bancho  
- `!alertu  <username> <message>` - Wysyła powiadomienie do konkretnego użytkownika
