# P2 · Tra cứu 10 mẫu QC lo3 bản final

Đã tạo task 49/job 48 trên CVAT máy P2, tên D25-BFTS-lo3-QC-final-7f44a7aa, từ ket-qua/lo3_fixed.json của origin/main. Đã đối chiếu 183/183 cuboid bằng số (tâm, góc, kích thước). SHA canonical frames khớp mẫu qc.csv: `7f44a7aa234d8f1a7c6dd9ee599e50c81ce70a068da530a692f1af867742dc81`.

Mở: http://localhost:8080/tasks/49/jobs/48

Task 46/job 45 là bản đề xuất chỉnh tay 85 box, vẫn được giữ nguyên. Các số job là ID local trên máy P2; bản nhóm gọi job25 được đối chiếu qua tệp final và SHA, không qua số ID.

| Frame | Box mẫu | Class | Frame CVAT (từ 0) | Shape ID local |
| --- | --- | --- | ---: | ---: |
| s01f33 | p23 | Cyclist | 0 | 10427 |
| s03f14 | p11 | Car | 1 | 10447 |
| s03f45 | p19 | Car | 2 | 10480 |
| s03f45 | p31 | Car | 2 | 10492 |
| s03f45 | p33 | Car | 2 | 10494 |
| s03f45 | p41 | Car | 2 | 10502 |
| s04f59 | p5 | Car | 3 | 10507 |
| s04f59 | p14 | Cyclist | 3 | 10516 |
| s05f24 | p1 | Car | 5 | 10554 |
| s05f24 | p22 | Car | 5 | 10575 |

## Trạng thái

Đã xác minh phiên bản và ánh xạ mẫu bằng API. P2 đã kiểm lại 10/10 mẫu trên task mới qua các xác nhận trong chat: 5 E6, 4 OK, 1 chờ đo (s03f14/p11, pp_id264, đáy-nền khoảng +0.30m và tâm gần 50m). Chưa chốt đủ 10/10. P2 kiểm trực tiếp LiDAR/Side/Front và camera khi cần, ghi OK hoặc lỗi thực tế; không sửa hình học trong khi chấm mẫu đã chốt. Nếu cần sửa, chuyển thành đề xuất cho P1 chốt và rút lại mẫu. Chỉ điền code/level sau khi có bằng chứng; thay đổi Z không tự chứng minh E2.

## Số đo bổ sung pp_id264

Bản final s03f14/p11: rXY=49.936614m (trong 50m); baseZ=-1.930050m; 8 điểm trong box. Vành quanh footprint mở rộng 4m chỉ có 7 điểm (<12 tối thiểu), nên hàm ground_z trả None. Không sử dụng một percentile từ 7 điểm làm nền thật và không chốt E2/OK từ kết quả này. P1 cần xác minh nền; kết quả tổng hiện là 5 E6, 4 OK, 1 thiếu bằng chứng nền. Không sửa hoặc xoá box trong đợt QC này.
