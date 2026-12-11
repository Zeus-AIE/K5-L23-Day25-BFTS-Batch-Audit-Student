# TK-1 · Lỗi độ cao cả lô (L-Z) ở lo6

- **Mã:** TK-1
- **Batch:** lo6
- **Mức:** nang
- **Trạng thái:** mở (đã tạo bản sửa `lo6_fixed.json`, chờ xác minh trực quan CVAT)
- **Kiểu:** L-Z (E2 hàng loạt)
- **Hiện tượng:** Toàn bộ 3 class của `lo6` (192 box trên 6 frame) đều bị nâng cao khoảng `+0,44 m` so với mặt đường: `Car` có 91/128 box bị cờ E2 (71,1%), trung vị đáy−nền `+0,518 m` so với các lô đối chiếu `+0,079 m`; `Cyclist` có 40/59 box E2 (67,8%), trung vị `+0,555 m` so với `+0,116 m`; `Pedestrian` có 4/5 box E2 (80,0%), trung vị `+0,873 m`.
- **Bằng chứng:** `ket-qua/batch_report.json`, `ket-qua/flags.csv`, `ket-qua/batch_report_sau_sua.json`. Kết quả kiểm Side/Front trên CVAT chờ bổ sung khi bật CVAT cục bộ.
- **Ví dụ:** `s01f43/p9` (Car, 14,5 m, đáy `−1,06 m`), `s01f43/p10` (Car, 8,1 m, đáy `−1,29 m`), `s01f43/p5` (Cyclist, 10,8 m, đáy `−1,06 m`), `s01f43/p15` (Cyclist, 13,1 m, đáy `−0,50 m`).
- **Tác động:** 135/192 box trong `lo6` bị cờ E2; nếu Release bản gốc, toàn bộ box 3D bay lơ lửng trên mặt đường, sai nghiêm trọng cao độ huấn luyện.
- **Đề nghị:** Kiểm tra offset trục `z` ở khâu xuất pre-label hoặc hiệu chuẩn chiều cao cảm biến của lô `lo6`.
- **Đã làm:** Chạy `scripts/fix_lot.py data/lo6/prelabel.json --out ket-qua/lo6_fixed.json --dz -0.45` (192 box). Sau sửa: Car đáy−nền `+0,518 → +0,068 m`, E2 `71,1% → 27,3%`, số Car có ≥ 20 điểm tăng `108 → 113`; Cyclist đáy−nền `+0,555 → +0,105 m`, lệch tâm điểm `0,309 → 0,137 m`. Chờ mở CVAT xác minh Side/Front ≥ 2 box khác trước khi chốt.
