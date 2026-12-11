# Báo cáo cá nhân Day 25 · Trịnh Đức Mạnh

MSSV `2A202603167` · Vai `P4` · Nhóm BFTS

## 1. Phân công và dữ liệu thực tế

Theo [TEAM.md](../../TEAM.md) và [group_report.md](group_report.md), `P4` phụ trách:

- **Vai trò chung:** Script (`src/batch_checks.py`, `scripts/fix_lot.py`), đánh giá phép sửa và báo cáo trước/sau, giữ `lo5`.
- **Lịch 3 vòng T4 (nhóm 5 người):** Vòng 1 `lo5` · Vòng 2 `lo4` · Vòng 3 `lo3` (cùng bàn giao kiểm `lo3`/`lo6` và chạy lại báo cáo trên cả 6 lô).
- **QC T6 (theo người giữ lô):** các dòng `lo5` trong [qc.csv](../../ket-qua/qc.csv).

### Dữ liệu chính thức và trạng thái CVAT-local

- Đã giải mã gói chính thức **`d25-lots.enc`** (163.952.712 byte) vào `data/` bằng `python -m labkit.vault unlock` (không commit `data/`, `local/`, ảnh hay mật khẩu lên GitHub). Bộ chính thức gồm **6 lô × 6 frame = 36 frame**, tổng **1.060 box đủ điều kiện (`≤ 50 m`)**: `lo1` (219), `lo2` (114), `lo3` (183), `lo4` (170), `lo5` (182), `lo6` (192).
- **Đồng bộ `origin/main` (`0a4de1b`):** Nhánh `day25/P4-review` đã hợp nhất `origin/main` và dùng đúng bản `src/batch_checks.py` khớp mục thay đổi 11:09 trong `ket-qua/audit_plan.md` để `P1` hợp nhất không xung đột. Toàn bộ kết quả trong báo cáo này, `batch_report*.json`, `lo*_fixed.json`, `audit_log.csv`, `fix_log.csv`, `tickets/TK-1..4.md` và `qc.csv` đều thống nhất trên **gói chính thức `d25-lots.enc`**.
- **Trạng thái CVAT-local (`http://localhost:8080`, bản `2.81.0`):** Theo hướng dẫn của coach, bản `2.81.0` dùng bình thường nếu không phát sinh lỗi. Đã tạo và đẩy đủ 7 task 3D (kèm 100% thuộc tính `pp_id/pp_score/warn`, bỏ qua 0 cuboid) trên máy `P4`:
  - Bản gốc: `D25-BFTS-lo3` (task `33` / job `29`, 6 frame, 183 cuboid), `D25-BFTS-lo4` (task `34` / job `30`, 6 frame, 170 cuboid), `D25-BFTS-lo5` (task `35` / job `31`, 6 frame, 182 cuboid), `D25-BFTS-lo6` (task `36` / job `32`, 6 frame, 192 cuboid).
  - Bản đã sửa xác minh: `D25-BFTS-lo3-fixed` (task `37` / job `33`, 183 cuboid), `D25-BFTS-lo4-fixed` (task `38` / job `34`, 170 cuboid), `D25-BFTS-lo6-fixed` (task `39` / job `35`, 192 cuboid).
  - Đã đối chiếu trực tiếp trên máy chủ CVAT-local xác nhận **9/9 box QC `lo5`** khớp duy nhất với cuboid thật trong task `35` / job `31` (`pp_id` `49, 491, 189, 545, 181, 617, 294, 297, 896` ↔ shape `4598, 4641, 4661, 4669, 4685, 4690, 4720, 4727, 4735`), kết hợp kiểm tra trực quan BEV/Side/Front + chiếu 3D lên 7 camera bằng `calib.json`.

## 2. Phần việc `P4` đã trực tiếp thực hiện và bằng chứng

### 2.1. Cập nhật script `src/batch_checks.py` và chạy báo cáo trước/sau

