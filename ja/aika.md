---
title: "Aikaのコマンド"
reference_version: d1336ea03d0d21a2a691c3e191a7bd7d
---

チャットbotのAikaで使えるコマンドの一覧です。  

### 一般コマンド
- `!roll` - 0から100までの数字をランダムに返します  
- `!roll <num>` - 0からnumまでの数字をランダムに返します  
- `!help` - ヘルプメッセージを表示します  

### FAQコマンド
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

### Tillerino風コマンド
Aikaには、Tillerinoに似たコマンドがいくつかあります。これらのコマンドは、AikaにPMで送った場合にのみ動作します。なお、PPシステムが実装されているのはosu!standardとosu!maniaだけなので注意してください。ビートマップのおすすめ機能には今のところ対応していませんが、いずれ追加できればと思っています。

- `/np` - 現在プレイ中の曲のPPを表示します（osu!standardの曲のみ）  
- `!last` - 最後に送信したスコアの情報を表示します（osu!standardのスコアなら、獲得したPPも表示します）  
- `!with <mods>` - 直前にリクエストしたビートマップについて、指定したModでのPPを表示します。対応しているModは`NF, EZ, HD, HR, DT, HT, NC, FL, SO, RX, AP.`です。複数のModを指定するときは、スペースを入れないでください（例：`!with HDHR`）

### 管理者用コマンド
- `!system restart` - サーバーを再起動します。全員の接続がいったん切れ、自動的に再接続されます  
- `!system status` - サーバーの状態を表示します  
- `!system reload` - Banchoの設定（RAPから編集できるもの）を再読み込みします  
- `!system maintenance on/off` - Banchoのメンテナンスモードをオン/オフにします  
- `!moderated on/off` - 現在のチャンネルのモデレートモードをオン/オフにします  
- `!silence <username> <count> <unit (s/m/h/d)> <reason>` - ユーザーをサイレンスにします  
- `!unsilence <target>` - 対象のユーザーのサイレンスを解除します   
- `!kick <username>` - ユーザーをサーバーからキックします  
- `!ban <username>` - ユーザーをBANしてキックします  
- `!unban <username>` - ユーザーのBANを解除します  
- `!restrict <username>` - ユーザーを制限します  
- `!unrestrict <username>` - ユーザーの制限を解除します  
- `!alert <message>` - Banchoに接続している全ユーザーに通知を送信します  
- `!alertu  <username> <message>` - 特定のユーザーに通知を送信します
