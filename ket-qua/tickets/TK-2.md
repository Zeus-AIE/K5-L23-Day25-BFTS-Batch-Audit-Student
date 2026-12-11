# TK-2 · Hai box Car ngắn ở lo4

- **Mã:** TK-2
- **Lô:** lo4
- **Mức đề xuất:** chinh
- **Trạng thái:** chờ xác minh
- **Kiểu:** E3
- **Hiện tượng:** 2/72 box Car có chiều dài dưới cận dưới 3,23 m sau dung sai của luật sàng lọc.
- **Ví dụ:** `s04f16/p16` dài 3,224 m, ở 18,35 m và có 160 điểm trong box. `s05f44/p3` dài 3,053 m, ở 44,64 m và có 57 điểm trong box.
- **Bằng chứng:** `flags.csv` và hai frame trên trong job 11. Với Day 24 v1, `s05f44/p3` khớp Car 4147 với IoU 0,793 và vẫn vượt dung sai chỉnh box. `s04f16/p16` không có cặp đạt IoU 0,50. Kiểm lại biên xe và tình trạng bị che bằng LiDAR và camera.
- **Tác động:** Nếu biên thực vượt box, hai nhãn Car có thể cắt mất đầu hoặc đuôi xe.
- **Đề nghị:** Ưu tiên xem ca 44,64 m và đối chiếu ca 18,35 m để phân biệt vật bị che với xe thực sự ngắn.
- **Đã làm:** Đo chiều dài và số điểm. Chờ xác minh trước khi thay đổi nhãn.
