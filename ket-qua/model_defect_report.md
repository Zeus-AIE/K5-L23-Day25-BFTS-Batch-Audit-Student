# T5 · Sàng lọc lỗi model BFTS

Bảng ghi cờ tự động theo lô, class và khoảng cách. Các ca ở cuối báo cáo đang chờ xác minh trong CVAT.

| Lô | Class | Khoảng cách (m) | Box | E2 | E3 | E6 |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| lo1 | Car | 0–15 | 13 | 5 | 0 | 0 |
| lo1 | Car | 15–30 | 31 | 8 | 0 | 0 |
| lo1 | Car | 30–50 | 11 | 1 | 0 | 0 |
| lo1 | Cyclist | 0–15 | 1 | 1 | 0 | 0 |
| lo1 | Cyclist | 15–30 | 1 | 1 | 0 | 0 |
| lo1 | Cyclist | 30–50 | 2 | 1 | 0 | 0 |
| lo1 | Pedestrian | 30–50 | 1 | 0 | 0 | 0 |
| lo2 | Car | 0–15 | 14 | 2 | 0 | 0 |
| lo2 | Car | 15–30 | 13 | 5 | 0 | 0 |
| lo2 | Car | 30–50 | 16 | 4 | 0 | 0 |
| lo2 | Cyclist | 0–15 | 2 | 1 | 0 | 0 |
| lo2 | Cyclist | 15–30 | 6 | 1 | 0 | 0 |
| lo2 | Cyclist | 30–50 | 1 | 0 | 0 | 0 |
| lo3 | Car | 0–15 | 17 | 3 | 0 | 0 |
| lo3 | Car | 15–30 | 19 | 7 | 0 | 0 |
| lo3 | Car | 30–50 | 22 | 3 | 0 | 0 |
| lo3 | Cyclist | 0–15 | 1 | 1 | 0 | 0 |
| lo3 | Cyclist | 15–30 | 4 | 3 | 0 | 0 |
| lo3 | Cyclist | 30–50 | 4 | 3 | 0 | 0 |
| lo4 | Car | 0–15 | 23 | 1 | 0 | 0 |
| lo4 | Car | 15–30 | 29 | 3 | 1 | 0 |
| lo4 | Car | 30–50 | 20 | 3 | 1 | 0 |
| lo4 | Cyclist | 0–15 | 2 | 0 | 0 | 0 |
| lo4 | Cyclist | 15–30 | 2 | 0 | 0 | 0 |
| lo4 | Cyclist | 30–50 | 4 | 2 | 0 | 0 |
| lo5 | Car | 0–15 | 19 | 3 | 0 | 0 |
| lo5 | Car | 15–30 | 26 | 3 | 0 | 0 |
| lo5 | Car | 30–50 | 17 | 5 | 0 | 0 |
| lo5 | Cyclist | 0–15 | 1 | 0 | 0 | 0 |
| lo5 | Cyclist | 15–30 | 3 | 1 | 0 | 0 |
| lo5 | Cyclist | 30–50 | 3 | 1 | 0 | 0 |
| lo6 | Car | 0–15 | 7 | 1 | 0 | 0 |
| lo6 | Car | 15–30 | 19 | 7 | 0 | 1 |
| lo6 | Car | 30–50 | 16 | 1 | 0 | 0 |
| lo6 | Cyclist | 0–15 | 2 | 1 | 0 | 0 |
| lo6 | Cyclist | 15–30 | 1 | 1 | 0 | 0 |
| lo6 | Cyclist | 30–50 | 2 | 0 | 0 | 0 |

Day 24 ghi nhận nền LiDAR có thể dính bó vỉa hoặc cây. Bảng 4.3 cũng có thể bỏ sót sai kích thước của từng vật. Khi kiểm E2, so đáy với nền thật bằng Side/Front. Khi kiểm E3, đo biên vật bằng LiDAR và camera. Với E6, kiểm vật ở xa, vật bị che và box ma trước khi ghi nguyên nhân.

Phiếu chờ kiểm trong CVAT: [TK-1 · đáy Cyclist](tickets/TK-1.md), [TK-2 · chiều dài Car](tickets/TK-2.md), [TK-3 · Car ít điểm](tickets/TK-3.md).
