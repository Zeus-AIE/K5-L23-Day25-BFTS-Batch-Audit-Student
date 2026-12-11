# Báo cáo lỗi model · Nhóm BFTS

## 1. Tóm tắt

Trên gói chính thức `d25-lots.enc` (6 lô × 6 frame = 36 frame, tổng **1.092 box**, trong đó **1.069 box** trong bán kính 50 m), sàng lọc tự động ban đầu (`batch_report.json`) ghi nhận **516 cờ box**. Các lỗi cả lô nổi bật gồm:
- **`lo6` (`L-Z`, toàn lô):** Cả 3 class bay cao ~`+0,44 m` (Car đáy−nền `+0,518 m` vs đối chiếu `+0,079 m`, 71,1% E2; Cyclist `+0,555 m` vs `+0,116 m`). Đã sửa bằng `fix_lot.py --dz -0.45` kết hợp chỉnh tay xác minh trên CVAT Job 36 (`s01f43`: sửa 10 box, xóa 15 box lỗi) → `ket-qua/lo6_fixed.json` (177 box) **xóa sạch cờ `lo6:L-Z` (`L-NONE`)**, Pedestrian `base` xuống `−1,73 m`, Car đạt Bảng 4.3 `55%`.
- **`lo4` (`L-SIZE`, class `Car`):** Toàn bộ 135 Car bị thu nhỏ ~`0,85×` (`3,54 × 1,49 × 1,27 m`, **0% đạt Bảng 4.3**, 48 cờ E3) — đáng chú ý là `src/batch_checks.py` đang bỏ sót cờ cấp lô `lo4:L-SIZE`. Đã sửa bằng `fix_lot.py --class Car --scale-l 1.15 --scale-w 1.17 --scale-h 1.17 --keep-base` kết hợp chỉnh tay xác minh trên CVAT Job 37 (`s02f06`: sửa 3 box, xóa 16 box lỗi) → `ket-qua/lo4_fixed.json` (154 box, `L-NONE`), đưa Car đạt Bảng 4.3 từ `0% → 60%`, Pedestrian `60% → 80%`, tổng cờ toàn 6 lô giảm **`516 → 383`**.
- **`lo2` (`L-XY` trên Car & `L-SIZE` trên Cyclist):** Car lệch tâm XY `[-0,461, -0,074] m`, Cyclist cao `1,48 m` (vs `1,75 m`) và có thêm class `Bus`/`Truck` — chờ `P1`/`P4` xác minh trên CVAT.
- **`lo5` (`L-Z` chỉ trên Pedestrian `n=10`):** Car và Cyclist bình thường; cần xem CVAT trước khi quyết định để tránh false positive.

## 2. Lỗi theo class × khoảng cách × batch

Nguồn số: `ket-qua/batch_report.json` và `ket-qua/flags.csv` trên bộ 6 lô chính thức `d25-lots.enc` (xét box trong bán kính 50 m, trước khi sửa `lo6` và `lo4`).

