# T1 · Mốc đối chiếu BFTS

T1 dùng frame `s02f15` của L1 Day 24. Task và job CVAT T1 đều có ID 14. Xử lý tự động mười box đầu theo thứ tự của pre-label PointPillars bằng cách ghép với nhãn Day 24 v1 `r2_L1_K2.csv`. Giữ bảy box trong dung sai và sửa ba box `p4`, `p7`, `p8`. Nhật ký Day 24 ghi lỗi E2 và E3 cho cả ba cặp tương ứng 74, 77 và 78. Tệp T1 được xuất lại từ CVAT sau khi sửa. Số dưới đây do `prelabel.py cost` tính trên toàn frame trong phạm vi 50 m.

| Đối chiếu | Giữ | Sửa | Xóa | Thêm | Công sửa |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pre-label → bản xuất T1 | 15 | 3 | 0 | 0 | 1,50 |
| Pre-label → Day 24 v1 | 7 | 5 | 6 | 0 | 4,30 |
| Bản xuất T1 → Day 24 v1 | 10 | 2 | 6 | 0 | 2,80 |

Ví dụ từ báo cáo script Day 24: `s02f15/p11` có đáy −1,50 m, cao hơn nền ước lượng −1,88 m khoảng 0,38 m. Cần xem Side/Front và camera trước khi sửa đáy.

`checks.py` Day 24 chạy trên 18 box và tạo 11 cờ gồm 5 E2, 4 E7, 2 E1. Các cờ là đầu mối kiểm trong CVAT.

Phép ghép tìm được cặp cho đủ 12 box trong nhãn tham chiếu v1. Kết quả này chưa xác định vật bị sót ngoài phạm vi nhãn v1. Các tệp nguồn và bản xuất CVAT nằm trong `local/`.
