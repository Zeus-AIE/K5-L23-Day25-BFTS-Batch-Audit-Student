# Báo cáo cá nhân Day 25 · Nguyễn Thế Phách

MSSV `2A202603045` · Vai `P3` · Nhóm BFTS

## Phân công và tiến độ

Tôi phụ trách CVAT, nhật ký audit và nhật ký sửa, đồng thời theo dõi ngân sách 40 lượt mở box của nhóm. Theo [TEAM.md](../../TEAM.md), tôi đọc báo cáo lo4 ở vòng 1, mở box và đánh giá phương án sửa lo3 ở vòng 2, rồi xác minh lo1–lo2 ở vòng 3. Phần QC của tôi gồm 11 box lo4 trong gói Day 25 chính thức.

| Phần việc        | Trạng thái                                                                                                                                   |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| Vòng 1 · lo4     | Đã đọc báo cáo sàng lọc, mở 3 box ưu tiên và cập nhật TK-2.                                                                                  |
| Vòng 2 · lo3     | Đã mở 2 box trên task P3 cục bộ và đối chiếu số liệu bản sửa P4. Ảnh camera ở task P3 chưa đủ rõ để tự xác nhận hướng; P3 chưa sửa hình học. |
| Vòng 3 · lo1–lo2 | P1 đã xác nhận dùng bản gốc job 16–17. Chưa mở box vì CVAT dùng chung không kết nối, CVAT cục bộ trả 503 ở trang job. |
| QC · lo4         | Đã chấm 11/11 box trên bản gốc job 19. Đã nhập bản sửa vào task 62 cục bộ. Mẫu hiện hành còn 0/11 dòng được chấm. |
| Nhật ký và sửa   | Đã ghi 5 lượt audit: 3 lo4 và 2 lo3. P3 chưa thay đổi hình học.                                                                              |

## Audit lo4 và cập nhật TK-2

Đã giải mã gói chính thức và chạy `check_setup.py --data data --counts` cho cả sáu lô. Lo4 có 6 frame và 170 cuboid. Tôi kiểm ba box trên job 19 của nhóm, tương ứng với task 58/job 61 trong phiên CVAT đã dùng. Các phép đo dưới đây dựa trên cuboid và LiDAR. Biên xe trên camera còn chờ đối chiếu.

| Frame / box  | Dài × rộng × cao (m)  | Kết quả                                                 |
| ------------ | --------------------- | ------------------------------------------------------- |
| `s02f06/p6`  | 3,423 × 1,547 × 1,333 | E3, cả ba chiều ngoài khoảng kích thước Car             |
| `s04f07/p13` | 3,580 × 1,478 × 1,313 | E3, cả ba chiều ngoài khoảng kích thước Car             |
| `s05f09/p20` | 3,657 × 1,459 × 1,534 | E3, chiều dài và chiều rộng ngoài khoảng kích thước Car |

Cả ba lượt đều được ghi với `reviewer=P3` và `opened=Y`. Tôi giữ nguyên hình học của ba box và bổ sung số đo vào TK-2. [Nhật ký audit](../../ket-qua/audit_log.csv) · [TK-2](../../ket-qua/tickets/TK-2.md)

## QC lo4 và bàn giao

Tôi chấm đủ 11 dòng có mã băm khớp với bản lo4 gốc của gói chính thức. Kết quả gồm **9 E3** (8 Car và 1 Cyclist), **1 E2** (Pedestrian) và **1 OK** (Cyclist). Với box chỉ có 0–1 điểm LiDAR, tôi giữ ghi chú về mật độ điểm và để ngỏ khả năng E6. [Mẫu QC](../../ket-qua/qc.csv)

`main` tại `7f78faa` có 31/60 kết quả QC hợp lệ của nhóm và 0/11 ở lo4. Đã kiểm bằng `labkit/qc_contract.py`: 11/11 mẫu khớp frame, thứ tự box, class và mã băm chuẩn hóa của `ket-qua/lo4_fixed.json` (`ccf9e14f6bfa142a7d9995b43ac1dbf5d80381f47ada3ce7ee0cf4b9b34cf732`). Cả 11 nằm trong bán kính 50 m, thuộc quần thể 170 box đủ điều kiện. Job nhóm là 22 (mở từ danh sách Jobs trên máy chung ở cổng 8088). Bản sửa đã được nhập vào task 62 cục bộ theo nhật ký P3. Dùng `pp_id` dưới đây khi ID shape khác trên máy cục bộ. [Bảng định vị mẫu hiện hành](qc_cvat_official.md)

