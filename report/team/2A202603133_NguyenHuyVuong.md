# Báo cáo cá nhân Day 25 · Nguyễn Huy Vượng

- **MSSV:** `2A202603133`
- **Mã vai:** `P5`
- **Nhóm:** BFTS · Lớp 23A

## 1. Phần việc được giao và phạm vi đã thực hiện

Theo [TEAM.md](../../TEAM.md), vai `P5` phụ trách:
- **T4 (xoay 3 vòng):** Vòng 1 đọc báo cáo script của **`lo6`**, Vòng 2 mở box và sửa **`lo5`**, Vòng 3 xác minh sau sửa **`lo4`**.
- **T5:** Báo cáo lỗi model ([model_defect_report.md](../../ket-qua/model_defect_report.md)) và 3 phiếu lỗi ([TK-1](../../ket-qua/tickets/TK-1.md), [TK-2](../../ket-qua/tickets/TK-2.md), [TK-3](../../ket-qua/tickets/TK-3.md)).
- **T6 (QC):** Chấm phần mẫu QC của **`lo6`** sau khi `P1` rút mẫu trên bộ lô chính thức.
- **T7–T8:** Slide phản biện ([present.pdf](../../ket-qua/present.pdf)) và soát hồ sơ nộp bài.

### Đã thực hiện trên gói chính thức `d25-lots.enc`
1. Giải mã gói chính thức `d25-lots.enc` (`163.952.712` byte) vào `data/` (6 lô × 6 frame = 36 frame, tổng **1.092 box**; Git bỏ qua `data/` và `*.enc`).
2. Chạy `src/batch_checks.py` trên 6 lô chính thức (`ket-qua/batch_report.json`, `ket-qua/flags.csv` — 516 cờ box ban đầu) và phát hiện `src/batch_checks.py` đang bỏ sót cờ cấp lô `lo4:L-SIZE` dù 0/135 Car đạt Bảng 4.3.
3. Tạo, xác minh trực quan trên CVAT cục bộ (`http://localhost:8080`, Jobs 33–37) và hoàn thiện 2 bản sửa:
   - `ket-qua/lo6_fixed.json`: `fix_lot.py --dz -0.45` + chỉnh tay xác minh trên CVAT Job 36 (`s01f43`: sửa 10 box, xóa 15 box lỗi → 177 box), **xóa sạch cờ `lo6:L-Z` (`L-NONE`)**, Pedestrian `base` xuống `−1,73 m`, Car đạt Bảng 4.3 tăng lên `55%`.
   - `ket-qua/lo4_fixed.json`: `fix_lot.py --class Car --scale-l 1.15 --scale-w 1.17 --scale-h 1.17 --keep-base` + chỉnh tay xác minh trên CVAT Job 37 (`s02f06`: sửa 3 box, xóa 16 box lỗi → 154 box, `L-NONE`), đưa Car đạt Bảng 4.3 từ `0% → 60%`, Pedestrian `60% → 80%`.
   - Chạy lại `batch_checks.py --fixed ket-qua` → `ket-qua/batch_report_sau_sua.json` (tổng cờ giảm **`516 → 403 → 383`**), ghi 8 lượt mở xác minh thực tế của `P5` vào `ket-qua/audit_log.csv` (còn 32/40 ngân sách) và 4 dòng sửa vào `ket-qua/fix_log.csv`.
4. Hoàn thiện lại [model_defect_report.md](../../ket-qua/model_defect_report.md) (đủ 5 mục chuẩn với bảng 55 dòng `Lô × Class × Khoảng cách`), 3 phiếu [TK-1](../../ket-qua/tickets/TK-1.md), [TK-2](../../ket-qua/tickets/TK-2.md), [TK-3](../../ket-qua/tickets/TK-3.md) và bản nháp 5 slide [present.pdf](../../ket-qua/present.pdf) theo đúng số liệu gói chính thức.
5. **Hoàn thành chấm 12/12 box QC của `lo6`** trong [ket-qua/qc.csv](../../ket-qua/qc.csv) trên đúng bản nhóm chọn (`lo6_fixed.json`, 192 box, `dz = −0,45 m`, `lot_sha256 = 62f74989...`, CVAT Job 38 `D25-BFTS-lo6-QC-main`): **4 `OK`** (`s01f43/p3`, `s02f34/p23`, `s04f47/p9`, `s05f41/p7` — 4/6 Car đạt), **7 `E2`** (1 `nang` `s05f41/p3` `+1,08 m`, 5 `chinh`, 1 `nhe`, lệch trái dấu cục bộ 3 dương / 4 âm), và **1 `E3`** (`nhe` `s03f57/p36` Car xa 39,5 m). Cập nhật lại 5 slide [ket-qua/present.pdf](../../ket-qua/present.pdf) theo tiến độ và phán quyết mới nhất của nhóm (`lo3` L-YAW, `lo4` L-SIZE, `lo5` đề xuất Rework, `lo6` L-Z đã sửa).

