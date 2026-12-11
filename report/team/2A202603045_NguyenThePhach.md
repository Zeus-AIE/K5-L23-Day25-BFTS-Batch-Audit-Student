# Báo cáo cá nhân Day 25 · Nguyễn Thế Phách

MSSV `2A202603045` · Vai `P3` · Nhóm BFTS

## Phần việc và trạng thái

P3 phụ trách CVAT/máy chung, nhật ký audit và sửa, theo dõi ngân sách. Theo lịch nhóm 5 người: vòng 1 lo4; vòng 2 lo3; vòng 3 lo1–lo2. QC được giao theo máy giữ task: 12 dòng lo4 trên job 15.

Đã cập nhật nhánh `main` fast-forward từ `origin/main` trước khi làm. Đã đọc TEAM.md, README.md, RULES.md, SUBMISSION.md và báo cáo nhóm. Repo cho biết lo4 đã sửa riêng `s05f44/p3`; bản dùng để kiểm là `lo4_fixed.json` trên job 15, còn job 11 giữ bản gốc. TK-2 vẫn ghi `s04f16/p16` cần xác minh.

Kiểm tra lại ngày 11/12/2026: nhánh P3 đã chứa commit mới nhất của `origin/main` sau khi fetch. Đã giải mã gói phát hành vào `data/`; `check_setup.py --data data --counts` qua cho cả sáu lô. Tuy nhiên, `data/lo4` có 6 frame, 170 box (`s02f06`, `s02f27`, `s03f52`, `s04f07`, `s04f27`, `s05f09`), không trùng 5 frame/80 box của lo4 BFTS ở job 15 (`s01f54`, `s03f07`, `s04f16`, `s05f03`, `s05f44`). CVAT nhóm `http://127.0.0.1:8088` từ máy này từ chối kết nối; CVAT cá nhân `http://localhost:8080` là 2.82.1, thấp hơn yêu cầu tối thiểu 2.83 và chỉ hiển thị task Day 24. Chưa mở được job 15 hoặc kiểm tra LiDAR, Side/Front và camera trên đúng dữ liệu. Nhật ký nhóm hiện có 0 lượt mở, còn 40 lượt theo các dòng đã ghi. P3 chưa mở box hoặc xác nhận trực quan.

Đã kiểm tra 12 dòng QC của lo4: tất cả còn trống kết quả review. Fingerprint hình học trong các dòng (`e8456ddeb7d49c9d3cc182320417e344730c3d6f9c415bd97592ee5fea6c7cbb`) khớp với `lo4_fixed.json` theo `labkit.qc_contract`; tuy nhiên fingerprint chỉ xác nhận phiên bản hình học, không thay thế việc xem box trong CVAT. Chưa điền reviewer/code/level/note vì chưa kiểm tra được các box.

| Phần | Công việc thực tế / trạng thái |
| --- | --- |
| T1 | Chưa có lượt kiểm T1 cá nhân trong phiên này; xem số liệu nhóm trong `ket-qua/prelabel_report.md`. |
| T4 vòng 1 · lo4 | Đọc TK-2 và đối chiếu với nhật ký sửa. Bản sàng lọc ban đầu có 9 cờ E2 và 2 cờ E3. `s04f16/p16` dài 3,224 m, có 160 điểm trong box và còn chờ kiểm biên xe ở job 15. Dùng `s05f44/p3` để xác minh bản sửa đã ghi trong repo: chiều dài 3,0525 → 3,7666 m, BEV IoU với Day 24 v1 tăng 0,7931 → 1,0000. |
| T4 vòng 2 · lo3 | Job 10, ưu tiên TK-1. Số đo sàng lọc cho `s01f32/p7` là −0,945 m và `s05f00/p15` là +0,688 m so với nền ước lượng. Kiểm nền tại hai ca trái dấu và dùng `s04f05/p14` (−0,455 m) làm ca bổ sung. Phép dịch +0,354 m còn ở bản thử vì làm 3/9 box xấu đi. |
| T4 vòng 3 · lo1–lo2 | Job 8 và 9. Báo cáo nhóm ghi cả hai lô chưa có cờ cấp lô hay bản sửa hiện hành. Nếu cần kiểm đối chứng, chọn `lo1/s01f03/p2` và `lo2/s01f29/p8` trong `flags.csv`. Hai lô có lần lượt 17 và 13 cờ E2 tự động. |
| QC · lo4 | Chưa chấm 12 dòng: `s01f54/p8`, `s03f07/p7`, `s04f16/p7`, `s04f16/p8`, `s04f16/p9`, `s04f16/p16`, `s05f03/p2`, `s05f03/p6`, `s05f03/p7`, `s05f03/p17`, `s05f44/p5`, `s05f44/p7`. Cần kiểm đúng bản job 15; không dùng kết quả ghép tự động để ghi `OK`. |
| Nhật ký | Không thêm dòng audit/fix vì không có thao tác mở hoặc sửa nào do P3 thực hiện. `fix_log.csv` hiện có bản ghi sửa `lo4/s05f44/p3` đã tồn tại trong repo, không phải thao tác của P3 trong phiên này. |

