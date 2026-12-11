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

Không có nhật ký từng lần mở hoặc tổng lượt mở thực tế cho 333 box. Vì vậy chưa thể xác nhận tuân thủ ngân sách chung 40 lượt; P1/P3 cần đối soát và báo trung thực phần vượt/thiếu nhật ký. Không quy đổi kiểm toàn bộ thành 6 lượt giả định.

## Đính chính QC lo3

P2 xác nhận đã kiểm 10 mẫu trên task46/job45 và xoá box ảo. API trước đó ghi nhận mất pp_id ở 5 vị trí, và 5 vị trí có chỉnh Z khoảng -0.117, +0.106, -0.069, +0.051, +0.097 m. Mất pp_id riêng lẻ chưa chứng minh xoá; xác nhận xoá box ảo đến từ P2. Chỉnh Z chưa đủ chứng minh đáy lệch nền trên ngưỡng E2.

Thu hồi kết luận “10 OK” và “5 E6 + 5 E2 đã QC final” trước đây. 10 dòng lo3 giữ nguyên định danh và lot_sha256, reviewer=P2, để trống code/level và ghi rõ chờ xác minh phiên bản. Nếu chọn bản job45, P1 phải chốt tệp cuối, tính SHA và rút lại mẫu trước khi chấm. Không đánh dấu đã xác minh lại hai box khi chưa có bằng chứng. Đã bỏ 10 dòng lo3 vốn ghi trùng QC vào audit_log ngân sách 40; QC có ngân sách riêng.

## Exit ticket

1. Lỗi cả lô cần bằng chứng lặp trong class ở nhiều frame và so với lô đối chiếu; thay đổi một Truck lo2 chưa đủ kết luận lỗi cả lô.
2. Giữ phép sửa cần số đo trước–sau và P3 kiểm ít nhất hai box khác. Chỉnh Truck đã có số đo nhưng đang chờ xác minh, chưa tự quyết giữ bản final cho nhóm.
3. Nếu chỉ xem được 7 box QC, ghi thiếu mẫu và Hold theo hướng dẫn; không suy ra OK cho mẫu chưa kiểm. Với lo3 hiện cần chốt lại phiên bản sau thay đổi hình học.

## Việc còn chờ người khác

- P3 xác minh vòng 3 lo1–lo2, đặc biệt Truck s01f05/p8 và ít nhất hai box đối chứng; đối soát nhật ký và ngân sách.
- P1 nhận bàn giao, thống nhất bản cuối lo1–lo3, rút lại mẫu khi cần; QC lo1–lo2 vẫn do P1 phụ trách.
- P1 cập nhật báo cáo nhóm, quyết định, lock-d25 và submit-d25 sau khi đủ bằng chứng; P2 không tự tạo lock/submit.
