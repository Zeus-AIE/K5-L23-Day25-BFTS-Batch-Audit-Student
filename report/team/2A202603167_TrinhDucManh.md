# Báo cáo cá nhân Day 25 · Trịnh Đức Mạnh

MSSV `2A202603167` · Vai `P4` · Nhóm BFTS

## 1. Phân công và trạng thái môi trường

Theo [TEAM.md](../../TEAM.md) và [group_report.md](group_report.md), `P4` phụ trách:

- **Vai trò chung:** Script (`src/batch_checks.py`, `scripts/fix_lot.py`), đánh giá phép sửa và báo cáo trước/sau, giữ task `lo5` (CVAT task 12 / job 12).
- **Lịch 3 vòng T4 (nhóm 5 người):**
  - **Vòng 1 (Đọc báo cáo script):** `lo5` (`s01f55, s03f25, s04f18, s05f07, s05f50`; 69 box: 62 Car, 7 Cyclist; job 12).
  - **Vòng 2 (Mở box và sửa):** `lo4` (`s01f54, s03f07, s04f16, s05f03, s05f44`; 80 box: 72 Car, 8 Cyclist; dùng bản đã sửa `ket-qua/lo4_fixed.json` ở **job 15**, job 11 lưu bản gốc).
  - **Vòng 3 (Xác minh sau sửa):** `lo3` (`s01f32, s03f05, s04f05, s05f00, s05f43`; 67 box: 58 Car, 9 Cyclist; job 10).
- **Bàn giao nhóm:** Kiểm `lo3`/`lo6`, chỉ đưa phép sửa đã xác minh vào bài nộp rồi chạy lại báo cáo trên 6 lô.
- **QC T6 (theo máy giữ task):** 10 box thuộc `lo5` trên job 12 trong [qc.csv](../../ket-qua/qc.csv).

### Giới hạn dữ liệu và kết nối trên máy hiện tại

Đã đồng bộ kiểm tra từ `origin/main` (commit `45cf420`), không ghi đè thay đổi của thành viên khác. Tuy nhiên trên máy cá nhân hiện tại của `P4`:

1. **Thiếu gói dữ liệu cục bộ:** Không có thư mục `data/` (`lo1`–`lo6` gồm `prelabel.json`, `lidar/*.bin`, `calib.json`, `cvat.zip`) và không có thư mục `local/` (chưa có file đối chiếu trung gian `local/t4-thu-dz.csv`, `local/lo3-lo6-kiem-tra.csv`).
2. **Không kết nối được server CVAT giữ task của nhóm:** Cả `http://127.0.0.1:8088` và `http://localhost:8080` đều không có tiến trình lắng nghe trên máy này (`curl --noproxy "*" http://127.0.0.1:8088/api/server/about` báo `Could not connect to server`). Địa chỉ `127.0.0.1:8088` chỉ truy cập được trực tiếp trên máy giữ task CVAT của nhóm, nên chưa thể xác minh đăng nhập hay quyền mở job.
3. **Tuân thủ nguyên tắc bằng chứng:** Vì chưa mở trực quan được LiDAR, Side/Front hay camera trên CVAT, `P4` **không** ghi dòng `opened=Y` vào [audit_log.csv](../../ket-qua/audit_log.csv) (ngân sách chung giữ nguyên `0/40`, còn `40` lượt), **không** thêm phép sửa mới vào [fix_log.csv](../../ket-qua/fix_log.csv), và **không** điền `OK`/mã lỗi cho 10 dòng `lo5` trong [qc.csv](../../ket-qua/qc.csv).

## 2. Phần việc `P4` đã trực tiếp thực hiện và kiểm chứng có bằng chứng

### 2.1. Kiểm tra bộ công cụ, script và hợp đồng nộp bài