### Đối chiếu 11 box trên tệp sửa

| Frame / box | Class | Shape job 22 | `pp_id` | Dài × rộng × cao (m) | Chiều ngoài Bảng 4.3 |
| --- | --- | ---: | ---: | --- | --- |
| `s02f27/p15` | Car | 2189 | 143 | 3,8611 × 1,7387 × 1,4963 | — |
| `s03f52/p16` | Cyclist | 2217 | 203 | 1,9694 × 0,7208 × 1,8401 | — |
| `s03f52/p18` | Pedestrian | 2219 | 486 | 0,8408 × 0,8495 × 1,6988 | — |
| `s03f52/p20` | Car | 2221 | 917 | 4,1637 × 1,7564 × 1,4803 | — |
| `s03f52/p33` | Car | 2234 | 296 | 3,7303 × 1,6744 × 1,4636 | dài, rộng |
| `s03f52/p36` | Cyclist | 2237 | 22 | 1,6476 × 0,4755 × 1,6579 | rộng |
| `s03f52/p37` | Car | 2238 | 677 | 4,1291 × 1,7458 × 1,4881 | — |
| `s04f07/p5` | Car | 2248 | 89 | 4,2274 × 1,7394 × 1,4285 | — |
| `s04f07/p20` | Car | 2263 | 238 | 4,4367 × 1,8202 × 1,6050 | — |
| `s05f09/p12` | Car | 2299 | 39 | 4,2200 × 1,7217 × 1,4481 | — |
| `s05f09/p13` | Car | 2300 | 674 | 4,6336 × 1,7878 × 1,4301 | — |

Bảy trong tám Car mẫu nằm trong cả ba khoảng của Bảng 4.3 sau co giãn. Xem trước `s03f52/p33` để kiểm biên đồng thời xác nhận có vật thật hay không. Bản gốc ghi 1 điểm trong box này và 0 điểm ở `s05f09/p12`, nên cần xem lại cả hai trên hình học mới. Ở `s03f52/p36`, rộng 0,4755 m vẫn dưới ngưỡng 0,50 m của Cyclist. Ở `s03f52/p18`, bản gốc ghi đáy thấp hơn nền ước lượng 0,379 m. Hai class này nằm ngoài phạm vi co giãn của bản sửa. Cần xem Side/Front ở vị trí đặt chân và xem LiDAR/camera để xác minh biên và vật thật. Theo báo cáo toàn lô, tỷ lệ Car đạt cả ba khoảng tăng từ 0/135 lên 77/135. [Báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json)

Đây là phép đo và danh sách định vị trước khi chấm. Sau khi xem trực tiếp, ghi `reviewer=P3`, `code`, `level` và `note` vào 11 dòng hiện hành. Với `OK`, để trống `level`. P1 dùng kết quả vòng này để chốt lo4.

## Đối chiếu vòng 2 và vòng 3

- **Lo3, job gốc 18.** Bản sàng lọc trên `main` không có cờ cấp lô. Nhật ký P4 ở commit `63952ce` ghi nhận hai ca Cyclist ngược hướng ở `s03f45/p2` và `s05f12/p4`, cùng hai ca kiểm sau sửa `s05f24/p9` và `s05f24/p30`. Tôi đối chiếu bản xuất của P4 với pre-label gốc theo frame và vị trí box. Cả hai bản có 183 box. Đúng 38 Cyclist trên 6 frame đổi yaw 180°, tâm và kích thước giữ nguyên, 145 box còn lại giữ nguyên. Đây là căn cứ để ưu tiên kiểm L-YAW dù script ban đầu không gắn cờ. Các quan sát camera trong nhật ký thuộc P4.
- Tôi mở hai box trên bản gốc lo3 ở task 61/job 64 cục bộ và ghi vào `audit_log.csv` với `pass=2`. Ảnh cam01, cam03 và cam05 chưa đủ rõ để xác định hướng đầu xe. Cả hai dòng để trống mã lỗi và mức độ. Tôi giữ nguyên hình học.

| Frame / box | `pp_id` | Dài × rộng × cao (m)  | Yaw trước → sau trong bản P4 (rad) |
| ----------- | ------- | --------------------- | ---------------------------------- |
| `s03f45/p2` | 277     | 2,003 × 0,843 × 1,765 | 3,0297 → 6,1713                    |
| `s05f12/p4` | 739     | 1,947 × 0,582 × 1,698 | 0,1367 → 3,2783                    |

