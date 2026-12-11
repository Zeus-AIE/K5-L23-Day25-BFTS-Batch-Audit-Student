# Báo cáo lỗi model · Nhóm BFTS

## 1. Tóm tắt

Trên 6 lô pre-label PointPillars (375 box, 30 frame Data-VF), sàng lọc tự động ban đầu (`batch_report.json`) ghi nhận **86 cờ box** (83 E2, 2 E3, 1 E6) và **2 cờ cấp lô `L-Z`** trên class Cyclist ở `lo3` (`n=9`, trung vị đáy−nền `−0,317 m`) và `lo6` (`n=5`, trung vị `+0,267 m`). Hai phép dịch thử `dz` cho `lo3` (`+0,354 m`) và `lo6` (`−0,333 m`) không làm giảm công sửa đối chiếu Day 24 v1 (`27,2` và `22,7`) và làm xấu một số box riêng lẻ nên nhóm hoàn tác, giữ bản gốc để xác minh trực quan. Riêng `lo4/s05f44/p3` (Car ngắn `3,053 m` ở `44,64 m`) đã được xác nhận qua Day 24 v1 và sửa trong `lo4_fixed.json` (job 15), đưa chiều dài lên `3,767 m` (IoU `0,7931 → 1,0000`) và giảm tổng cờ trong `batch_report_sau_sua.json` còn **85 cờ** (83 E2, 1 E3, 1 E6). Các ca còn lại và 3 phiếu lỗi đang chờ xác minh trực tiếp bằng Side/Front và camera trên CVAT.

## 2. Lỗi theo class × khoảng cách × batch

Nguồn số: `batch_report.json` và `flags.csv` (bản gốc 86 cờ; sau sửa `lo4/s05f44/p3`, `lo4` Car 30–50 m giảm từ `1` xuống `0` cờ E3 trong `batch_report_sau_sua.json`).

| Lô | Class | Khoảng cách (m) | Box | E2 | E3 | E6 |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| lo1 | Car | 0–15 | 13 | 5 | 0 | 0 |
| lo1 | Car | 15–30 | 31 | 8 | 0 | 0 |
| lo1 | Car | 30–50 | 11 | 1 | 0 | 0 |
| lo1 | Cyclist | 0–15 | 1 | 1 | 0 | 0 |
| lo1 | Cyclist | 15–30 | 1 | 1 | 0 | 0 |
| lo1 | Cyclist | 30–50 | 2 | 1 | 0 | 0 |
| lo1 | Pedestrian | 30–50 | 1 | 0 | 0 | 0 |
| lo2 | Car | 0–15 | 14 | 2 | 0 | 0 |
| lo2 | Car | 15–30 | 13 | 5 | 0 | 0 |
| lo2 | Car | 30–50 | 16 | 4 | 0 | 0 |
| lo2 | Cyclist | 0–15 | 2 | 1 | 0 | 0 |
| lo2 | Cyclist | 15–30 | 6 | 1 | 0 | 0 |
| lo2 | Cyclist | 30–50 | 1 | 0 | 0 | 0 |
| lo3 | Car | 0–15 | 17 | 3 | 0 | 0 |
| lo3 | Car | 15–30 | 19 | 7 | 0 | 0 |
| lo3 | Car | 30–50 | 22 | 3 | 0 | 0 |
| lo3 | Cyclist | 0–15 | 1 | 1 | 0 | 0 |
| lo3 | Cyclist | 15–30 | 4 | 3 | 0 | 0 |
| lo3 | Cyclist | 30–50 | 4 | 3 | 0 | 0 |
| lo4 | Car | 0–15 | 23 | 1 | 0 | 0 |
| lo4 | Car | 15–30 | 29 | 3 | 1 | 0 |
| lo4 | Car | 30–50 | 20 | 3 | 1 | 0 |
| lo4 | Cyclist | 0–15 | 2 | 0 | 0 | 0 |
| lo4 | Cyclist | 15–30 | 2 | 0 | 0 | 0 |
| lo4 | Cyclist | 30–50 | 4 | 2 | 0 | 0 |
| lo5 | Car | 0–15 | 19 | 3 | 0 | 0 |
| lo5 | Car | 15–30 | 26 | 3 | 0 | 0 |
| lo5 | Car | 30–50 | 17 | 5 | 0 | 0 |
| lo5 | Cyclist | 0–15 | 1 | 0 | 0 | 0 |
| lo5 | Cyclist | 15–30 | 3 | 1 | 0 | 0 |
| lo5 | Cyclist | 30–50 | 3 | 1 | 0 | 0 |
| lo6 | Car | 0–15 | 7 | 1 | 0 | 0 |
| lo6 | Car | 15–30 | 19 | 7 | 0 | 1 |
| lo6 | Car | 30–50 | 16 | 1 | 0 | 0 |
| lo6 | Cyclist | 0–15 | 2 | 1 | 0 | 0 |
| lo6 | Cyclist | 15–30 | 1 | 1 | 0 | 0 |
| lo6 | Cyclist | 30–50 | 2 | 0 | 0 | 0 |

## 3. Nguyên nhân gốc

*(Phân loại sơ bộ từ số liệu sàng lọc và đối chiếu Day 24 v1; sẽ chốt sau khi xác minh trực quan trên CVAT.)*