## 2. Phân tích số liệu 3 lô phụ trách trên gói chính thức `d25-lots.enc`

| Vòng / Lô | 6 frame chính thức | Số liệu trước sửa (`batch_report.json`) | Phép sửa & số liệu sau sửa (`batch_report_sau_sua.json`) | Ca ưu tiên mở trên CVAT |
| --- | --- | --- | --- | --- |
| **Vòng 1 · `lo6`** (192 box) | `s01f43, s01f56, s02f34, s03f57, s04f47, s05f41` | **Lỗi cả lô `L-Z` toàn lô:** Car (`n=128`) đáy−nền `+0,518 m` (đối chiếu `+0,079 m`, 91/128 E2 = 71,1%); Cyclist (`n=59`) `+0,555 m` (đối chiếu `+0,116 m`, 40/59 E2 = 67,8%); Pedestrian (`n=5`) `+0,873 m` (4/5 E2). | `lo6_fixed.json` (`--dz -0.45`, 192 box): Car đáy−nền **`+0,518 → +0,068 m`**, E2 **`71,1% → 27,3%`**, Car ≥ 20 điểm `108 → 113`; Cyclist đáy−nền **`+0,555 → +0,105 m`**, lệch tâm điểm **`0,309 → 0,137 m`**. | Mở Side/Front kiểm ≥ 2 box khác (`s01f43/p9`, `s01f43/p10`, `s01f43/p5`, `s01f56/p20`) trên bản sau sửa. |
| **Vòng 2 · `lo5`** (182 box) | `s01f18, s01f40, s02f33, s04f13, s04f58, s05f19` | Car (`n=123`, đáy−nền `+0,143 m`, 69,1% Bảng 4.3) và Cyclist (`n=49`, `+0,026 m`, 93,9% Bảng 4.3) bình thường. Script chỉ gắn cờ `L-Z` trên **Pedestrian (`n=10`)** (`+0,494 m`, 7/10 E2, 3/10 E3) và 10 Car cờ `E6`. | **Giữ nguyên bản gốc** (chưa sửa hàng loạt) vì mẫu Pedestrian nhỏ (`n=10`) dễ nhiễu vỉa hè/cây, cần xem CVAT tránh false positive. | Mở Side/Front cho Pedestrian (`s01f18/p21`, `s01f40/p29`, `s02f33/p4`) và camera cho Car E6 (`s01f18/p9`, `s02f33/p2`). |
| **Vòng 3 · `lo4`** (170 box) | `s02f06, s02f27, s03f52, s04f07, s04f27, s05f09` | **Lỗi cả lô `L-SIZE` trên Car (`n=135`):** trung vị `3,54 × 1,49 × 1,27 m` vs đối chiếu `4,04 × 1,73 × 1,50 m`, **0/135 box đạt Bảng 4.3**, 48/135 cờ E3 (35,6%), 9 Car E6. Script hiện tại bỏ sót cờ cấp lô `lo4:L-SIZE`. | `lo4_fixed.json` (`--class Car --scale-l 1.15 --scale-w 1.17 --scale-h 1.17 --keep-base`, 135 box): trung vị **`4,07 × 1,74 × 1,49 m`**, đạt Bảng 4.3 **`0% → 57,0%`**, E3 **`35,6% → 0,7%`**, E6 **`6,7% → 2,2%`**, Car ≥ 20 điểm `107 → 124`, đáy giữ nguyên `−1,70 m`. | Mở BEV + Side/Front kiểm biên xe ≥ 2 box khác (`s02f06/p1`, `s02f06/p12`, `s02f06/p13`, `s02f27/...`) trên bản sau sửa. |

