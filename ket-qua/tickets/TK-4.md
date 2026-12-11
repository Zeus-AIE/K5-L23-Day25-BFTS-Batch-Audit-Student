# TK-4 · Box ma (E6) trên cây xanh, lan can và xe ego ở lo5 (gây cờ giả L-Z)

- **Mã:** TK-4
- **Lô:** lo5
- **Mức:** chinh
- **Trạng thái:** đã xác minh trực quan (lỗi lẻ của model, không sửa cả lô)
- **Kiểu:** E6 (box ma lặp lại trên vật tĩnh/nền cao)
- **Hiện tượng:** Script gắn cờ `lo5:L-Z` trên `Pedestrian` (`n = 10`, `7/10` E2, trung vị `đáy − nền = +0,494 m`). Khi đối chiếu trực quan bằng camera và LiDAR, 3/3 Pedestrian cờ E2 đã mở đều là **thân cây trên dải phân cách cao** chứ không phải người đi bộ bị nâng cao độ. Trong mẫu QC 9 box của `lo5`, có thêm 5/9 box là box ma `E6` (1 box vẽ lên chính xe ego ở `r = 0,5 m`, 4 box vẽ lên bụi cây/hàng rào/tường tôn với điểm tin cậy thấp `0,20–0,43` hoặc trống).
- **Ví dụ:** Pedestrian cây: `s01f18/p21` (`cam01`, `+0,74 m`), `s01f40/p29` (`cam07`, `+0,45 m`), `s02f33/p18` (`cam05`, `+1,06 m`). Box ma trong QC `lo5`: `s01f40/p18` (xe ego, `r = 0,5 m`), `s01f40/p38` (bụi cây), `s02f33/p8` (hàng rào cây), `s02f33/p24` (bụi cây sau lan can), `s04f58/p17` (tường tôn/lan can).
- **Bằng chứng:** `ket-qua/audit_log.csv`, `ket-qua/qc.csv` (9 dòng `lo5` do `P4` chấm), `ket-qua/batch_report.json` và đối chiếu camera (`cam01`, `cam05`, `cam06`, `cam07`, `cam09`) + LiDAR BEV/Side/Front.
- **Tác động:** Gây cờ dương tính giả `lo5:L-Z` nếu chỉ đọc script, và làm tăng công xóa box ma trong giai đoạn hậu xử lý. Không phải lỗi biến đổi hình học cả lô (4/4 vật thể thật trong mẫu QC `s01f18/p6`, `s02f33/p29`, `s04f58/p2`, `s04f58/p9` đều `OK`).
- **Đề nghị:** Lọc ngưỡng `pp_score` và loại vùng thân xe ego (`r < 2,0 m`) ở bước hậu xử lý PointPillars; giữ nguyên hình học `lo5` (không dịch `dz` cả class) và đối chiếu tỷ lệ `E6` với các lô PointPillars khác khi chốt quyết định `Release`/`Rework` trong `decision.md`.
- **Đã làm:** Đã kiểm chứng trực quan 3 box audit Pedestrian và 9 box QC `lo5`, giữ nguyên pre-label gốc `lo5` để tránh phá hỏng các vật thể thật đang đúng.
