---
title: "คำสั่งของ Aika"
reference_version: d1336ea03d0d21a2a691c3e191a7bd7d
---

นี่คือคำสั่งที่ใช้กับ Aika แชทบอทของเราได้  

### คำสั่งทั่วไป
- `!roll` - สุ่มตัวเลขตั้งแต่ 0 ถึง 100  
- `!roll <num>` - สุ่มตัวเลขตั้งแต่ 0 ถึง num  
- `!help` - แสดงข้อความช่วยเหลือ  

### คำสั่งคำถามที่พบบ่อย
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

### คำสั่งแบบ Tillerino
Aika มีคำสั่งบางอย่างที่คล้ายกับของ Tillerino คำสั่งเหล่านี้ใช้ได้เฉพาะตอนที่ส่งหา Aika ทาง PM เท่านั้น อย่าลืมว่าระบบ PP มีเฉพาะใน osu!standard และ osu!mania ตอนนี้บอทยังแนะนำ beatmap ไม่ได้ แต่หวังว่าจะมีฟีเจอร์นี้ตามมาทีหลัง

- `/np` - แสดง PP ของเพลงที่กำลังเล่นอยู่ (เฉพาะเพลงของ osu!standard)  
- `!last` - แสดงข้อมูลของคะแนนล่าสุดที่ส่งเข้าระบบ (รวมถึง PP ที่ได้ ถ้าเป็นคะแนนของ osu!standard)  
- `!with <mods>` - แสดง PP ของ beatmap ที่ขอดูก่อนหน้านี้ เมื่อใช้ mods ที่ระบุ โดย mods ที่รองรับคือ `NF, EZ, HD, HR, DT, HT, NC, FL, SO, RX, AP.` ถ้าใส่หลาย mods ไม่ต้องเว้นวรรค (เช่น `!with HDHR`)

### คำสั่งแอดมิน
- `!system restart` - รีสตาร์ทเซิร์ฟเวอร์ ทุกคนจะหลุดออกแล้วเชื่อมต่อใหม่โดยอัตโนมัติ  
- `!system status` - แสดงสถานะเซิร์ฟเวอร์  
- `!system reload` - โหลดการตั้งค่าของ Bancho ใหม่ (ส่วนที่แก้ไขได้จาก RAP)  
- `!system maintenance on/off` - เปิด/ปิดโหมดปิดปรับปรุงของ Bancho  
- `!moderated on/off` - เปิด/ปิดโหมด moderated ของห้องแชทปัจจุบัน  
- `!silence <username> <count> <unit (s/m/h/d)> <reason>` - ปิดเสียงผู้ใช้  
- `!unsilence <target>` - ยกเลิกการปิดเสียงของ target   
- `!kick <username>` - เตะผู้ใช้ออกจากเซิร์ฟเวอร์  
- `!ban <username>` - แบนผู้ใช้และเตะออกจากเซิร์ฟเวอร์  
- `!unban <username>` - ปลดแบนผู้ใช้  
- `!restrict <username>` - จำกัดสิทธิ์ผู้ใช้  
- `!unrestrict <username>` - ยกเลิกการจำกัดสิทธิ์ผู้ใช้  
- `!alert <message>` - ส่งการแจ้งเตือนถึงผู้ใช้ทุกคนที่เชื่อมต่อกับ Bancho อยู่  
- `!alertu  <username> <message>` - ส่งการแจ้งเตือนถึงผู้ใช้ที่ระบุ
