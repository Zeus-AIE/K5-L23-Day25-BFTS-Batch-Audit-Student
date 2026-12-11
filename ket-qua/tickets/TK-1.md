# TK-1 · Đáy Cyclist lệch nền ở lo3

- **Mã:** TK-1
- **Lô:** lo3
- **Mức đề xuất:** chinh
- **Trạng thái:** chờ xác minh
- **Kiểu:** E2, cần xác minh dấu hiệu L-Z
- **Hiện tượng:** 7/9 Cyclist có cờ E2. Trung vị đáy trừ nền là −0,317 m, trong khi trung vị các lô đối chiếu là +0,036 m.
- **Ví dụ:** `s01f32/p7` có đáy −2,568 m, nền ước lượng −1,623 m. `s05f00/p15` lại cao hơn nền ước lượng 0,688 m.
- **Bằng chứng:** `batch_report.json`, `flags.csv` và hai frame trên trong job 10. Kết quả kiểm Side/Front chờ bổ sung.
- **Tác động:** Gắn cờ 7 Cyclist. Nếu mặt nền bị ước lượng sai thì dịch cả class có thể làm xấu box đang đúng.
- **Đề nghị:** Kiểm mặt đường ngay dưới bánh và điểm phản hồi ngoài box trước khi quyết định sửa từng box hay cả class.
- **Đã làm:** Thử dz +0,354 m. Độ lệch tuyệt đối của `s05f00/p15` tăng lên 1,042 m, nên phép dịch đang giữ ở bản thử.