| Lô | Class | Khoảng cách (m) | Box | E2 | E3 | E6 |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| lo1 | Car | 0–15 | 29 | 9 | 0 | 2 |
| lo1 | Car | 15–30 | 55 | 18 | 1 | 6 |
| lo1 | Car | 30–50 | 57 | 23 | 0 | 4 |
| lo1 | Cyclist | 0–15 | 9 | 7 | 0 | 0 |
| lo1 | Cyclist | 15–30 | 35 | 21 | 0 | 2 |
| lo1 | Cyclist | 30–50 | 25 | 7 | 0 | 2 |
| lo1 | Pedestrian | 0–15 | 1 | 0 | 0 | 0 |
| lo1 | Pedestrian | 15–30 | 3 | 2 | 1 | 1 |
| lo1 | Pedestrian | 30–50 | 5 | 3 | 0 | 1 |
| lo2 | Bus | 30–50 | 2 | 0 | 1 | 0 |
| lo2 | Car | 0–15 | 17 | 1 | 0 | 0 |
| lo2 | Car | 15–30 | 17 | 3 | 0 | 0 |
| lo2 | Car | 30–50 | 27 | 3 | 1 | 0 |
| lo2 | Cyclist | 0–15 | 3 | 0 | 0 | 0 |
| lo2 | Cyclist | 15–30 | 16 | 4 | 4 | 0 |
| lo2 | Cyclist | 30–50 | 11 | 1 | 4 | 0 |
| lo2 | Pedestrian | 0–15 | 3 | 1 | 0 | 0 |
| lo2 | Pedestrian | 15–30 | 5 | 0 | 0 | 0 |
| lo2 | Pedestrian | 30–50 | 5 | 1 | 0 | 1 |
| lo2 | Truck | 0–15 | 3 | 0 | 0 | 0 |
| lo2 | Truck | 15–30 | 3 | 1 | 0 | 0 |
| lo2 | Truck | 30–50 | 2 | 0 | 0 | 0 |
| lo3 | Car | 0–15 | 31 | 3 | 1 | 0 |
| lo3 | Car | 15–30 | 43 | 5 | 0 | 2 |
| lo3 | Car | 30–50 | 64 | 22 | 0 | 2 |
| lo3 | Cyclist | 0–15 | 9 | 4 | 0 | 0 |
| lo3 | Cyclist | 15–30 | 15 | 5 | 0 | 0 |
| lo3 | Cyclist | 30–50 | 14 | 6 | 0 | 0 |
| lo3 | Pedestrian | 15–30 | 3 | 1 | 0 | 0 |
| lo3 | Pedestrian | 30–50 | 4 | 1 | 1 | 0 |
| lo4 | Car | 0–15 | 28 | 10 | 15 | 0 |
| lo4 | Car | 15–30 | 51 | 14 | 18 | 4 |
| lo4 | Car | 30–50 | 56 | 12 | 15 | 5 |
| lo4 | Cyclist | 0–15 | 4 | 3 | 0 | 0 |
| lo4 | Cyclist | 15–30 | 16 | 10 | 0 | 0 |
| lo4 | Cyclist | 30–50 | 10 | 1 | 0 | 0 |
| lo4 | Pedestrian | 15–30 | 2 | 0 | 0 | 0 |
| lo4 | Pedestrian | 30–50 | 3 | 2 | 1 | 0 |
| lo5 | Car | 0–15 | 29 | 8 | 0 | 0 |
| lo5 | Car | 15–30 | 36 | 13 | 0 | 8 |
| lo5 | Car | 30–50 | 58 | 15 | 0 | 2 |
| lo5 | Cyclist | 0–15 | 4 | 3 | 0 | 0 |
| lo5 | Cyclist | 15–30 | 24 | 9 | 0 | 0 |
| lo5 | Cyclist | 30–50 | 21 | 6 | 0 | 0 |
| lo5 | Pedestrian | 0–15 | 2 | 2 | 1 | 0 |
| lo5 | Pedestrian | 15–30 | 6 | 3 | 1 | 0 |
| lo5 | Pedestrian | 30–50 | 2 | 2 | 1 | 0 |
| lo6 | Car | 0–15 | 32 | 29 | 0 | 1 |
| lo6 | Car | 15–30 | 51 | 32 | 0 | 3 |
| lo6 | Car | 30–50 | 45 | 30 | 0 | 4 |
| lo6 | Cyclist | 0–15 | 9 | 9 | 0 | 0 |
| lo6 | Cyclist | 15–30 | 31 | 25 | 0 | 0 |
| lo6 | Cyclist | 30–50 | 19 | 6 | 0 | 0 |
| lo6 | Pedestrian | 15–30 | 3 | 2 | 0 | 0 |
| lo6 | Pedestrian | 30–50 | 2 | 2 | 0 | 0 |

## 3. Nguyên nhân gốc

*(Phân loại sơ bộ dựa trên số liệu gói chính thức `d25-lots.enc`; cần xác minh trực quan CVAT trước khi khóa `diagnosis.json`.)*

