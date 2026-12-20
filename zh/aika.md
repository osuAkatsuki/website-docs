---
title: "Aika 指令"
reference_version: d1336ea03d0d21a2a691c3e191a7bd7d
---

以下是我们的聊天机器人 Aika 支持的指令。  

### 常规指令
- `!roll` - 返回一个 0 到 100 之间的随机数  
- `!roll <num>` - 返回一个 0 到 num 之间的随机数  
- `!help` - 显示帮助信息  

### FAQ 指令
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

### 类似 Tillerino 的指令
Aika 有一些和 Tillerino 类似的指令。这些指令只有通过私信发送给 Aika 才有效。请记住,PP 系统目前只在 osu!standard 和 osu!mania 中实现。机器人暂时还不支持推荐谱面,希望以后能加上这个功能。

- `/np` - 显示当前播放歌曲的 PP(仅限 osu!standard 谱面)  
- `!last` - 显示最近一次提交的成绩的信息(如果是 osu!standard 成绩,还会显示获得的 PP)  
- `!with <mods>` - 显示上一次查询的谱面在指定 Mods 下的 PP。支持的 Mods 有 `NF, EZ, HD, HR, DT, HT, NC, FL, SO, RX, AP.`。使用多个 Mods 时不要加空格(例如:`!with HDHR`)

### 管理员指令
- `!system restart` - 重启服务器。所有人都会断开连接,然后自动重连  
- `!system status` - 显示服务器状态  
- `!system reload` - 重新加载 Bancho 设置(可在 RAP 中编辑的那些)  
- `!system maintenance on/off` - 开启/关闭 Bancho 维护模式  
- `!moderated on/off` - 开启/关闭当前频道的管制模式  
- `!silence <username> <count> <unit (s/m/h/d)> <reason>` - 禁言用户  
- `!unsilence <target>` - 解除目标用户的禁言   
- `!kick <username>` - 将用户踢出服务器  
- `!ban <username>` - 封禁并踢出用户  
- `!unban <username>` - 解除用户的封禁  
- `!restrict <username>` - 限制用户  
- `!unrestrict <username>` - 解除用户的限制  
- `!alert <message>` - 向所有已连接到 Bancho 的用户发送通知  
- `!alertu  <username> <message>` - 向指定用户发送通知
