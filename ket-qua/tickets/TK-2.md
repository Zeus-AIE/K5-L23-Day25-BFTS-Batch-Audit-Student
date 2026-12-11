# TK-2 · Kích thước Car đồng loạt nhỏ ở lo4

- **Mã:** TK-2
- **Lô:** lo4 chính thức, job 19
- **Mức đề xuất:** chinh
- **Trạng thái:** chờ xác minh
- **Kiểu:** E3, dấu hiệu L-SIZE
- **Hiện tượng:** 0/135 box Car phù hợp cả ba chiều theo Bảng 4.3. Trung vị dài × rộng × cao là 3,540 × 1,486 × 1,274 m.
- **Bằng chứng:** Cỡ nhỏ lặp trên 6 frame. Kiểm biên xe và tình trạng bị che trong CVAT.
- **Ví dụ:** s02f06/p6 dài 3,423 m; s04f07/p13 dài 3,580 m; s05f09/p20 dài 3,657 m.
- **Tác động:** Kích thước nhỏ có thể bỏ phần đầu, đuôi và chiều cao của xe.
- **Đề nghị:** Đối chiếu kích thước thật và kiểm đáy trước khi áp dụng cùng hệ số cho cả class.
- **Đã làm:** Thử nhân 1,16 cho ba chiều Car và giữ đáy. Cờ E3 lô giảm 49 → 2, tỷ lệ Car trong Bảng 4.3 tăng từ 0% lên khoảng 53%.
