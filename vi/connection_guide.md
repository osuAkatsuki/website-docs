---
title: "Cách kết nối"
reference_version: 97d1b88975a17b794a7e547469227598
---

## Cách kết nối tới Akatsuki: Patcher

- Tải Akatsuki Patcher [tại đây](https://akatsuki.gg/patcher).
- Chạy Akatsuki Patcher.
- Chúc bạn chơi osu! vui vẻ trên Akatsuki!

Patcher sẽ gửi cho chúng mình một số thông tin kỹ thuật, như được mô tả trong [chính sách quyền riêng tư](https://akatsuki.gg/doc/privacy).

## Cách kết nối tới Akatsuki: Shortcut trên Windows

- Tìm ứng dụng `osu!.exe` trên máy tính của bạn.
- Nhấp chuột phải vào tệp `osu!.exe` rồi chọn **Tạo lối tắt (Create Shortcut)**.
- Nhấp chuột phải vào shortcut vừa tạo rồi chọn **Thuộc tính (Properties)**.
- Trong cửa sổ **Thuộc tính (Properties)**, thêm `-devserver akatsuki.gg` vào cuối ô **Đích (Target)**.
- Nhấp vào nút **Áp dụng (Apply)** để lưu thay đổi.
- Đóng cửa sổ **Thuộc tính (Properties)**.
- Chạy game từ shortcut đó.
- Chúc bạn chơi osu! vui vẻ trên Akatsuki!

Bạn cũng có thể xem video hướng dẫn [tại đây](https://youtu.be/vN8zqgmN_kI)!

## Cách kết nối tới Akatsuki: Linux 

- Mở script khởi chạy osu! của bạn.
- Nếu sau `osu!.exe` chưa có `"$@"` thì hãy thêm vào. Ví dụ: sửa `wine osu\!.exe` thành `wine osu\!.exe "$@"`.
- Khi chạy script, thêm `-devserver akatsuki.gg`. Chẳng hạn, nếu bạn thường dùng `./osu.sh` để mở osu!, hãy chạy `./osu.sh -devserver akatsuki.gg`.

Nếu chỉ chơi trên Akatsuki, bạn có thể thay `"$@"` bằng `-devserver akatsuki.gg`. Như vậy, bạn sẽ không phải gõ địa chỉ máy chủ mỗi lần muốn chơi nữa!

## Cách kết nối tới Akatsuki: macOS

### Nếu bạn chạy trực tiếp `osu!.exe`: 
- Tìm mục **EXE Flags** trong phần thuộc tính của tệp.
- Thêm `-devserver akatsuki.gg` vào ô tham số.
- Lưu thay đổi rồi chạy game như bình thường.
- Chúc bạn chơi osu! vui vẻ trên Akatsuki!

### Nếu bạn chạy `osu!.exe` qua tệp bat (`execute.bat`):
- Mở **tệp bat** bằng một trình soạn thảo.
- Thêm `-devserver akatsuki.gg` vào cùng dòng với lệnh start `C:\osu!\osu!.exe`.
- Lưu thay đổi rồi chạy tệp như bình thường.
- Chúc bạn chơi osu! vui vẻ trên Akatsuki!

## Cách quay lại Bancho:

- Xóa lệnh `-devserver akatsuki.gg` khỏi shortcut mà bạn dùng để mở osu!.

Bạn nên có ít nhất 2 shortcut: một cho [máy chủ chính thức](https://osu.ppy.sh) và một cho Akatsuki. Vì lý do bảo mật, mỗi lần chuyển máy chủ, bạn sẽ phải nhập lại thông tin đăng nhập.

## Khắc phục sự cố:

- Nếu gặp vấn đề gì, bạn cứ thoải mái liên hệ với chúng mình qua [Discord](https://akatsuki.gg/discord) nhé!
