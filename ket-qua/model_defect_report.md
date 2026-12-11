# Báo cáo lỗi model · BFTS · Gói chính thức

## 1. Tóm tắt

Script đo 1.060 box trong 50 m và ghi 516 cờ box. P4 xác minh L-YAW ở lo3, L-SIZE ở lo4 và L-Z ở lo6. Ba phép sửa đã được tích hợp và báo cáo chạy lại còn 403 cờ. P4 bác bỏ L-Z ở lo5 khi đối chiếu ba ca Pedestrian được gắn trên thân cây.

## 2. Cờ theo lô, class và khoảng cách

| Lô | Class | Dải (m) | Box | E2 | E3 | E6 |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| lo1 | Car | 0–15 | 29 | 9 | 0 | 2 |
| lo1 | Car | 15–30 | 55 | 18 | 1 | 6 |
| lo1 | Car | 30–50 | 57 | 23 | 0 | 4 |
| lo1 | Cyclist | 0–15 | 9 | 7 | 0 | 0 |
| lo1 | Cyclist | 15–30 | 35 | 21 | 0 | 2 |
| lo1 | Cyclist | 30–50 | 25 | 7 | 0 | 2 |
| lo1 | Pedestrian | 0–15 | 1 | 0 | 0 | 0 |
| lo1 | Pedestrian | 15–30 | 3 | 2 | 1 | 1 |
| lo1 | Pedestrian | 30–50 | 5 | 3 | 0 | 1 |
| lo2 | Bus | 30–50 | 2 | 0 | 1 | 0 |
| lo2 | Car | 0–15 | 17 | 1 | 0 | 0 |
| lo2 | Car | 15–30 | 17 | 3 | 0 | 0 |
| lo2 | Car | 30–50 | 27 | 3 | 1 | 0 |
| lo2 | Cyclist | 0–15 | 3 | 0 | 0 | 0 |
| lo2 | Cyclist | 15–30 | 16 | 4 | 4 | 0 |
| lo2 | Cyclist | 30–50 | 11 | 1 | 4 | 0 |
| lo2 | Pedestrian | 0–15 | 3 | 1 | 0 | 0 |
| lo2 | Pedestrian | 15–30 | 5 | 0 | 0 | 0 |
| lo2 | Pedestrian | 30–50 | 5 | 1 | 0 | 1 |
| lo2 | Truck | 0–15 | 3 | 0 | 0 | 0 |
| lo2 | Truck | 15–30 | 3 | 1 | 0 | 0 |
| lo2 | Truck | 30–50 | 2 | 0 | 0 | 0 |
| lo3 | Car | 0–15 | 31 | 3 | 1 | 0 |
| lo3 | Car | 15–30 | 43 | 5 | 0 | 2 |
| lo3 | Car | 30–50 | 64 | 22 | 0 | 2 |
| lo3 | Cyclist | 0–15 | 9 | 4 | 0 | 0 |
| lo3 | Cyclist | 15–30 | 15 | 5 | 0 | 0 |
| lo3 | Cyclist | 30–50 | 14 | 6 | 0 | 0 |
| lo3 | Pedestrian | 15–30 | 3 | 1 | 0 | 0 |
| lo3 | Pedestrian | 30–50 | 4 | 1 | 1 | 0 |
| lo4 | Car | 0–15 | 28 | 10 | 15 | 0 |
| lo4 | Car | 15–30 | 51 | 14 | 18 | 4 |
| lo4 | Car | 30–50 | 56 | 12 | 15 | 5 |
| lo4 | Cyclist | 0–15 | 4 | 3 | 0 | 0 |
| lo4 | Cyclist | 15–30 | 16 | 10 | 0 | 0 |
| lo4 | Cyclist | 30–50 | 10 | 1 | 0 | 0 |
| lo4 | Pedestrian | 15–30 | 2 | 0 | 0 | 0 |
| lo4 | Pedestrian | 30–50 | 3 | 2 | 1 | 0 |
| lo5 | Car | 0–15 | 29 | 8 | 0 | 0 |
| lo5 | Car | 15–30 | 36 | 13 | 0 | 8 |
| lo5 | Car | 30–50 | 58 | 15 | 0 | 2 |
| lo5 | Cyclist | 0–15 | 4 | 3 | 0 | 0 |
| lo5 | Cyclist | 15–30 | 24 | 9 | 0 | 0 |
| lo5 | Cyclist | 30–50 | 21 | 6 | 0 | 0 |
| lo5 | Pedestrian | 0–15 | 2 | 2 | 1 | 0 |
| lo5 | Pedestrian | 15–30 | 6 | 3 | 1 | 0 |
| lo5 | Pedestrian | 30–50 | 2 | 2 | 1 | 0 |
| lo6 | Car | 0–15 | 32 | 29 | 0 | 1 |
| lo6 | Car | 15–30 | 51 | 32 | 0 | 3 |
| lo6 | Car | 30–50 | 45 | 30 | 0 | 4 |
| lo6 | Cyclist | 0–15 | 9 | 9 | 0 | 0 |
| lo6 | Cyclist | 15–30 | 31 | 25 | 0 | 0 |
| lo6 | Cyclist | 30–50 | 19 | 6 | 0 | 0 |
| lo6 | Pedestrian | 15–30 | 3 | 2 | 0 | 0 |
| lo6 | Pedestrian | 30–50 | 2 | 2 | 0 | 0 |

## 3. Nguyên nhân gốc đang kiểm

| Lô | Dấu hiệu | Việc xác minh |
| --- | --- | --- |
| lo2 | Cờ cỡ Cyclist/Pedestrian và lệch tâm Car | Kiểm loại vật, độ phủ LiDAR và biên box trong camera ở các frame khác nhau |
| lo4 | Car cùng nhỏ ở nhiều chiều | Kiểm biên thật và nền trước khi chấp nhận co giãn |
| lo5 | Cờ đáy Pedestrian nhưng các frame lệch hai dấu | Xem nền và vật bị che ở từng frame |
| lo6 | Đáy cao ở nhiều class | Xác minh Side/Front và độ ổn định theo frame |

## 4. So với Day 24

Day 24 cho thấy ước lượng nền có thể dính bó vỉa hoặc tán cây. Luật E3 chỉ khớp 1/20 lỗi kích thước đã ghi nhận vì sai biên từng vật có thể vẫn nằm trong dải của Bảng 4.3. Ở Day 25, dùng cờ để chọn ca xem và số liệu theo frame để kiểm dấu hiệu lặp.

## 5. Chưa xem

Còn chờ xác minh các tín hiệu ở lo2 và chấm đủ mẫu trên tệp cuối. Xem [TK-1 · độ cao lo6](tickets/TK-1.md), [TK-2 · kích thước lo4](tickets/TK-2.md), [TK-3 · hướng Cyclist lo3](tickets/TK-3.md) và [TK-4 · box ma lo5](tickets/TK-4.md).