- `python check_setup.py`: **Đạt** (Python `3.12.10`, đủ `cvat-sdk`, 6/6 script starter và nhóm mở được).
- `python -m unittest discover -s tests -v`: **Đạt 17/17 test** (`10,093 s`), xác nhận `batch_checks.py`, `fix_lot.py`, `qc_sample.py`, `audit_report.py` và `labkit` đúng hợp đồng kỹ thuật.
- `python -m labkit --checkpoint plan`, `--checkpoint script`, `--checkpoint audit`: **Đạt cả 3 mốc cấu trúc**.
- `python scripts/audit_report.py ket-qua/audit_log.csv`: xác nhận `opened = 0`, `budget_left = 40`.
- `python scripts/qc_sample.py summary ket-qua/qc.csv`: xác nhận `0/60` dòng đã chấm, toàn bộ 60 định danh và `lot_sha256` được giữ nguyên.
- Soát mã nguồn [src/batch_checks.py](../../src/batch_checks.py) so với [audit_plan.md](../../ket-qua/audit_plan.md): đủ 3 luật box (`rule_base` E2 > `0,30 m`; `rule_size` E3 ngoài `±15%` Bảng 4.3; `rule_points` E6 `< 5` điểm) và 4 luật lô (`batch_rule_base` `L-Z`, `batch_rule_size` `L-SIZE`, `batch_rule_xy` `L-XY`, `batch_rule_yaw` `L-YAW`). Ghi nhận 2 giới hạn quan trọng cần bù bằng mắt trên CVAT:
  - `batch_rule_base` chỉ xét trung vị **có dấu** `đáy − nền`, chưa kiểm độ phân tán trái dấu giữa các box trong class, dễ tạo tín hiệu `L-Z` gây hiểu nhầm khi box lệch hai chiều ngược nhau (`lo3`, `lo6`).
  - `batch_rule_yaw` yêu cầu `n_near_car ≥ 5`, trong khi cả 6 lô chỉ có `0–3` Cyclist gần Car trong bán kính `8 m` (`lo1=1, lo2=2, lo3=3, lo4=2, lo5=0, lo6=0`), nên `L-YAW` không thể tự kích hoạt và bắt buộc kiểm đầu–đuôi qua camera.

### 2.2. Vòng 1 · Đọc báo cáo script `lo5` (job 12)

Đối chiếu [batch_report.json](../../ket-qua/batch_report.json), [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json), [flags.csv](../../ket-qua/flags.csv), [qc_cvat_automated.md](qc_cvat_automated.md) và [qc_day24_reference.md](qc_day24_reference.md):

- **Trạng thái cấp lô:** `flag = false`, `type = L-NONE` (không có cờ cấp lô trên cả 69 box).
- **Car (`n = 62`, `n_ground = 57`):** trung vị kích thước `4,328 × 1,786 × 1,501 m`, `70,97%` nằm trong Bảng 4.3, trung vị đáy `−1,637 m` (tham chiếu `−1,74 m`), trung vị `đáy − nền = +0,119 m` (≤ `0,25 m`), vectơ lệch tâm điểm XY `(−0,141; +0,030) m` (độ lớn `0,145 m` ≤ `0,30 m`). Có **11/62 (`17,74%`)** cờ E2, `0` E3, `0` E6.
- **Cyclist (`n = 7`, `n_ground = 6`):** trung vị kích thước `1,901 × 0,622 × 1,713 m`, `71,43%` trong Bảng 4.3, trung vị đáy `−1,763 m` (tham chiếu `−1,56 m`), trung vị `đáy − nền = +0,053 m` (≤ `0,25 m`), `n_near_car = 0`. Có **2/7 (`28,57%`)** cờ E2, `0` E3, `0` E6.
- **13 cờ E2 cần ưu tiên lọc khi mở job 12:** `s01f55/p14` (Cyclist), `s03f25/p3, p4, p5` (Car), `s04f18/p16, p18` (Car), `s05f07/p4, p10, p11` (Car), `s05f50/p2, p6, p7` (Car), `s05f50/p5` (Cyclist).
- **Ca ưu tiên mở đầu tiên trên job 12:** `s05f50/p2` (cờ E2, `đáy − nền = +0,933 m`, 178 điểm, không có cặp Day 24 v1), `s04f18/p18` (cờ E2, `+0,368 m`, 215 điểm, vượt dung sai Day 24 v1), `s04f18/p14` (không cờ script nhưng lệch tâm `0,477 m` / BEV IoU `0,746` so với Day 24 v1).

### 2.3. Vòng 2 · Kiểm tra tệp đã sửa `ket-qua/lo4_fixed.json` (job 15)