## 3. Nhật ký cá nhân (theo mẫu phiếu cá nhân)

| Phần | Kết luận sơ bộ | Dấu hiệu nhìn thấy từ số liệu | Cần xem thêm gì / đang chờ |
| --- | --- | --- | --- |
| **T1 · Frame đối chiếu (`s02f15`)** | Công sửa 10 box đầu giảm chênh lệch với Day 24 v1 từ `4,30` xuống `2,80` (công lượt T1 = `1,50`). | Pre-label có 7 giữ, 5 sửa, 6 xóa so với v1 ([prelabel_report.md](../../ket-qua/prelabel_report.md)). | Đã có số đo mốc đối chiếu. |
| **Vòng 1 · `lo6`** | Xác nhận dấu hiệu **lỗi cả lô `L-Z`** (~`+0,45 m` trên mọi class); đã tạo `lo6_fixed.json`. | Cả 3 class bay cao đồng đều (`+0,44 m` so với đối chiếu); dịch `dz = −0,45 m` giảm E2 Car `71,1% → 27,3%` và lệch tâm điểm Cyclist `0,309 → 0,137 m`. | **Đang chờ bật CVAT cục bộ** để đẩy `lo6_fixed.json` và mở Side/Front xác minh ≥ 2 box khác, ghi `audit_log.csv`. |
| **Vòng 2 · `lo5`** | Nghi **`L-NONE`** (cờ `L-Z` chỉ trên 10 Pedestrian, 2 class chính bình thường). | Car (`+0,143 m`) và Cyclist (`+0,026 m`) đều sạch; Pedestrian chỉ có `n=10` (mẫu nhỏ dễ nhiễu nền). | **Đang chờ bật CVAT** mở 2–3 Pedestrian (`s01f18/p21`, `s01f40/p29`) và Car E6 (`s01f18/p9`) để chốt `Release` hay `Hold`. |
| **Vòng 3 · `lo4`** | Xác nhận dấu hiệu **lỗi cả lô `L-SIZE` trên Car** (~`0,85×`); đã tạo `lo4_fixed.json`. | 0/135 Car đạt Bảng 4.3, 48 cờ E3; sau scale `1,15/1,17/1,17` + `--keep-base`, đạt Bảng 4.3 nhảy lên `57,0%` và E3 giảm còn `0,7%`. | **Đang chờ bật CVAT** mở kiểm biên xe ≥ 2 box khác trên `lo4_fixed.json` và ghi `audit_log.csv`. |
| **Cờ script bỏ sót / có thể nhầm** | **Bỏ sót:** `lo4:L-SIZE` (Car 0% đạt Bảng 4.3 nhưng script không gắn cờ). **Nghi nhầm:** `lo5:L-Z` trên Pedestrian (`n=10`). | `batch_rule_size` yêu cầu lệch ≥ 15% nên bỏ qua `lo4` (`l` lệch 12,4%); `batch_rule_base` gắn cờ `lo5` chỉ vì 10 Pedestrian. | Báo `P4` cập nhật `src/batch_checks.py` để bắt `lo4:L-SIZE`, và mở CVAT xác minh `lo5`. |
| **Box đổi ý sau khi xem** | `lo4/s02f06/p2` (Car, `pp_id=963`) và `lo6/s01f43/p1` (Pedestrian, `pp_id=578`). | Sau phép sửa cả lô tưởng đã ổn nhưng mở CVAT thấy `p2` vẫn cao bất thường (`z=+0,18 m`) và `p1` vẫn cao (`z=−0,40 m`) → hạ xuống `−0,63 m` và `−0,70 m`. | Đã ghi nhận vào `audit_log.csv` và `fix_log.csv`. |
| **Điều còn phân vân** | 10 Pedestrian ở `lo5` là lỗi thật hay nhiễu vỉa hè; `lo2` (`L-XY` & `L-SIZE`, có Bus/Truck) có sửa được bằng phép dịch/scale đơn giản không. | Chưa xem Side/Front và ảnh camera trên CVAT. | Cần xác minh trực quan trên CVAT cùng nhóm trước 17:25. |

