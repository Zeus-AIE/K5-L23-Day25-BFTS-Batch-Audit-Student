
# Báo cáo nhóm · Day 25

Nhóm BFTS · lớp 23A. [Phân công và lịch đổi vòng](../../TEAM.md)

## Chuẩn bị

- T1 xử lý tự động mười box đầu trên frame `s02f15` theo bản v1 đã qua kiểm ở Day 24 và xuất lại từ CVAT job 14. Công sửa cho lượt T1 là 1,50. Chênh lệch với v1 giảm từ 4,30 xuống 2,80. [Số đo T1](../../ket-qua/prelabel_report.md)
- T2 dành 18 lượt điều tra, 12 lượt xác minh và 10 lượt dự phòng. [Kế hoạch kiểm định](../../ket-qua/audit_plan.md)
- T3 dùng 375 box PointPillars của Day 24 trên 30 frame Data-VF, chia xen kẽ sáu lô theo tên frame, mỗi lô năm frame. Nhóm dùng bộ tự chọn này cho Day 25. Kết quả ban đầu có 86 cờ box, gồm 83 E2, 2 E3 và 1 E6. [Báo cáo ban đầu](../../ket-qua/batch_report.json)

## Kết quả sàng lọc và thử phép sửa trên Data-VF

| Lô | Box | Cảnh báo ban đầu | Sửa thử Cyclist | Trung vị đáy trừ nền trước → sau (m) | Mẫu QC sơ bộ |
| --- | ---: | --- | --- | --- | ---: |
| lo1 | 60 | Không có cờ cấp lô | — | — | 9 |
| lo2 | 52 | Không có cờ cấp lô | — | — | 10 |
| lo3 | 67 | L-Z, 9 Cyclist đo được nền | 9 box, dz +0,354 m | −0,317 → +0,037 | 9 |
| lo4 | 80 | Không có cờ cấp lô | — | — | 12 |
| lo5 | 69 | Không có cờ cấp lô | — | — | 10 |
| lo6 | 47 | L-Z, 5 Cyclist đo được nền | 5 box, dz −0,333 m | +0,267 → −0,066 | 10 |

Hai cờ L-Z biến mất sau phép sửa thử. Dấu hiệu này dựa trên chính chỉ số dùng để chọn tham số. Cần xem Side/Front, kiểm mặt đất quanh Cyclist và xem lại ít nhất hai box khác trước khi giữ phép sửa. Mẫu QC rút bằng seed BFTS trên pre-label ban đầu và chưa được chấm. Các phép sửa thử được giữ trong `local/`.

Danh sách mở ưu tiên trong `local/lo3-lo6-kiem-tra.csv` chọn tối đa ba frame khác nhau mỗi lô. Lo3 có chênh đáy–nền trái dấu giữa `s01f32/p7` (−0,945 m) và `s05f00/p15` (+0,688 m). Lo6 cũng có box lệch trái dấu, như `s05f54/p1` (+0,743 m) và `s02f06/p16` (−0,169 m). Cần kiểm hiện tượng này trước khi áp dụng cùng một mức dịch cho cả class.

Đối chiếu từng box với cùng mức nền ước lượng, số liệu lưu tại `local/t4-thu-dz.csv`:

| Lô | Trung vị độ lệch tuyệt đối trước → sau (m) | Box xấu đi | Tổng điểm LiDAR trong box trước → sau |
| --- | --- | ---: | --- |
| lo3 | 0,455 → 0,107 | 3/9 | 1.339 → 1.222 |
| lo6 | 0,267 → 0,410 | 1/5 | 803 → 771 |

Lo6 hoàn tác phép dịch thử vì trung vị độ lệch tuyệt đối tăng và `s02f06/p16` vượt 0,30 m sau dịch. Lo3 giữ phép dịch ở bản thử vì `s05f00/p15` lệch tuyệt đối tăng từ 0,688 m lên 1,042 m. Cả hai task CVAT vẫn dùng pre-label gốc để xác minh từng box.

## Hồ sơ Day 25

Đã đóng gói đủ sáu lô trong `data/` và nhập vào CVAT 2.84.0 bằng SDK. Đã kiểm tra số frame và cuboid tại máy chủ.

