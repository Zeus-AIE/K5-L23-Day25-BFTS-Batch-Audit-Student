# T6 · Kiểm tra tự động annotation trên CVAT

Đọc trực tiếp các cuboid lưu trên CVAT 2.84.0. Ghép từng box mẫu theo frame, thuộc tính pp_id, class và hình học. Dấu hiệu E2/E3/E6 là kết quả sàng lọc trên cuboid đã ghép. Cột Day 24 v1 chỉ dùng để ưu tiên kiểm.

| Lô | Frame | Box | Shape CVAT | Điểm trong box | Đáy trừ nền (m) | Cờ | Day 24 v1 |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| lo1 | s01f03 | p7 | 583 | 406 | -0.061 | — | Vượt dung sai |
| lo1 | s02f15 | p9 | 602 | 349 | +0.122 | — | Trong dung sai |
| lo1 | s02f15 | p12 | 605 | 30 | +0.266 | — | Vượt dung sai |
| lo1 | s02f15 | p14 | 607 | 105 | +0.276 | — | Không có cặp |
| lo1 | s02f15 | p17 | 610 | 13 | — | — | Không có cặp |
| lo1 | s04f50 | p5 | 622 | 137 | -0.013 | — | Trong dung sai |
| lo1 | s04f50 | p7 | 624 | 24 | — | — | Không có cặp |
| lo1 | s05f38 | p2 | 626 | 142 | — | — | Trong dung sai |
| lo1 | s05f38 | p7 | 631 | 288 | +1.148 | E2 | Không có cặp |
| lo2 | s01f29 | p1 | 637 | 959 | +0.044 | — | Trong dung sai |
| lo2 | s01f29 | p6 | 642 | 65 | +0.185 | — | Vượt dung sai |
| lo2 | s01f29 | p8 | 644 | 77 | -0.325 | E2 | Vượt dung sai |
| lo2 | s02f24 | p5 | 650 | 495 | +0.145 | — | Trong dung sai |
| lo2 | s03f52 | p1 | 658 | 696 | +0.128 | — | Trong dung sai |
| lo2 | s03f52 | p2 | 659 | 966 | +0.083 | — | Vượt dung sai |
| lo2 | s03f52 | p5 | 662 | 570 | -0.805 | E2 | Trong dung sai |
| lo2 | s03f52 | p7 | 664 | 242 | +0.657 | E2 | Không có cặp |
| lo2 | s05f39 | p7 | 687 | 242 | +0.971 | E2 | Không có cặp |
| lo2 | s05f39 | p8 | 688 | 50 | +1.710 | E2 | Không có cặp |
| lo3 | s03f05 | p10 | 706 | 30 | +0.071 | — | Trong dung sai |
| lo3 | s04f05 | p2 | 710 | 147 | +0.081 | — | Trong dung sai |
| lo3 | s04f05 | p11 | 719 | 187 | +0.343 | E2 | Trong dung sai |
| lo3 | s05f00 | p1 | 726 | 410 | +0.235 | — | Trong dung sai |
| lo3 | s05f00 | p6 | 731 | 1363 | +0.527 | E2 | Vượt dung sai |
| lo3 | s05f00 | p12 | 737 | 13 | +0.154 | — | Trong dung sai |
| lo3 | s05f00 | p15 | 740 | 334 | +0.688 | E2 | Không có cặp |
| lo3 | s05f43 | p2 | 742 | 2724 | +0.302 | E2 | Trong dung sai |
| lo3 | s05f43 | p14 | 754 | 186 | +0.460 | E2 | Trong dung sai |
| lo4 | s01f54 | p8 | 763 | 91 | +0.026 | — | Trong dung sai |
| lo4 | s03f07 | p7 | 779 | 175 | +0.464 | E2 | Vượt dung sai |
| lo4 | s04f16 | p7 | 793 | 1774 | +0.185 | — | Vượt dung sai |
| lo4 | s04f16 | p8 | 794 | 88 | +0.123 | — | Vượt dung sai |
| lo4 | s04f16 | p9 | 795 | 3014 | +0.123 | — | Trong dung sai |
| lo4 | s04f16 | p16 | 802 | 160 | +0.144 | E3 | Không có cặp |
| lo4 | s05f03 | p2 | 804 | 631 | +0.226 | — | Vượt dung sai |
| lo4 | s05f03 | p6 | 808 | 2180 | +0.302 | E2 | Vượt dung sai |
| lo4 | s05f03 | p7 | 809 | 361 | — | — | Vượt dung sai |
| lo4 | s05f03 | p17 | 819 | 153 | -0.246 | — | Không có cặp |
| lo4 | s05f44 | p5 | 825 | 184 | +0.050 | — | Trong dung sai |
| lo4 | s05f44 | p7 | 827 | 359 | -0.079 | — | Trong dung sai |
| lo5 | s01f55 | p3 | 838 | 746 | +0.182 | — | Trong dung sai |
| lo5 | s01f55 | p4 | 839 | 402 | +0.031 | — | Trong dung sai |
| lo5 | s01f55 | p5 | 840 | 1740 | +0.206 | — | Trong dung sai |
| lo5 | s04f18 | p4 | 860 | 1191 | +0.119 | — | Trong dung sai |
| lo5 | s04f18 | p14 | 870 | 104 | +0.091 | — | Vượt dung sai |
| lo5 | s04f18 | p18 | 874 | 215 | +0.368 | E2 | Vượt dung sai |
| lo5 | s04f18 | p21 | 877 | 725 | +0.189 | — | Vượt dung sai |
| lo5 | s05f07 | p6 | 884 | 273 | +0.040 | — | Trong dung sai |
| lo5 | s05f07 | p16 | 894 | 15 | +0.122 | — | Trong dung sai |
| lo5 | s05f50 | p2 | 899 | 178 | +0.933 | E2 | Không có cặp |
| lo6 | s02f06 | p1 | 905 | 487 | +0.041 | — | Trong dung sai |
| lo6 | s02f06 | p8 | 912 | 76 | -0.185 | — | Không có cặp |
| lo6 | s02f06 | p11 | 915 | 284 | +0.267 | — | Vượt dung sai |
| lo6 | s03f34 | p2 | 924 | 91 | +0.073 | — | Trong dung sai |
| lo6 | s03f34 | p4 | 926 | 136 | +0.900 | E2 | Không có cặp |
| lo6 | s04f33 | p6 | 935 | 55 | — | — | Trong dung sai |
| lo6 | s05f17 | p2 | 940 | 861 | +0.166 | — | Vượt dung sai |
| lo6 | s05f17 | p3 | 941 | 3463 | +0.295 | — | Vượt dung sai |
| lo6 | s05f17 | p7 | 945 | 375 | +0.153 | — | Trong dung sai |
| lo6 | s05f17 | p8 | 946 | 145 | -0.878 | E2 | Vượt dung sai |

Kết quả: 60/60 box khớp duy nhất trên CVAT; 18 box có cờ (17 E2, 1 E3, 0 E6).

Mẫu kiểm tự động chưa xác nhận đầu–đuôi, class theo hình ảnh, vật bỏ sót, box ma hay mặt đường nơi bị che. Reviewer vẫn cần điền kết quả quan sát vào qc.csv. Không tính các dòng tự động vào ngân sách mở box.
