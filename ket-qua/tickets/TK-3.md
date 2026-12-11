# TK-3 · Lỗi ngược hướng 180° (L-YAW) trên Cyclist ở lo3

- **Mã:** TK-3
- **Lô:** lo3
- **Mức:** nang
- **Trạng thái:** đã sửa và xác minh trực quan (`ket-qua/lo3_fixed.json`)
- **Kiểu:** L-YAW (E1 hàng loạt trên riêng class Cyclist)
- **Hiện tượng:** Toàn bộ các box `Cyclist` thật (38 box trong lô) ở `lo3` bị quay ngược hướng 180° (`+π`) so với chiều chuyển động thực tế trên camera, trong khi class `Car` (`n = 138`) vẫn đúng đầu–đuôi. Script `batch_rule_yaw` bỏ sót vì `opposite_yaw_fraction` ban đầu đạt `41,2%` (`7/17`, dưới ngưỡng `60%` do xe đạp trên làn riêng có thể chạy ngược chiều ô tô gần nhất).
- **Ví dụ:** `s03f45/p2` (`cam08`, scooter đi trái nhưng mặt trước box nằm ở đuôi phải), `s03f45/p34` (`cam08`, xe đạp đi trái, mặt trước ở đuôi phải), `s05f12/p4` (`cam06`, xe đạp đi trái, mặt trước ở đuôi phải), `s05f24/p9` và `s05f24/p30` (`cam08`, hai xe máy đi hai chiều trái/phải đều ngược 180°). Đối chứng Car `s01f33/p22` (`cam01`) và `s03f45/p26` (`cam01`) đều đúng hướng mũi xe.
- **Bằng chứng:** `ket-qua/audit_log.csv`, `ket-qua/fix_log.csv`, `ket-qua/batch_report.json`, `ket-qua/batch_report_sau_sua.json` và đối chiếu chiếu 3D lên camera (`cam08`, `cam06`, `cam01`) bởi `P4`.
- **Tác động:** Toàn bộ nhãn hướng của class `Cyclist` trong `lo3` bị đảo 180°, gây sai nghiêm trọng dự đoán hướng di chuyển nếu đưa vào huấn luyện.
- **Đề nghị:** Kiểm tra quy ước góc `yaw` của nhánh xuất nhãn `Cyclist` trong pipeline tạo `lo3` và bổ sung bước kiểm đầu–đuôi bằng camera cho mọi lô có `opposite_yaw_fraction > 30%`.
- **Đã làm:** `P4` áp `python scripts/fix_lot.py data/lo3/prelabel.json --out ket-qua/lo3_fixed.json --class Cyclist --dyaw 3.14159265` (38 box). Sau sửa: `opposite_yaw_fraction` giảm từ `41,2% (7/17)` xuống `17,6% (3/17)` (tương đương các lô sạch `lo5: 13,0%`, `lo4: 20,0%`). Kiểm lại trực quan trên `s05f24/p9` và `s05f24/p30` (`cam08`) xác nhận mặt trước box khớp chính xác đầu đèn xe máy.
