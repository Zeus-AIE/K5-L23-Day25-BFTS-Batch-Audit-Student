# Định vị mẫu QC trên CVAT · Gói Day 25 chính thức

60 box được ghép duy nhất theo frame, class và hình học. Đây là bảng định vị, kết quả kiểm cần ghi vào qc.csv. Với lo2 thiếu pp_id, dùng ID shape ở bảng.

Lo4/job 19 của nhóm hiện được truy cập trong CVAT qua task nội bộ 58/job 61 (`http://localhost:8080/tasks/58/jobs/61`). ID shape có thể khác giữa các lần nhập/tạo task; ưu tiên tìm theo frame + box index và đối chiếu `pp_id`, không dựa riêng vào ID shape.

| Lô | Job | Frame | Box | ID shape |
| --- | ---: | --- | --- | ---: |
| lo1 | 16 | s01f29 | p28 | 1077 |
| lo1 | 16 | s03f21 | p26 | 1153 |
| lo1 | 16 | s03f49 | p8 | 1165 |
| lo1 | 16 | s03f49 | p17 | 1174 |
| lo1 | 16 | s03f49 | p27 | 1184 |
| lo1 | 16 | s03f49 | p44 | 1201 |
| lo1 | 16 | s04f15 | p19 | 1220 |
| lo1 | 16 | s05f39 | p8 | 1234 |
| lo1 | 16 | s05f39 | p13 | 1239 |
| lo1 | 16 | s05f39 | p42 | 1268 |
| lo2 | 17 | s01f05 | p2 | 1271 |
| lo2 | 17 | s01f05 | p3 | 1272 |
| lo2 | 17 | s01f44 | p7 | 1300 |
| lo2 | 17 | s01f44 | p27 | 1320 |
| lo2 | 17 | s01f44 | p30 | 1323 |
| lo2 | 17 | s02f22 | p8 | 1335 |
| lo2 | 17 | s05f28 | p15 | 1395 |
| lo2 | 17 | s05f28 | p21 | 1401 |
| lo3 | 18 | s01f33 | p23 | 1437 |
| lo3 | 18 | s03f14 | p11 | 1457 |
| lo3 | 18 | s03f45 | p19 | 1490 |
| lo3 | 18 | s03f45 | p31 | 1502 |
| lo3 | 18 | s03f45 | p33 | 1504 |
| lo3 | 18 | s03f45 | p41 | 1512 |
| lo3 | 18 | s04f59 | p5 | 1517 |
| lo3 | 18 | s04f59 | p14 | 1526 |
| lo3 | 18 | s05f24 | p1 | 1564 |
| lo3 | 18 | s05f24 | p22 | 1585 |
| lo4 | 19 | s02f27 | p15 | 1645 |
| lo4 | 19 | s03f52 | p16 | 1673 |
| lo4 | 19 | s03f52 | p18 | 1675 |
| lo4 | 19 | s03f52 | p20 | 1677 |
| lo4 | 19 | s03f52 | p33 | 1690 |
| lo4 | 19 | s03f52 | p36 | 1693 |
| lo4 | 19 | s03f52 | p37 | 1694 |
| lo4 | 19 | s04f07 | p5 | 1704 |
| lo4 | 19 | s04f07 | p20 | 1719 |
| lo4 | 19 | s05f09 | p12 | 1755 |
| lo4 | 19 | s05f09 | p13 | 1756 |
| lo5 | 20 | s01f18 | p6 | 1773 |
| lo5 | 20 | s01f40 | p18 | 1816 |
| lo5 | 20 | s01f40 | p38 | 1836 |
| lo5 | 20 | s02f33 | p8 | 1844 |
| lo5 | 20 | s02f33 | p24 | 1860 |
| lo5 | 20 | s02f33 | p29 | 1865 |
| lo5 | 20 | s04f58 | p2 | 1895 |
| lo5 | 20 | s04f58 | p9 | 1902 |
| lo5 | 20 | s04f58 | p17 | 1910 |
| lo6 | 21 | s01f43 | p3 | 1952 |
| lo6 | 21 | s01f43 | p13 | 1962 |
| lo6 | 21 | s01f43 | p31 | 1980 |
| lo6 | 21 | s01f56 | p4 | 1989 |
| lo6 | 21 | s02f34 | p3 | 2028 |
| lo6 | 21 | s02f34 | p10 | 2035 |
| lo6 | 21 | s02f34 | p23 | 2048 |
| lo6 | 21 | s03f57 | p17 | 2072 |
| lo6 | 21 | s03f57 | p36 | 2091 |
| lo6 | 21 | s04f47 | p9 | 2103 |
| lo6 | 21 | s05f41 | p3 | 2117 |
| lo6 | 21 | s05f41 | p7 | 2121 |
