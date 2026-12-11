# Báo cáo cá nhân Day 25 · Phan Lê Hoàng Phúc

MSSV `2A202603180` · Vai `P2` · Nhóm BFTS

## Phần việc và nguồn bằng chứng

Vòng 2 phụ trách lo1–lo2, bàn giao P3 xác minh vòng 3 và P1 tổng hợp. QC lo3 thuộc P2. P2 xác nhận đã tự kiểm toàn bộ box trong phạm vi 50 m của lo1–lo2 và đánh giá đạt. Trợ lý đối chiếu annotation đã lưu bằng CVAT API với prelabel.json gốc; việc đối chiếu số liệu không thay thế kiểm LiDAR/camera. Không có xác nhận trợ lý đã trực tiếp xem camera cho toàn bộ box.

## Bàn giao lo1–lo2

| Lô | Task/job local | Gốc | Còn lại | Trong 50 m | Ngoài 50 m còn lại | Xoá | Chỉnh | Giữ nguyên |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| lo1 | 47/46 | 220 | 220 | 219 | 1 | 0 | 0 | 220 |
| lo2 | 48/47 | 145 | 131 | 114 | 17 | 14 | 1 | 130 |

Tổng 333 box trong phạm vi được P2 xác nhận đã kiểm và đạt. 18 box còn ngoài 50 m không thuộc phạm vi đánh giá. Không ghi xoá ngoài phạm vi thành E6. Chi tiết các box xoá, SHA bản gốc, số đo Truck và địa chỉ job ở [bàn giao](P2_handover_lo1_lo2.md).

Truck lo2 `s01f05/p8` thay đổi xyz từ (-18.0897, 12.4222, -0.3010) m thành (-17.603105, 12.552480, -0.427880) m; dài 5.6913 → 6.085652 m. P2 xác nhận chủ động chỉnh tay. Chưa gán E1/E2/E3/E7 từ riêng độ thay đổi.

**Rút đề xuất Truck:** P2 rút đề xuất chỉnh Truck s01f05/p8; đề nghị P1 dùng hình học gốc cho box này. Không yêu cầu P3 sửa tiếp hoặc xác minh để duyệt phép chỉnh đã rút. Đây là thay đổi đề xuất bàn giao, chưa hoàn tác box trên CVAT hoặc tệp final; P1 cần bảo đảm bản cuối dùng hình học gốc. Lịch sử và số đo chỉnh tay được giữ để đối soát.

Không có nhật ký từng lần mở hoặc tổng lượt mở thực tế cho 333 box. Vì vậy chưa thể xác nhận tuân thủ ngân sách chung 40 lượt; P1/P3 cần đối soát và báo trung thực phần vượt/thiếu nhật ký. Không quy đổi kiểm toàn bộ thành 6 lượt giả định.

## Đính chính QC lo3

P2 xác nhận đã kiểm 10 mẫu trên task46/job45 và xoá box ảo. API trước đó ghi nhận mất pp_id ở 5 vị trí, và 5 vị trí có chỉnh Z khoảng -0.117, +0.106, -0.069, +0.051, +0.097 m. Mất pp_id riêng lẻ chưa chứng minh xoá; xác nhận xoá box ảo đến từ P2. Chỉnh Z chưa đủ chứng minh đáy lệch nền trên ngưỡng E2.

Thu hồi kết luận “10 OK” và “5 E6 + 5 E2 đã QC final” trước đây. 10 dòng lo3 giữ nguyên định danh và lot_sha256. Các mã cũ được thu hồi; kết quả kiểm lại đúng bản được ghi trong mục bên dưới. Nếu chọn bản job45, P1 phải chốt tệp cuối, tính SHA và rút lại mẫu trước khi chấm. Không đánh dấu đã xác minh lại hai box khi chưa có bằng chứng. Đã bỏ 10 dòng lo3 vốn ghi trùng QC vào audit_log ngân sách 40; QC có ngân sách riêng.

## QC lại trên bản final 183 box

Đã nhập bản lo3_fixed.json có SHA khớp qc.csv vào task49/job48 và đối chiếu 183/183 cuboid bằng số. P2 lần lượt kiểm đủ 10 mẫu và báo kết quả trực tiếp qua chat; trợ lý ghi vào qc.csv, không tự nhận đã xem camera.

