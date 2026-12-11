# TK-1 · Lỗi độ cao cả lô (L-Z) ở lo6

- **Mã:** TK-1
- **Lô:** lo6
- **Mức:** nang
- **Trạng thái:** đã sửa và xác minh trực quan (`ket-qua/lo6_fixed.json`)
- **Kiểu:** L-Z (E2 hàng loạt trên cả 3 class)
- **Hiện tượng:** Toàn bộ 192 box của `lo6` (6 frame) bị nâng cao khoảng `+0,45 m` so với mặt đường: Car có `91/128 (71,1%)` cờ E2, trung vị `đáy − nền = +0,518 m` (đối chiếu `+0,079 m`); Cyclist có `40/59 (67,8%)` cờ E2, trung vị `+0,555 m` (đối chiếu `+0,116 m`); Pedestrian có `4/5 (80,0%)` cờ E2, trung vị `+0,873 m`.
- **Ví dụ:** `s01f43/p5` (Cyclist, `cam07`, đáy `−1,06 m`, nền `−1,42 m`, lệch `+0,36 m`), `s04f47/p5` (Car, `cam01`, lệch `+0,49 m`), `s02f34/p29` (Car, `cam01`, lệch `+0,80 m`).
- **Bằng chứng:** `ket-qua/batch_report.json`, `ket-qua/batch_report_sau_sua.json`, `ket-qua/audit_log.csv`, `ket-qua/fix_log.csv` và đối chiếu Side/Front + chiếu 3D lên camera (`cam07`, `cam01`) bởi `P4`.
- **Tác động:** 135/192 box bị cờ E2, làm box bay lơ lửng phía trên bánh xe và cắt mất điểm LiDAR phần thân dưới.
- **Đề nghị:** Kiểm tra offset trục `z` ở khâu xuất pre-label hoặc hiệu chuẩn chiều cao cảm biến của lô `lo6`.
- **Đã làm:** `P4` áp `python scripts/fix_lot.py data/lo6/prelabel.json --out ket-qua/lo6_fixed.json --dz -0.45` (192 box). Sau sửa: Car `đáy − nền` giảm `+0,518 → +0,068 m`, E2 `71,1% → 27,3%`, tổng điểm trong box tăng `34.106 → 38.399`; Cyclist `đáy − nền` giảm `+0,555 → +0,105 m`, tổng điểm tăng `6.237 → 7.331`. Kiểm lại trực quan trên `s04f47/p5` và `s02f34/p29` xác nhận đáy box hạ sát mặt đường và ôm thân xe.
