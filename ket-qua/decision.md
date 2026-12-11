# Quyết định sáu lô · BFTS · Bản nháp

Seed QC `BFTS`. Lệnh rút mẫu là `python scripts/qc_sample.py draw data --group BFTS --fixed ket-qua --out ket-qua/qc.csv`. Mẫu hiện hành khớp sáu pre-label gốc và gồm 60 box. Chạy summary cho thấy 0 lượt QC đã hoàn thành. Cột trạng thái dưới đây phản ánh phần bằng chứng đang chờ kiểm.

| Lô | Cờ cấp lô trên bản hiện hành | Mẫu đã rút / đã chấm | Trạng thái |
| --- | --- | --- | --- |
| lo1 | Không có cờ cấp lô | 9 / 0 | Chờ audit và QC |
| lo2 | Không có cờ cấp lô | 10 / 0 | Chờ audit và QC |
| lo3 | L-Z, Cyclist; trung vị đáy trừ nền −0,317 m, n=9 | 9 / 0 | Chờ kiểm mặt đường và QC |
| lo4 | Không có cờ cấp lô; hai cờ E3 lẻ chờ kiểm | 12 / 0 | Chờ audit và QC |
| lo5 | Không có cờ cấp lô | 10 / 0 | Chờ audit và QC |
| lo6 | L-Z, Cyclist; trung vị đáy trừ nền +0,267 m, n=5 | 10 / 0 | Chờ kiểm mặt đường và QC |

Cả hai phép dịch thử đều giữ nguyên công sửa khi đối chiếu Day 24 v1, lần lượt 27,2 và 22,7. Nhóm hiện kiểm trên bản gốc. Ghi vào `diagnosis.json` sau khi có chẩn đoán, quyết định, số lượt mở và bằng chứng thực tế theo từng lô. Mỗi quyết định Hold hoặc Rework cần nguyên nhân gốc có căn cứ.

Theo hướng dẫn T6, nếu lô cuối có dưới 8 box đủ điều kiện, xem hết các box của lô, ghi `qc_shortfall` và giữ Hold đến lúc nộp. Nếu phiên bản lô thay đổi, rút lại mẫu trên phiên bản cuối trước khi chấm.
