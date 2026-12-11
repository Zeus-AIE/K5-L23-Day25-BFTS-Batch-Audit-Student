# Báo cáo cá nhân Day 25 · Nguyễn Thế Phách

MSSV `2A202603045` · Vai `P3` · Nhóm BFTS

## Phân công và tiến độ

Tôi phụ trách CVAT, nhật ký audit và nhật ký sửa, đồng thời theo dõi ngân sách 40 lượt mở box của nhóm. Theo [TEAM.md](../../TEAM.md), tôi đọc báo cáo lo4 ở vòng 1, mở box và đánh giá phương án sửa lo3 ở vòng 2, rồi xác minh lo1–lo2 ở vòng 3. Phần QC của tôi gồm 11 box lo4 trong gói Day 25 chính thức.

| Phần việc | Trạng thái |
| --- | --- |
| Vòng 1 · lo4 | Đã đọc báo cáo sàng lọc, mở 3 box ưu tiên và cập nhật TK-2. |
| Vòng 2 · lo3 | Đã mở 2 box trên task P3 cục bộ và đối chiếu số liệu bản sửa P4. Ảnh camera ở task P3 chưa đủ rõ để tự xác nhận hướng; P3 chưa sửa hình học. |
| Vòng 3 · lo1–lo2 | Đã sàng lọc LiDAR để chọn ca. Chưa thấy bản sửa lo1–lo2 từ P2; task P3 hiện chỉ chứa bản gốc nên chưa thể xác minh sau sửa. |
| QC · lo4 | Đã chấm 11/11 box trên bản pre-label chính thức ở job 19. Kết quả có trên nhánh P3 và đang chờ P1 tổng hợp vào `main`. |
| Nhật ký và sửa | Đã ghi 5 lượt audit: 3 lo4 và 2 lo3. P3 chưa thay đổi hình học. |

## Audit lo4 và cập nhật TK-2

Đã giải mã gói chính thức và chạy `check_setup.py --data data --counts` cho cả sáu lô. Lo4 có 6 frame và 170 cuboid. Tôi kiểm ba box trên job 19 của nhóm, tương ứng với task 58/job 61 trong phiên CVAT đã dùng. Các phép đo dưới đây dựa trên cuboid và LiDAR. Biên xe trên camera còn chờ đối chiếu.

| Frame / box | Dài × rộng × cao (m) | Kết quả |
| --- | --- | --- |
| `s02f06/p6` | 3,423 × 1,547 × 1,333 | E3, cả ba chiều ngoài khoảng kích thước Car |
| `s04f07/p13` | 3,580 × 1,478 × 1,313 | E3, cả ba chiều ngoài khoảng kích thước Car |
| `s05f09/p20` | 3,657 × 1,459 × 1,534 | E3, chiều dài và chiều rộng ngoài khoảng kích thước Car |

Cả ba lượt đều được ghi với `reviewer=P3` và `opened=Y`. Tôi giữ nguyên hình học của ba box và bổ sung số đo vào TK-2. [Nhật ký audit](../../ket-qua/audit_log.csv) · [TK-2](../../ket-qua/tickets/TK-2.md)

## QC lo4 và bàn giao

Tôi chấm đủ 11 dòng có mã băm khớp với bản lo4 gốc của gói chính thức. Kết quả gồm **9 E3** (8 Car và 1 Cyclist), **1 E2** (Pedestrian) và **1 OK** (Cyclist). Với box chỉ có 0–1 điểm LiDAR, tôi giữ ghi chú về mật độ điểm và để ngỏ khả năng E6. [Mẫu QC](../../ket-qua/qc.csv)

Nhánh P3 đã ghi kết quả audit và QC tại commit `1598fe7`. Tại thời điểm đối chiếu với `origin/main` ở commit `0a4de1b`, nhật ký audit trên `main` còn trống và 11 dòng lo4 vẫn chưa có kết quả chấm. Nếu P1 chốt bản sửa ở job 22, cần xác nhận tệp cuối, rút lại mẫu và chấm theo phiên bản mới. Trước vòng kiểm tiếp theo, cần đối chiếu tổng lượt đã mở sau khi nhóm hợp nhất nhật ký.

## Đối chiếu vòng 2 và vòng 3

