# Quyết định BFTS · Bản nháp gói chính thức

Seed QC `random.seed("BFTS")`. Mẫu dùng các bản sửa lo3, lo4, lo6 của P4 và pre-label gốc lo1, lo2, lo5. Hiện có 46 lượt QC hợp lệ: 6 lo1, 1 lo2, 9 lo3, 9 lo4, 9 lo5 và 12 lo6. Lượt chấm lo4 của P3 thuộc bản gốc nên cần kiểm lại sau sửa.

| Lô | Tín hiệu sàng lọc | Mẫu đã rút / đã chấm | Phán quyết |
| --- | --- | ---: | --- |
| lo1 | P2 báo đã kiểm 219 box trong 50 m, giữ bản gốc | 10 / 6 | Sáu E6 nặng; còn 4 mẫu |
| lo2 | P2 rút đề xuất chỉnh Truck. Giữ toàn bộ hình học gốc trên job 17 | 8 / 1 | Một E6 nặng; còn 7 mẫu và cờ cấp lô |
| lo3 | Giữ bản xoay 180° của P4, job 25. P2 xác nhận 5 E6 nặng và 4 OK trên bản 183 box | 10 / 9 | Đề xuất Rework; còn s03f14/p11 thiếu bằng chứng nền |
| lo4 | P3/P4 xác nhận L-SIZE Car; P4 đã kiểm biên sau co giãn | 11 / 9 | Thêm ba E6 nặng qua ảnh chiếu; còn 2 mẫu |
| lo5 | P4 bác bỏ L-Z qua ba ca Pedestrian là cây. QC có 5/9 box ma E6 mức nặng | 9 / 9 | Đề xuất Rework (model), xem TK-4 |
| lo6 | Sau dịch −0,45 m, QC còn 6/12 box E2 mức nặng hoặc chính | 12 / 12 | Đề xuất Rework |

Chốt bảng quyết định và nguyên nhân gốc sau khi nhập nốt kết quả QC. Các chỉnh lẻ và lượt xóa của P5 trên lo4/lo6 được giữ để tham khảo trong nhánh P5, chờ đối chiếu độc lập phạm vi xóa.

## Đề xuất của P1 trước khi khóa bài

| Lô | Tệp đang chọn | Đề xuất | Căn cứ và điều kiện chốt |
| --- | --- | --- | --- |
| lo1 | Pre-label gốc, job 16 | Hold | Chờ 4 lượt QC và kết quả vòng 3. Chưa có cờ cấp lô từ script. |
| lo2 | Pre-label gốc, job 17 | Hold | Chờ 7 lượt QC. Lệch tâm Car theo x đổi dấu, còn hướng lệch về cảm biến lặp trên sáu frame. Kiểm biên vật trước khi quy nguyên nhân cho dịch tâm. |
| lo3 | lo3_fixed.json, job 25 | Rework | P2 ghi 5 E6 nặng trong 9 lượt hợp lệ sau sửa L-YAW, nguyên nhân sơ bộ là model. Còn s03f14/p11 thiếu bằng chứng nền. |
| lo4 | lo4_fixed.json, job 22 | Hold | Đã sửa L-SIZE, 9 mẫu hiện có 3 E6 nặng, 2 OK, 2 E3 nhẹ, 1 E2 nhẹ và 1 E2 chính. Chờ 2 lượt QC do P1 tiếp quản. |
| lo5 | Pre-label gốc, job 20 | Rework | 5/9 box là E6 nặng, gồm xe ego và vật tĩnh. Nguyên nhân sơ bộ là model, theo TK-4. |
| lo6 | lo6_fixed.json, job 23 | Rework | 6/12 box vẫn có E2 mức chính hoặc nặng sau dịch. Lỗi cao độ còn lặp. Nguồn độ lệch cần phân xử trước khi ghi nguyên nhân gốc. |

Hold ở đây là trạng thái tạm trong khi bổ sung bằng chứng. Đối chiếu các lỗi lẻ với những lô cùng model trước khi chốt đề xuất Rework lo3 và lo5 theo quy tắc của README.

Task 46/job 45 của P2 có chỉnh tay và xóa box. Chưa có bản xuất để xác minh và chọn làm tệp chung. Job 25 trên máy chung là bản dùng để chấm 10 mẫu lo3 hiện hành. P2 báo đã kiểm 333 box trong phạm vi ở lo1–lo2 nhưng chưa có số lượt mở riêng, nên 28/40 chỉ là số đã ghi trong nhật ký.