### Ca cần xác minh ở vòng 3

- **Lo1, job 16.** Chọn `s03f21/p9` và `s05f39/p21` để kiểm riêng từng box Car. Đáy cao hơn nền ước lượng lần lượt 2,044 m và 1,719 m, với 0 và 55 điểm trong box. Cần xem Side/Front và bối cảnh trước khi chốt mã lỗi.
- **Lo2, job 17.** Trung vị độ lệch theo trục x giữa điểm LiDAR trong box và tâm box Car là +0,658 m ở `s01f05` và −0,941 m ở `s01f44`. Chọn hai frame trái dấu để kiểm cờ L-XY trước khi cân nhắc dịch đồng loạt. Ca `s01f05/p5` là Cyclist có đáy cao hơn nền ước lượng 1,144 m và 12 điểm trong box, cần kiểm riêng.

P2 đã bàn giao vòng 2 tại commit `13c1504`. SHA-256 của hai tệp gốc trên máy tôi khớp bàn giao. P2 báo lo1 giữ nguyên 220 box, gồm 219 box trong 50 m. Với lo2, P2 báo chỉnh một Truck và xóa 14 box ngoài 50 m trên task 48/job 47 của máy P2. Repo chưa có tệp xuất lo2 đã sửa. Bản trên job 17 của máy nhóm và task 60 cục bộ là bản gốc. Cần quyền xem job P2 hoặc bản xuất annotation tương ứng để kiểm sau sửa.

**Truck `lo2/s01f05/p8`.** Theo bàn giao, tâm xyz đổi từ −18,0897 / 12,4222 / −0,3010 m sang −17,6031 / 12,5525 / −0,4279 m, chiều dài từ 5,6913 lên 6,0857 m. Cần xem biên xe và đáy trên cùng frame ở hai phiên bản. Kiểm thêm hai Car đối chứng `s01f05/p6` và `s01f44/p29` sau khi P1 xác nhận ngân sách. Chưa ghi kết quả trực quan hoặc đề nghị giữ phép sửa.

Nhật ký `main` ghi 28/40 lượt. P2 đã bỏ 10 dòng audit ghi trùng QC lo3. Báo cáo P2 nói đã kiểm 333 box trong phạm vi ở lo1–lo2 nhưng thiếu nhật ký từng lượt. Chưa xác nhận được số lượt thực tế còn lại. P1/P2/P3 cần đối soát trước khi mở thêm. P2 cũng đã thu hồi các mã QC lo3 cũ trong `13c1504`, còn `main` vẫn có 10 kết quả đã gộp trước đó. P1 cần đối chiếu và chốt cách xử lý các dòng này.

CVAT dùng chung tại `127.0.0.1:8088/jobs` từ phiên này báo `ERR_CONNECTION_REFUSED`. Trong phiên kiểm trước, CVAT cá nhân `localhost:8080` tải được trang task nhưng job 63 (task 60) chỉ hiện “Connecting...” và trả 503; task cục bộ 58 là bản lo4 gốc, chưa xác minh khớp `ket-qua/lo4_fixed.json`. Vì vậy chưa xem được box nào trên bản lo4 sửa hoặc lo1–lo2, và không ghi thêm lượt audit/QC. Khi CVAT hoạt động, bắt đầu QC job 22 tại `s02f27/p15` (shape 2189), rồi chỉ chấm sau khi xác nhận box trên đúng phiên bản sửa.

Bổ sung từ P1 ở commit `adfe905`: độ lệch chiếu theo hướng từ cảm biến đến Car lo2 có trung vị −1,084 m trên 53 box đủ điểm, cùng dấu ở cả sáu frame dù độ lệch theo trục x đổi dấu. Cần kiểm mặt xe hướng về cảm biến trước khi kết luận L-XY. Bản đối chiếu của P1 cũng lệch về cảm biến ở lo1 (−0,706 m) và lo3 (−0,908 m). Ưu tiên hai box P1 nêu cho lượt kiểm L-XY `s01f05/p6` và `s01f44/p29`. Số đo từ tệp gốc trong báo cáo P3 cho thấy hai box có tâm x/y lần lượt là −31,760/33,065 m và 8,479/2,766 m, chứa 21 và 958 điểm. Đây là thông tin để định vị. Khi có bàn giao vòng 2 và đủ hai lượt audit, xem hai ca này trước để phân biệt dịch tâm thật với LiDAR chủ yếu thu mặt gần cảm biến. Nếu ngân sách nhóm chỉ còn hai lượt, dùng cả hai ở lo2 và ghi lo1 chờ thêm bằng chứng.

