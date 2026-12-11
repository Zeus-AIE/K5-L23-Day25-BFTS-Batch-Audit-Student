# Quyết định BFTS · Day 25

Seed QC `random.seed("BFTS")`. 60/60 dòng khớp quần thể tệp cuối. P1 dùng AI hỗ trợ đối chiếu ảnh chiếu và LiDAR cho 24 ca, trong đó 6 nhận định cuối ghi rõ giới hạn bằng chứng trong qc.csv.

| Lô | Tệp cuối | QC | Nặng | Chính | Quyết định | Nguyên nhân |
| --- | --- | ---: | ---: | ---: | --- | --- |
| lo1 | Pre-label gốc | 10 | 6 | 3 | Rework | model |
| lo2 | Pre-label gốc | 8 | 1 | 2 | Hold | quy trình |
| lo3 | lo3_fixed.json | 10 | 5 | 0 | Rework | model |
| lo4 | lo4_fixed.json | 11 | 3 | 2 | Rework | model |
| lo5 | Pre-label gốc | 9 | 5 | 0 | Rework | model |
| lo6 | lo6_fixed.json | 12 | 1 | 5 | Rework | nhãn |

- **Lo1, lo3, lo4, lo5:** Box ma chiếm từ 4/11 đến 8/10 mẫu theo từng lô. Chọn Rework để rà và loại box thừa trên các lớp liên quan. Lo3 và lo4 đã sửa dấu hiệu hình học cấp lô.
- **Lo2:** Hold vì dấu hiệu lệch tâm đổi chiều theo frame và còn mâu thuẫn giữa cảnh báo kích thước với hình ảnh. Giữ hình học gốc.
- **Lo6:** Rework vì 6/12 box còn E2 nặng hoặc chính sau dịch. Nguồn phát sinh lệch cao độ trong pipeline chưa xác định.

Nhật ký có 28 lượt được ghi. P2 thiếu nhật ký riêng cho lo1–lo2, nên nhóm chưa xác nhận tổng số lượt mở thực tế. Lượt kiểm QC tính riêng.
