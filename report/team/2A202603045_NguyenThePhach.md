# Báo cáo cá nhân Day 25 · Nguyễn Thế Phách

MSSV `2A202603045` · Vai `P3` · Nhóm BFTS

Bản nháp theo phân công. Thành viên bổ sung phần đã trực tiếp làm và tự xác nhận trước khi nộp.

## Phần việc

CVAT, máy chung và nhật ký. Vòng 1 phụ trách lo4, vòng 2 phụ trách lo3, vòng 3 phụ trách lo1–lo2.

Lo3 có hai box ưu tiên s01f32/p7 và s05f00/p15. Ghi opened=Y và kết quả thực tế theo từng lượt.

## Nhật ký cá nhân

Ghi kết luận, dấu hiệu quan sát và việc cần kiểm cho T1 và ba vòng T4. Ghi một cờ script có thể nhầm, một box đổi ý sau khi xem và một điều còn phân vân sau phản biện.

## Exit ticket

1. **Lỗi cả lô và lỗi một box.** Lỗi cả lô là dấu hiệu lặp trong một class và khác rõ so với các lô đối chiếu. Ví dụ đang kiểm là L-Z ở lo3: 9 Cyclist có nền ước lượng, trung vị đáy trừ nền −0,317 m so với +0,036 m ở các lô đối chiếu. Kết luận cá nhân cần ghi thêm box đã xem.
2. **Giữ hay hoàn tác.** Khi thử dịch lo6 −0,333 m, trung vị độ lệch tuyệt đối tăng từ 0,267 m lên 0,410 m, dù trung vị có dấu gần 0 hơn. Cần xem Side/Front ít nhất hai box khác sau sửa, kiểm xem đáy sát nền thật và box còn ôm vật. Bổ sung ví dụ từ lượt kiểm của mình.
3. **Chỉ còn 7 box QC.** Xem hết 7 box, chọn Hold và ghi lý do vào `qc_shortfall` trong `diagnosis.json`. Giữ Hold đến khi nộp.
