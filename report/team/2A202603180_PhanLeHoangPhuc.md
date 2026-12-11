# Báo cáo cá nhân Day 25 · Phan Lê Hoàng Phúc

MSSV `2A202603180` · Vai `P2` · Nhóm BFTS

## Phần việc

P2 phụ trách kiểm lo3 và các vòng đổi lô theo `TEAM.md`. Trong lượt QC này, tôi kiểm 10 mẫu lo3 trên CVAT job 45 của task 46, đối chiếu LiDAR cùng các góc Side/Front và camera.

## Kết quả QC lo3

Đã kiểm đủ 10/10 mẫu: `s01f33/p23`, `s03f14/p11`, `s03f45/p19`, `s03f45/p31`, `s03f45/p33`, `s03f45/p41`, `s04f59/p5`, `s04f59/p14`, `s05f24/p1`, `s05f24/p22`.

Kết luận: 5 box ảo được xoá với mã `E6`; 5 box còn lại được chỉnh cao độ theo nền LiDAR với mã `E2`. Không ghi nhận box thiếu hoặc sai class trong mẫu này.

## Nhật ký cá nhân

Kết quả sàng lọc tự động chỉ được dùng để chọn ca kiểm. Kết luận QC được ghi sau khi đối chiếu trực tiếp LiDAR/Side/Front và camera trên job đang mở. Các cờ E2/E3/E6 ở các box khác không được suy rộng thành lỗi cho 10 mẫu QC này.

## Exit ticket

1. Lỗi cả lô cần có dấu hiệu lặp trong cùng class và khác rõ so với lô đối chiếu; một box sai riêng lẻ chưa đủ kết luận lỗi cả lô.
2. Chỉ giữ một phép sửa khi có số đo trước–sau và kiểm lại ít nhất hai box khác; các chỉnh sửa E2 trong lượt này được giữ sau khi đối chiếu lại nền LiDAR.
3. QC lo3 đã hoàn tất 10/10 mẫu: 5 box E6 đã xoá, 5 box E2 đã chỉnh; P1 còn cần tổng hợp kết quả lo1–lo2 và chốt báo cáo nhóm.

## Việc còn chờ

- P1 xác nhận phiên bản CVAT cuối cùng dùng chung cho báo cáo nhóm.
- P1 tổng hợp phần bàn giao lo1–lo2 và khóa bộ hồ sơ nộp.