Kiểm trực tiếp tệp [lo4_fixed.json](../../ket-qua/lo4_fixed.json) bằng `labkit.qc_contract.population` và `src.batch_checks`:

- **Tính toàn vẹn & hash QC:** Đủ 5 frame (`s01f54, s03f07, s04f16, s05f03, s05f44`), `80` box trong bán kính `50 m` (72 Car, 8 Cyclist). Mã `lot_sha256` tính lại là `e8456ddeb7d49c9d3cc182320417e344730c3d6f9c415bd97592ee5fea6c7cbb`, **khớp 100%** với cả 12 dòng `lo4` trong `ket-qua/qc.csv`.
- **Kiểm trực tiếp luật kích thước `rule_size` (E3) liên quan [TK-2](../../ket-qua/tickets/TK-2.md):**
  - `lo4/s05f44/p3` (Car, khoảng cách `44,75 m`, `score = 0,9329`): bản sửa có `x = 40,3129 m`, `y = 19,4371 m`, `z = −1,5122 m`, `l = 3,7666 m` (tăng từ `3,0525 m`, `+0,7141 m`), `w = 1,8770 m`, `h = 1,4618 m`, `base = −2,2431 m` → **đã hết cờ `rule_size`**. Tỷ lệ E3 Car `lo4` trong `batch_report_sau_sua.json` giảm từ `2/72 (2,78%)` xuống `1/72 (1,39%)`, khớp bản ghi trong [fix_log.csv](../../ket-qua/fix_log.csv).
  - `lo4/s04f16/p16` (Car, khoảng cách `18,35 m`, `score = 0,5209`): là **cờ E3 duy nhất còn lại** trong `lo4_fixed.json` với `l = 3,2239 m`, `w = 1,6540 m`, `h = 1,4921 m`, `base = −1,6029 m` (160 điểm LiDAR theo `qc_cvat_automated.md`, không có cặp Day 24 v1 đạt IoU `0,50`). Chiều dài `3,2239 m` chỉ thấp hơn cận dưới `rule_size` (`3,8 × 0,85 = 3,23 m`) đúng **`0,0061 m` (6,1 mm)** → chưa đủ cơ sở sửa bằng script; bắt buộc mở **job 15** đối chiếu LiDAR và camera để xem là xe ngắn/bị che hay cắt mất biên/box ma.
- **Ghi nhận đồng bộ tệp:** `ket-qua/flags.csv` hiện vẫn giữ `86` cờ bản trước sửa (còn dòng `lo4,s05f44,p3,Car,E3,rule_size`), trong khi `batch_report_sau_sua.json` phản ánh `85` cờ sau sửa. Không chạy lại `batch_checks.py` được trên máy này vì thiếu `data/`.

### 2.4. Vòng 3 (`lo3`) và đánh giá phép sửa thử `lo3` / `lo6`

- **`lo3` (job 10 · cờ `L-Z` Cyclist, `n_ground = 9`, `7/9` E2, trung vị `đáy − nền = −0,317 m` so với đối chiếu `+0,036 m`, [TK-1](../../ket-qua/tickets/TK-1.md)):**
  - Chênh lệch giữa các box có dấu trái ngược (`s01f32/p7`: `−0,945 m` so với `s05f00/p15`: `+0,688 m`).
  - Thử `dz = +0,354 m` làm trung vị độ lệch tuyệt đối giảm (`0,455 → 0,107 m`), nhưng **`3/9` box xấu đi** (`s05f00/p15` lệch tuyệt đối tăng từ `0,688 m` lên `1,042 m`), tổng điểm LiDAR trong box giảm (`1.339 → 1.222`) và công sửa đối chiếu Day 24 v1 giữ nguyên (`27,2 → 27,2`).
  - **Kết luận có bằng chứng:** Không đủ căn cứ đưa phép dịch đồng loạt cả class `Cyclist` vào `ket-qua/lo3_fixed.json` khi chưa xem Side/Front trên job 10 ở ít nhất 3 frame (`s01f32/p7`, `s05f00/p15`, `s04f05/p14`) và kiểm lại ít nhất 2 box khác nếu đề xuất sửa.