- Đồng bộ [src/batch_checks.py](../../src/batch_checks.py) theo mục thay đổi 11:09 của [audit_plan.md](../../ket-qua/audit_plan.md) (`batch_rule_size` bắt tự động `lo4:L-SIZE` khi ít nhất 2 chiều lệch cùng phía `≥ 10%` và `within_table_4_3 ≤ 10%` so với đối chiếu `≥ 50%`).
- Chạy `python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv` (bản gốc: **516 cờ box**, cờ lô: `lo2:L-SIZE`, `lo2:L-XY`, `lo4:L-SIZE`, `lo5:L-Z`, `lo6:L-Z`) và chạy lại với `--fixed ket-qua` cho [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json) (**403 cờ box**, giảm **113 cờ**; cờ `lo4:L-SIZE` biến mất hoàn toàn và cờ `lo6:L-Z` biến mất trên Car/Cyclist).
- Chạy `python -m unittest discover -s tests -v`: **17/17 test đạt**; `python -m labkit --checkpoint plan / script / audit`: **đạt cả 3 mốc**.

### 2.2. Kết quả audit trực quan và các phép sửa đã xác minh (`15/40` lượt trong `audit_log.csv`)

| Lô (Vòng) | Chẩn đoán có bằng chứng | Phép sửa đã áp (`ket-qua/fix_log.csv`) | Chỉ số trước → sau | Box đã mở kiểm & xác minh (`audit_log.csv`) |
| --- | --- | --- | --- | --- |
| **`lo5`** (Vòng 1) | **`L-NONE`** (cờ `lo5:L-Z` trên 10 Pedestrian là **dương tính giả** do box ma `E6` nhận nhầm thân cây trên dải phân cách cao; Car `123` và Cyclist `49` bình thường) | Không sửa cả lô (giữ pre-label gốc) | Car `bg = +0,143 m`; Cyclist `bg = +0,026 m` | 3 lượt mở (`s01f18/p21` cam01, `s01f40/p29` cam07, `s02f33/p18` cam05): **3/3 đều là thân cây** trên dải phân cách cao (`+0,45` đến `+1,06 m`), ghi [TK-4](../../ket-qua/tickets/TK-4.md). |
| **`lo4`** (Vòng 2) | **`L-SIZE` trên riêng class `Car` (135 box)**: toàn bộ Car bị co nhỏ `~0,85×` (`3,54 × 1,49 × 1,27 m`, `0/135` đạt Bảng 4.3, `48/135` cờ E3); Cyclist bình thường (`96,7%` đạt Bảng 4.3) | `ket-qua/lo4_fixed.json` (`--class Car --scale-l 1.15 --scale-w 1.17 --scale-h 1.17 --keep-base`, 135 box) | `lwh`: `3,54/1,49/1,27 → 4,07/1,74/1,49 m`; trong Bảng 4.3: `0,0% → 57,0%`; E3: `35,6% → 0,7%`; E6: `6,7% → 2,2%`; điểm trong box: `17.763 → >39.300`; cờ `lo4:L-SIZE` biến mất | 4 lượt mở: kiểm trước sửa `s02f06/p12`, `s03f52/p31` (Audi trắng cam09 bị cắt gương/nóc); kiểm lại sau sửa 2 box khác `s04f27/p7` (sedan đen cam05), `s04f27/p10` (sedan đỏ cam01) đều ôm kín nóc và đầu–đuôi, ghi [TK-2](../../ket-qua/tickets/TK-2.md). |
| **`lo3`** (Vòng 3) | **`L-YAW` trên riêng class `Cyclist` (38 box)**: toàn bộ Cyclist thật quay ngược 180° trên camera (script bỏ sót vì `opp_yaw = 41,2% < 60%`); Car (`138` box) đúng hướng | `ket-qua/lo3_fixed.json` (`--class Cyclist --dyaw 3.14159265`, 38 box) | Cyclist `opposite_yaw_fraction`: `41,2% (7/17) → 17,6% (3/17)` (khớp `lo5: 13,0%`, `lo4: 20,0%`); 5/5 Cyclist thật trên camera khớp đúng đầu xe | 5 lượt mở: kiểm trước sửa `s03f45/p2` (cam08), `s05f12/p4` (cam06) đều ngược 180°; đối chứng Car `s01f33/p22` (cam01 Peugeot trắng đúng mũi xe); kiểm lại sau sửa 2 box khác `s05f24/p9`, `s05f24/p30` (cam08) khớp đúng đầu đèn xe máy, ghi [TK-3](../../ket-qua/tickets/TK-3.md). |
| **`lo6`** (Bàn giao P4) | **`L-Z` trên toàn bộ 3 class (192 box)**: mọi box bay cao `~+0,45 m` so với mặt đường (`135/192` cờ E2) | `ket-qua/lo6_fixed.json` (`--dz -0.45`, 192 box) | Car `bg`: `+0,518 → +0,068 m` (E2 `71,1% → 27,3%`, điểm `34.106 → 38.399`); Cyclist `bg`: `+0,555 → +0,105 m` (điểm `6.237 → 7.331`) | 3 lượt mở: kiểm trước sửa `s01f43/p5` (Cyclist cam07 bay `+0,36 m`); kiểm lại sau sửa 2 box khác `s04f47/p5` (Hyundai đỏ cam01, `+0,49 → +0,04 m`) và `s02f34/p29` (SUV đen cam01, `+0,80 → +0,35 m`) hạ sát mặt đường, ghi [TK-1](../../ket-qua/tickets/TK-1.md). |

