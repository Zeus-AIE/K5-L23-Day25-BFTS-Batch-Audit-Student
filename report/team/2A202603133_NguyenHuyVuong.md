# Báo cáo cá nhân Day 25 · Nguyễn Huy Vượng

- **MSSV:** `2A202603133`
- **Mã vai:** `P5`
- **Nhóm:** BFTS · Lớp 23A

## 1. Phần việc được giao và phạm vi đã thực hiện

Theo [TEAM.md](../../TEAM.md) và [group_report.md](group_report.md), vai `P5` phụ trách:
- **T4 (xoay 3 vòng):** Vòng 1 đọc báo cáo script của **`lo6`** (job 13), Vòng 2 mở box và sửa **`lo5`** (job 12), Vòng 3 xác minh sau sửa **`lo4`** (bản sửa `lo4_fixed.json`, job 15).
- **T5:** Báo cáo lỗi model ([model_defect_report.md](../../ket-qua/model_defect_report.md)) và 3 phiếu lỗi ([TK-1](../../ket-qua/tickets/TK-1.md), [TK-2](../../ket-qua/tickets/TK-2.md), [TK-3](../../ket-qua/tickets/TK-3.md)).
- **T6 (QC):** Chấm 10 box mẫu của **`lo6`** trong [qc.csv](../../ket-qua/qc.csv) trên job 13.
- **T7–T8:** Slide phản biện (`ket-qua/present.pdf`) và soát hồ sơ nộp bài.

### Đã thực hiện trên máy cá nhân (từ số liệu hiện có trong repo)
1. Đồng bộ repo nhóm mới nhất (`origin/main`), kiểm tra thiết lập môi trường (`.venv`, `requirements.txt`, `check_setup.py`).
2. Rà soát số liệu sàng lọc tự động ([batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json), [flags.csv](../../ket-qua/flags.csv)) và đối chiếu mốc Day 24 v1 ([qc_cvat_automated.md](qc_cvat_automated.md), [qc_day24_reference.md](qc_day24_reference.md)) cho các lô phụ trách (`lo6`, `lo5`, `lo4`).
3. Hoàn thiện cấu trúc 5 mục chuẩn theo [templates/model_defect_report.md](../../templates/model_defect_report.md) cho [model_defect_report.md](../../ket-qua/model_defect_report.md): tóm tắt, bảng class × khoảng cách × lô, bảng nguyên nhân gốc theo từng lô, đối chiếu 2 điểm yếu Day 24, và mục chưa xem.
4. Giữ nguyên [audit_log.csv](../../ket-qua/audit_log.csv) (0 lượt mở, còn nguyên ngân sách 40 lượt), [fix_log.csv](../../ket-qua/fix_log.csv) và 10 dòng `lo6` trong [qc.csv](../../ket-qua/qc.csv) (không ghi khống kết quả khi chưa xem trực tiếp CVAT).

## 2. Phân tích số liệu các lô phụ trách