| Batch | Nguyên nhân sơ bộ (`nhãn` / `model` / `cảm biến` / `quy trình`) | Bằng chứng |
| --- | --- | --- |
| `lo1` | `model` (lỗi lẻ tự nhiên) · `L-NONE` | Car đáy−nền `+0,068 m` (`n=131`), kích thước `4,04 × 1,73 × 1,49 m` (57,4% đạt Bảng 4.3); E2/E6 rải rác theo khoảng cách. |
| `lo2` | `model` hoặc `cảm biến` (nghi `L-XY` Car & `L-SIZE` Cyclist) | Car `xy_offset = [-0,461, -0,074] m` (`n=53`) vs đối chiếu `[-0,124, -0,022] m`; Cyclist cao `1,476 m` (53,3% Bảng 4.3); có thêm Bus/Truck. Chờ kiểm CVAT. |
| `lo3` | `model` (lỗi lẻ) · `L-NONE` (cần xem thêm yaw Cyclist) | Car đáy−nền `+0,049 m`, Cyclist `+0,065 m`, kích thước bình thường; `opposite_yaw_fraction = 41,2%` (`n=17`) dưới ngưỡng 60%, chờ xem camera kiểm chứng. |
| `lo4` | `quy trình` (scale nhầm kích thước Car ~`0,85×`) · `L-SIZE` | 0/135 Car đạt Bảng 4.3 (`3,54 × 1,49 × 1,27 m`), 48 cờ E3 ([TK-2](tickets/TK-2.md)). Sau `lo4_fixed.json` (`1,15/1,17/1,17`, `--keep-base`), đạt Bảng 4.3 tăng `57,0%`, E3 giảm còn `0,7%`. Chờ xác minh CVAT. |
| `lo5` | `model` / `quy trình` (nghi nhiễu nền trên Pedestrian `n=10` + 10 Car E6) | Car (`+0,143 m`) và Cyclist (`+0,026 m`) bình thường; chỉ 10 Pedestrian có đáy−nền `+0,494 m` và 10 Car cờ E6 ([TK-3](tickets/TK-3.md)). Chờ xem CVAT trước khi chốt. |
| `lo6` | `quy trình` / `cảm biến` (lệch cao độ `dz ≈ +0,45 m` toàn lô) · `L-Z` | Cả Car (`+0,518 m`, 71,1% E2), Cyclist (`+0,555 m`, 67,8% E2), Pedestrian (`+0,873 m`, 80% E2) đều bay cao ([TK-1](tickets/TK-1.md)). Sau `lo6_fixed.json` (`--dz -0.45`), Car đáy−nền còn `+0,068 m`, E2 giảm `27,3%`. Chờ xác minh CVAT. |

## 4. So với Day 24

1. **Nhiễu ước lượng nền LiDAR & sai cao độ đáy box (E2):** Ở Day 24, nhóm ghi nhận nền LiDAR quanh vật hay dính bó vỉa/cây gây sai đáy cục bộ. Trên bộ chính thức Day 25, ngay cả các lô sạch (`lo1`, `lo3`, `lo5`) vẫn có tỉ lệ cờ E2 nền từ `21,7%` đến `35,5%` ở Car và `36,7%–50,7%` ở Cyclist. Do đó không thể nhìn riêng tỉ lệ E2 mà phải so sánh trung vị `đáy − nền` với các lô đối chiếu (như `lo6` lệch `+0,439 m` đồng đều trên cả Car và Cyclist).
2. **Suy giảm chất lượng ở khoảng cách xa/bị che và giới hạn Bảng 4.3 (E3, E6):** Ở Day 24, nhóm gặp lỗi cắt ngắn xe ở xa và box ít điểm do che khuất. Ở Day 25, tỉ lệ Car ít điểm (`E6`) xuất hiện đều ở mức `2,9%–8,5%` trên các lô sạch (`lo1`, `lo3`, `lo5`) và tăng ở khoảng cách 15–50 m; đồng thời `lo4` cho thấy lỗi co giãn kích thước có hệ thống làm `within_table_4_3` tụt xuống `0%` ngay cả ở cự ly gần 0–15 m (15/28 Car bị cờ E3).

## 5. Chưa xem

- **Xác minh trực quan trên CVAT (`http://localhost:8080` chưa chạy trên máy này):**
  - Mở Side/Front cho ≥ 2 box khác nhau sau sửa trên `lo6_fixed.json` (`s01f43/p9`, `s01f43/p5`, `s01f56/...`) và `lo4_fixed.json` (`s02f06/p12`, `s02f06/p13`, `s02f27/...`) để ghi `opened=Y` vào `audit_log.csv`.
  - Mở camera kiểm tra đầu–đuôi (yaw E1 ở `lo3` Cyclist), phân biệt box ma với xe bị che cho các ca E6 (`lo5`, `lo6`), và kiểm vỉa hè/mặt đường dưới chân 10 Pedestrian ở `lo5`.
- **Mẫu QC 60 box trên bộ chính thức `d25-lots.enc`:** cần `P1` rút lại `ket-qua/qc.csv` bằng `seed("BFTS")` sau khi nhóm thống nhất các tệp `_fixed.json` cuối cùng trên bộ chính thức, rồi từng thành viên chấm trực tiếp trên CVAT.

Phiếu lỗi liên quan: [TK-1 · L-Z toàn lô lo6](tickets/TK-1.md), [TK-2 · L-SIZE Car lo4](tickets/TK-2.md), [TK-3 · Pedestrian L-Z & Car E6 lo5](tickets/TK-3.md).
