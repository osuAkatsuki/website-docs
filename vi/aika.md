---
title: "Các lệnh của Aika"
reference_version: d1336ea03d0d21a2a691c3e191a7bd7d
---

Đây là các lệnh mà Aika, bot chat của chúng mình, hỗ trợ.  

### Lệnh chung
- `!roll` - Trả về một số ngẫu nhiên từ 0 đến 100  
- `!roll <num>` - Trả về một số ngẫu nhiên từ 0 đến num  
- `!help` - Hiện tin nhắn trợ giúp  

### Lệnh FAQ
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

### Lệnh kiểu Tillerino
Aika có một số lệnh tương tự Tillerino. Các lệnh này chỉ hoạt động khi bạn gửi cho Aika qua tin nhắn riêng (PM). Lưu ý rằng hệ thống PP mới chỉ có cho osu!standard và osu!mania. Hiện tại bot chưa hỗ trợ gợi ý beatmap, hy vọng sau này sẽ có tính năng đó.

- `/np` - Hiện PP của bài đang chơi (chỉ khi đó là bài osu!standard)  
- `!last` - Hiện thông tin (và lượng PP nhận được, nếu đó là điểm số osu!standard) về điểm số được gửi lên gần nhất  
- `!with <mods>` - Hiện PP của beatmap đã yêu cầu trước đó với các mod bạn chọn. Các mod được hỗ trợ là `NF, EZ, HD, HR, DT, HT, NC, FL, SO, RX, AP.`. Đừng dùng dấu cách khi nhập nhiều mod (vd: `!with HDHR`)

### Lệnh quản trị
- `!system restart` - Khởi động lại máy chủ. Mọi người sẽ bị ngắt kết nối rồi tự động kết nối lại  
- `!system status` - Hiện trạng thái máy chủ  
- `!system reload` - Tải lại cài đặt của Bancho (những cài đặt có thể chỉnh sửa từ RAP)  
- `!system maintenance on/off` - Bật/tắt chế độ bảo trì của Bancho  
- `!moderated on/off` - Bật/tắt chế độ kiểm duyệt cho kênh hiện tại  
- `!silence <username> <count> <unit (s/m/h/d)> <reason>` - Cấm chat một người dùng  
- `!unsilence <target>` - Gỡ cấm chat cho người dùng được chỉ định   
- `!kick <username>` - Kick một người dùng khỏi máy chủ  
- `!ban <username>` - Ban và kick một người dùng  
- `!unban <username>` - Gỡ ban cho một người dùng  
- `!restrict <username>` - Hạn chế một người dùng  
- `!unrestrict <username>` - Gỡ hạn chế cho một người dùng  
- `!alert <message>` - Gửi thông báo đến mọi người dùng đang kết nối với Bancho  
- `!alertu  <username> <message>` - Gửi thông báo đến một người dùng cụ thể
