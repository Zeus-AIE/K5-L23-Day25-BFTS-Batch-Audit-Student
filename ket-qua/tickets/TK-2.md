# TK-2 · Kích thước Car đồng loạt nhỏ ở lo4

- **Mã:** TK-2
- **Lô:** lo4 chính thức, job 19
- **Mức đề xuất:** chinh
- **Trạng thái:** P3 đã kiểm ba ví dụ trên bản sao cục bộ task 58/job 61; chờ xác minh trên job chính thức 19.
- **Kiểu:** E3, dấu hiệu L-SIZE
- **Hiện tượng:** 0/135 box Car phù hợp cả ba chiều theo Bảng 4.3. Trung vị dài × rộng × cao là 3,540 × 1,486 × 1,274 m.
- **Bằng chứng:** Cỡ nhỏ lặp trên 6 frame. P3 mở ba ví dụ ở task 58/job 61 (bản sao cục bộ, không phải job 19): p6 = 3,423 × 1,547 × 1,333 m; p13 = 3,580 × 1,478 × 1,313 m; p20 = 3,657 × 1,459 × 1,534 m. Các số đo đều ngoài Bảng 4.3 Car; chưa xác nhận bằng camera trên job chính thức.
- **Ví dụ:** s02f06/p6 dài 3,423 m; s04f07/p13 dài 3,580 m; s05f09/p20 dài 3,657 m.
- **Tác động:** Kích thước nhỏ có thể bỏ phần đầu, đuôi và chiều cao của xe.
- **Đề nghị:** Đối chiếu kích thước thật và kiểm đáy trước khi áp dụng cùng hệ số cho cả class.
- **Đã làm:** Thử nhân 1,16 cho ba chiều Car và giữ đáy. Cờ E3 lô giảm 49 → 2, tỷ lệ Car trong Bảng 4.3 tăng từ 0% lên khoảng 53%.
- **Trạng thái sửa của P3:** Không chỉnh hình học; chưa có số đo trước–sau hoặc kiểm lại sau sửa. Giữ nguyên việc chọn bản cuối và rút lại QC cho P1.
