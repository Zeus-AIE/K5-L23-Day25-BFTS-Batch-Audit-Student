# TK-3 · Cờ L-Z trên Pedestrian (mẫu nhỏ) và Car ít điểm (E6) ở lo5

- **Mã:** TK-3
- **Batch:** lo5
- **Mức:** chinh
- **Trạng thái:** mở (chờ xác minh trực quan CVAT, chưa sửa cả lô)
- **Kiểu:** E2 / nghi L-Z (Pedestrian) và E6 (Car)
- **Hiện tượng:** Trong `lo5` (182 box), `Car` (`n=123`, đáy−nền `+0,143 m`) và `Cyclist` (`n=49`, `+0,026 m`) hoàn toàn bình thường, nhưng `Pedestrian` (`n=10`) có 7/10 box cờ E2 với trung vị đáy−nền `+0,494 m` (vs đối chiếu `+0,125 m`) và 3/10 cờ E3 (`within_table_4_3 = 20%`). Ngoài ra `lo5` có 10/123 box `Car` (8,1%) bị cờ E6 (ít hơn 5 điểm LiDAR).
- **Bằng chứng:** `ket-qua/batch_report.json` (`lo5:L-Z` chỉ kích hoạt trên `Pedestrian`, `n=10`), `ket-qua/flags.csv` (7 E2 + 3 E3 Pedestrian, 10 E6 Car). Chờ xem Side/Front và camera trên CVAT.
- **Ví dụ:** Pedestrian: `s01f18/p21` (14,2 m, `1,17 × 0,87 × 1,86 m`, đáy `−1,07 m`), `s01f40/p29` (7,0 m, đáy `−1,29 m`), `s02f33/p4` (48,2 m, `1,43 × 0,66 × 1,81 m`). Car E6: `s01f18/p9` (28,0 m), `s01f18/p10` (34,4 m), `s02f33/p2` (18,0 m).
- **Tác động:** Nếu `Pedestrian` ở `lo5` chỉ là nhiễu nền/vỉa hè trên mẫu nhỏ (`n=10`), việc dịch cả class hoặc kết luận lỗi cả lô sẽ gây false positive (trừ điểm chẩn đoán). Các box Car E6 nếu là box ma sẽ làm tăng công xóa.
- **Đề nghị:** Kiểm tra vỉa hè/nền thật dưới chân 3–4 Pedestrian ở `lo5` và đối chiếu camera cho 10 box Car E6 trước khi quyết định `Release` hay `Hold`.
- **Đã làm:** Giữ nguyên pre-label gốc cho `lo5` (chưa áp dụng dịch `dz` hàng loạt) vì `Car` và `Cyclist` đều ổn định; chờ xác minh trực quan trên CVAT.
