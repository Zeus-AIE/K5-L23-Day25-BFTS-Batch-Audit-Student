# TK-2 · Lỗi thu nhỏ kích thước Car cả lô (L-SIZE) ở lo4

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** nang
- **Trạng thái:** đã xác minh trên CVAT Job 37 và hoàn tất `lo4_fixed.json` (`L-NONE`)
- **Kiểu:** L-SIZE (E3 hàng loạt)
- **Hiện tượng:** Toàn bộ 135 box `Car` của `lo4` bị co nhỏ khoảng `0,85×` theo cả 3 chiều: trung vị `3,54 × 1,49 × 1,27 m` so với các lô đối chiếu (`4,04 × 1,73 × 1,50 m`), khiến **0/135 box (0%)** nằm trong Bảng 4.3 và 48/135 box (35,6%) bị gắn cờ E3. `Cyclist` (`1,90 × 0,68 × 1,77 m`, 96,7% đạt Bảng 4.3) và `Pedestrian` không bị ảnh hưởng.
- **Bằng chứng:** `ket-qua/batch_report.json` (`lo4` Car `within_table_4_3 = 0.0`), `ket-qua/flags.csv` (48 cờ E3 trên Car `lo4`), `ket-qua/batch_report_sau_sua.json`. Lưu ý: `src/batch_checks.py` bỏ sót cờ cấp lô `lo4:L-SIZE` vì tỉ số chiều dài (`0,876`) lệch dưới 15%. Chờ xác minh trực quan biên xe trên CVAT.
- **Ví dụ:** `s02f06/p1` (Car, 44,7 m, `3,09 × 1,36 × 1,29 m`), `s02f06/p12` (Car, 13,0 m, `3,35 × 1,62 × 1,17 m`), `s02f06/p13` (Car, 20,4 m, `3,03 × 1,42 × 1,20 m`), `s02f06/p15` (Car, 36,6 m, `3,22 × 1,46 × 1,30 m`).
- **Tác động:** Làm hỏng toàn bộ 135 nhãn Car của `lo4`, cắt cụt biên điểm LiDAR trên thân xe (chỉ 107/135 Car ôm được ≥ 20 điểm và 9 Car bị cờ E6 ít điểm).
- **Đề nghị:** Kiểm tra bước hậu xử lý/scale kích thước theo class `Car` khi sinh pre-label cho `lo4`, đồng thời cập nhật `batch_rule_size` để bắt lỗi khi `within_table_4_3` sụt về 0%.
- **Đã làm:** (1) Chạy `fix_lot.py --class Car --scale-l 1.15 --scale-w 1.17 --scale-h 1.17 --keep-base` (135 box), đưa đạt Bảng 4.3 `0% → 57,0%`, E3 `35,6% → 0,7%`. (2) `P5` mở xác minh và chỉnh tay thêm trên CVAT Job 37 (`s02f06`: sửa `p2`, `p14`, `p30`, xóa 16 box lỗi như `p1`, ghi `audit_log.csv` dòng 5–8). Kết quả trong `batch_report_sau_sua.json`: `lo4` còn 154 box (`L-NONE`), Car đạt Bảng 4.3 tăng lên `60%`, Pedestrian tăng lên `80%`.
