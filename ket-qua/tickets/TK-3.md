# TK-3 · Box Car ít điểm ở lo6

- **Mã:** TK-3
- **Lô:** lo6
- **Mức đề xuất:** chinh
- **Trạng thái:** chờ xác minh
- **Kiểu:** nghi E6
- **Hiện tượng:** 1/42 box Car có dưới 5 điểm bên trong.
- **Ví dụ:** `s02f06/p14` nằm ở 22,58 m và có 3 điểm LiDAR trong box.
- **Bằng chứng:** `flags.csv` và `s02f06/p14` trong job 13. Day 24 v1 không có cặp ghép đạt IoU 0,50. Đối chiếu camera và cụm điểm lân cận trước khi kết luận.
- **Tác động:** Nếu là box ma, lô có thêm một nhãn Car sai. Nếu xe bị che, bỏ box có thể tạo lỗi thiếu nhãn.
- **Đề nghị:** Xác nhận có vật thật, rồi kiểm che khuất hoặc lệch tâm trước khi giữ hay xóa.
- **Đã làm:** Đo số điểm và khoảng cách. Chờ xác minh trước khi thay đổi nhãn.
