# TK-1 · Lỗi độ cao cả lô (L-Z) ở lo6

- **Mã:** TK-1
- **Batch:** lo6
- **Mức:** nang
- **Trạng thái:** đã xác minh trên CVAT Job 36 và hoàn tất `lo6_fixed.json` (xóa sạch cờ `lo6:L-Z`)
- **Kiểu:** L-Z (E2 hàng loạt)
- **Hiện tượng:** Toàn bộ 3 class của `lo6` (192 box trên 6 frame) đều bị nâng cao khoảng `+0,44 m` so với mặt đường: `Car` có 91/128 box bị cờ E2 (71,1%), trung vị đáy−nền `+0,518 m` so với các lô đối chiếu `+0,079 m`; `Cyclist` có 40/59 box E2 (67,8%), trung vị `+0,555 m` so với `+0,116 m`; `Pedestrian` có 4/5 box E2 (80,0%), trung vị `+0,873 m`.
- **Bằng chứng:** `ket-qua/batch_report.json`, `ket-qua/flags.csv`, `ket-qua/batch_report_sau_sua.json`. Kết quả kiểm Side/Front trên CVAT chờ bổ sung khi bật CVAT cục bộ.
- **Ví dụ:** `s01f43/p9` (Car, 14,5 m, đáy `−1,06 m`), `s01f43/p10` (Car, 8,1 m, đáy `−1,29 m`), `s01f43/p5` (Cyclist, 10,8 m, đáy `−1,06 m`), `s01f43/p15` (Cyclist, 13,1 m, đáy `−0,50 m`).
- **Tác động:** 135/192 box trong `lo6` bị cờ E2; nếu Release bản gốc, toàn bộ box 3D bay lơ lửng trên mặt đường, sai nghiêm trọng cao độ huấn luyện.
- **Đề nghị:** Kiểm tra offset trục `z` ở khâu xuất pre-label hoặc hiệu chuẩn chiều cao cảm biến của lô `lo6`.
- **Đã làm:** (1) Chạy `fix_lot.py --dz -0.45` (192 box), giảm Car đáy−nền `+0,518 → +0,068 m` và E2 `71,1% → 27,3%`. (2) `P5` mở xác minh và chỉnh tay thêm trên CVAT Job 36 (`s01f43`: sửa 10 box như `p1`, `p3`, `p7`, xóa 15 box lỗi như `p9`, ghi `audit_log.csv` dòng 1–4). Kết quả trong `batch_report_sau_sua.json`: `lo6` còn 177 box, **xóa sạch cờ `lo6:L-Z` (`L-NONE`)**, đáy Pedestrian xuống `−1,73 m`, Car đạt Bảng 4.3 tăng lên `55%`.
