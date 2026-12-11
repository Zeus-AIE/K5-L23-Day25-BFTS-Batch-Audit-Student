# TK-2 · Hai box Car ngắn ở lo4

- **Mã:** TK-2
- **Lô:** lo4
- **Mức đề xuất:** chinh
- **Trạng thái:** xác nhận một box bằng đối chiếu Day 24 v1; một box chờ xác minh
- **Kiểu:** E3
- **Hiện tượng:** 2/72 box Car có chiều dài dưới cận dưới 3,23 m sau dung sai của luật sàng lọc.
- **Ví dụ:** `s04f16/p16` dài 3,224 m, ở 18,35 m và có 160 điểm trong box. `s05f44/p3` dài 3,053 m, ở 44,64 m và có 57 điểm trong box.
- **Bằng chứng:** `flags.csv` và hai frame trên trong job 11. Với Day 24 v1, `s05f44/p3` khớp Car 4147 với IoU 0,793 và vẫn vượt dung sai chỉnh box. `s04f16/p16` không có cặp đạt IoU 0,50. Kiểm lại biên xe và tình trạng bị che bằng LiDAR và camera.
- **Tác động:** Nếu biên thực vượt box, hai nhãn Car có thể cắt mất đầu hoặc đuôi xe.
- **Đề nghị:** Ưu tiên xem ca 44,64 m và đối chiếu ca 18,35 m để phân biệt vật bị che với xe thực sự ngắn.
- **Đã làm:** Sửa riêng `s05f44/p3` trong `lo4_fixed.json` (job 15): chiều dài tăng từ 3,0525 lên 3,7666 m, IoU với Day 24 v1 tăng từ 0,7931 lên 1,0000. Đo trực tiếp LiDAR `Data-VF` xác nhận `s05f44/p3` ôm 74 điểm (tăng từ 57), trải điểm 3,32 × 1,61 × 1,36 m, 0 điểm thừa ở 2 đầu trong 1,2 m, đáy−nền +0,073 m. Với `s04f16/p16`, 160 điểm LiDAR chỉ trải 1,19 × 1,31 × 1,47 m và 0 điểm nối dài ở 2 đầu (nghi bị che hoặc sai class), vẫn chờ xác minh camera trên job 15.