- **`lo6` (job 13 · cờ `L-Z` Cyclist, `n_ground = 5`, `2/5` E2, trung vị `đáy − nền = +0,267 m` so với đối chiếu `−0,066 m`):**
  - Thử `dz = −0,333 m` kéo trung vị có dấu gần `0` hơn (`+0,267 → −0,066 m`) nhưng **trung vị độ lệch tuyệt đối tăng từ `0,267 m` lên `0,410 m`**, tổng điểm LiDAR trong box giảm (`803 → 771`), box `s02f06/p16` vượt ngưỡng `0,30 m`, và công sửa đối chiếu Day 24 v1 không đổi (`22,7 → 22,7`).
  - **Kết luận có bằng chứng:** Hoàn tác phép dịch thử là chính xác; giữ bản gốc `lo6` để xác minh trực quan từng box trên job 13 (`s03f34/p4`, `s05f54/p1`, `s02f06/p11`) và kiểm ca ít điểm [TK-3](../../ket-qua/tickets/TK-3.md) (`s02f06/p14`, 3 điểm).

## 3. Phiếu cá nhân theo vòng

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Chưa mở trực tiếp job 14 trong phiên này; bám số liệu nhóm ở `prelabel_report.md` (công sửa `1,50`; chênh v1 giảm `4,30 → 2,80`). | 3 box `p4, p7, p8` trên `s02f15` cần sửa (E2/E3); `checks.py` báo 11 cờ trên 18 box (5 E2, 4 E7, 2 E1). | Chờ `P1` xác nhận phần vật có thể bị sót ngoài nhãn v1 trên job 14. |
| Lô của tôi ở vòng 1 (`lo5`) | Chưa có dấu hiệu lỗi cả lô (`L-NONE` trên 62 Car, 7 Cyclist). Chưa kết luận cuối vì chưa mở job 12. | 13/69 box có cờ E2; Car trung vị `đáy − nền = +0,119 m`, Cyclist `+0,053 m`. Nổi bật: `s05f50/p2` (`+0,933 m`), `s04f18/p18` (`+0,368 m`), `s04f18/p14` (lệch tâm `0,477 m` so với v1). | Mở CVAT job 12 trên máy giữ task: xem Side/Front + camera cho 3 box ưu tiên và chấm 10 box QC `lo5`. |
| Lô của tôi ở vòng 2 (`lo4` bản sửa job 15) | Xác minh bằng số `lo4_fixed.json` khớp SHA-256 QC và đã xử lý xong `s05f44/p3`; chưa xác minh trực quan `s04f16/p16`. | `s05f44/p3` tăng `l` `3,0525 → 3,7666 m` (hết cờ E3, IoU v1 `1,0000`); chỉ còn 1 cờ E3 là `s04f16/p16` (`l = 3,2239 m`, kém ngưỡng `0,0061 m`, 160 điểm). | Mở CVAT **job 15** xem LiDAR + camera cho `s04f16/p16` (và kiểm lại ≥ 2 box khác nếu sửa); cập nhật `audit_log.csv` và `TK-2.md`. |
| Lô của tôi ở vòng 3 (`lo3`) | Chưa chấp nhận phép dịch `dz = +0,354 m` cho Cyclist; giữ bản gốc chờ kiểm trực quan job 10. | 7/9 Cyclist cờ E2, trung vị `−0,317 m`, nhưng lệch trái dấu (`s01f32/p7` `−0,945 m` vs `s05f00/p15` `+0,688 m`); sau dịch thử `3/9` box xấu đi, điểm trong box giảm `1.339 → 1.222`, công sửa v1 giữ nguyên `27,2`. | Mở CVAT job 10 xem Side/Front mặt đường dưới bánh cho `s01f32/p7`, `s05f00/p15`, `s04f05/p14` trước khi chốt giữ gốc hay sửa cục bộ. |
| Một cảnh báo của script mà tôi cho là nhầm (nghi dương tính giả) | Cờ cấp lô `L-Z` trên Cyclist `lo6` (`n = 5`) nhiều khả năng không phải dịch độ cao đồng nhất cả class. | Dịch `dz = −0,333 m` xóa cờ `L-Z` nhưng làm trung vị độ lệch tuyệt đối tăng `0,267 → 0,410 m` và tổng điểm giảm `803 → 771`; các box lệch trái dấu (`+0,743 m` vs `−0,169 m`). | Xác minh Side/Front trên job 13 (`s03f34/p4`, `s05f54/p1`, `s02f06/p11`) để khẳng định do nền ước lượng nhiễu hay lỗi lẻ. |
| Một box tôi định giữ nguyên nhưng xem kỹ cần xác minh/sửa | `lo5/s04f18/p14` (Car): không có cờ tự động từ `batch_checks.py`, dễ bị bỏ qua nếu chỉ tin `flags.csv`. | `đáy − nền = +0,091 m` (không cờ E2/E3/E6), 104 điểm, nhưng đối chiếu Day 24 v1 cho BEV IoU `0,7460` và lệch tâm `0,4774 m` (vượt ngưỡng `0,30 m` của E7). | Mở BEV + camera trên job 12 kiểm biên thực tế của `s04f18/p14` xem có lệch tâm E7 thật hay do LiDAR quét một mặt. |

