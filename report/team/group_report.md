# Báo cáo nhóm · BFTS · Day 25

## Trạng thái tích hợp

Lượt xem bổ sung dùng ảnh camera chiếu cuboid từ tệp lô qua calibration, có hỗ trợ tự động. Đã ghi 10 ca E6 có vật tĩnh rõ trong vùng box: 6 ở lo1, 1 ở lo2 và 3 ở lo4. Mẫu hiện có 60/60 lượt chấm. Sáu ca cuối dùng nhận định có ghi giới hạn bằng chứng ngay trong qc.csv. Đây là lượt QC, không cộng vào nhật ký audit. Ảnh đối chiếu lưu cục bộ.

Đã nhập 28 lượt audit từ P3, P4 và P5, 12 lượt chưa được ghi trong mức 40. Số lượt thực tế chưa xác minh vì P2 thiếu nhật ký lo1–lo2. Dùng ba phép sửa P4 đã có lượt kiểm trước–sau và đã tái kiểm thay đổi trên tệp: lo3 xoay 38 Cyclist 180°, lo4 co giãn 135 Car giữ đáy và lo6 hạ 192 box 0,45 m. Báo cáo chạy lại cho 403 cờ box, giảm từ 516.

Mẫu cuối có 60/60 lượt QC đúng phiên bản. Có 21 lỗi nặng và 12 lỗi chính. P1 hoàn tất các dòng còn thiếu bằng đối chiếu ảnh chiếu và LiDAR. Sáu ca cuối có ghi độ tin cậy hoặc giới hạn quan sát. [Phán quyết ban đầu](../../ket-qua/decision.md)

Để QC bản sửa, trên máy chung dùng job 25 (lo3), 22 (lo4) và 23 (lo6). Trên máy P4, các job tương ứng là 33, 34 và 35. Đã đối chiếu mẫu hiện hành với cuboid trên máy chung.

## Bộ dữ liệu đang dùng

### Đối soát lịch sử P2

| Lô | Box trong 50 m theo bản gốc | Phạm vi P2 báo đã kiểm | Thay đổi đối chiếu được trên bản riêng | Lượt mở audit thực tế |
| --- | ---: | ---: | --- | --- |
| lo1 | 219 | 219 box | Giữ nguyên 220 box | Chưa xác định |
| lo2 | 114 | 114 box | 14 box bị loại ngoài 50 m và 1 Truck từng chỉnh. Bản chung giữ hình học gốc. | Chưa xác định |

P1 đã tái kiểm số box trong phạm vi và đủ 14 khoảng cách ngoài 50 m từ pre-label. Số 333 là số box P2 báo đã kiểm, còn 14 lượt loại và một chỉnh hình học là thay đổi trên bản riêng. Hồ sơ P2 có ví dụ giả định 3 lượt mỗi lô để minh họa cách đếm. Nhật ký nhóm vẫn ghi 28 lượt có bằng chứng, tổng lượt thực tế chưa xác định vì thiếu nhật ký P2. [Bàn giao P2](P2_handover_lo1_lo2.md) · [Phụ lục mô phỏng](2A202603180_PhanLeHoangPhuc.md)