- **Trả lời trực tiếp câu hỏi mở của `P1` ở `group_report.md` về phạm vi sửa `lo6` (`job 23` toàn lô vs `job 24` chỉ Car):** Kiểm tra trực quan `lo6/s04f47/p10` (`cam01`, `score = 0,1234`, `9` điểm) xác nhận đây là **box ma (`E6`) vẽ lên trụ lan can phân cách màu vàng**, không phải người đi bộ thật; trong khi Cyclist thật `lo6/s01f43/p5` (`cam07`, xe máy điện) bay cao `+0,36 m` trên mặt đường giống hệt các xe Car (`s04f47/p5`, `s02f34/p29`). Do đó **chọn dịch toàn lô `--dz -0,45 m` (`lo6_fixed.json` / job 23)** là có căn cứ hơn phương án chỉ dịch Car.
- **Quyết định `P4` đã đổi sau khi mở box (đưa vào slide 4 theo `TEAM.md`):** Ban đầu dựa trên `batch_checks.py`, `P4` định giữ nguyên `lo3` (`L-NONE`) và nghi ngờ `lo5` bị `L-Z`; sau khi mở camera và LiDAR, `P4` đã **đổi sang sửa `lo3` (`L-YAW` trên 38 Cyclist bằng `--dyaw +pi`)** và **bác bỏ cờ `lo5:L-Z`** vì 3/3 Pedestrian cờ E2 đều là thân cây trên dải phân cách.
- **Phát hiện bàn giao thêm cho `P1`/`P2` (ngoài phạm vi vòng của `P4`, chưa ghi đè tệp sửa):**
  - **`lo1` có dấu hiệu rất rõ của `L-XY` toàn lô** (script `batch_rule_xy` bỏ sót vì chỉ tính điểm nằm trong box gốc): dịch `(dx = −0,40 m; dy = +0,30 m)` làm tổng điểm LiDAR bên trong 219 box tăng **`30.406 → 45.594 (+50,0%)`** (Car `+11.195`, Cyclist `+3.639`, Pedestrian `+354`) và đối chiếu trực quan `lo1/s03f49/p7` (`cam08`) xác nhận box gốc lệch ~0,5 m ra trước–trái khỏi xe đạp. Đề xuất `P1`/`P2` xác minh và chốt `lo1_fixed.json`.
  - **`lo2` có khả năng sạch (`L-NONE`)**: không có `pp_score` (`0/114`), có thêm `Truck` (8) và `Bus` (2), Car có kích thước chuẩn VF (`4,39 × 1,83 × 1,56 m`), `0%` E6 trên Car/Cyclist; hai ca đối chiếu `s05f28/p8` (`cam01`) và `s02f22/p14` (`cam08`) ôm khít vật và đúng hướng. Hai cờ `L-SIZE`/`L-XY` của script trên `lo2` là do so sánh khác nguồn nhãn.

### 2.3. Kết quả chấm 9 box QC `lo5` trong `ket-qua/qc.csv`

Mẫu QC chính thức được rút bằng lệnh `python scripts/qc_sample.py draw data --group BFTS --fixed ket-qua --out ket-qua/qc.csv` (seed `BFTS`, 60 box; `lo5` có **9 box**, `lot_sha256` = `2f078c946466f279fbb2a495ed8d2ae1e55df723ea544c1c4b3b7c1e44123b96`). `P4` đã chấm đủ **9/9 dòng `lo5`** và giữ trống 51 dòng của các lô còn lại cho `P1`, `P2`, `P3`, `P5`:

| Frame / Box | Class | Kết quả | Mức | Bằng chứng trực quan (LiDAR + Camera) |
| --- | --- | --- | --- | --- |
| `s01f18/p6` | Car | `OK` | — | `cam09`: SUV bạc đúng hướng mũi xe, ôm thân xe, `bg = +0,14 m` |
| `s01f40/p18` | Car | `E6` | `nang` | BEV/Side/Front: box ma vẽ lên chính xe thu dữ liệu (`r = 0,5 m`, `bg = +0,54 m`) |
| `s01f40/p38` | Cyclist | `E6` | `nang` | `cam05`: box ma trên bụi cây dải phân cách sau ô tô xanh, không có Cyclist |
| `s02f33/p8` | Car | `E6` | `nang` | `cam07`: box ma trên hàng rào cây xanh ven đường (`score = 0,43`) |
| `s02f33/p24` | Car | `E6` | `nang` | `cam05`: box ma trên bụi cây sau lan can trắng (`score = 0,27`) |
| `s02f33/p29` | Car | `OK` | — | `cam01`: sedan đen đi cùng chiều, đúng hướng, ôm thân xe, `bg = +0,16 m` |
| `s04f58/p2` | Cyclist | `OK` | — | `cam01`: xe đạp làn trái đúng hướng đầu xe, `bg = +0,20 m` |
| `s04f58/p9` | Cyclist | `OK` | — | `cam06`: xe đạp đúng hướng đầu xe, ôm gọn cụm điểm, `bg = +0,15 m` |
| `s04f58/p17` | Car | `E6` | `nang` | `cam06`: box ma trên tường tôn/lan can (`score = 0,20`), không có ô tô |

- **Tổng hợp `qc_sample.py summary` cho `lo5`:** `n = 9`, `OK = 4`, `E6 (nang) = 5` (`55,6%`, gợi ý tự động `Rework`). Tuy nhiên 4/4 vật thể thật đều `OK`, còn 5/5 lỗi đều là box ma `E6` trên cây/bụi/tường/ego của model PointPillars (đặc trưng chung của model khi không lọc ngưỡng điểm tin cậy và vùng ego). Nhóm cần đối chiếu tỷ lệ `E6` trên các lô PointPillars khác khi chốt `Release` hay `Rework` trong `decision.md`.
- **Ghi chú phối hợp `P1`:** Nếu nhóm bổ sung `lo1_fixed.json` (`--dx -0.4 --dy 0.3`) rồi rút lại `qc.csv` bằng seed `BFTS`, chỉ có 1 dòng của `lo5` đổi từ `s02f33/p24` sang `s02f33/p23` — `P4` đã kiểm sẵn `lo5/s02f33/p23` (`cam01`: SUV đen ngược chiều ở `47,9 m`, đúng hướng và ôm cụm điểm → **`OK`**) để cập nhật ngay khi rút lại mẫu.