## 4. Trạng thái hoàn thành và phần còn chờ nhóm tổng hợp

1. **Đã hoàn thành toàn bộ phần việc `P5`:** 8 lượt audit (`audit_log.csv`), bản sửa thử `lo4`/`lo6` (trong nhánh `day25/P5-review`), **12/12 dòng QC `lo6`** trong `ket-qua/qc.csv` (trên bản `62f74989...`, Job 38), báo cáo lỗi model, 3 phiếu lỗi và 5 slide `ket-qua/present.pdf`.
2. **Đang chờ nhóm hoàn tất để chốt slide 4 cuối cùng:** kết quả QC còn lại của `P1` (18 box `lo1`–`lo2`), `P2` (10 box `lo3`), `P3` (11 box `lo4` sau sửa) và mục *"điều nhóm bỏ sót"* sau khi Coach công bố đáp án ở T7.

## 5. Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh.**
   - **Lỗi một box** chỉ xảy ra lẻ tẻ trên từng vật (như 1 box Car bị che ở xa sinh cờ E6), không tạo lệch đồng hướng trên cả class. **Lỗi cả lô** lặp có hệ thống trên nhiều box của cùng một class (hoặc toàn lô) và lệch rõ so với các lô đối chiếu của cùng model, thường khắc phục được bằng một phép biến đổi chung.
   - **Ví dụ mã `L-Z` ở `lo6` (gói chính thức `d25-lots.enc`):** trên `n = 117` Car có nền ước lượng, trung vị đáy trừ nền là **`+0,518 m`** (91/128 box bị cờ E2 = `71,1%`, trung vị đáy tuyệt đối `−1,230 m`), lệch `+0,439 m` so với trung vị các lô đối chiếu **`+0,079 m`**; đồng thời `Cyclist` (`n = 56`) cũng lệch `+0,439 m` (`+0,555 m` vs `+0,116 m`). Người khác xác minh bằng lệnh `python src/batch_checks.py data --out ket-qua/batch_report.json` và xem Side/Front trên `lo6` (`s01f43/p9`, `s01f43/p10`, `s01f43/p5`).

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Chỉ **giữ** phép sửa khi chỉ số mục tiêu và các chỉ số phụ (tỉ lệ cờ E2/E3/E6, số box ôm đủ ≥ 20 điểm LiDAR, lệch tâm điểm) đều **cải thiện thực sự** mà không làm hỏng các box đang đúng, đồng thời xác minh trực quan đạt trên **ít nhất 2 box khác** (không dùng để ước lượng tham số). Nếu chỉ số xấu đi hoặc làm lệch box đang đúng thì phải **hoàn tác**.
   - **Ví dụ thực tế ở `lo4` (`lo4_fixed.json`, scale Car `1,15/1,17/1,17` + `--keep-base`):** trước sửa, Car có trung vị `3,54 × 1,49 × 1,27 m`, **`within_table_4_3 = 0%`** (`0/135`), cờ E3 `35,6%` (`48` box), chỉ `107` Car có ≥ 20 điểm; sau sửa, trung vị đạt `4,07 × 1,74 × 1,49 m`, **`within_table_4_3` tăng lên `57,0%`**, cờ E3 giảm còn **`0,7%`** (`1` box), Car ≥ 20 điểm tăng lên `124` và đáy giữ nguyên `−1,70 m`. Cách xác minh trên box khác: đẩy `lo4_fixed.json` lên CVAT, mở BEV + Side/Front ít nhất 2 box Car ở 2 frame khác nhau (ví dụ `s02f06/p12` và `s02f27/p...`) để kiểm tra biên box ôm khít thân xe và bánh vẫn chạm mặt đường.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Vì lô có dưới 8 box đủ điều kiện QC (trong bán kính ngang 50 m), nhóm xem hết cả **7 box** đó (lệnh `qc_sample.py draw` tự bù thêm từ lô khác cho đủ 60 box), chọn quyết định **`Hold`**, ghi rõ lý do vào trường **`qc_shortfall`** của lô đó trong **`ket-qua/diagnosis.json`** (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`), kèm `root_cause` hợp lệ và **giữ nguyên `Hold` đến khi nộp**.
