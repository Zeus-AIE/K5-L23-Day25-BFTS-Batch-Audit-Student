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

Kết quả QC của bản gốc lo4 được lưu trong lịch sử nhánh P3. `main` tại `adfe905` đã có cả 5 lượt audit của tôi và 31/60 kết quả QC của nhóm. Mẫu lo4 hiện hành gồm 11 box trên bản sửa job 22, cả 11 dòng còn trống. Tôi đã đối chiếu mã băm của tất cả 11 dòng với tệp dùng để nhập vào task 62 cục bộ. Nhật ký nhập ghi đủ 170 cuboid. API task 62 vẫn yêu cầu đăng nhập trong phiên kiểm tra này. Box đầu tiên cần xem là `s02f27/p15`, `pp_id=143` trên task cục bộ hoặc shape 2189 trên job 22 của nhóm. [Bảng định vị mẫu hiện hành](qc_cvat_official.md)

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

P1 xác nhận lo1–lo2 dùng bản gốc của gói chính thức, tương ứng job 16 và 17 trên máy chung. `origin/main` ghi 28/40 lượt audit. Trên commit `35a0c68` của P2, 10 dòng `opened=Y` ở lo3 có đúng cùng định danh với 10 dòng QC lo3. Báo cáo P2 mô tả lượt xem này là QC, vốn nằm ngoài ngân sách audit. P1/P2 cần xác nhận có lượt audit riêng cho các box đó hay chỉ có lượt QC trước khi tính ngân sách: còn 12 lượt theo `main`, hoặc còn 2 nếu xác nhận cả 10 là lượt audit riêng. Ưu tiên hai Car `s01f05/p2` và `s01f44/p7` ở lo2. Commit của P2 chưa ghi kết quả kiểm lo1–lo2.

CVAT dùng chung tại `127.0.0.1:8088/jobs` từ phiên này báo `ERR_CONNECTION_REFUSED`. CVAT cá nhân `localhost:8080` tải được trang task nhưng job 63 (task 60) chỉ hiện “Connecting...” và trả 503; task cục bộ 58 là bản lo4 gốc, chưa xác minh khớp `ket-qua/lo4_fixed.json`. Vì vậy chưa xem được box nào trên bản lo4 sửa hoặc lo1–lo2, và không ghi thêm lượt audit/QC. Khi CVAT hoạt động, bắt đầu QC job 22 tại `s02f27/p15` (shape 2189), rồi chỉ chấm sau khi xác nhận box trên đúng phiên bản sửa.

Bổ sung từ P1 ở commit `adfe905`: độ lệch chiếu theo hướng từ cảm biến đến Car lo2 có trung vị −1,084 m trên 53 box đủ điểm, cùng dấu ở cả sáu frame dù độ lệch theo trục x đổi dấu. Cần kiểm mặt xe hướng về cảm biến trước khi kết luận L-XY. P1 ưu tiên `s01f05/p6` và `s01f44/p29`. Tôi đối chiếu tệp gốc: hai box có tâm x/y lần lượt là −31,760/33,065 m và 8,479/2,766 m, chứa 21 và 958 điểm. Đây là thông tin để định vị, chưa có lượt mở hai box này.

Job 15 được ghi trong hồ sơ của bộ Data-VF tự chia trước khi nhóm chuyển sang gói chính thức. Mẫu cũ gồm 12 box trên năm frame `s01f54`, `s03f07`, `s04f16`, `s05f03` và `s05f44`. Các frame này không trùng với mẫu QC lo4 hiện tại. Đã đối chiếu lại đủ 11 định danh và mã băm hiện hành với `data/lo4/prelabel.json`. Nếu P1 yêu cầu quay lại bản ở job 15, cần xác nhận tệp cuối và mẫu tương ứng trước khi chấm.

## Task kiểm cục bộ

Theo kết quả nhập do P3 cung cấp, CVAT cục bộ có task 59 (lo1, 220 cuboid), task 60 (lo2, 145 cuboid) và task 61/job 64 (lo3, 183 cuboid). Mỗi lô có sáu frame; task 59–61 là bản gốc P3 cục bộ, không thay thế job nhóm chính thức.

Để tìm ca vòng 3 trên task 59, dùng `pp_id=766` cho `s03f21/p9` và `pp_id=901` cho `s05f39/p21`. Trên task 60, tìm `s01f05/p2` theo tâm x/y ≈ −28,444/12,576 m và `s01f44/p7` theo tâm x/y ≈ 22,587/3,089 m vì lo2 thiếu `pp_id`.

## Exit ticket

1. **Lỗi cả lô và lỗi từng box.** Lỗi từng box có bằng chứng ở một đối tượng. Dấu hiệu L-SIZE ở lo4 lặp trên sáu frame, với 0/135 box Car đạt cả ba khoảng kích thước trong Bảng 4.3. Một ca tôi đã mở là `s02f06/p6`, có kích thước 3,423 × 1,547 × 1,333 m.
2. **Giữ hay hoàn tác phép sửa.** Ở lo3, bản P4 giữ 183 box và xoay 38 Cyclist thêm 180°. Ví dụ, yaw của `s03f45/p2` đổi từ 3,0297 lên 6,1713 rad. Tôi sẽ giữ phép sửa nếu kiểm trên bản cuối cho thấy đầu box khớp đầu xe ở ít nhất hai box khác. Nếu phép xoay làm box quay sai hướng, cần hoàn tác và ghi lý do. Hai lượt tôi đã mở trên bản gốc chưa đủ rõ để tự xác nhận hướng.
3. **Khi chỉ còn 7 box đủ điều kiện QC.** Kiểm đủ 7 box, chọn Hold và ghi lý do thiếu mẫu vào `qc_shortfall` trong `diagnosis.json`. Giữ Hold đến khi nộp.

## Việc còn chờ trước khi bàn giao

- **Lo3:** Giữ hai lượt đã mở trong nhật ký. Chỉ bổ sung mã lỗi khi có góc nhìn đủ rõ để xác định hướng xe. Nếu P1 cần tôi xác minh bản sửa, cần đúng job hoặc tệp cuối nhóm đã chốt.
- **Lo1–lo2:** Đã có xác nhận phiên bản của P1 nhưng chưa mở box. Cần quyền truy cập CVAT và xác nhận cách tính 10 dòng lo3 của P2 trước khi dùng ngân sách audit còn lại.
- **QC lo4:** Chấm 11 dòng hiện hành trên CVAT job 22 sau khi truy cập được đúng bản sửa; bắt đầu ở `s02f27/p15`, shape 2189. Không dùng lại kết quả job 19.
- **Slide 4:** Sau hai lượt ở lo3, vẫn để trống kết luận về hướng xe vì ảnh chưa đủ rõ. Chưa có ví dụ cá nhân về một quyết định đã thay đổi sau khi mở box để gửi P5.
