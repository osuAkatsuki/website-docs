---
title: "Aika 명령어"
reference_version: d1336ea03d0d21a2a691c3e191a7bd7d
---

Akatsuki의 채팅 봇 Aika가 지원하는 명령어예요.  

### 일반 명령어
- `!roll` - 0부터 100 사이의 숫자를 무작위로 뽑아요  
- `!roll <num>` - 0부터 num 사이의 숫자를 무작위로 뽑아요  
- `!help` - 도움말을 표시해요  

### FAQ 명령어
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

### Tillerino와 비슷한 명령어
Aika에는 Tillerino와 비슷한 명령어가 몇 가지 있어요. 이 명령어들은 Aika에게 개인 메시지(PM)로 보낼 때만 작동해요. PP 시스템은 osu!standard와 osu!mania에만 적용되어 있다는 점을 기억해 주세요. 비트맵 추천 기능은 아직 지원하지 않지만, 나중에 추가될 수 있기를 바라고 있어요.

- `/np` - 지금 재생 중인 곡의 PP를 표시해요 (osu!standard 곡만 가능)  
- `!last` - 마지막으로 제출한 점수의 정보를 표시해요 (osu!standard 점수라면 획득한 PP도 표시)  
- `!with <mods>` - 직전에 요청한 비트맵에 원하는 모드를 적용했을 때의 PP를 표시해요. 지원하는 모드는 `NF, EZ, HD, HR, DT, HT, NC, FL, SO, RX, AP.`예요. 모드를 여러 개 쓸 때는 띄어 쓰지 마세요 (예: `!with HDHR`)

### 관리자 명령어
- `!system restart` - 서버를 재시작해요. 모든 유저의 접속이 끊겼다가 자동으로 다시 연결돼요  
- `!system status` - 서버 상태를 표시해요  
- `!system reload` - Bancho 설정(RAP에서 편집할 수 있는 설정)을 다시 불러와요  
- `!system maintenance on/off` - Bancho 점검 모드를 켜거나 꺼요  
- `!moderated on/off` - 현재 채널의 중재 모드(moderated mode)를 켜거나 꺼요  
- `!silence <username> <count> <unit (s/m/h/d)> <reason>` - 유저를 침묵시켜요  
- `!unsilence <target>` - 대상 유저의 침묵을 해제해요   
- `!kick <username>` - 유저를 서버에서 추방해요  
- `!ban <username>` - 유저를 밴하고 추방해요  
- `!unban <username>` - 유저의 밴을 해제해요  
- `!restrict <username>` - 유저를 제한해요  
- `!unrestrict <username>` - 유저의 제한을 해제해요  
- `!alert <message>` - Bancho에 접속 중인 모든 유저에게 알림을 보내요  
- `!alertu  <username> <message>` - 특정 유저에게 알림을 보내요