## 3. Phiếu cá nhân theo vòng

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Giữ số liệu T1 của nhóm ở `ket-qua/prelabel_report.md` (công sửa `1,50`; chênh Day 24 v1 giảm `4,30 → 2,80`). | 3/10 box đầu (`p4, p7, p8`) phải sửa E2/E3; `checks.py` báo 11 cờ trên 18 box. | `P1` xác nhận phần vật có thể bị bỏ sót trên T1 nếu cần bổ sung trước `lock-d25`. |
| Lô của tôi ở vòng 1 (`lo5`) | Không có lỗi hình học cả lô (`L-NONE`); nhiều box ma `E6` của model PointPillars. | Car `bg = +0,143 m`, Cyclist `+0,026 m`; 3/3 Pedestrian cờ E2 (`s01f18/p21`, `s01f40/p29`, `s02f33/p18`) là thân cây; QC `lo5` có `4/9 OK`, `5/9 E6`. | So sánh tỷ lệ `E6` với các lô `lo1, lo3, lo4, lo6` để chốt `Release` hay `Rework` trong `decision.md`. |
| Lô của tôi ở vòng 2 (`lo4`) | Xác nhận `L-SIZE` trên riêng 135 Car (`~0,85×`), đã sửa bằng `lo4_fixed.json` (`1,15/1,17/1,17 + keep-base`). | Bản gốc `0/135` Car trong Bảng 4.3, cắt nóc và gương trên `s02f06/p12`, `s03f52/p31`; sau sửa đạt `57,0%` Bảng 4.3, E3 `35,6% → 0,7%`, kiểm lại `s04f27/p7, p10` đạt. | Chờ `P3` chấm QC các dòng `lo4` trên `lo4_fixed.json`. |
| Lô của tôi ở vòng 3 (`lo3`) | Xác nhận `L-YAW` (ngược 180°) trên riêng 38 Cyclist, đã sửa bằng `lo3_fixed.json` (`--class Cyclist --dyaw +pi`). | 5/5 Cyclist thật trên camera (`s03f45/p2, p34`, `s05f12/p4`, `s05f24/p9, p30`) ngược 180°, trong khi 2/2 Car (`s01f33/p22`, `s03f45/p26`) đúng hướng; sau sửa `opp_yaw` giảm `41,2% → 17,6%`. | Chờ `P2` chấm QC các dòng `lo3` trên `lo3_fixed.json`. |
| Một cảnh báo của script mà tôi cho là nhầm | Cờ `lo5:L-Z` trên 10 box `Pedestrian` (`đáy − nền = +0,494 m`, `7/10` E2). | Mở camera `cam01/cam07/cam05` cho `s01f18/p21`, `s01f40/p29`, `s02f33/p18` đều thấy là **thân cây trên dải phân cách cao**, không phải lỗi độ cao cả lô. | Giữ bản gốc `lo5`, ghi lỗi `E6` vào `TK-4.md` và báo cáo lỗi model. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Các box `Cyclist` ở `lo3` (ví dụ `s03f45/p2`, `s05f24/p9`): không bị cờ cấp lô từ `batch_checks.py`, kích thước và độ cao đều đẹp (`bg = −0,07 m`). | Nhìn BEV/Side/Front thì box ôm khít xe máy và sát mặt đường; chỉ khi chiếu mặt trước `+yaw` lên ảnh camera `cam08` mới thấy toàn bộ bị **ngược đầu–đuôi 180°**. | Đã áp `lo3_fixed.json` (`--dyaw +pi`) và kiểm lại bằng camera trên `s05f24/p9`, `s05f24/p30`. |

**Một điều tôi vẫn còn phân vân (chờ đồng bộ nhóm và phản biện T7–T8):** Trong mẫu QC 9 box của `lo5`, tỷ lệ `E6` là `5/9 (55,6%)` vượt ngưỡng gợi ý `30%` của `qc_sample.py summary`, nhưng tất cả vật thể thật (`4/4`) đều `OK` và box ma trên cây/lan can cũng xuất hiện ở các lô PointPillars khác (như `lo4/s03f52/p20`, `lo3/s01f33/p3`). Cần thống nhất với `P1`–`P5` dựa trên tỷ lệ `E6` của cả 5 lô PointPillars trong QC xem `lo5` chốt `Release` (lỗi chung của model) hay `Rework`.

## 4. Các mục đang chờ thành viên khác

- **`P1` & `P2`:** Xác minh trực quan `lo1:L-XY` (`--dx -0.4 --dy 0.3`, tăng `+15.188` điểm LiDAR), xác minh `lo2` (`L-NONE`), và quyết định có đưa `lo1_fixed.json` vào bộ tệp cuối không. Nếu có thêm `lo1_fixed.json`, `P1` rút lại `ket-qua/qc.csv` (seed `BFTS`) trước khi khóa bài (`P4` đã kiểm sẵn cả `lo5/s02f33/p23` = `OK` lẫn `p24` = `E6`).
- **`P1`, `P2`, `P3`, `P5`:** Chấm 51 dòng QC còn lại trong `ket-qua/qc.csv` (`lo1`: 10, `lo2`: 8, `lo3`: 10, `lo4`: 11, `lo6`: 12) trên đúng phiên bản tệp cuối.
- **`P1`:** Tổng hợp các nhánh `day25/P*-review`, hoàn thiện `decision.md`, `diagnosis.json`, kiểm tra `python -m labkit --checkpoint lock` và tạo tag `lock-d25`, `submit-d25`.

