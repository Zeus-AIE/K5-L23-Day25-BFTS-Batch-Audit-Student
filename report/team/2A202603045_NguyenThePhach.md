# Báo cáo cá nhân Day 25 · Nguyễn Thế Phách

MSSV `2A202603045` · Vai `P3` · Nhóm BFTS

## Phân công và trạng thái

Theo [TEAM.md](../../TEAM.md), P3 phụ trách CVAT, nhật ký audit/sửa và ngân sách. Bản chính thức hiện giao lo4 ở CVAT job 19; QC có 11 box. Các vòng khác của P3 là lo3 ở vòng 2, lo1–lo2 ở vòng 3.

Gói chính thức đã giải mã vào `data/`; `python check_setup.py --data data --counts` qua cho sáu lô. Lo4 có 6 frame, 170 box, khớp số lượng trong [báo cáo nhóm](group_report.md).

Đã mở job lo4 số 19 của nhóm tại `http://localhost:8080/tasks/58/jobs/61`. Trong CVAT hiện tại, job nhóm 19 được phục vụ bằng task nội bộ 58/job 61; có 6 frame và 170 cuboid. CVAT server 2.82.1 hiển thị cảnh báo SDK 2.83.0 không tương thích hoàn toàn.

## Việc đã làm

- Đọc phân công, quy định và báo cáo nhóm; xác nhận bản hiện hành đã chuyển từ Data-VF tự chia sang gói `d25-lots-v1`.
- Giải mã gói cục bộ và kiểm tra cấu trúc/số box bằng `check_setup.py`. Dữ liệu chỉ nằm trong thư mục bị Git bỏ qua; không đưa dữ liệu ảnh/LiDAR hay mật khẩu lên Git.
- Mở các frame/box theo danh sách audit và QC trên job nhóm 19 (CVAT task 58/job 61). Fingerprint chuẩn lo4 `6b63f7498ed8122f182132ed554af538b7c8a3f1dc99be6a6497a6565e58f0e1` khớp hash 11 dòng mẫu.
- Dùng kích thước cuboid và điểm LiDAR làm bằng chứng hỗ trợ; không dùng số sàng lọc tự động làm kết luận độc lập. CVAT 2.82.1 không chiếu box lên ảnh camera để xác nhận biên, nên không ghi nhận đã xác nhận bằng camera.
- Không sửa hình học. `fix_log.csv` giữ nguyên header; không có phép sửa của P3 cần đo trước–sau hay kiểm lại.

## Audit và QC được giao

Đã audit ba box ưu tiên trên job nhóm 19 (CVAT task 58/job 61); ghi 3 lượt `opened=Y` trong `audit_log.csv`. Cả ba là Car ngoài Bảng 4.3; chưa sửa:

| Frame / box | Kích thước dài × rộng × cao (m) | Kết quả |
| --- | --- | --- |
| `s02f06/p6` | 3.423 × 1.547 × 1.333 | E3, cả ba chiều ngoài khoảng Car |
| `s04f07/p13` | 3.580 × 1.478 × 1.313 | E3, cả ba chiều ngoài khoảng Car |
| `s05f09/p20` | 3.657 × 1.459 × 1.534 | E3, dài và rộng ngoài khoảng Car |

CVAT 2.82.1 không chiếu box lên ảnh camera để xác nhận biên; kết luận kích thước dựa trên box/LiDAR, không ghi nhận xác nhận camera.

11 box QC chính thức của P3:

`s02f27/p15`, `s03f52/p16`, `s03f52/p18`, `s03f52/p20`, `s03f52/p33`, `s03f52/p36`, `s03f52/p37`, `s04f07/p5`, `s04f07/p20`, `s05f09/p12`, `s05f09/p13`.

Đã chấm 11 dòng với reviewer `P3` trên job nhóm 19 (CVAT task 58/job 61), cùng fingerprint với mẫu QC hiện hành: 9 E3 (8 Car, 1 Cyclist), 1 E2 (Pedestrian), 1 OK (Cyclist). Các note ghi số đo và điểm LiDAR; với box chỉ có 0–1 điểm, không gán E6. `fix_log.csv` giữ nguyên vì P3 không sửa hình học. Nếu P1 chọn một phiên bản đã sửa, cần thống nhất file cuối và rút lại mẫu trước khi dùng các chấm hiện tại.

## Exit ticket

1. **Lỗi cả lô và lỗi một box:** L-SIZE Car lo4 lặp qua 6 frame và 0/135 box đạt cả ba khoảng Bảng 4.3; ví dụ mở trên job nhóm 19 là `s02f06/p6` = 3.423 × 1.547 × 1.333 m. Một lỗi đơn lẻ chỉ ảnh hưởng một box và không đủ để kết luận cả class.
2. **Giữ hay hoàn tác:** P3 chưa sửa hình học, nên chưa có số đo trước–sau để quyết định giữ hay hoàn tác. Nếu P1 chọn phép sửa, cần so số đo trước–sau trên cùng phiên bản và mở lại ít nhất hai box ở frame khác trước khi giữ; nếu không cải thiện thì hoàn tác.
3. **Chỉ còn 7 box đủ điều kiện QC:** xem hết 7 box, chọn Hold và ghi lý do vào `qc_shortfall` trong `diagnosis.json`; giữ Hold đến khi nộp.

## Cần tiếp tục

1. Chờ P1 thống nhất phiên bản cuối của lo4; nếu có thay đổi hình học sau khi lấy mẫu, rút lại mẫu và chấm lại trước khi dùng QC làm kết quả cuối.
2. Theo phân công nhóm 5 người, tiếp tục T4 vòng 2 trên lo3 và vòng 3 trên lo1–lo2; ghi đúng box đã mở và tuân thủ ngân sách audit chung.
3. Khi nhật ký nhóm được hợp nhất, kiểm tra tổng lượt audit chung trước khi mở thêm box.
