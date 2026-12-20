---
title: "Aika 指令"
reference_version: d1336ea03d0d21a2a691c3e191a7bd7d
---

以下是我們的聊天機器人 Aika 支援的指令。  

### 一般指令
- `!roll` - 隨機傳回 0 到 100 之間的數字  
- `!roll <num>` - 隨機傳回 0 到 num 之間的數字  
- `!help` - 顯示說明訊息  

### 常見問題指令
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

### 類似 Tillerino 的指令
Aika 有一些和 Tillerino 類似的指令。這些指令只有在你私訊 Aika 時才有作用。請記得,PP 系統目前只在 osu!standard 和 osu!mania 中實作。機器人目前還不支援推薦圖譜,希望之後會加入這項功能。

- `/np` - 顯示目前播放歌曲的 PP(僅限 osu!standard 的歌曲)  
- `!last` - 顯示最近一次上傳成績的資訊(如果是 osu!standard 成績,也會顯示獲得的 PP)  
- `!with <mods>` - 顯示上一張查詢的圖譜在使用指定 Mods 時的 PP。支援的 Mods 有 `NF, EZ, HD, HR, DT, HT, NC, FL, SO, RX, AP.`。使用多個 Mods 時,中間不要加空格(例如:`!with HDHR`)

### 管理員指令
- `!system restart` - 重新啟動伺服器。所有人都會斷線,並自動重新連線  
- `!system status` - 顯示伺服器狀態  
- `!system reload` - 重新載入 Bancho 設定(可以在 RAP 中編輯的那些設定)  
- `!system maintenance on/off` - 開啟/關閉 Bancho 維護模式  
- `!moderated on/off` - 開啟/關閉目前頻道的管制模式  
- `!silence <username> <count> <unit (s/m/h/d)> <reason>` - 禁言使用者  
- `!unsilence <target>` - 解除目標使用者的禁言   
- `!kick <username>` - 將使用者踢出伺服器  
- `!ban <username>` - 封鎖並踢出使用者  
- `!unban <username>` - 解除封鎖使用者  
- `!restrict <username>` - 限制使用者  
- `!unrestrict <username>` - 解除使用者的限制  
- `!alert <message>` - 傳送通知給所有連上 Bancho 的使用者  
- `!alertu  <username> <message>` - 傳送通知給指定的使用者