**Một điều tôi vẫn còn phân vân (chờ mở CVAT và phản biện T7–T8):** Trong `lo3` (`n = 9` Cyclist), có `7/9` box bị cờ E2 và trung vị `đáy − nền` là `−0,317 m`, nhưng tồn tại ngoại lệ dương mạnh (`s05f00/p15` ở `+0,688 m`). Chưa thể khẳng định hiện tượng này là lỗi độ cao hệ thống trên một nhóm frame/cảm biến hay do vòng nền `0–4 m` trong `ground_z()` bị nhiễu bởi vỉa hè/dốc đường cho tới khi xem trực tiếp Side/Front trên job 10.

## 4. Danh sách cụ thể các mục đang chờ dữ liệu, quyền CVAT và phối hợp nhóm

| Hạng mục | Lô / Job CVAT | Frame / Box cụ thể | Thiếu gì / Đang chờ ai |
| --- | --- | --- | --- |
| Audit Vòng 1 & QC 10 box `lo5` | `lo5` · Job 12 | QC (`lot_sha256` `4d968a5e0e2d...`): `s01f55/p3, p4, p5`; `s04f18/p4, p14, p18, p21`; `s05f07/p6, p16`; `s05f50/p2`. Audit ưu tiên: `s05f50/p2`, `s04f18/p18`, `s04f18/p14`. | Cần ngồi máy giữ CVAT (`127.0.0.1:8088`) hoặc nhận gói `data/lo5` + quyền mở job 12 để xem LiDAR/Side/Front/camera, ghi `audit_log.csv` và chấm 10 dòng `qc.csv`. |
| Audit Vòng 2 `lo4` (bản sửa) | `lo4` · Job 15 | `s04f16/p16` (E3 còn lại trên `TK-2.md`); đối chiếu thêm ≥ 2 box khác nếu có sửa. | Cần truy cập job 15 trên máy giữ CVAT. Nếu có thay đổi hình học sau khi rút mẫu QC, phải báo `P1` chốt tệp cuối và rút lại `qc.csv` trước khi chấm tiếp. |
| Xác minh Vòng 3 `lo3` & kiểm `lo6` | `lo3` · Job 10; `lo6` · Job 13 | `lo3`: `s01f32/p7`, `s05f00/p15`, `s04f05/p14` (`TK-1.md`). `lo6`: `s03f34/p4`, `s05f54/p1`, `s02f06/p11`, `s02f06/p14` (`TK-3.md`). | Cần truy cập job 10, job 13 và `data/` trên máy chung để xem Side/Front + camera, chốt giữ gốc hay sửa, rồi chạy lại `python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json`. |
| Đồng bộ nhật ký & khóa bài | Cả 6 lô | `audit_log.csv`, `fix_log.csv`, `qc.csv`, `decision.md`, `diagnosis.json`, `present.pdf` | Chờ `P1`, `P2`, `P3`, `P5` hoàn tất phần audit/QC các lô còn lại trên máy CVAT; `P1` tổng hợp các nhánh `day25/P*-review` và tạo tag `lock-d25`, `submit-d25`. |