- **Lo3, job gốc 18.** Bản sàng lọc trên `main` không có cờ cấp lô. Nhật ký P4 ở commit `63952ce` ghi nhận hai ca Cyclist ngược hướng ở `s03f45/p2` và `s05f12/p4`, cùng hai ca kiểm sau sửa `s05f24/p9` và `s05f24/p30`. Tôi đối chiếu bản xuất của P4 với pre-label gốc theo frame và vị trí box. Cả hai bản có 183 box. Đúng 38 Cyclist trên 6 frame đổi yaw 180°, tâm và kích thước giữ nguyên, 145 box còn lại giữ nguyên. Đây là căn cứ để ưu tiên kiểm L-YAW dù script ban đầu không gắn cờ. Các quan sát camera trong nhật ký thuộc P4.
- Trên task P3 cục bộ lo3 (task 61/job 64), tôi mở `s03f45/p2` (`pp_id=277`) và `s05f12/p4` (`pp_id=739`), ghi 2 lượt ở `audit_log.csv` với `pass=2`. Kích thước lần lượt là 2.003×0.843×1.765 m và 1.947×0.582×1.698 m. Ảnh cam01/cam03/cam05 trong task này không đủ rõ để tự nhận diện hướng đầu–đuôi; tôi không gán E1/OK, không chỉnh hình học và ghi rõ đây là task cục bộ, không phải job chính thức 18.
- Đối chiếu `lo3_fixed.json` trên nhánh P4 cho đúng hai `pp_id`: yaw 3.0297→6.1713 và 0.1367→3.2783 rad (mỗi box +π). So sánh toàn tệp cho thấy 183 box trước/sau, đúng 38 thay đổi yaw đều là Cyclist, không có thay đổi class/tâm/kích thước. Đây là đối chiếu số liệu tệp, không thay cho xác minh trực quan sau sửa; các lượt kiểm camera sau sửa do P4 ghi.
- **Lo1, job 16.** Chọn `s03f21/p9` và `s05f39/p21` để kiểm riêng từng box Car. Đáy cao hơn nền ước lượng lần lượt 2,044 m và 1,719 m, với 0 và 55 điểm trong box. Cần xem Side/Front và bối cảnh trước khi chốt mã lỗi.
- **Lo2, job 17.** Trung vị độ lệch theo trục x giữa điểm LiDAR trong box và tâm box Car là +0,658 m ở `s01f05` và −0,941 m ở `s01f44`. Chọn hai frame trái dấu để kiểm cờ L-XY trước khi cân nhắc dịch đồng loạt. Ca `s01f05/p5` là Cyclist có đáy cao hơn nền ước lượng 1,144 m và 12 điểm trong box, cần kiểm riêng.

Ngày 11/12/2026 tôi đăng nhập CVAT tại `http://localhost:8080` và truy cập task cục bộ P3: task 59 (lo1), 60 (lo2), 61 (lo3) và 58 (lo4). Task 61/job 64 chứa bản gốc lo3, không phải job chính thức 18; cổng nhóm 8088 hiện không kết nối được. Vì vậy, 2 lượt mới chỉ ghi là kiểm trên task cục bộ, không nhận là xác minh job 18. Các nhánh hiện thấy có P3 5 lượt, P4 15 lượt, P5 8 lượt, P2 0 và main 0: tổng 28/40, còn 12 lượt theo dữ liệu nhánh hiện thấy; P1 cần hợp nhất nhật ký để xác nhận ngân sách chung trước khi mở thêm.

Nhánh P5 ở commit `3aca39c` còn có một bản lo4 khác từ job 37. Nhật ký P5 ghi đã chỉnh 3 box và xóa 16 box ở `s02f06` sau bước co giãn. Kết quả QC 11 box của tôi gắn với bản gốc job 19. Nếu nhóm chọn bản job 22 hoặc job 37, cần lấy lại mẫu trên đúng tệp được chốt.

Job 15 được ghi trong hồ sơ của bộ Data-VF tự chia trước khi nhóm chuyển sang gói chính thức. Mẫu cũ gồm 12 box trên năm frame `s01f54`, `s03f07`, `s04f16`, `s05f03` và `s05f44`. Các frame này không trùng với mẫu QC lo4 hiện tại. Đã đối chiếu lại đủ 11 định danh và mã băm hiện hành với `data/lo4/prelabel.json`. Nếu P1 yêu cầu quay lại bản ở job 15, cần xác nhận tệp cuối và mẫu tương ứng trước khi chấm.

## Task kiểm cục bộ

Theo kết quả nhập do P3 cung cấp, CVAT cục bộ có task 59 (lo1, 220 cuboid), task 60 (lo2, 145 cuboid) và task 61/job 64 (lo3, 183 cuboid). Mỗi lô có sáu frame; task 59–61 là bản gốc P3 cục bộ, không thay thế job nhóm chính thức.

Trên task 61, đã mở `s03f45/p2` (`pp_id=277`) và `s05f12/p4` (`pp_id=739`); quan sát ảnh chưa đủ xác nhận hướng nên không gán mã lỗi. Trên task 59, các ứng viên sàng lọc là `s03f21/p9` (`pp_id=766`) và `s05f39/p21` (`pp_id=901`). Các box lo2 không có `pp_id`; tìm `s01f05/p2` theo tâm x/y ≈ −28,444/12,576 m và `s01f44/p7` theo tâm x/y ≈ 22,587/3,089 m. Tuy nhiên task 59/60 hiện chỉ là bản gốc; P2 chưa đưa bản sửa lo1/lo2 lên nhánh nên P3 chưa có phiên bản sau sửa để xác minh vòng 3.

## Exit ticket


1. **Lỗi cả lô và lỗi từng box.** Lỗi từng box có bằng chứng ở một đối tượng. Dấu hiệu L-SIZE ở lo4 lặp trên sáu frame, với 0/135 box Car đạt cả ba khoảng kích thước trong Bảng 4.3. Một ca tôi đã mở là `s02f06/p6`, có kích thước 3,423 × 1,547 × 1,333 m.
2. **Giữ hay hoàn tác phép sửa.** Tệp P4 lo3 giữ 183 box, đổi yaw +π cho 38 Cyclist và không đổi tâm/kích thước; hai box P3 mở có yaw 3.0297→6.1713 và 0.1367→3.2783 rad. Tuy vậy ảnh trên task P3 không đủ rõ để tôi xác nhận hướng và tôi chưa kiểm trực quan tệp sau sửa. Trước khi chốt cần dựa vào các lượt camera sau sửa do P4 ghi và mở lại ít nhất hai box khác trên phiên bản cuối.
3. **Khi chỉ còn 7 box đủ điều kiện QC.** Kiểm đủ 7 box, chọn Hold và ghi lý do thiếu mẫu vào `qc_shortfall` trong `diagnosis.json`. Giữ Hold đến khi nộp.
