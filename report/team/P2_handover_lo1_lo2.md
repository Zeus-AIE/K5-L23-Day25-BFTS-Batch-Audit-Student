# Bàn giao P2 → P3/P1 · vòng 2 lo1–lo2

P2 xác nhận đã kiểm toàn bộ box trong bán kính XY 50 m và đánh giá đạt. Kết luận quan sát là xác nhận của P2; số lượng và thay đổi dưới đây được đối chiếu bằng API CVAT với prelabel.json đã dùng tạo task.

- Lo1: http://localhost:8080/tasks/47/jobs/46 — 220 → 220; 219 trong 50 m, 1 ngoài 50 m; không thêm, sửa hoặc xoá.
- Lo2: http://localhost:8080/tasks/48/jobs/47 — 145 → 131; 114 trong 50 m, 17 ngoài 50 m; xoá 14 ngoài 50 m; chỉnh 1 Truck; 130 box giữ nguyên.
- Địa chỉ localhost chỉ dùng trên máy P2. P1 nhận bản nhãn xuất từ máy P2 qua kênh nội bộ nếu chọn dùng; không dùng ID job local làm ID trên máy khác.
- Không cập nhật mẫu QC lo1–lo2 do P1 chấm. Không đổi mã băm mẫu khi chưa thống nhất bản final.

## Danh sách đã xoá ngoài 50 m

| Frame | Box gốc | Class | Khoảng cách XY (m) |
| --- | --- | --- | ---: |
| s04f12 | p1 | Car | 61.7387 |
| s04f12 | p3 | Truck | 69.9466 |
| s04f12 | p5 | Car | 50.0268 |
| s04f12 | p6 | Car | 54.4145 |
| s04f12 | p11 | Car | 68.5076 |
| s04f12 | p14 | Truck | 57.9710 |
| s04f12 | p21 | Car | 57.3925 |
| s05f28 | p6 | Car | 69.6631 |
| s05f28 | p11 | Car | 59.7152 |
| s05f28 | p14 | Car | 70.5828 |
| s05f28 | p17 | Car | 50.9085 |
| s05f28 | p22 | Car | 56.1074 |
| s05f28 | p27 | Truck | 59.3347 |
| s05f28 | p29 | Cyclist | 50.9958 |

Các box này bị loại theo phạm vi; không ghi E6.

## Truck chỉnh tay · đã rút đề xuất

P2 rút đề xuất chỉnh Truck s01f05/p8; đề nghị nhóm dùng hình học gốc. Các số đo dưới đây ghi lại lịch sử bản local; không phải đề nghị áp dụng vào tệp final. Chưa hoàn tác trên CVAT. P1 cần kiểm tra bản cuối dùng hình học gốc trước khi chốt.

Lo2 s01f05/p8, Truck:
- Tâm xyz (m): -18.0897 / 12.4222 / -0.3010 → -17.603105 / 12.552480 / -0.427880.
- Dài: 5.6913 → 6.085652 m; rộng/cao giữ 2.4619 / 2.8375 m.
- Yaw (rad): 3.0187 → -3.121040, tương đương 3.162146 trong [0, 2π).
- Roll/pitch: 0/0 → -0.021787 / +0.014975 rad.
- P2 xác nhận chủ động chỉnh nhưng đã rút đề xuất. Không yêu cầu P3 sửa tiếp hoặc xác minh để duyệt phép chỉnh này; không tự kết luận hình học gốc đạt từ việc rút đề xuất.

## Nguồn và khả năng tái kiểm

SHA-256 prelabel.json gốc:
- lo1: `2a14ca44bcce9710c139cb52ca71532448c592379e622dbd2a441d68f99809bc`
- lo2: `43b25e4b9e50e8e388ac5ba7838e89a84c971988518a9e3dbfd66fec3634f9f2`

Bản snapshot XML dựng từ dữ liệu gốc và API nằm tại local/p2-comparison/ trên máy P2. Đây là XML đối chiếu do công cụ dựng, không phải native CVAT export. comparison.json ghi thống kê và danh sách trên. Các file này không đưa lên GitHub.

## Bàn giao còn chờ

1. P1 xác nhận dùng hình học gốc Truck s01f05/p8. Phần xác minh vòng 3 lo1–lo2 vẫn theo phân công leader; P2 không còn đề nghị P3 duyệt hoặc sửa tiếp Truck theo bản chỉnh tay.
2. P1/P3 đối soát ngân sách: P2 báo kiểm 333 box trong phạm vi nhưng chưa có từng lượt mở; không thể chứng nhận ngân sách 40 đã được tuân thủ.
3. P1 chốt tệp final và rút lại QC nếu chọn hình học mới. Kết quả “P2 xác nhận đạt” không thay thế QC mẫu của P1.
4. Lo3 cần xác minh lại phiên bản và QC; các kết luận E2 trước đây dựa riêng trên thay đổi Z đã được thu hồi trong báo cáo P2.

