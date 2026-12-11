# T1 · Mốc đối chiếu BFTS

Đo thử trên frame `s02f15` của L1 Day 24. Dùng `local/pre_L1.csv` làm pre-label, `r1_L1_T.csv` làm mốc sau lượt tác giả Day 24 và `r2_L1_K2.csv` làm v1 theo quyết định Day 24. Số dưới đây do `prelabel.py cost` tính trên toàn frame trong phạm vi 50 m.

| Đối chiếu | Giữ | Sửa | Xóa | Thêm | Công sửa |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pre-label → lượt tác giả Day 24 | 15 | 1 | 2 | 0 | 1,10 |
| Pre-label → Day 24 v1 | 7 | 5 | 6 | 0 | 4,30 |
| Lượt tác giả Day 24 → Day 24 v1 | 8 | 4 | 4 | 0 | 3,20 |

Ví dụ từ báo cáo script Day 24: `s02f15/p11` có đáy −1,50 m, cao hơn nền ước lượng −1,88 m khoảng 0,38 m. Cần xem Side/Front và camera trước khi sửa đáy.

`checks.py` Day 24 chạy trên 18 box và tạo 11 cờ gồm 5 E2, 4 E7, 2 E1. Các cờ là đầu mối kiểm trong CVAT.

Tệp PCD, pre-label JSON, CSV v1 và danh sách cờ nằm trong `local/`. Chờ thực hiện lượt T1 trên 10 box đầu theo `pp_id` và quét vật bị sót. Sau khi xuất job CVAT T1, đo lại hàng thứ nhất và thứ ba với tệp xuất mới.
