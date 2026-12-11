# Báo cáo nhóm · BFTS · Day 25

## Trạng thái tích hợp

Đã nhập 28 lượt audit từ P3, P4 và P5, còn 12 lượt. Dùng ba phép sửa P4 đã có lượt kiểm trước–sau và đã tái kiểm thay đổi trên tệp: lo3 xoay 38 Cyclist 180°, lo4 co giãn 135 Car giữ đáy và lo6 hạ 192 box 0,45 m. Báo cáo chạy lại cho 403 cờ box, giảm từ 516.

Mẫu hiện hành có 31/60 lượt QC hợp lệ, gồm 10 box lo3 của P2, 9 box lo5 của P4 và 12 box lo6 của P5. Lo3 có 5 E6 mức nặng và 5 E2 mức chính. Lo5 có 5 box E6 mức nặng. Lo6 có 1 box E2 mức nặng và 5 box E2 mức chính. P3 đã chấm 11 box lo4 trên bản gốc; cần xem lại trên bản sửa lo4 vì mã băm đã đổi. Lượt sửa và xóa thủ công của P5 được ghi trong nhật ký như bằng chứng từ bản thử riêng. Các tệp sửa được chọn hiện giữ nguyên số lượng box.

Để QC bản sửa, trên máy chung dùng job 25 (lo3), 22 (lo4) và 23 (lo6). Trên máy P4, các job tương ứng là 33, 34 và 35. Đã đối chiếu mẫu hiện hành với cuboid trên máy chung.

## Bộ dữ liệu đang dùng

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
| lo2 | L-SIZE Cyclist/Pedestrian và L-XY Car | Các frame có độ lệch tâm Car khác dấu. Kiểm biên và class trước khi sửa. |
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

[Script và cờ](../../ket-qua/script_note.md) · [Báo cáo lỗi và ticket](../../ket-qua/model_defect_report.md) · [Bảng quyết định nháp](../../ket-qua/decision.md)

## Việc đang chờ

- P3 đã mở ba box ưu tiên trên job lo4 số 19 của nhóm (CVAT nội bộ hiển thị task 58/job 61): s02f06/p6 = 3,423 × 1,547 × 1,333 m; s04f07/p13 = 3,580 × 1,478 × 1,313 m; s05f09/p20 = 3,657 × 1,459 × 1,534 m. Cả ba ngoài Bảng 4.3 Car; đã ghi 3 lượt vào `audit_log.csv`, không sửa hình học.
- P3 đã điền 11 dòng QC lo4 trên job nhóm 19 (CVAT task 58/job 61), fingerprint `6b63f749…e58f0e1`: 9 E3, 1 E2, 1 OK. Nếu nhóm chốt thay đổi hình học, P1 cần thống nhất tệp cuối và rút lại mẫu trước khi dùng kết quả QC.
- P3 mở thêm `s03f45/p2` (`pp_id=277`) và `s05f12/p4` (`pp_id=739`) trên task cục bộ P3 lo3 61/job 64, không phải job chính thức 18. Ảnh cam01/cam03/cam05 chưa đủ rõ để kết luận hướng, nên không gán E1/OK và không sửa; hai lượt ghi rõ phạm vi cục bộ trong audit log. Đối chiếu số liệu `lo3_fixed.json` của P4: cùng 183 box, 38 Cyclist đổi yaw +π, các trường tâm/kích thước/class giữ nguyên; P3 chưa xác minh trực quan sau sửa.
- P3 chưa thể làm vòng 3 lo1–lo2: task 59/60 trên máy P3 là bản gốc, chưa thấy `lo1_fixed.json`/`lo2_fixed.json` trên nhánh P2 để mở kiểm sau sửa. Nhật ký audit hiện thấy trên các nhánh P3/P4/P5/P2/main lần lượt là 5/15/8/0/0 (28 lượt tổng, 12 còn lại theo dữ liệu đang thấy); P1 cần hợp nhất nhật ký để xác nhận ngân sách chung trước khi mở thêm.
- Chấm các lô còn lại trên phiên bản nhóm chốt. Nếu chọn bản đã sửa, rút mẫu lại từ tệp cuối với seed BFTS.
- Các nhánh day25/P2-review đến P5-review được giữ nguyên. P5 đã có phân tích định lượng trên gói chính thức. Khi cập nhật báo cáo cá nhân, thay bằng chứng còn phụ thuộc bộ cũ bằng quan sát trên các job 16–21 hoặc 22–23 theo phạm vi kiểm.
- Chốt diagnosis, báo cáo cá nhân và slide sau khi có kết quả kiểm và phản biện.
