# Báo cáo cá nhân Day 25 · Nguyễn Thế Phách

MSSV `2A202603045` · Vai `P3` · Nhóm BFTS

## Phân công và trạng thái

Theo [TEAM.md](../../TEAM.md), P3 phụ trách CVAT, nhật ký audit/sửa và ngân sách. Bản chính thức hiện giao lo4 ở CVAT job 19; QC có 11 box. Các vòng khác của P3 là lo3 ở vòng 2, lo1–lo2 ở vòng 3.

Gói chính thức đã giải mã vào `data/`; `python check_setup.py --data data --counts` qua cho sáu lô. Lo4 có 6 frame, 170 box, khớp số lượng trong [báo cáo nhóm](group_report.md).

Đã kiểm tra `http://localhost:8080` trên máy này. CVAT là 2.82.1; task chính thức `D25-BFTS-official-lo4`/job 19 không có trên máy. Theo yêu cầu tiếp tục với dữ liệu sẵn có, đã tạo bản sao cục bộ `D25-BFTS-LOCAL-lo4` (task 58/job 61, 6 frame, 170 cuboid). Đây không phải job 19. Cảnh báo SDK 2.83.0 không tương thích hoàn toàn với server 2.82.1; thao tác xem và ghi nhận dưới đây chỉ gắn với bản sao.

## Việc đã làm

- Đọc phân công, quy định và báo cáo nhóm; xác nhận bản hiện hành đã chuyển từ Data-VF tự chia sang gói `d25-lots-v1`.
- Giải mã gói cục bộ và kiểm tra cấu trúc/số box bằng `check_setup.py`. Dữ liệu chỉ nằm trong thư mục bị Git bỏ qua; không đưa dữ liệu ảnh/LiDAR hay mật khẩu lên Git.
- Mở các frame/box theo danh sách audit và QC trên task 58/job 61. Đã xác nhận fingerprint chuẩn của gói lo4 là `6b63f7498ed8122f182132ed554af538b7c8a3f1dc99be6a6497a6565e58f0e1`, trùng hash 11 dòng mẫu; đây chỉ xác nhận dữ liệu cục bộ khớp mẫu, không xác nhận job chính thức.
- Dùng kích thước cuboid và điểm LiDAR làm bằng chứng hỗ trợ; không dùng số sàng lọc tự động làm kết luận độc lập. CVAT 2.82.1 không chiếu box lên ảnh camera để xác nhận biên, nên không ghi nhận đã xác nhận bằng camera.
- Không sửa hình học. `fix_log.csv` giữ nguyên header; không có phép sửa của P3 cần đo trước–sau hay kiểm lại.

## Audit và QC được giao

Đã audit ba box ưu tiên trên bản sao cục bộ task 58/job 61; ghi 3 lượt `opened=Y` trong `audit_log.csv` (ngân sách audit còn 37/40). Cả ba là Car ngoài Bảng 4.3; chưa sửa:

| Frame / box | Kích thước dài × rộng × cao (m) | Kết quả |
| --- | --- | --- |
| `s02f06/p6` | 3.423 × 1.547 × 1.333 | E3, cả ba chiều ngoài khoảng Car |
| `s04f07/p13` | 3.580 × 1.478 × 1.313 | E3, cả ba chiều ngoài khoảng Car |
| `s05f09/p20` | 3.657 × 1.459 × 1.534 | E3, dài và rộng ngoài khoảng Car |

Các kết quả này chưa được xác minh trên job 19; không khẳng định đã xem hoặc xác nhận camera.

11 box QC chính thức của P3:

`s02f27/p15`, `s03f52/p16`, `s03f52/p18`, `s03f52/p20`, `s03f52/p33`, `s03f52/p36`, `s03f52/p37`, `s04f07/p5`, `s04f07/p20`, `s05f09/p12`, `s05f09/p13`.

Đã chấm 11 dòng với reviewer `P3` trên bản sao task 58/job 61, cùng fingerprint với 11 dòng QC hiện hành: 9 E3 (8 Car, 1 Cyclist), 1 E2 (Pedestrian), 1 OK (Cyclist). Các note ghi số đo, điểm LiDAR và giới hạn bằng chứng; với box chỉ có 0–1 điểm, không gán E6. Đây không thay cho QC trên job chính thức 19. `fix_log.csv` giữ nguyên vì P3 không sửa hình học. Nếu P1 chọn một phiên bản đã sửa, cần thống nhất file cuối và rút lại mẫu trước khi dùng các chấm hiện tại.

## Exit ticket

1. **Lỗi cả lô và lỗi một box:** L-SIZE Car lo4 lặp qua 6 frame và 0/135 box đạt cả ba khoảng Bảng 4.3; ví dụ mở được trên bản sao là `s02f06/p6` = 3.423 × 1.547 × 1.333 m. Một lỗi đơn lẻ chỉ ảnh hưởng một box và không đủ để kết luận cả class.
2. **Giữ hay hoàn tác:** P3 chưa sửa hình học, nên chưa có số đo trước–sau để quyết định giữ hay hoàn tác. Nếu P1 chọn phép sửa, cần so số đo trước–sau trên cùng phiên bản và mở lại ít nhất hai box ở frame khác trước khi giữ; nếu không cải thiện thì hoàn tác.
3. **Chỉ còn 7 box đủ điều kiện QC:** xem hết 7 box, chọn Hold và ghi lý do vào `qc_shortfall` trong `diagnosis.json`; giữ Hold đến khi nộp.

## Cần tiếp tục

1. Nhờ người có quyền trên máy giữ task chính thức xác minh lại lo4/job 19; task 58/job 61 chỉ là bản sao cục bộ.
2. Nếu nhóm chọn bản đã sửa cho lo4, P1 cần thống nhất tệp cuối và rút lại mẫu trước khi QC được dùng làm kết quả cuối.
3. Nếu có lượt mở bổ sung trên job chính thức, ghi riêng đúng box, reviewer và bằng chứng; không sửa các bản ghi local thành kết quả chính thức.