Bài nhóm dùng gói chính thức d25-lots-v1 từ [release của lớp](https://github.com/VinUni-AI20k/K5-L23-Day25-Batch-Audit-Student/releases/tag/d25-lots-v1). Giải nén gói vào data/ trên máy giữ task. Bộ Data-VF tự chia trước đây đã lưu riêng; các phép sửa, mẫu QC và kết quả của bộ cũ không áp dụng cho gói này.

T1 vẫn dùng frame s02f15 của Day 24 và CVAT job 14. Công sửa lượt T1 là 1,50; chênh lệch so với Day 24 v1 giảm từ 4,30 xuống 2,80. [Báo cáo T1](../../ket-qua/prelabel_report.md)

## CVAT và phân công QC

Các job dưới đây ở http://127.0.0.1:8088 trên máy đang giữ đủ sáu lô. Dùng job trong bảng để xem đúng hình học của mẫu hiện hành.

| Lô | Task / job | Frame | Cuboid nhập | Box trong 50 m | QC | Người giữ |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| lo1 | 16 | 6 | 220 | 219 | 10 | P1 |
| lo2 | 17 | 6 | 145 | 114 | 8 | P1 |
| lo3 | 25 | 6 | 183 | 183 | 10 | P2 |
| lo4 | 22 | 6 | 170 | 170 | 11 | P3 |
| lo5 | 20 | 6 | 182 | 182 | 9 | P4 |
| lo6 | 23 | 6 | 192 | 192 | 12 | P5 |
| Tổng | | 36 | 1.092 | 1.060 | 60 | |

Đã ghép 60/60 dòng mẫu hiện hành với ID cuboid duy nhất trên CVAT. [Bảng định vị hiện hành](qc_cvat_official.md) · [Mẫu chấm hiện hành](../../ket-qua/qc.csv) · [Phân công ba vòng](../../TEAM.md)

## Sàng lọc và phép sửa thử

| Lô | Tín hiệu định lượng | Việc cần xác minh |
| --- | --- | --- |
| lo1 | Không có cờ cấp lô | Kiểm mẫu và cờ box lẻ. |
| lo2 | L-SIZE Cyclist/Pedestrian và L-XY Car | Giữ hình học gốc ở job 17. P2 rút đề xuất chỉnh Truck. Cờ cấp lô vẫn chờ xác minh. |
| lo3 | Không có cờ cấp lô | Kiểm mẫu và cờ box lẻ. |
| lo4 | L-SIZE Car, 0/135 box trong Bảng 4.3 | Kiểm s02f06/p6, s04f07/p13 và s05f09/p20 ở các frame khác nhau. |
| lo5 | L-Z Pedestrian | Đáy trừ nền ở s02f33/p4 là +0,541 m, s05f19/p7 là +0,856 m, s04f13/p26 là −0,224 m. Kiểm độ tin cậy của nền. |
| lo6 | L-Z nhiều class, trung vị Car +0,518 m | Kiểm s01f43/p12, s02f34/p15 và s05f41/p14 bằng Side/Front. |

Lượt thử đầu dùng hệ số 1,16 cho ba chiều Car lo4 và giữ đáy; cờ E3 giảm 49 → 2. Thử dz −0,44 m trên lo6 làm cờ E2 giảm 135 → 71 và cờ L-Z còn ở mức lô. Các phép thử này lưu trong `local/official-trial/`. Bản tích hợp dùng tham số P4 đã xác minh.

Đã chạy lại hai phép thử từ nhánh P5 trên gói chính thức. Tổng số cờ giảm từ 516 xuống 403. Hai job thử ở CVAT dùng để kiểm trước–sau, với cùng tham số co giãn lo4 và dịch lo6 đang dùng trong bản đã tích hợp.

| Bản thử P5 | Job đối chiếu | Tham số | Kết quả khi chạy lại |
| --- | ---: | --- | --- |
| lo4 Car | 22 | Nhân dài/rộng/cao với 1,15/1,17/1,17, giữ đáy | E3 toàn lô 49 → 2; tỷ lệ Car đạt Bảng 4.3 từ 0% lên 57% |
| lo6 | 23 | dz −0,45 m trên toàn lô | E2 135 → 73; đáy trừ nền trung vị Car +0,518 → +0,068 m; Pedestrian còn +0,423 m và cờ cấp lô vẫn bật |

Kiểm mỗi bản thử trên ít nhất hai box khác trước khi chọn tệp cuối. Chỉ rút lại QC khi nhóm chốt bản nào được giữ.

### So sánh theo frame để chốt phép sửa

**Lo4.** Phép co giãn của P5 đưa số Car nằm trong Bảng 4.3 từ 0 lên lần lượt 12/25, 11/20, 13/30, 14/22, 11/16 và 16/22 ở sáu frame theo thứ tự. Trung vị đáy trừ nền thay đổi nhiều nhất 0,025 m. Ưu tiên so biên xe giữa job 19 và job 22 ở ít nhất hai frame khác nhau.

**Lo6.** Đã thêm job 24 với bản thử chỉ dịch 128 Car xuống 0,45 m và giữ nguyên 64 box thuộc hai class khác. Đối chiếu ba phương án trên cùng frame:

| Phiên bản | Job | Cờ E2 toàn lo6 | Trung vị đáy − nền Car theo sáu frame |
| --- | ---: | ---: | --- |
| Gốc | 21 | 135 | +0,471 đến +0,633 m |
| Dịch toàn lô | 23 | 73 | +0,021 đến +0,183 m |
| Chỉ dịch Car | 24 | 79 | +0,021 đến +0,183 m |

Điểm phân biệt là các class còn lại. Bản dịch toàn lô hạ Cyclist ở `s03f57` từ +0,952 xuống +0,502 m, nhưng đẩy Pedestrian ở `s04f47/p10` từ −0,032 xuống −0,482 m. P4 xác minh box Pedestrian này là box ma trên trụ lan can, và Cyclist thật ở `s01f43/p5` cũng cần hạ. Bản dịch toàn lô được chọn cho mẫu QC hiện hành.

[Script và cờ](../../ket-qua/script_note.md) · [Báo cáo lỗi và ticket](../../ket-qua/model_defect_report.md) · [Bảng quyết định](../../ket-qua/decision.md)

## Đối chiếu bổ sung

### P1 tiếp quản phần P3

P1 tiếp quản 6 mẫu QC còn lại của lo4 trên bản sửa job 22 và vòng 3 lo1–lo2. Giữ 5 lượt chấm đã được P3 xác nhận. Lo2 dùng hình học gốc, nên không còn bước duyệt bản chỉnh Truck trên máy P2.

Kiểm độ nhạy của ước lượng nền trên 6 mẫu lo4 chưa chấm. Bảng dùng trung vị thấp của vùng lân cận theo quy tắc phân vị 5% của script, với vành mở rộng 1, 2 và 4 m. Dấu “—” nghĩa là không đủ điểm hỗ trợ nền. Số đo dùng để chọn góc kiểm trong CVAT.

| Frame / box | Điểm trong box | Đáy − nền ở 1 m | 2 m | 4 m | Cần xác minh |
| --- | ---: | ---: | ---: | ---: | --- |
| s02f27/p15 | 44 | — | — | −0,080 | Xe bị che hay box ma |
| s03f52/p16 | 93 | −0,257 | −0,098 | +0,077 | Class, hướng và biên Cyclist |
| s03f52/p20 | 189 | −0,175 | −0,173 | −0,169 | Vật thật và biên xe |
| s03f52/p37 | 91 | −0,132 | −0,133 | −0,132 | Thân xe và điểm ở hai đầu box |
| s04f07/p5 | 67 | — | — | +0,088 | Chọn lại đúng box và kiểm biên xe |
| s05f09/p12 | 26 | — | +0,290 | +0,323 | Mặt đường thật vì số đo nằm hai phía ngưỡng E2 |

Kết quả các ca sau lượt đối chiếu cuối được ghi trong qc.csv, kèm căn cứ và giới hạn quan sát.

## Kết quả chốt hồ sơ

Theo xác nhận của P1, các thành viên đã kiểm tra thực tế toàn bộ kết quả có hỗ trợ tự động trước khi chấp nhận. Nhóm chủ động thực hiện việc kiểm tra và thống nhất giữ kết quả QC hiện hành cùng các phán quyết đã khóa. Hỗ trợ tự động dùng để đối chiếu số liệu và ảnh chiếu cuboid. Mã người kiểm và giới hạn bằng chứng theo từng ca được giữ theo nhật ký QC hiện có.

Nhóm thống nhất giữ các phán quyết tại `lock-d25`. Lo2 Hold. Lo1, lo3, lo4, lo5 và lo6 Rework. Bảng QC đủ 60 mẫu và có ghi giới hạn bằng chứng ở các ca độ tin cậy thấp. Nhật ký ghi 28 lượt mở có chứng từ, còn tổng lượt thực tế chưa xác định do thiếu nhật ký lo1–lo2.

Điểm nhóm từng bỏ sót là Car lo4 cùng nhỏ ở nhiều chiều dù độ lệch từng chiều chưa chạm ngưỡng 15%. Nhóm kiểm lại bằng Bảng 4.3 trên sáu frame và đối chiếu ảnh chiếu trước–sau trên các box khác. Phép co giãn làm tỷ lệ đạt kích thước tăng từ 0% lên 57%, nhưng QC vẫn phát hiện 4/11 box ma. [Slide tổng kết](../../ket-qua/present.pdf)
