# TK-3 · Tâm Car ở lo2 lệch khác dấu theo frame

- **Mã:** TK-3
- **Lô:** lo2 chính thức, job 17
- **Mức đề xuất:** chinh
- **Trạng thái:** chờ xác minh
- **Kiểu:** dấu hiệu L-XY
- **Hiện tượng:** Trung vị tâm điểm trừ tâm box theo x là −0,461 m trên 53 Car có đủ điểm, so với −0,124 m ở các lô đối chiếu.
- **Bằng chứng:** Trung vị theo frame biến thiên từ −0,941 m đến +0,658 m. Cần so hướng quét và biên vật.
- **Ví dụ:** s01f05/p6 (+0,658 m), s01f44/p29 (−0,941 m), s04f12/p19 (−0,675 m).
- **Tác động:** Dịch đồng loạt có thể làm xấu các frame lệch ngược dấu.
- **Đề nghị:** Kiểm tâm thật trên các frame trái dấu và đối chiếu đúng class. Lo2 thiếu pp_id nên định vị bằng frame và hình học.
- **Đã làm:** Sàng lọc các frame và giữ nguyên hình học trong tệp lô.