### Đối chiếu 12 box QC lo4 với Day 24 v1

Đọc trực tiếp năm snapshot `r2_L1_K2.csv` đến `r2_L5_K2.csv` của BFTS và so với `lo4_fixed.json`. Dùng phép ghép một–một của `scripts/prelabel.py` trên cùng frame, trong bán kính 50 m, với BEV IoU ≥ 0,50. Kết quả có 4 box trong dung sai, 6 box vượt dung sai và 2 box chưa ghép được. Đây là số liệu đối chiếu nhãn để xếp thứ tự mở box. QC chính thức cần kiểm trên job 15.

| Frame/box | ID Day 24 | BEV IoU | Đối chiếu hình học |
| --- | --- | ---: | --- |
| `s01f54/p8` | 4043 | 1,0000 | Trong dung sai |
| `s03f07/p7` | 63 | 1,0000 | Chiều cao thấp hơn 0,508 m |
| `s04f16/p7` | 2549 | 0,8895 | Chiều cao thấp hơn 0,424 m |
| `s04f16/p8` | 2550 | 0,8353 | Chiều dài lớn hơn 0,553 m |
| `s04f16/p9` | 2551 | 0,8683 | Trong dung sai |
| `s04f16/p16` | — | Tối đa 0,1691 | TK-2. Cần kiểm biên xe và che khuất |
| `s05f03/p2` | 2582 | 0,8503 | Chiều dài lớn hơn 0,253 m |
| `s05f03/p6` | 2586 | 0,7704 | Lệch yaw 178,6° và chênh cả ba kích thước |
| `s05f03/p7` | 2587 | 0,8395 | Chiều rộng nhỏ hơn 0,203 m |
| `s05f03/p17` | — | 0,0000 | Cần kiểm có Cyclist thật hay không |
| `s05f44/p5` | 4149 | 1,0000 | Trong dung sai |
| `s05f44/p7` | 4151 | 1,0000 | Trong dung sai |

Kiểm riêng box đã sửa `s05f44/p3` ngoài mẫu QC: khớp nhãn 4147 với BEV IoU 1,0000. Hai box đối chứng cùng frame `p5` và `p7` đều trong dung sai Day 24. Ba kết quả này là kiểm số học trên bản đã sửa và còn chờ kiểm trực quan.

### Cần tiếp tục khi có quyền truy cập máy CVAT

Đã mở gói phát hành Day 25 vào thư mục cục bộ. Lo4 trong gói có sáu frame `s02f06`, `s02f27`, `s03f52`, `s04f07`, `s04f27`, `s05f09`. Không frame nào trùng năm frame lo4 của BFTS (`s01f54`, `s03f07`, `s04f16`, `s05f03`, `s05f44`). Do đó 12 box QC vẫn cần bộ BFTS trên job 15, hoặc đúng dữ liệu 5 frame để dựng lại task với `lo4_fixed.json`.

Mở job 15 trên máy chạy CVAT và đối chiếu trực quan 12 box QC lo4, cùng các box audit ở các vòng được phân công. Với mỗi box audit thực sự mở, ghi đúng một dòng `reviewer=P3`, `opened=Y` trong `audit_log.csv`. Chỉ ghi lỗi hoặc OK sau khi xem bằng chứng. Nếu có thay đổi hình học, ghi phép sửa và số đo trước–sau vào `fix_log.csv`, kiểm lại ít nhất hai box khác, rồi báo P1 để thống nhất phiên bản và rút lại QC nếu cần.

## Exit ticket

Các câu dưới dùng số liệu đã có trong báo cáo nhóm; chúng không phải kết quả kiểm trực tiếp của P3 trong phiên này.

1. **Lỗi cả lô và lỗi một box:** lỗi cả lô lặp trên nhiều box cùng class và khác rõ lô đối chiếu; lỗi một box chỉ tác động một đối tượng. Báo cáo nhóm ghi dấu hiệu L-Z ở lo3: 9 Cyclist có nền đo được, trung vị đáy trừ nền `-0,317 m`, so với `+0,036 m` ở lô đối chiếu. Cần xác minh Side/Front và mặt đường trước khi kết luận.
2. **Giữ hay hoàn tác phép sửa:** theo phép thử nhóm ở lo6, dịch `dz=-0,333 m` làm trung vị độ lệch tuyệt đối tăng `0,267 → 0,410 m`, dù trung vị có dấu gần 0 hơn; nhóm hoàn tác phép thử. Muốn giữ sửa cần kiểm trực quan và kiểm ít nhất hai box khác trên phiên bản sau sửa.
3. **Chỉ còn 7 box đủ điều kiện QC:** xem hết 7 box, chọn Hold và ghi lý do vào `qc_shortfall` trong `diagnosis.json`; giữ Hold đến lúc nộp.