| Batch | Nguyên nhân sơ bộ (`nhãn` / `model` / `cảm biến` / `quy trình`) | Bằng chứng |
| --- | --- | --- |
| `lo1` | `model` (lỗi lẻ E2) · không có cờ cấp lô (`L-NONE`) | 17/60 box có cờ E2 (14 Car, 3 Cyclist), trung vị đáy−nền Car `+0,158 m` (`n=48`); công sửa Day 24 v1 = `22,9`. Chờ audit & QC job 8. |
| `lo2` | `model` (lỗi lẻ E2) · không có cờ cấp lô (`L-NONE`) | 13/52 box có cờ E2 (11 Car, 2 Cyclist), trung vị đáy−nền Car `+0,126 m` (`n=40`), Cyclist `+0,019 m` (`n=9`); công sửa Day 24 v1 = `21,5`. Chờ audit & QC job 9. |
| `lo3` | `quy trình` (ước lượng nền quanh box) kết hợp `model` (dự đoán `z` Cyclist) | Cờ `L-Z` trên 9 Cyclist (7/9 E2, trung vị `−0,317 m` vs đối chiếu `+0,036 m`), nhưng trái dấu (`s01f32/p7` `−0,945 m` vs `s05f00/p15` `+0,688 m`) và dịch thử `+0,354 m` giữ nguyên công sửa `27,2` ([TK-1](tickets/TK-1.md)). Chờ kiểm Side/Front job 10. |
| `lo4` | `model` (cắt ngắn Car ở xa/bị che) · không có cờ cấp lô (`L-NONE`) | 2 Car cờ E3 ban đầu: `s05f44/p3` (`44,64 m`, dài `3,053 m`) xác nhận thiếu `0,714 m` theo Day 24 v1 và đã sửa ở `lo4_fixed.json` (job 15); `s04f16/p16` (`18,35 m`, dài `3,224 m`, 160 điểm) chờ kiểm LiDAR + camera ([TK-2](tickets/TK-2.md)). |
| `lo5` | `model` (lỗi lẻ E2) · không có cờ cấp lô (`L-NONE`) | 13/69 box có cờ E2 (11 Car, 2 Cyclist), trung vị đáy−nền Car `+0,119 m`, Cyclist `+0,053 m` đều trong `±0,25 m`; công sửa Day 24 v1 = `24,2`. Chờ audit & QC job 12. |
| `lo6` | `quy trình` / `model` (cờ `L-Z` Cyclist) và `model` / `cảm biến` (`E6` ít điểm) | Cờ `L-Z` trên 5 Cyclist (`+0,267 m` vs đối chiếu `−0,066 m`) lệch trái dấu (`s03f34/p4` `+0,900 m`, `s05f54/p1` `+0,743 m`, `s02f06/p16` `−0,169 m`), thử dịch `−0,333 m` làm trung vị lệch tuyệt đối tăng `0,267 → 0,410 m`. Ngoài ra `s02f06/p14` (`22,58 m`, 3 điểm, không có cặp Day 24 v1) bị cờ E6 ([TK-3](tickets/TK-3.md)). Chờ kiểm Side/Front & camera job 13. |

## 4. So với Day 24

1. **Ước lượng nền LiDAR bị nhiễu và lệch độ cao đáy box (E2 / dấu hiệu `L-Z`):** Ở Day 24, nhóm ghi nhận nền LiDAR quanh vật dễ dính bó vỉa, cây hoặc vật thấp cạnh bánh xe. Ở Day 25, E2 chiếm 83/86 cờ ban đầu (96,5%), đồng thời tạo ra chênh đáy−nền trái dấu trong cùng class Cyclist ở `lo3` và `lo6`. Khi so toàn bộ 375 box với Day 24 v1 (167 giữ, 114 sửa, 94 xóa, 69 thêm, tổng công sửa `154,2`), hai phép dịch thử đều không giảm công sửa, cho thấy cần kiểm Side/Front để tách nhiễu ước lượng nền khỏi lỗi thật của model.
2. **Giới hạn của Bảng 4.3 và suy giảm chất lượng ở khoảng cách xa hoặc bị che (E3 / E6):** Ở Day 24, nhóm ghi nhận Bảng 4.3 dễ bỏ sót sai kích thước của từng xe và box ở xa/bị che thường bị cắt ngắn hoặc thiếu điểm. Trên Day 25, model cắt ngắn `lo4/s05f44/p3` (`44,64 m`) tới `0,714 m` và sinh box Car chỉ có 3 điểm LiDAR `lo6/s02f06/p14` (`22,58 m`). Điểm khác với lỗi người gán ở Day 24 là model tạo nhiều box thừa (94 xóa) và bỏ sót (69 thêm) rải đều ở cả 6 lô.

## 5. Chưa xem

- **Kiểm trực quan Side/Front trên CVAT:** chưa mở mặt đường thật dưới bánh Cyclist cho `lo3` (job 10) và `lo6` (job 13) để chốt cờ `L-Z` là lỗi thật hay nhiễu ước lượng nền.
- **Kiểm camera trên CVAT:** chưa xác nhận đầu–đuôi (yaw E1), sai class (E4), vật bị bỏ sót (E5), biên xe `lo4/s04f16/p16` (job 15, [TK-2](tickets/TK-2.md)) và trạng thái box ma/bị che của `lo6/s02f06/p14` (job 13, [TK-3](tickets/TK-3.md)).
- **Mẫu QC 60 box (`ket-qua/qc.csv`):** mới hoàn thành kiểm tự động ghép shape CVAT và đối chiếu Day 24 v1; chưa có reviewer chấm trực tiếp trên CVAT cho 60/60 dòng.

Phiếu lỗi liên quan: [TK-1 · đáy Cyclist](tickets/TK-1.md), [TK-2 · chiều dài Car](tickets/TK-2.md), [TK-3 · Car ít điểm](tickets/TK-3.md).
