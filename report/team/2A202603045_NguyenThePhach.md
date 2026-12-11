# Báo cáo cá nhân Day 25 · Nguyễn Thế Phách

MSSV `2A202603045` · Vai `P3` · Nhóm BFTS

Bản nháp theo phân công. Thành viên bổ sung phần đã trực tiếp làm và tự xác nhận trước khi nộp.

## Phần việc

CVAT, máy chung và nhật ký. Vòng 1 phụ trách lo4, vòng 2 phụ trách lo3, vòng 3 phụ trách lo1–lo2.

Lo4 chính thức ở job 19. Các ca lo3 và lo1–lo2 ở job 18, 16 và 17; ghi đúng lượt mở và nguồn gói.

## Nhật ký cá nhân

Ghi kết luận, dấu hiệu quan sát và việc cần kiểm cho T1 và ba vòng T4. Ghi một cờ script có thể nhầm, một box đổi ý sau khi xem và một điều còn phân vân sau phản biện.

## Exit ticket

1. **Lỗi cả lô và lỗi một box.** Lỗi cả lô là dấu hiệu lặp trong một class và khác rõ so với các lô đối chiếu. Ví dụ đang kiểm là L-Z ở lo6 chính thức: 117 Car có nền ước lượng, trung vị đáy trừ nền +0,518 m so với +0,079 m ở các lô đối chiếu. Kết luận cá nhân cần ghi thêm box đã xem.
2. **Giữ hay hoàn tác.** Thử dz −0,44 m ở lo6 chính thức làm số cờ E2 giảm từ 135 xuống 71, cờ L-Z cấp lô vẫn còn. Cần xem Side/Front ít nhất hai box khác sau sửa, kiểm xem đáy sát nền thật và box còn ôm vật. Bổ sung ví dụ từ lượt kiểm của mình.
3. **Chỉ còn 7 box QC.** Xem hết 7 box, chọn Hold và ghi lý do vào `qc_shortfall` trong `diagnosis.json`. Giữ Hold đến khi nộp.
