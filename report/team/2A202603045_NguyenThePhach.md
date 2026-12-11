# Báo cáo cá nhân Day 25 · Nguyễn Thế Phách

MSSV `2A202603045` · Vai `P3` · Nhóm BFTS

## Phần việc và trạng thái

P3 phụ trách CVAT/máy chung, nhật ký audit và sửa, theo dõi ngân sách. Theo lịch nhóm 5 người: vòng 1 lo4; vòng 2 lo3; vòng 3 lo1–lo2. QC được giao theo máy giữ task: 12 dòng lo4 trên job 15.

Đã cập nhật nhánh `main` fast-forward từ `origin/main` trước khi làm. Đã đọc TEAM.md, README.md, RULES.md, SUBMISSION.md và báo cáo nhóm. Repo cho biết lo4 đã sửa riêng `s05f44/p3`; bản dùng để kiểm là `lo4_fixed.json` trên job 15, còn job 11 giữ bản gốc. TK-2 vẫn ghi `s04f16/p16` cần xác minh.

Trong phiên làm việc này, thư mục `data/` và `local/` không có trên máy. Kết nối `http://127.0.0.1:8088` bị từ chối cả qua HTTP lẫn trình duyệt; vì vậy không truy cập được CVAT/job 15, LiDAR, Side/Front hoặc camera. Đây là giới hạn kết nối tới máy CVAT, chưa thể xác định vấn đề quyền đăng nhập. Không có lượt audit nào được mở hoặc xác nhận trực quan.

Đã kiểm tra 12 dòng QC của lo4: tất cả còn trống kết quả review. Fingerprint hình học trong các dòng (`e8456ddeb7d49c9d3cc182320417e344730c3d6f9c415bd97592ee5fea6c7cbb`) khớp với `lo4_fixed.json` theo `labkit.qc_contract`; tuy nhiên fingerprint chỉ xác nhận phiên bản hình học, không thay thế việc xem box trong CVAT. Chưa điền reviewer/code/level/note vì chưa kiểm tra được các box.

| Phần | Công việc thực tế / trạng thái |
| --- | --- |
| T1 | Chưa có lượt kiểm T1 cá nhân trong phiên này; xem số liệu nhóm trong `ket-qua/prelabel_report.md`. |
| T4 vòng 1 · lo4 | Chưa mở job 15. Ưu tiên ticket TK-2, nhất là `s04f16/p16`; không xem lại `s05f44/p3` như lỗi chưa sửa vì repo ghi box này đã được sửa. |
| T4 vòng 2 · lo3 | Chưa mở CVAT. Các box nhóm đề nghị ưu tiên là `s01f32/p7` và `s05f00/p15`; số đo trong báo cáo chỉ là sàng lọc, chưa phải xác nhận trực quan. |
| T4 vòng 3 · lo1–lo2 | Chưa mở CVAT; chưa có box nào được P3 xác minh. |
| QC · lo4 | Chưa chấm 12 dòng: `s01f54/p8`, `s03f07/p7`, `s04f16/p7`, `s04f16/p8`, `s04f16/p9`, `s04f16/p16`, `s05f03/p2`, `s05f03/p6`, `s05f03/p7`, `s05f03/p17`, `s05f44/p5`, `s05f44/p7`. Cần kiểm đúng bản job 15; không dùng kết quả ghép tự động để ghi `OK`. |
| Nhật ký | Không thêm dòng audit/fix vì không có thao tác mở hoặc sửa nào do P3 thực hiện. `fix_log.csv` hiện có bản ghi sửa `lo4/s05f44/p3` đã tồn tại trong repo, không phải thao tác của P3 trong phiên này. |

### Cần tiếp tục khi có quyền truy cập máy CVAT

Mở job 15 trên máy chạy CVAT và đối chiếu trực quan 12 box QC lo4, cùng các box audit ở các vòng được phân công. Với mỗi box audit thực sự mở, ghi đúng một dòng `reviewer=P3`, `opened=Y` trong `audit_log.csv`. Chỉ ghi lỗi hoặc OK sau khi xem bằng chứng. Nếu có thay đổi hình học, ghi phép sửa và số đo trước–sau vào `fix_log.csv`, kiểm lại ít nhất hai box khác, rồi báo P1 để thống nhất phiên bản và rút lại QC nếu cần.

## Exit ticket

Các câu dưới dùng số liệu đã có trong báo cáo nhóm; chúng không phải kết quả kiểm trực tiếp của P3 trong phiên này.

1. **Lỗi cả lô và lỗi một box:** lỗi cả lô lặp trên nhiều box cùng class và khác rõ lô đối chiếu; lỗi một box chỉ tác động một đối tượng. Báo cáo nhóm ghi dấu hiệu L-Z ở lo3: 9 Cyclist có nền đo được, trung vị đáy trừ nền `-0,317 m`, so với `+0,036 m` ở lô đối chiếu. Cần xác minh Side/Front và mặt đường trước khi kết luận.
2. **Giữ hay hoàn tác phép sửa:** theo phép thử nhóm ở lo6, dịch `dz=-0,333 m` làm trung vị độ lệch tuyệt đối tăng `0,267 → 0,410 m`, dù trung vị có dấu gần 0 hơn; nhóm hoàn tác phép thử. Muốn giữ sửa cần kiểm trực quan và kiểm ít nhất hai box khác trên phiên bản sau sửa.
3. **Chỉ còn 7 box đủ điều kiện QC:** xem hết 7 box, chọn Hold và ghi lý do vào `qc_shortfall` trong `diagnosis.json`; giữ Hold đến lúc nộp.