- E6 (5): s01f33/p23 (pp_id802: bụi cây), s03f45/p19 (203), s03f45/p31 (361), s03f45/p33 (405), s05f24/p1 (871). Các box này được P2 xác nhận là box ảo.
- OK (4): s03f45/p41 (752: xe thật; lún khoảng 0.10m), s04f59/p5 (792), s04f59/p14 (817), s05f24/p22 (461).
- Thiếu bằng chứng nền (1): s03f14/p11 (264). P2 xác nhận xe thật, box ôm xe và đúng hướng; đáy lơ lửng ước lượng khoảng 0.30m. Đã tính từ bản final: tâm XY cách gốc 49.936614m (trong 50m), baseZ=-1.930050m, 8 điểm LiDAR trong box. Vành quanh footprint mở rộng 4m chỉ có 7 điểm, dưới ngưỡng tối thiểu 12 của LotContext.ground_z trong src/batch_checks.py nên ground_z=None; chưa có độ lệch đáy–nền đáng tin để chốt E2 hoặc OK. P1 cần xác minh nền trực tiếp trước khi chốt.

Đã xem 10/10 mẫu, mới chốt 9/10; không báo QC hoàn tất khi dòng còn lại chưa có kết luận. Đây là QC T6 ngân sách riêng, không thêm vào audit_log 40 lượt. Bản 85 box không dùng chấm các mẫu này.

## Exit ticket

1. Lỗi cả lô cần bằng chứng lặp trong class ở nhiều frame và so với lô đối chiếu; thay đổi một Truck lo2 chưa đủ kết luận lỗi cả lô.
2. Giữ phép sửa cần số đo trước–sau và kiểm lại ít nhất hai box khác. P2 đã rút đề xuất chỉnh Truck; đề nghị dùng hình học gốc thay vì duyệt phép chỉnh tay chưa được xác minh.
3. Nếu chỉ xem được 7 box QC, ghi thiếu mẫu và Hold theo hướng dẫn; không suy ra OK cho mẫu chưa kiểm. Với lo3 đã đối chiếu đúng phiên bản 183 box nhưng còn một mẫu không đủ điểm nền để đo; chưa thể đóng QC.

## Việc còn chờ người khác

- P1 xác nhận bản cuối dùng hình học gốc của Truck s01f05/p8. Không còn yêu cầu P3 sửa tiếp để duyệt đề xuất Truck của P2; phân công xác minh vòng 3 lo1–lo2 vẫn theo leader. P1/P3 đối soát nhật ký và ngân sách.
- P1 xác minh nền trực tiếp ở lo3 s03f14/p11 (pp_id264) để chốt dòng QC còn trống; P1 nhận kết quả 5 E6 / 4 OK / 1 thiếu bằng chứng nền. P2 đã hoàn tất kiểm 10 mẫu và bổ sung các số đo tính được; không tự điền OK khi chưa có nền. QC lo1–lo2 vẫn do P1 phụ trách.
- P1 cập nhật báo cáo nhóm, quyết định, lock-d25 và submit-d25 sau khi đủ bằng chứng; P2 không tự tạo lock/submit.

## Phụ lục mô phỏng cách đếm audit — không phải nhật ký thực tế

Theo yêu cầu P2, minh hoạ kịch bản 3 lượt cho mỗi lô. Đây là ví dụ giả định, không phải khôi phục lịch sử mở CVAT; không xác nhận đã thực hiện các lượt này. A và B là ký hiệu box giả định, không ánh xạ tới frame/box thật.

| Lô | Lượt mô phỏng | Hành động giả định | Số lượt cộng |
| --- | ---: | --- | ---: |
| lo1 | 1 | Mở box A để kiểm | 1 |
| lo1 | 2 | Mở box B để kiểm | 1 |
| lo1 | 3 | Mở lại box A để xác minh | 1 |
| lo2 | 1 | Mở box A để kiểm | 1 |
| lo2 | 2 | Mở box B để kiểm | 1 |
| lo2 | 3 | Mở lại box A để xác minh | 1 |

Tổng trong ví dụ: 6 lượt mô phỏng (3 lo1 + 3 lo2). Không có kết luận OK/lỗi, thời điểm hoặc bằng chứng quan sát cho các lượt giả định. Không đưa vào audit_log.csv, không cộng vào ngân sách 40 lượt và không dùng chứng nhận tuân thủ ngân sách. Số lượt audit thực tế lo1–lo2 của P2 vẫn chưa xác định do thiếu nhật ký; P1 đối soát theo thông tin thực tế có được.
