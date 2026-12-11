# TK-2 · Lỗi thu nhỏ kích thước Car cả lô (L-SIZE) ở lo4

- **Mã:** TK-2
- **Lô:** lo4
- **Mức:** nang
- **Trạng thái:** đã sửa và xác minh trực quan (`ket-qua/lo4_fixed.json`)
- **Kiểu:** L-SIZE (E3 hàng loạt trên class Car)
- **Hiện tượng:** Toàn bộ 135 box `Car` của `lo4` bị co nhỏ khoảng `0,85×` theo cả 3 chiều: trung vị `3,54 × 1,49 × 1,27 m` so với các lô đối chiếu (`4,04 × 1,73 × 1,50 m`), khiến `0/135 (0,0%)` box nằm trong Bảng 4.3 và `48/135 (35,6%)` bị gắn cờ E3. `Cyclist` (`1,90 × 0,68 × 1,77 m`, `96,7%` đạt Bảng 4.3) không bị ảnh hưởng.
- **Ví dụ:** `s02f06/p12` (`3,35 × 1,62 × 1,17 m`, cắt nóc xe trên Side/Front), `s03f52/p31` (`3,73 × 1,63 × 1,23 m`, Audi trắng bị cắt gương và nóc trên `cam09`), `s04f27/p7` (`3,92 × 1,57 × 1,23 m`), `s04f27/p10` (`3,66 × 1,48 × 1,23 m`).
- **Bằng chứng:** `ket-qua/batch_report.json`, `ket-qua/batch_report_sau_sua.json`, `ket-qua/audit_log.csv`, `ket-qua/fix_log.csv` và đối chiếu BEV/Side/Front + chiếu 3D lên camera (`cam09`, `cam05`, `cam01`) bởi `P4`.
- **Tác động:** Cắt cụt nóc, gương và đầu–đuôi trên toàn bộ 135 Car của `lo4`, làm giảm mạnh điểm LiDAR trong box (`17.763` điểm; 9 Car bị cờ E6).
- **Đề nghị:** Kiểm tra bước hậu xử lý/scale kích thước riêng class `Car` khi sinh pre-label cho `lo4`. `P4` đã bổ sung điều kiện sụp đổ Bảng 4.3 vào `batch_rule_size` của `src/batch_checks.py` để bắt tự động lỗi này.
- **Đã làm:** `P4` áp `python scripts/fix_lot.py data/lo4/prelabel.json --out ket-qua/lo4_fixed.json --class Car --scale-l 1.15 --scale-w 1.17 --scale-h 1.17 --keep-base` (135 box). Sau sửa: kích thước trung vị Car đạt `4,07 × 1,74 × 1,49 m`, tỷ lệ trong Bảng 4.3 tăng `0,0% → 57,0%`, E3 giảm `35,6% → 0,7%` (còn 1 box), E6 giảm `6,7% → 2,2%`, tổng điểm trong box tăng `17.763 → >39.300`. Kiểm lại trực quan trên `s04f27/p7` (`cam05`) và `s04f27/p10` (`cam01`) xác nhận box ôm kín thân xe và giữ đúng mặt đường.
