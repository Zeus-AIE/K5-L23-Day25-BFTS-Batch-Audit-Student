# Báo cáo cá nhân Day 25 · Nguyễn Thế Phách

MSSV `2A202603045` · Vai `P3` · Nhóm BFTS

## Phân công và trạng thái

Theo [TEAM.md](../../TEAM.md), P3 phụ trách CVAT, nhật ký audit/sửa và ngân sách. Bản chính thức hiện giao lo4 ở CVAT job 19; QC có 11 box. Các vòng khác của P3 là lo3 ở vòng 2, lo1–lo2 ở vòng 3.

Gói chính thức đã giải mã vào `data/`; `python check_setup.py --data data --counts` qua cho sáu lô. Lo4 có 6 frame, 170 box, khớp số lượng trong [báo cáo nhóm](group_report.md).

Đã kiểm tra `http://localhost:8080` trên máy này. `check_setup.py` nhận diện CVAT 2.82.1, thấp hơn mức tối thiểu 2.83; giao diện hiện các task Day 24, không thấy task `D25-BFTS-official-lo4` hoặc job 19. Vì vậy chưa xác nhận đây là máy giữ task chính thức và chưa mở được job 19. Chưa xem LiDAR, Side/Front hay camera của lô chính thức.

## Việc đã làm

- Đọc phân công, quy định và báo cáo nhóm; xác nhận bản hiện hành đã chuyển từ Data-VF tự chia sang gói `d25-lots-v1`.
- Giải mã gói cục bộ và kiểm tra cấu trúc/số box bằng `check_setup.py`. Dữ liệu chỉ nằm trong thư mục bị Git bỏ qua; không đưa dữ liệu ảnh/LiDAR hay mật khẩu lên Git.
- Kiểm tra CVAT tại URL được cung cấp và đối chiếu phiên bản/task đang hiển thị. Chưa mở box, xác nhận lỗi trực quan hoặc sửa hình học.
- Nhật ký hiện hành có 0 lượt mở trên ngân sách 40; không ghi lượt audit hoặc sửa chưa thực hiện.

## Audit và QC được giao

Ưu tiên audit lo4 theo báo cáo nhóm: `s02f06/p6`, `s04f07/p13`, `s05f09/p20`. Đây là các ca cần mở kiểm, không phải kết luận lỗi.

11 box QC chính thức của P3:

`s02f27/p15`, `s03f52/p16`, `s03f52/p18`, `s03f52/p20`, `s03f52/p33`, `s03f52/p36`, `s03f52/p37`, `s04f07/p5`, `s04f07/p20`, `s05f09/p12`, `s05f09/p13`.

Các trường reviewer/code/level/note của 11 dòng vẫn để trống vì chưa xem đúng job 19. `fix_log.csv` hiện chưa có dòng sửa; P3 chưa đề xuất sửa. Nếu có sửa sau khi xem, sẽ ghi số đo trước–sau và kiểm lại ít nhất hai box khác; thay đổi hình học sẽ cần P1 thống nhất phiên bản và rút lại mẫu QC.

## Exit ticket

Các số liệu dưới đây lấy từ báo cáo nhóm, chưa phải kết luận trực quan của P3. Cần bổ sung ví dụ từ lượt mở thực tế.

1. **Lỗi cả lô và lỗi một box:** lỗi cả lô lặp trên một class và khác rõ so với các lô đối chiếu; lỗi một box chỉ ảnh hưởng một đối tượng. Báo cáo nhóm ghi dấu hiệu L-Z ở lo6 chính thức: 117 Car có nền ước lượng, trung vị đáy trừ nền `+0,518 m`, so với `+0,079 m` ở các lô đối chiếu. Cần kiểm tra box và mặt nền trên CVAT trước khi kết luận.
2. **Giữ hay hoàn tác:** thử dịch lo6 `dz=-0,44 m` làm cờ E2 giảm `135 → 71`, nhưng cờ L-Z cấp lô vẫn còn. Chỉ cân nhắc giữ phép sửa sau khi xem Side/Front ở ít nhất hai box khác nhau và xác nhận box còn ôm vật.
3. **Chỉ còn 7 box đủ điều kiện QC:** xem hết 7 box, chọn Hold và ghi lý do vào `qc_shortfall` trong `diagnosis.json`; giữ Hold đến khi nộp.

## Cần tiếp tục

1. Mở đúng CVAT 2.84.0 trên máy giữ task chính thức và vào lo4 job 19.
2. Ghi từng box audit thực sự mở vào `audit_log.csv` với reviewer `P3`; không dùng kết quả sàng lọc tự động thay cho quan sát.
3. Kiểm 11 box QC trên đúng phiên bản lô cuối và điền reviewer/code/level/note theo quy định.
4. Bổ sung ví dụ quan sát cá nhân vào exit ticket sau khi audit/QC thực tế.