## 5. Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh.**
   - **Lỗi một box** là sai lệch rời rạc trên từng vật riêng lẻ (ví dụ 1 box Car cắt ngắn `lo4/s05f44/p3` dài `3,0525 m`, hay 1 box ít điểm `lo6/s02f06/p14` có 3 điểm) và không kéo lệch phân phối chung của cả class. **Lỗi cả lô** là cùng một kiểu sai lặp lại có hệ thống trên nhiều box của một class trong lô, làm chỉ số tổng hợp của class đó lệch rõ so với mặt đất/Bảng 4.3 và so với các lô đối chiếu của cùng model (thường xử lý được bằng một phép biến đổi chung).
   - **Ví dụ mã `L-Z` (sai độ cao) đang kiểm ở `lo3`:** Trên `n = 9` Cyclist có mặt nền ước lượng (`n_ground = 9`), có `7/9 (77,78%)` box bị cờ E2, trung vị độ cao đáy là `−2,2472 m` và **trung vị `đáy − nền` là `−0,3175 m`**, lệch **`0,3537 m`** so với trung vị các lô đối chiếu **`+0,0362 m`** (cả hai đều vượt ngưỡng `0,25 m` của giả thuyết H1). Người khác có thể xác minh lại bằng lệnh `python src/batch_checks.py data --out ket-qua/batch_report.json` để tái lập đúng các số trong `batch_report.json` và đối chiếu Side/Front các box `s01f32/p7`, `s04f05/p14`, `s05f00/p15` trên job 10.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Chỉ **giữ** phép sửa khi thỏa đồng thời: (a) dấu hiệu sai lặp trên class đã có căn cứ trực quan, (b) chỉ số định lượng sau sửa **thực sự cải thiện** (độ lệch tuyệt đối/tỷ lệ lỗi giảm, không làm xấu nhiều box đang đúng và không làm tệ công sửa đối chiếu), và (c) kiểm trực quan trên **ít nhất 2 box khác** (không dùng để chọn tham số) cho thấy box bám nền và ôm biên vật tốt hơn. Nếu chỉ số xấu đi hoặc gây sai thêm trên các box đúng thì **hoàn tác**.
   - **Ví dụ chỉ số trước → sau sửa:** Khi thử dịch 5 Cyclist ở `lo6` với `dz = −0,333 m`, dù trung vị có dấu `đáy − nền` gần `0` hơn (`+0,267 m → −0,066 m`) và xóa cờ `L-Z`, **trung vị độ lệch tuyệt đối lại tăng từ `0,267 m` lên `0,410 m`**, tổng điểm LiDAR trong box giảm (`803 → 771`), box `s02f06/p16` vượt ngưỡng `0,30 m`, và công sửa đối chiếu Day 24 v1 giữ nguyên `22,7` → **hoàn tác** phép dịch. Ngược lại, khi sửa cục bộ `lo4/s05f44/p3`, chiều dài tăng `3,0525 → 3,7666 m`, cờ E3 biến mất (E3 Car `lo4` giảm `2/72 → 1/72`), và BEV IoU với nhãn đối chiếu Day 24 v1 tăng `0,7931 → 1,0000`.
   - **Cách xác minh trên box khác:** Đẩy tệp `lo<n>_fixed.json` lên task CVAT kiểm chứng (cùng `cvat.zip`), sau đó mở góc nhìn Side/Front và BEV/camera cho ít nhất 2 box khác ở tối thiểu 2 frame khác nhau (không nằm trong tập box chọn tham số ban đầu) để kiểm tra đáy box có sát mặt đường thật dưới bánh, biên box ôm đủ cụm điểm vật thể và không cắt mất điểm, rồi ghi rõ 2 box xác minh đó vào `audit_log.csv` (`opened=Y`) và cột `rechecked` của `fix_log.csv`.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Vì lô chỉ còn `7 < 8` box đủ điều kiện trong bán kính ngang `50 m`, nhóm vẫn kiểm hết cả **7 box** của lô đó (`scripts/qc_sample.py draw` sẽ tự rút hết 7 box và bù thêm từ các lô khác cho đủ 60 box), chọn quyết định **`Hold`** cho lô đó, ghi rõ lý do vào trường **`qc_shortfall`** của lô tương ứng trong **`ket-qua/diagnosis.json`** (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`), đồng thời điền `root_cause` hợp lệ và **giữ nguyên `Hold` cho đến lúc nộp (`submit-d25`)** (theo `labkit/qc_contract.py`, `verdict_revised.json` không được phép đổi `Hold` đối với lô thiếu mẫu QC).