| Vòng / Hạng mục | Lô (Job CVAT) | Số đo từ repo (`batch_report_sau_sua.json`, `flags.csv`, `qc_day24_reference.md`) | Ca ưu tiên kiểm trên CVAT |
| --- | --- | --- | --- |
| **Vòng 1 · Đọc báo cáo** | `lo6` (Job 13) | 47 box (42 Car, 5 Cyclist). Cờ cấp lô `L-Z` trên 5 Cyclist: trung vị đáy−nền `+0,267 m` (đối chiếu `−0,066 m`), nhưng lệch trái dấu (`s03f34/p4` `+0,900 m`, `s05f54/p1` `+0,743 m`, `s02f06/p16` `−0,169 m`). Dịch thử `dz = −0,333 m` làm trung vị lệch tuyệt đối tăng `0,267 → 0,410 m`, công sửa Day 24 v1 giữ nguyên `22,7` → hoàn tác. Có 1 cờ `E6`: `s02f06/p14` (22,58 m, 3 điểm LiDAR, không có cặp Day 24 v1 — TK-3). | `s03f34/p4`, `s05f54/p1`, `s02f06/p11` (Side/Front cho L-Z); `s02f06/p14` (camera cho TK-3) |
| **Vòng 2 · Mở box & sửa** | `lo5` (Job 12) | 69 box (62 Car, 7 Cyclist), không có cờ cấp lô (`L-NONE`). Có 13 cờ box (đều là E2: 11 Car, 2 Cyclist). Trung vị đáy−nền Car `+0,119 m` (n=57), Cyclist `+0,053 m` (n=6). Công sửa đối chiếu Day 24 v1 là `24,2` (31 giữ, 24 sửa, 14 xóa, 8 thêm). | `s05f50/p2` (đáy−nền `+0,933 m`, không có cặp Day 24 v1), `s04f18/p18` (`+0,368 m`, vượt dung sai), `s04f18/p14` (lệch tâm `0,477 m` so với Day 24 v1) |
| **Vòng 3 · Xác minh sau sửa** | `lo4` (Job 15, `lo4_fixed.json`) | 80 box (72 Car, 8 Cyclist), `L-NONE`. Đã sửa `s05f44/p3` (dài `3,0525 → 3,7666 m`, IoU Day 24 v1 `0,7931 → 1,0000`). **Đo trực tiếp LiDAR `Data-VF`:** `s05f44/p3` ôm 74 điểm (tăng từ 57), trải `3,32 × 1,61 × 1,36 m`, 0 điểm thừa dọc trục trong 1,2 m, đáy−nền `+0,073 m`; `s04f16/p16` có 160 điểm nhưng trải chỉ `1,19 × 1,31 × 1,47 m`, 0 điểm nối dài (nghi bị che/sai class — TK-2); 3 box đối chiếu khác (`s05f44/p5`, `s05f44/p7`, `s04f16/p9`) đều ôm gọn điểm và đáy−nền trong `±0,12 m`. | Xác minh trực quan bằng camera trên job 15 cho `s04f16/p16` và `s03f07/p7` (`+0,463 m`) |
| **T6 · QC 10 box** | `lo6` (Job 13) | 10 dòng `lo6` trong `qc.csv` (`lot_sha256`: `8574736c...`), gồm 8 Car và 2 Cyclist. Theo đối chiếu tự động: 2 cờ E2 (`s03f34/p4` `+0,900 m`, `s05f17/p8` `−0,878 m`), 4 box vượt dung sai Day 24 v1 (`s02f06/p11`, `s05f17/p2`, `s05f17/p3`, `s05f17/p8`), 2 box không có cặp Day 24 v1 (`s02f06/p8`, `s03f34/p4`). | Chấm đủ 10 dòng `lo6` trên job 13 rồi điền `P5`, `code`, `level`, `note` vào `qc.csv` |

## 3. Nhật ký cá nhân (theo mẫu phiếu cá nhân)