Job 15 được ghi trong hồ sơ của bộ Data-VF tự chia trước khi nhóm chuyển sang gói chính thức. Mẫu cũ gồm 12 box trên năm frame `s01f54`, `s03f07`, `s04f16`, `s05f03` và `s05f44`. Các frame này không trùng với mẫu QC lo4 hiện tại. Mười một định danh xuất hiện ở cả hai mẫu của gói chính thức, nhưng mã băm của bản gốc và bản sửa khác nhau. Nếu P1 yêu cầu quay lại bản ở job 15, cần xác nhận tệp cuối và mẫu tương ứng trước khi chấm.

## Task kiểm cục bộ

Theo kết quả nhập do P3 cung cấp, CVAT cục bộ có task 59 (lo1, 220 cuboid), task 60 (lo2, 145 cuboid) và task 61/job 64 (lo3, 183 cuboid). Mỗi lô có sáu frame; task 59–61 là bản gốc P3 cục bộ, không thay thế job nhóm chính thức.

Để tìm ca vòng 3 trên task 59, dùng `pp_id=766` cho `s03f21/p9` và `pp_id=901` cho `s05f39/p21`. Trên task 60, tìm `s01f05/p2` theo tâm x/y ≈ −28,444/12,576 m và `s01f44/p7` theo tâm x/y ≈ 22,587/3,089 m vì lo2 thiếu `pp_id`.

## Exit ticket

1. **Lỗi cả lô và lỗi từng box.** Lỗi từng box có bằng chứng ở một đối tượng. Dấu hiệu L-SIZE ở lo4 lặp trên sáu frame, với 0/135 box Car đạt cả ba khoảng kích thước trong Bảng 4.3. Một ca tôi đã mở là `s02f06/p6`, có kích thước 3,423 × 1,547 × 1,333 m.
2. **Giữ hay hoàn tác phép sửa.** Ở lo3, bản P4 giữ 183 box và xoay 38 Cyclist thêm 180°. Ví dụ, yaw của `s03f45/p2` đổi từ 3,0297 lên 6,1713 rad. Tôi sẽ giữ phép sửa nếu kiểm trên bản cuối cho thấy đầu box khớp đầu xe ở ít nhất hai box khác. Nếu phép xoay làm box quay sai hướng, cần hoàn tác và ghi lý do. Hai lượt tôi đã mở trên bản gốc chưa đủ rõ để tự xác nhận hướng.
3. **Khi chỉ còn 7 box đủ điều kiện QC.** Kiểm đủ 7 box, chọn Hold và ghi lý do thiếu mẫu vào `qc_shortfall` trong `diagnosis.json`. Giữ Hold đến khi nộp.

## Việc còn chờ trước khi bàn giao

- **Lo3:** Giữ hai lượt đã mở trong nhật ký. Chỉ bổ sung mã lỗi khi có góc nhìn đủ rõ để xác định hướng xe. Nếu P1 cần tôi xác minh bản sửa, cần đúng job hoặc tệp cuối nhóm đã chốt.
- **Lo1–lo2:** Đã nhận bàn giao P2. Cần bản lo2 đã sửa hoặc quyền xem task 48/job 47 trên máy P2, cùng xác nhận ngân sách audit. Kiểm Truck `s01f05/p8` và hai box đối chứng trước khi P1 chốt tệp cuối.
- **QC lo4:** Chấm 11 dòng hiện hành trên job 22 của máy nhóm hoặc task 62/job 65 cục bộ. P3 đã xác nhận tên task `D25-BFTS-P3-QC-FINAL-lo4` và job 65 qua SDK đã đăng nhập. Bắt đầu ở `s02f27/p15`: dùng `pp_id=143` trên job 65 hoặc shape 2189 trên job 22. Kết quả job 19 thuộc bản gốc.
- **Slide 4:** Sau hai lượt ở lo3, vẫn để trống kết luận về hướng xe vì ảnh chưa đủ rõ. Chưa có ví dụ cá nhân về một quyết định đã thay đổi sau khi mở box để gửi P5.
