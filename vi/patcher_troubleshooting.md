---
title: "Khắc phục sự cố patcher"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## Mình không bật được miss/fail cho Relax khi dùng patcher!
Nếu bạn không thấy hai mục "Akatsuki" ở đầu menu tùy chọn, nghĩa là patcher thực ra chưa được nạp vào game. Nguyên nhân thường là do Windows Defender nhận nhầm các tệp của patcher là mã độc. Chúng mình gần như không thể làm gì để khắc phục chuyện này, nên cách duy nhất để sửa lỗi là **tạm thời** tắt Windows Defender:

- Mở phần cài đặt **Bảo mật Windows (Windows Security)** bằng cách mở **Menu Bắt đầu (Start)** rồi gõ "Windows Security".
- Chọn **Bảo vệ khỏi vi-rút và mối đe dọa (Virus & threat protection)**.
- Trong phần **Cài đặt bảo vệ khỏi vi-rút và mối đe dọa (Virus & threat protection settings)**, chọn **Quản lý cài đặt (Manage settings)**.
- Tắt **Bảo vệ theo thời gian thực (Real-time protection)**.
- Tải lại patcher từ [trang tải chính thức](https://akatsuki.gg/patcher).

Lưu ý là tính năng bảo vệ theo thời gian thực sẽ tự động bật lại sau một thời gian. Vì vậy, để lỗi này không tái diễn, bạn nên thêm tệp patcher vào danh sách loại trừ của Windows Defender:

- Cũng trong menu **Cài đặt bảo vệ khỏi vi-rút và mối đe dọa (Virus & threat protection settings)** đó, cuộn xuống đến khi thấy **Loại trừ (Exclusions)**.
- Chọn **Thêm hoặc xóa loại trừ (Add or remove exclusions)** (có thể bạn sẽ phải cấp quyền quản trị viên cho ứng dụng).
- Chọn **Thêm loại trừ (Add an exclusion)** > **Tệp (File)** rồi chọn tệp thực thi của patcher.
- Có thể bạn cũng cần loại trừ thư mục temp, vì thư mục này cũng chứa các tệp cần thiết cho patcher:
- Chọn **Thêm loại trừ (Add an exclusion)** > **Thư mục (Folder)**, rồi gõ `%temp%` vào thanh địa chỉ ở trên cùng.
- Nhấn **Chọn thư mục (Select Folder)**.

## Mình không chơi được beatmap nào khi dùng patcher! ("Beatmap could not be loaded successfully")
Để sửa lỗi này, bạn phải dùng patcher để chỉ định lại thư mục osu! của mình:

- Mở tệp thực thi của patcher.
- Nhấn vào tùy chọn **Locate** (định vị), rồi tìm đến thư mục osu! của bạn.
- Nhấn **Chọn thư mục (Select Folder)**.
- Khởi chạy osu! bằng patcher.

## Mình không mở được patcher! (OS Error 10061)
Bạn đang mở một phiên bản patcher cũ không còn được hỗ trợ. Hãy tải phiên bản patcher mới nhất từ [trang tải chính thức](https://akatsuki.gg/patcher).

## Mình vẫn gặp lỗi!
Nếu đã làm theo hướng dẫn này mà vẫn gặp lỗi, bạn hãy mở ticket trong [Discord](https://akatsuki.gg/discord) của chúng mình và mô tả lỗi đang gặp. Chúng mình sẽ cố gắng hết sức để giúp bạn!
