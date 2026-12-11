# Quyết định BFTS · Bản nháp gói chính thức

Seed QC BFTS. Mẫu được rút lại trên các bản sửa lo3, lo4, lo6 của P4 và pre-label gốc lo1, lo2, lo5. Đã đối chiếu mã băm và giữ 9 lượt chấm lo5 của P4 cùng 12 lượt chấm lo6 của P5. Lượt chấm lo4 của P3 thuộc bản gốc nên cần kiểm lại sau sửa.

| Lô | Tín hiệu sàng lọc | Mẫu đã rút / đã chấm | Phán quyết |
| --- | --- | ---: | --- |
| lo1 | Không có cờ cấp lô | 10 / 0 | Chờ QC |
| lo2 | L-SIZE và L-XY cần xác minh | 8 / 0 | Chờ audit và QC |
| lo3 | Sau xoay 180°, P2 báo 5 E6 mức nặng và 5 E2 mức chính trên mẫu của bản hiện hành | 10 / 10 | Đề xuất Rework |
| lo4 | P3/P4 xác nhận L-SIZE Car; P4 đã kiểm biên sau co giãn | 11 / 0 | Chờ QC bản sửa |
| lo5 | P4 bác bỏ L-Z qua ba ca Pedestrian là cây. QC có 5/9 box ma E6 mức nặng | 9 / 9 | Đề xuất Rework (model), xem TK-4 |
| lo6 | Sau dịch −0,45 m, QC còn 6/12 box E2 mức nặng hoặc chính | 12 / 12 | Đề xuất Rework |

Chốt bảng quyết định và nguyên nhân gốc sau khi nhập nốt kết quả QC. Các chỉnh lẻ và lượt xóa của P5 trên lo4/lo6 được giữ để tham khảo trong nhánh P5, chờ đối chiếu độc lập phạm vi xóa.

QC lo3 từ nhánh P2 ghi lỗi của mẫu trước lượt chỉnh tay, với mã băm khớp tệp chung. Task 46/job 45 của P2 đã được chỉnh và xóa box theo báo cáo cá nhân, nên cần bản xuất riêng nếu muốn xét thay tệp chung. Job 25 trên máy chung vẫn là bản đang dùng. Mười dòng P2 được tính ở QC; số lượt audit riêng trước QC vẫn cần đối chiếu.