| Lô | Task CVAT | Job | Frame | Cuboid |
| --- | ---: | ---: | ---: | ---: |
| lo1 | 8 | 8 | 5 | 60 |
| lo2 | 9 | 9 | 5 | 52 |
| lo3 | 10 | 10 | 5 | 67 |
| lo4, bản đã sửa | 15 | 15 | 5 | 80 |
| lo5 | 12 | 12 | 5 | 69 |
| lo6 | 13 | 13 | 5 | 47 |

Tiếp theo xác minh trong CVAT, lập phiếu lỗi theo frame/box, chấm QC trên tệp cuối, ghi quyết định và chuẩn bị phần phản biện.

T5 đã có ba phiếu chờ xác minh về đáy Cyclist lo3, chiều dài Car lo4 và Car ít điểm lo6. [Báo cáo lỗi model và phiếu](../../ket-qua/model_defect_report.md)

T6 có [mẫu QC 60 box](../../ket-qua/qc.csv) với seed BFTS và mã băm của pre-label hiện tại. Chỉ điền kết quả sau khi kiểm box. Nếu chốt bất kỳ tệp đã sửa nào, rút lại mẫu từ tệp cuối trước khi chấm.

Phân bổ QC theo người giữ task hiện tại. Mỗi người lọc `qc.csv` theo lô của mình và chỉ điền reviewer, code, level sau khi kiểm box.

| Người giữ task | Lô | Job CVAT | Số box QC |
| --- | --- | --- | ---: |
| P1 | lo1, lo2 | 8, 9 | 19 |
| P2 | lo3 | 10 | 9 |
| P3 | lo4 bản sửa | 15 | 12 |
| P4 | lo5 | 12 | 10 |
| P5 | lo6 | 13 | 10 |

[Kiểm tự động trên CVAT](qc_cvat_automated.md) đã ghép đủ 60/60 box mẫu ban đầu với cuboid thật trên máy chủ. Có 18 box cần ưu tiên kiểm, gồm 17 cờ E2 và một cờ E3. Bảng ghi ID shape của phiên bản gốc; sau khi sửa lo4, mẫu đã được rút lại trên tệp mới.

### Đối chiếu nhãn Day 24 v1

So pre-label của sáu lô với năm snapshot `r2_L1_K2.csv` đến `r2_L5_K2.csv` của Day 24 trên đúng 30 frame, trong bán kính 50 m. Dùng cách ghép một–một theo BEV IoU ≥ 0,50 và ngưỡng tính công sửa của `prelabel.py`. Day 24 v1 là mốc đối chiếu đã qua hai vòng kiểm và vẫn có lỗi ghi nhận ở QC5.

| Lô | Giữ | Sửa | Xóa | Thêm | Công sửa | Công sau phép dịch thử |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| lo1 | 21 | 21 | 18 | 7 | 22,9 | — |
| lo2 | 27 | 10 | 15 | 12 | 21,5 | — |
| lo3 | 33 | 15 | 19 | 14 | 27,2 | 27,2 |
| lo4 | 31 | 35 | 14 | 14 | 35,7 | — |
| lo5 | 31 | 24 | 14 | 8 | 24,2 | — |
| lo6 | 24 | 9 | 14 | 14 | 22,7 | 22,7 |
| **Tổng** | **167** | **114** | **94** | **69** | **154,2** | |

Hai phép dịch thử giữ nguyên công sửa theo Day 24 v1. Kết hợp với số đo từng box xấu đi, nhóm giữ pre-label gốc làm phiên bản đang kiểm và không đưa hai bản thử vào bài nộp.

Trong 60 box QC, 28 box ghép được và trong dung sai, 19 box ghép được nhưng vượt ít nhất một ngưỡng sửa, 13 box không có cặp đạt ngưỡng IoU. [Đối chiếu theo từng box](qc_day24_reference.md) dùng để ưu tiên kiểm và giữ nguyên phần chấm trong `qc.csv` cho người xem CVAT điền.