| Phần | Kết luận sơ bộ | Dấu hiệu nhìn thấy từ số liệu | Cần xem thêm gì / đang chờ |
| --- | --- | --- | --- |
| **T1 · Frame đối chiếu (`s02f15`)** | Công sửa 10 box đầu giảm chênh lệch với Day 24 v1 từ `4,30` xuống `2,80` (công lượt T1 = `1,50`). | Pre-label có 7 giữ, 5 sửa, 6 xóa so với v1 ([prelabel_report.md](../../ket-qua/prelabel_report.md)). | Chờ P1 rà soát thêm vật bị bỏ sót trên `s02f15`. |
| **Vòng 1 · `lo6`** | Nghi cờ `L-Z` trên Cyclist không phải dịch đồng đều cả class. | Chỉ có `n=5` Cyclist nhưng lệch trái dấu (`+0,900 m` đến `−0,169 m`); dịch `dz = −0,333 m` làm trung vị lệch tuyệt đối xấu đi (`0,267 → 0,410 m`). | **Đang chờ truy cập CVAT job 13** để xem Side/Front 3 Cyclist (`s03f34/p4`, `s05f54/p1`, `s02f06/p11`) và camera cho `s02f06/p14` (TK-3). |
| **Vòng 2 · `lo5`** | Chưa thấy dấu hiệu lỗi cả lô (`L-NONE`). | 13 cờ E2 rải trên 5 frame; trung vị đáy−nền Car `+0,119 m`, Cyclist `+0,053 m` đều trong ngưỡng `±0,25 m`. | **Đang chờ truy cập CVAT job 12** để mở tối đa 2–3 box kiểm chứng (`s05f50/p2`, `s04f18/p18`, `s04f18/p14`) và ghi `audit_log.csv`. |
| **Vòng 3 · `lo4` (bản sửa)** | Phép sửa `s05f44/p3` hợp lý về mặt số liệu Day 24 v1; chưa cần sửa hàng loạt. | `s05f44/p3` tăng IoU `0,7931 → 1,0000`, `lo4` chỉ còn 1 cờ E3 (`s04f16/p16`). | **Đang chờ truy cập CVAT job 15** để xác minh trực quan `s05f44/p3`, kiểm `s04f16/p16` (TK-2) và ≥ 2 box khác của `lo4`. |
| **Cờ script có thể nhầm** | Cờ `L-Z` ở `lo6` (Cyclist, `n=5`). | Mẫu nhỏ, chênh đáy−nền trái dấu và thử dịch làm tăng sai số tuyệt đối. | Xác minh mặt đường thật trên Side/Front job 13. |
| **Box đổi ý sau khi xem** | Chưa mở trực tiếp trên CVAT. | — | Cập nhật ngay sau khi hoàn tất lượt mở CVAT ở T4. |
| **Điều còn phân vân** | `lo6/s02f06/p14` (TK-3, 3 điểm LiDAR) là box ma hay xe bị che; và `lo3`/`lo6` nên chọn `Release` hay `Hold` nếu cờ `L-Z` do nhiễu ước lượng nền. | Không có cặp Day 24 v1 nhưng chỉ nhìn số điểm chưa phân biệt được vật bị che với box ma. | Cần ảnh camera job 13 và kết quả QC thực tế trên cả 6 lô. |

## 4. Phần còn thiếu bằng chứng và nguyên nhân chặn trên máy cá nhân

Trên máy hiện tại của `P5`, các hạng mục cần mở trực tiếp CVAT **chưa thể thực hiện** vì:
1. **Thiếu `prelabel.json` cục bộ của `lo6` và `lo5`:** Máy đã có dữ liệu cảm biến thô `Data-VF/sequence_01..05` (LiDAR/camera/calib) nên đã đo trực tiếp được `lo4` qua `ket-qua/lo4_fixed.json`, nhưng chưa có `data/lo6/prelabel.json` (`s02f06, s03f34, s04f33, s05f17, s05f54`) và `data/lo5/prelabel.json` (`s01f55, s03f25, s04f18, s05f07, s05f50`) khớp `lot_sha256` của nhóm; link `d25-lots.enc` trả về HTTP 404.
2. **Không có quyền/kết nối tới CVAT giữ task của nhóm:** Trên máy này cả `http://127.0.0.1:8088` và `http://localhost:8080` đều không có server CVAT chạy (`WinError 10061`); địa chỉ `127.0.0.1:8088` chỉ truy cập được trực tiếp trên máy giữ task của nhóm.
3. **Các bước cần làm bù ngay khi ngồi máy giữ task (hoặc nhận gói `lo4`/`lo5`/`lo6`):**
   - Mở CVAT job 13 (`lo6`), job 12 (`lo5`), job 15 (`lo4`) để ghi các dòng `opened=Y` của `P5` vào `ket-qua/audit_log.csv`.
   - Cập nhật kết quả xác minh Side/Front và camera vào `ket-qua/tickets/TK-1.md`, `TK-2.md`, `TK-3.md` và `ket-qua/model_defect_report.md`.
   - Chấm đủ 10 dòng `lo6` trong `ket-qua/qc.csv` (giữ nguyên `lot_sha256` `8574736c...`).