## 5. Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh.**
   - **Lỗi một box** là sai lệch rời rạc trên từng vật cụ thể (ví dụ 1 box ma trên hàng rào `lo5/s02f33/p8` hay 1 thân cây `lo5/s01f18/p21`) và không làm lệch đồng hướng phân phối cả class. **Lỗi cả lô** là cùng một sai lệch lặp lại có hệ thống trên nhiều box của một class (hoặc cả lô), làm chỉ số tổng hợp lệch rõ so với mặt đất/Bảng 4.3/các lô đối chiếu và thường sửa được bằng một phép biến đổi chung.
   - **Ví dụ mã `L-SIZE` ở `lo4`:** Toàn bộ `n = 135` box `Car` có kích thước trung vị **`3,54 × 1,49 × 1,27 m`** so với các lô đối chiếu **`4,04 × 1,73 × 1,50 m`** (tỷ số `0,877 / 0,856 / 0,852`), khiến **`0/135 (0,0%)`** nằm trong Bảng 4.3 và **`48/135 (35,6%)`** bị gắn cờ E3. Người khác có thể xác minh bằng lệnh `python src/batch_checks.py data --out ket-qua/batch_report.json` để kiểm tra lại `within_table_4_3 = 0.0` và đối chiếu Side/Front/camera trên `s02f06/p12`, `s03f52/p31`.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Chỉ **giữ** phép sửa khi đồng thời: (a) lỗi lặp trên class đã được xác nhận trực quan, (b) chỉ số định lượng sau sửa **cải thiện thực chất** (tỷ lệ lỗi giảm, độ lệch tuyệt đối giảm, lượng điểm LiDAR ôm được tăng và không làm hỏng box đang đúng), và (c) khi mở kiểm lại trực quan trên **ít nhất 2 box khác** (không thuộc nhóm dùng để đo tham số), hình học box ôm vật và bám nền tốt hơn. Nếu chỉ số xấu đi hoặc làm sai thêm nhiều box thì **hoàn tác**.
   - **Chỉ số trước → sau sửa:** Trên `lo4` (`135` Car), sau `--class Car --scale-l 1.15 --scale-w 1.17 --scale-h 1.17 --keep-base`, tỷ lệ đạt Bảng 4.3 tăng **`0,0% → 57,0%`**, tỷ lệ cờ E3 giảm **`35,6% → 0,7%` (`48 → 1` box)**, E6 giảm **`6,7% → 2,2%`**, tổng điểm LiDAR trong box tăng **`17.763 → >39.300`** và cờ `lo4:L-SIZE` biến mất. Tương tự trên `lo6` (`192` box), sau `--dz -0.45`, trung vị `đáy − nền` của Car giảm **`+0,518 m → +0,068 m`** và cờ E2 giảm **`71,1% → 27,3%`**.
   - **Cách xác minh trên box khác:** Chọn ít nhất 2 box ở các frame khác với frame ước lượng tham số (ví dụ với `lo4`, sau khi đo trên `s02f06/p12` và `s03f52/p31`, kiểm lại trên `s04f27/p7` và `s04f27/p10` qua BEV/Side/Front + camera `cam05`/`cam01`; với `lo3`, sau khi kiểm `s03f45/p2` và `s05f12/p4`, kiểm lại đầu đèn xe máy trên `s05f24/p9` và `s05f24/p30`), rồi ghi các lượt xác minh này vào `audit_log.csv` (`opened=Y`) và cột `rechecked` của `fix_log.csv`.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Vì lô có dưới 8 box đủ điều kiện QC (trong bán kính ngang `50 m`), nhóm vẫn xem hết cả **7 box** đó (`scripts/qc_sample.py draw` sẽ lấy hết 7 box và bù thêm từ các lô khác cho đủ 60 box), chọn quyết định **`Hold`** cho lô đó, ghi rõ lý do vào trường **`qc_shortfall`** của lô tương ứng trong **`ket-qua/diagnosis.json`** (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`), đồng thời điền `root_cause` hợp lệ và **giữ nguyên `Hold` đến khi nộp (`submit-d25`)** (không được đổi sang quyết định khác trong `verdict_revised.json`).

## 6. Bàn giao cho nhóm theo mẫu điều phối (`origin/main` `ab98de7`)

- `P4 → P2` | `lo3`, job `25` máy chung (job `33` máy `P4`) | **Bản sửa** `ket-qua/lo3_fixed.json` (`lot_sha256` `7f44a7aa234d...`) | Trước sửa: `s03f45/p2`, `s05f12/p4` (Cyclist ngược 180°), đối chứng Car `s01f33/p22` (đúng hướng); kiểm lại sau sửa: `s05f24/p9`, `s05f24/p30` | `5` lượt mở (`audit_log.csv`) | Xoay riêng 38 `Cyclist` thêm `+π` (`--class Cyclist --dyaw 3.14159265`); `opp_yaw` giảm `41,2% → 17,6%`, 2 ca kiểm lại khớp đầu đèn xe máy trên `cam08` (`TK-3.md`). Mời `P2` chấm 10 box QC `lo3` trên job `25` và báo lại nếu còn ca sai hướng | commit `63952ce` / `baa70c4`
- `P4 → P3` | `lo4`, job `22` máy chung (job `34` máy `P4`) | **Bản sửa** `ket-qua/lo4_fixed.json` (`lot_sha256` `ccf9e14f6bfa...`) | Trước sửa: `s02f06/p12`, `s03f52/p31` (Car bị cắt nóc/gương); kiểm lại sau sửa: `s04f27/p7`, `s04f27/p10` | `4` lượt mở (`audit_log.csv`) | Co giãn riêng 135 `Car` (`1,15/1,17/1,17 + keep-base`); đạt Bảng 4.3 `0,0% → 57,0%`, E3 `35,6% → 0,7%` (`48 → 1`), E6 `6,7% → 2,2%`, điểm LiDAR `17.763 → >39.300` (`TK-2.md`). Mời `P3` chấm lại 11 box QC `lo4` trên job `22` và báo lại nếu còn box lệch biên | commit `63952ce` / `baa70c4`
- `P4 → P5` | `lo6`, job `23` máy chung (job `35` máy `P4`) | **Bản sửa** `ket-qua/lo6_fixed.json` (`lot_sha256` `62f7498965b6...`) | Trước sửa: `s01f43/p5` (Cyclist bay `+0,36 m`); kiểm lại sau sửa: `s04f47/p5`, `s02f34/p29` (Car hạ sát nền); đối chứng bổ sung `s04f47/p10` (box ma trụ lan can, không phải Pedestrian thật) | `3` lượt mở (`audit_log.csv`) | Dịch toàn lô 192 box `dz = −0,45 m`; Car `đáy − nền` `+0,518 → +0,068 m` (E2 `71,1% → 27,3%`), Cyclist `+0,555 → +0,105 m` (`TK-1.md`). Mời `P5` chấm 12 box QC `lo6` trên job `23` và báo lại nếu còn sai độ cao | commit `63952ce` / `baa70c4`
- `P4 → P1 & P5` | `lo5`, job `20` máy chung (job `31` máy `P4`) | **Bản gốc** `data/lo5/prelabel.json` (`lot_sha256` `2f078c946466...`) | Audit: `s01f18/p21`, `s01f40/p29`, `s02f33/p18` (3/3 Pedestrian cờ E2 là thân cây); QC 9/9: `4 OK` (`s01f18/p6`, `s02f33/p29`, `s04f58/p2`, `s04f58/p9`), `5 E6 nặng` (`s01f40/p18` xe ego `r=0,5 m`; `s01f40/p38`, `s02f33/p8`, `s02f33/p24`, `s04f58/p17` bụi cây/lan can/tường tôn) | `3` lượt audit + `9/9` QC (`qc.csv`) | Bác bỏ `lo5:L-Z`; không có lỗi biến đổi hình học cả lô, nhưng tỷ lệ box ma `E6` ở QC là **`5/9 (55,6% > 30%)`** → hỗ trợ `P1`/`P5` lập luận đề xuất **`Rework` (root_cause: `model`, xem `TK-4.md`)** hoặc đối chiếu tỷ lệ `E6` với các lô PointPillars khác khi chốt phán quyết cuối | commit `63952ce` / `ab98de7`
- **Lưu ý bổ sung `P4 → P1 & P2` (`lo1`):** Khi chạy kiểm tra độ nhạy điểm LiDAR, dịch `lo1` theo `(--dx -0.4 --dy 0.3)` tăng điểm trong 219 box từ `30.406 → 45.594 (+50%)` và camera `cam08` (`lo1/s03f49/p7`) thấy box lệch ~0,5 m khỏi xe đạp. Đề xuất `P1`/`P2` kiểm nhanh 1–2 box `lo1` trước khi chốt giữ gốc; nếu nhóm quyết định thêm `lo1_fixed.json` và rút lại `qc.csv`, `P4` đã kiểm sẵn box thay thế duy nhất ở `lo5` là `s02f33/p23` = `OK`.

