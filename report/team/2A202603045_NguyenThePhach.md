# Báo cáo cá nhân Day 25 · Nguyễn Thế Phách

MSSV `2A202603045` · Vai `P3` · Nhóm BFTS

## Phần việc và trạng thái

P3 phụ trách CVAT/máy chung, nhật ký audit và sửa, theo dõi ngân sách. Theo lịch nhóm 5 người: vòng 1 lo4; vòng 2 lo3; vòng 3 lo1–lo2. QC được giao theo máy giữ task: 12 dòng lo4 trên job 15.

Đã cập nhật nhánh `main` fast-forward từ `origin/main` trước khi làm. Đã đọc TEAM.md, README.md, RULES.md, SUBMISSION.md và báo cáo nhóm. Repo cho biết lo4 đã sửa riêng `s05f44/p3`; bản dùng để kiểm là `lo4_fixed.json` trên job 15, còn job 11 giữ bản gốc. TK-2 vẫn ghi `s04f16/p16` cần xác minh.

Kiểm tra lại ngày 11/12/2026: nhánh P3 đã chứa commit mới nhất của `origin/main` sau khi fetch. Workspace thiếu `data/` và `local/`. CVAT tại `http://localhost:8080` trả về phiên bản 2.82.1, trong khi báo cáo nhóm ghi máy giữ sáu lô chạy 2.84.0. API job 15 trả HTTP 401 khi chưa đăng nhập. Chưa xác định được job trên máy này có phải task BFTS hay tài khoản P3 có quyền xem. Cần một phiên đã đăng nhập trên đúng máy giữ task để mở LiDAR, Side/Front và camera. Nhật ký nhóm hiện có 0 lượt mở, còn 40 lượt theo các dòng đã ghi. P3 chưa mở box hoặc xác nhận trực quan.

Đã kiểm tra 12 dòng QC của lo4: tất cả còn trống kết quả review. Fingerprint hình học trong các dòng (`e8456ddeb7d49c9d3cc182320417e344730c3d6f9c415bd97592ee5fea6c7cbb`) khớp với `lo4_fixed.json` theo `labkit.qc_contract`; tuy nhiên fingerprint chỉ xác nhận phiên bản hình học, không thay thế việc xem box trong CVAT. Chưa điền reviewer/code/level/note vì chưa kiểm tra được các box.

| Phần | Công việc thực tế / trạng thái |
| --- | --- |
| T1 | Chưa có lượt kiểm T1 cá nhân trong phiên này; xem số liệu nhóm trong `ket-qua/prelabel_report.md`. |
| T4 vòng 1 · lo4 | Đọc TK-2 và đối chiếu với nhật ký sửa. Bản sàng lọc ban đầu có 9 cờ E2 và 2 cờ E3. `s04f16/p16` dài 3,224 m, có 160 điểm trong box và còn chờ kiểm biên xe ở job 15. Dùng `s05f44/p3` để xác minh bản sửa đã ghi trong repo: chiều dài 3,0525 → 3,7666 m, BEV IoU với Day 24 v1 tăng 0,7931 → 1,0000. |
| T4 vòng 2 · lo3 | Job 10, ưu tiên TK-1. Số đo sàng lọc cho `s01f32/p7` là −0,945 m và `s05f00/p15` là +0,688 m so với nền ước lượng. Kiểm nền tại hai ca trái dấu và dùng `s04f05/p14` (−0,455 m) làm ca bổ sung. Phép dịch +0,354 m còn ở bản thử vì làm 3/9 box xấu đi. |
| T4 vòng 3 · lo1–lo2 | Job 8 và 9. Báo cáo nhóm ghi cả hai lô chưa có cờ cấp lô hay bản sửa hiện hành. Nếu cần kiểm đối chứng, chọn `lo1/s01f03/p2` và `lo2/s01f29/p8` trong `flags.csv`. Hai lô có lần lượt 17 và 13 cờ E2 tự động. |
| QC · lo4 | Chưa chấm 12 dòng: `s01f54/p8`, `s03f07/p7`, `s04f16/p7`, `s04f16/p8`, `s04f16/p9`, `s04f16/p16`, `s05f03/p2`, `s05f03/p6`, `s05f03/p7`, `s05f03/p17`, `s05f44/p5`, `s05f44/p7`. Cần kiểm đúng bản job 15; không dùng kết quả ghép tự động để ghi `OK`. |
| Nhật ký | Không thêm dòng audit/fix vì không có thao tác mở hoặc sửa nào do P3 thực hiện. `fix_log.csv` hiện có bản ghi sửa `lo4/s05f44/p3` đã tồn tại trong repo, không phải thao tác của P3 trong phiên này. |

### Cần tiếp tục khi có quyền truy cập máy CVAT

Mở job 15 trên máy chạy CVAT và đối chiếu trực quan 12 box QC lo4, cùng các box audit ở các vòng được phân công. Với mỗi box audit thực sự mở, ghi đúng một dòng `reviewer=P3`, `opened=Y` trong `audit_log.csv`. Chỉ ghi lỗi hoặc OK sau khi xem bằng chứng. Nếu có thay đổi hình học, ghi phép sửa và số đo trước–sau vào `fix_log.csv`, kiểm lại ít nhất hai box khác, rồi báo P1 để thống nhất phiên bản và rút lại QC nếu cần.

## Exit ticket

Các câu dưới dùng số liệu đã có trong báo cáo nhóm; chúng không phải kết quả kiểm trực tiếp của P3 trong phiên này.

1. **Lỗi cả lô và lỗi một box:** lỗi cả lô lặp trên nhiều box cùng class và khác rõ lô đối chiếu; lỗi một box chỉ tác động một đối tượng. Báo cáo nhóm ghi dấu hiệu L-Z ở lo3: 9 Cyclist có nền đo được, trung vị đáy trừ nền `-0,317 m`, so với `+0,036 m` ở lô đối chiếu. Cần xác minh Side/Front và mặt đường trước khi kết luận.
2. **Giữ hay hoàn tác phép sửa:** theo phép thử nhóm ở lo6, dịch `dz=-0,333 m` làm trung vị độ lệch tuyệt đối tăng `0,267 → 0,410 m`, dù trung vị có dấu gần 0 hơn; nhóm hoàn tác phép thử. Muốn giữ sửa cần kiểm trực quan và kiểm ít nhất hai box khác trên phiên bản sau sửa.
3. **Chỉ còn 7 box đủ điều kiện QC:** xem hết 7 box, chọn Hold và ghi lý do vào `qc_shortfall` trong `diagnosis.json`; giữ Hold đến lúc nộp.