## 5. Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh.**
   - **Lỗi một box** xuất hiện rải rác trên từng vật cụ thể (ví dụ 1 box Car cắt ngắn `lo4/s05f44/p3` hay 1 box ít điểm `lo6/s02f06/p14`) và không tạo thành độ lệch đồng hướng trên cả class. **Lỗi cả lô** là cùng một kiểu sai lặp lại có hệ thống trên nhiều box thuộc một class và lệch rõ so với các lô đối chiếu của cùng model (thường sửa được bằng một phép biến đổi chung).
   - **Ví dụ mã `L-Z` (sai độ cao) đang kiểm ở `lo3`:** trên `n = 9` Cyclist có nền ước lượng, trung vị đáy trừ nền là **`−0,317 m`** (7/9 box bị cờ E2, trung vị đáy tuyệt đối `−2,247 m`), lệch `0,354 m` so với trung vị các lô đối chiếu là **`+0,036 m`** (vượt ngưỡng `0,25 m` của giả thuyết H1 trong `audit_plan.md`). Người khác có thể xác minh lại bằng cách chạy `python src/batch_checks.py data --out ket-qua/batch_report.json` và đối chiếu Side/Front trên job 10 (`s01f32/p7`, `s04f05/p14`, `s05f00/p15`).

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Chỉ **giữ** phép sửa khi: (i) dấu hiệu sai lặp trên cả class có căn cứ trực quan, (ii) chỉ số định lượng sau sửa **cải thiện thực sự** (không chỉ cải thiện trung vị có dấu mà độ lệch tuyệt đối/công sửa không xấu đi), và (iii) khi mở kiểm lại trực quan trên **ít nhất 2 box khác** (không dùng để ước lượng tham số), đáy/biên box khớp nền và ôm vật tốt hơn. Ngược lại, nếu chỉ số xấu đi hoặc làm hỏng các box đang đúng thì phải **hoàn tác**.
   - **Ví dụ thực tế ở `lo6`:** khi thử dịch 5 Cyclist với `dz = −0,333 m`, trung vị có dấu `đáy − nền` tiến gần 0 hơn (`+0,267 m → −0,066 m`) nhưng **trung vị độ lệch tuyệt đối lại tăng từ `0,267 m` lên `0,410 m`**, tổng điểm LiDAR trong box giảm (`803 → 771`), box `s02f06/p16` bị đẩy vượt ngưỡng `0,30 m`, và công sửa đối chiếu Day 24 v1 giữ nguyên `22,7` → nhóm **hoàn tác** phép dịch này. Cách xác minh trên box khác: sau khi đẩy bản sửa lên CVAT, mở Side/Front ít nhất 2 box Cyclist ở 2 frame khác nhau (ví dụ `s02f06/p11` và `s03f34/p4`) để kiểm xem đáy box có bám sát mặt đường thật dưới bánh và không cắt mất điểm trên thân xe/người hay không.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Vì lô có dưới 8 box đủ điều kiện QC (trong bán kính ngang 50 m), nhóm vẫn xem hết cả **7 box** đó (lệnh `qc_sample.py draw` sẽ tự bù thêm từ các lô khác cho đủ 60 box), chọn quyết định **`Hold`** cho lô đó, ghi rõ lý do vào trường **`qc_shortfall`** của lô tương ứng trong **`ket-qua/diagnosis.json`** (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`), đồng thời ghi `root_cause` phù hợp và **giữ nguyên `Hold` cho đến lúc nộp**.