Đã xác nhận và sửa riêng `lo4/s05f44/p3` bằng đối chiếu với nhãn Day 24 v1. Box Car ngắn hơn 0,714 m trước sửa; BEV IoU với box đã kiểm tăng từ 0,7931 lên 1,0000. Các box khác giữ nguyên. [Báo cáo chạy lại](../../ket-qua/batch_report_sau_sua.json) còn 85 cờ box và giữ hai cờ cấp lô ở lo3, lo6. Mẫu mới dùng `lo4_fixed.json` từ job 15, còn job 11 lưu bản gốc. Đã xác minh 60/60 box trong mẫu mới khớp duy nhất với cuboid CVAT ở các job hiện hành. Nhật ký ghi 0 lượt mở và còn 40 lượt. [Bảng quyết định nháp](../../ket-qua/decision.md) chờ chẩn đoán và kết quả QC thực tế.

## Bàn giao cho nhóm

| Vai | Việc có thể tiếp tục |
| --- | --- |
| P1 | Kiểm phần vật có thể bị bỏ sót trên T1 s02f15. Phân công người chấm mẫu QC seed BFTS. |
| P2 | Đọc báo cáo theo vòng trong TEAM.md, kiểm giả thuyết và ghi số liệu cho từng lô. |
| P3 | Điều phối task trên máy giữ lô và gom `audit_log.csv` cùng `fix_log.csv`. |
| P4 | Kiểm lo3/lo6, chỉ đưa phép sửa đã xác minh vào bài nộp, rồi chạy lại báo cáo trên sáu lô. |
| P5 | Hoàn thiện bảng lỗi model và viết ít nhất ba ticket có bằng chứng sau khi kiểm box. |

Mỗi người làm lô theo lịch trong [TEAM.md](../../TEAM.md), ghi mã vai và số liệu ngay khi kiểm. Các ID task/job ở trên thuộc máy đang giữ bộ sáu lô. Dùng máy giữ task hoặc nhận gói lô qua kênh riêng của nhóm để nhập trên máy được giao. Git chỉ có mã nguồn, nhật ký và số liệu nhãn.

| Lô | Frame Data-VF |
| --- | --- |
| lo1 | s01f03, s02f15, s03f38, s04f50, s05f38 |
| lo2 | s01f29, s02f24, s03f52, s04f59, s05f39 |
| lo3 | s01f32, s03f05, s04f05, s05f00, s05f43 |
| lo4 | s01f54, s03f07, s04f16, s05f03, s05f44 |
| lo5 | s01f55, s03f25, s04f18, s05f07, s05f50 |
| lo6 | s02f06, s03f34, s04f33, s05f17, s05f54 |

| Kiểm trước | Box theo số đo đáy trừ nền |
| --- | --- |
| lo3 | s01f32/p7 (−0,945 m), s05f00/p15 (+0,688 m), s04f05/p14 (−0,455 m) |
| lo6 | s03f34/p4 (+0,900 m), s05f54/p1 (+0,743 m), s02f06/p11 (+0,267 m) |

## Dàn ý năm slide phản biện

| Slide | Nội dung đã chuẩn bị | Cần bổ sung sau kiểm |
| --- | --- | --- |
| 1 · Lô và số liệu | 375 box trong 6 lô, 86 cờ box, hai cờ L-Z ở lo3 và lo6. | Lô được xác nhận và số box chứng minh. |
| 2 · Ngân sách | Kế hoạch 18 lượt điều tra, 12 lượt xác minh, 10 dự phòng. | Số đã mở theo lô và lý do đổi phân bổ nếu có. |
| 3 · Cảnh báo | Hai tín hiệu L-Z và ba ticket, kèm bảng 60 box đối chiếu Day 24 v1. | Cờ đúng, cờ nhầm, trường hợp script bỏ sót. |
| 4 · Quyết định | Phép thử lo3 và lo6 không giảm công sửa đối chiếu. | Quyết định từng lô, nguyên nhân có bằng chứng, điều người kiểm bỏ sót và lý do giữ hoặc đổi quyết định. |
| 5 · Bài học | Ở lo6, trung vị có dấu gần 0 hơn sau dịch nhưng trung vị độ lệch tuyệt đối tăng từ 0,267 lên 0,410 m. | Ví dụ từ lượt kiểm thực tế hoặc phản biện. |
