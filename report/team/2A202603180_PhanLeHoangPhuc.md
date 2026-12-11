# Báo cáo cá nhân Day 25 · Phan Lê Hoàng Phúc

MSSV `2A202603180` · Vai `P2` · Nhóm BFTS

Bản nháp theo phân công. Thành viên bổ sung phần đã trực tiếp làm và tự xác nhận trước khi nộp.

## Phần việc

Kế hoạch, mã lỗi và nguyên nhân gốc. Vòng 1 phụ trách lo3, vòng 2 phụ trách lo1–lo2, vòng 3 phụ trách lo6.

Kiểm lo3 ở job 18. Trong vòng kiểm lo1–lo2, chú ý tâm Car lo2 lệch x trái dấu giữa các frame ở TK-3.

## Nhật ký cá nhân

Ghi kết luận, dấu hiệu quan sát và việc cần kiểm cho T1 và ba vòng T4. Ghi một cờ script có thể nhầm, một box đổi ý sau khi xem và một điều còn phân vân sau phản biện.

## Exit ticket

1. **Lỗi cả lô và lỗi một box.** Lỗi cả lô là dấu hiệu lặp trong một class và khác rõ so với các lô đối chiếu. Ví dụ đang kiểm là L-Z ở lo6 chính thức: 117 Car có nền ước lượng, trung vị đáy trừ nền +0,518 m so với +0,079 m ở các lô đối chiếu. Kết luận cá nhân cần ghi thêm box đã xem.
2. **Giữ hay hoàn tác.** Thử dz −0,44 m ở lo6 chính thức làm số cờ E2 giảm từ 135 xuống 71, cờ L-Z cấp lô vẫn còn. Cần xem Side/Front ít nhất hai box khác sau sửa, kiểm xem đáy sát nền thật và box còn ôm vật. Bổ sung ví dụ từ lượt kiểm của mình.
3. **Chỉ còn 7 box QC.** Xem hết 7 box, chọn Hold và ghi lý do vào `qc_shortfall` trong `diagnosis.json`. Giữ Hold đến khi nộp.
