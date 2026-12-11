# Báo cáo cá nhân Day 25 · Phan Lê Hoàng Phúc

MSSV `2A202603180` · Vai `P2` · Nhóm BFTS

Phần này ghi các việc đã đối chiếu được từ hồ sơ nhóm và tách rõ những việc chưa thể xác nhận trên CVAT.

## Phần việc

Kế hoạch, mã lỗi và nguyên nhân gốc. Vòng 1 phụ trách lo3, vòng 2 phụ trách lo1–lo2, vòng 3 phụ trách lo6.

Đọc ngưỡng trong `audit_plan.md`, đối chiếu các số đo của lo3 với các lô khác và rà hai trường hợp độ lệch đáy–nền trái dấu. Theo lịch trong `TEAM.md`, P2 phụ trách lo3 ở vòng 1, lo1–lo2 ở vòng 2 và lo6 ở vòng 3.

## Bằng chứng đã có và trạng thái kiểm

Hồ sơ nhóm ghi lo3 có 9 Cyclist đo được nền, trung vị đáy trừ nền −0,317 m; hai ví dụ trái dấu là `s01f32/p7` (−0,945 m) và `s05f00/p15` (+0,688 m). Lo6 có các ví dụ `s05f54/p1` (+0,743 m) và `s02f06/p11` (+0,267 m). Đây là số liệu sàng lọc và chưa phải kết quả mở box của P2.

Trong phiên làm việc này, CVAT local truy cập được tại `http://localhost:8080`, nhưng danh sách task không có tên `D25` hoặc `lo3`; task #10 đang là `cp2_slice`, chỉ có 1 frame và 15 object, không khớp lo3 của nhóm (job 10, 5 frame, 67 box). Repo cũng không có thư mục `data/`. Vì vậy P2 đã kiểm thực tế **0 lượt audit và 0 box**, không thêm dòng `opened=Y` vào `ket-qua/audit_log.csv` và chưa chấm các dòng `lo3`, `lo1`, `lo2` hoặc `lo6` trong `ket-qua/qc.csv`.

## Nhật ký cá nhân

Đã rà các kết luận cần xác minh trong `TK-1.md` và `TK-3.md`: cờ L-Z ở lo3/lo6 có thể bị ảnh hưởng bởi nền ước lượng, nên chưa được suy ra thành lỗi cả lô chỉ từ kết quả script. Chưa có kết luận quan sát trực tiếp, box đổi ý sau khi xem hoặc lượt mở thực tế của P2 trong phiên này.

## Exit ticket

1. **Lỗi cả lô và lỗi một box.** Lỗi cả lô cần có dấu hiệu lặp trong một class và khác rõ so với các lô đối chiếu. Với lo3, số liệu hiện có là 9 Cyclist đo được nền và trung vị đáy trừ nền −0,317 m; cần mở các frame/box trong CVAT để kiểm nền thật trước khi kết luận.
2. **Giữ hay hoàn tác.** Phép dịch thử lo6 −0,333 m làm trung vị độ lệch tuyệt đối tăng từ 0,267 m lên 0,410 m, dù trung vị có dấu gần 0 hơn. Cần xem Side/Front ít nhất hai box khác sau sửa và ghi số đo trước–sau trước khi giữ phép sửa.
3. **QC và bằng chứng còn thiếu.** Chưa được tự ý chọn Hold hay điền `qc_shortfall` khi chưa mở đúng CVAT và chưa có kết quả QC. Việc còn chờ là kiểm các dòng được phân công, ghi `reviewer=P2`, `code`, `level`, `note` và báo P1 nếu phải rút lại mẫu sau thay đổi hình học.

## Việc còn chờ

- Quyền truy cập máy giữ task Day 25 đúng job lo3, lo1–lo2 và lo6; CVAT hiện tại chỉ có task khác bài lab.
- Gói dữ liệu cục bộ để đối chiếu LiDAR/Side/Front; riêng lo4 phải dùng job 15 nếu P2 được giao kiểm lại.
- Sau khi có quyền truy cập: mở các box ưu tiên trong ticket, ghi audit log, chấm QC và cập nhật P1 trước khi chốt quyết định.
