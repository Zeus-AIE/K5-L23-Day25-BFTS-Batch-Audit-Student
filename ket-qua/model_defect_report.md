# T5 · Sàng lọc lỗi model BFTS

Bảng ghi cờ tự động ban đầu theo lô, class và khoảng cách (`batch_report.json`, 86 cờ: 83 E2, 2 E3, 1 E6). Sau khi sửa riêng `lo4/s05f44/p3` trong `lo4_fixed.json`, `batch_report_sau_sua.json` còn 85 cờ (Car 30–50 m của `lo4` giảm từ 1 xuống 0 cờ E3). Các ca ở cuối báo cáo đang chờ xác minh trực tiếp trong CVAT.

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

## Đối chiếu điểm yếu của nhóm ở Day 24

1. **Ước lượng nền LiDAR bị nhiễu và lệch độ cao đáy box (E2 / dấu hiệu L-Z):** Ở Day 24, nhóm ghi nhận nền LiDAR dễ dính bó vỉa, cây hoặc vật thấp gần bánh xe. Trên bộ 6 lô Day 25, E2 chiếm 83/86 cờ ban đầu (96,5%). Riêng Cyclist ở `lo3` (7/9 box E2, trung vị đáy−nền −0,317 m) và `lo6` (2/5 box E2, trung vị +0,267 m) xuất hiện chênh đáy−nền trái dấu giữa các box trong cùng lô (`lo3`: `s01f32/p7` −0,945 m vs `s05f00/p15` +0,688 m; `lo6`: `s05f54/p1` +0,743 m vs `s02f06/p16` −0,169 m). Khi đối chiếu Day 24 v1 trên 375 box (167 giữ, 114 sửa, 94 xóa, 69 thêm, tổng công sửa 154,2), hai phép dịch thử ở `lo3`/`lo6` đều không giảm công sửa (27,2 và 22,7), cho thấy cần xem Side/Front để tách lỗi model khỏi nhiễu ước lượng nền.
2. **Giới hạn của Bảng 4.3 và suy giảm chất lượng với xe ở xa hoặc bị che (E3 / E6):** Ở Day 24, nhóm ghi nhận Bảng 4.3 có thể bỏ sót sai kích thước của từng xe và model hay cắt ngắn hoặc tạo box ít điểm khi vật bị che/ở xa. Trên Day 25, `lo4` có 2 Car bị cờ E3 (`s04f16/p16` dài 3,224 m ở 18,35 m; `s05f44/p3` dài 3,053 m ở 44,64 m — đã xác nhận thiếu 0,714 m so với Day 24 v1 và sửa trong `lo4_fixed.json` tăng IoU từ 0,7931 lên 1,0000). Ngoài ra `lo6/s02f06/p14` (22,58 m, 3 điểm LiDAR, không có cặp Day 24 v1) bị gắn cờ E6 và cần kiểm camera để phân biệt box ma với xe bị che.

## Nguyên nhân gốc sơ bộ (chờ xác minh CVAT)

| Nhóm lỗi | Tỉ lệ / Số ca | Nguyên nhân gốc sơ bộ | Căn cứ hiện có & việc cần kiểm thêm |
| --- | --- | --- | --- |
| E2 (đáy lệch nền) & cờ `L-Z` ở `lo3`, `lo6` | 83/375 box (96,5% tổng cờ) | `quy trình` (ước lượng nền quanh box dính bó vỉa/cây) kết hợp `model` (dự đoán `z` chưa ổn định cho Cyclist) | Lệch trái dấu trong cùng lô; phép dịch thử không giảm công sửa Day 24 v1. **Chờ kiểm Side/Front trên CVAT** (job 10, job 13). |
| E3 (Car ngắn dưới ngưỡng) ở `lo4` | 2/72 Car ban đầu, còn 1 sau sửa | `model` (cắt cụt đầu/đuôi xe ở khoảng cách xa hoặc bị che) | `s05f44/p3` (44,64 m) xác nhận thiếu 0,714 m so với Day 24 v1 (đã sửa ở job 15). `s04f16/p16` (18,35 m, 160 điểm) **chờ kiểm LiDAR + camera trên job 15**. |
| E6 (Car ít điểm) ở `lo6` | 1/42 Car (`s02f06/p14`) | `model` (box ma) hoặc `cảm biến` (khuất tia LiDAR) | Chỉ có 3 điểm ở 22,58 m, không có cặp Day 24 v1. **Chờ kiểm camera trên job 13** trước khi chốt xóa hay giữ. |

Phiếu lỗi liên quan: [TK-1 · đáy Cyclist](tickets/TK-1.md), [TK-2 · chiều dài Car](tickets/TK-2.md), [TK-3 · Car ít điểm](tickets/TK-3.md).
