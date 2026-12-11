# T5 ? S?ng l?c l?i model BFTS

C?c s? l? c? t? ??ng. ?ang ch? ??i chi?u frame/box trong CVAT.

| L? | Class | Kho?ng c?ch (m) | Box | E2 | E3 | E6 |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| lo1 | Car | 0?15 | 13 | 5 | 0 | 0 |
| lo1 | Car | 15?30 | 31 | 8 | 0 | 0 |
| lo1 | Car | 30?50 | 11 | 1 | 0 | 0 |
| lo1 | Cyclist | 0?15 | 1 | 1 | 0 | 0 |
| lo1 | Cyclist | 15?30 | 1 | 1 | 0 | 0 |
| lo1 | Cyclist | 30?50 | 2 | 1 | 0 | 0 |
| lo1 | Pedestrian | 30?50 | 1 | 0 | 0 | 0 |
| lo2 | Car | 0?15 | 14 | 2 | 0 | 0 |
| lo2 | Car | 15?30 | 13 | 5 | 0 | 0 |
| lo2 | Car | 30?50 | 16 | 4 | 0 | 0 |
| lo2 | Cyclist | 0?15 | 2 | 1 | 0 | 0 |
| lo2 | Cyclist | 15?30 | 6 | 1 | 0 | 0 |
| lo2 | Cyclist | 30?50 | 1 | 0 | 0 | 0 |
| lo3 | Car | 0?15 | 17 | 3 | 0 | 0 |
| lo3 | Car | 15?30 | 19 | 7 | 0 | 0 |
| lo3 | Car | 30?50 | 22 | 3 | 0 | 0 |
| lo3 | Cyclist | 0?15 | 1 | 1 | 0 | 0 |
| lo3 | Cyclist | 15?30 | 4 | 3 | 0 | 0 |
| lo3 | Cyclist | 30?50 | 4 | 3 | 0 | 0 |
| lo4 | Car | 0?15 | 23 | 1 | 0 | 0 |
| lo4 | Car | 15?30 | 29 | 3 | 1 | 0 |
| lo4 | Car | 30?50 | 20 | 3 | 1 | 0 |
| lo4 | Cyclist | 0?15 | 2 | 0 | 0 | 0 |
| lo4 | Cyclist | 15?30 | 2 | 0 | 0 | 0 |
| lo4 | Cyclist | 30?50 | 4 | 2 | 0 | 0 |
| lo5 | Car | 0?15 | 19 | 3 | 0 | 0 |
| lo5 | Car | 15?30 | 26 | 3 | 0 | 0 |
| lo5 | Car | 30?50 | 17 | 5 | 0 | 0 |
| lo5 | Cyclist | 0?15 | 1 | 0 | 0 | 0 |
| lo5 | Cyclist | 15?30 | 3 | 1 | 0 | 0 |
| lo5 | Cyclist | 30?50 | 3 | 1 | 0 | 0 |
| lo6 | Car | 0?15 | 7 | 1 | 0 | 0 |
| lo6 | Car | 15?30 | 19 | 7 | 0 | 1 |
| lo6 | Car | 30?50 | 16 | 1 | 0 | 0 |
| lo6 | Cyclist | 0?15 | 2 | 1 | 0 | 0 |
| lo6 | Cyclist | 15?30 | 1 | 1 | 0 | 0 |
| lo6 | Cyclist | 30?50 | 2 | 0 | 0 | 0 |

Day 24 ?? ghi nh?n n?n LiDAR c? th? d?nh b? v?a ho?c c?y v? B?ng 4.3 c? th? b? s?t sai k?ch th??c t?ng v?t. Khi ki?m E2, so ??y v?i n?n th?t b?ng Side/Front. Khi ki?m E3, ?o bi?n v?t b?ng LiDAR v? camera. V?i E6, ki?m xem m?t ?? th?p l? do v?t ? xa, b? che hay do model sinh box ma. Ch? ghi nguy?n nh?n g?c sau khi x?c minh.
