# Ghi chú script · BFTS

- Cờ L-Z dùng trung vị đáy trừ nền, L-SIZE dùng tỷ số trung vị từng chiều, L-XY dùng vectơ lệch tâm cụm điểm, L-YAW dùng Cyclist đối chiếu Car. Ngưỡng và cỡ mẫu ghi trong kế hoạch. JSON giữ thống kê cả lô có và chưa có cờ.
- Chạy trên sáu lô Data-VF được 86 cờ box. Hai cờ L-Z cấp lô ở Cyclist của lo3 và lo6 đang chờ xác minh trong CVAT. Ở Day 24 vòng 1, E7 khớp 0/207 cờ vì LiDAR có thể quét dày một mặt xe. Nền E2 có thể rơi trên bó vỉa hoặc tán cây. Xác minh bằng BEV, Side/Front và nhiều frame.
- Day 24 vòng 1, E3 khớp 1/20 lỗi có thể đối chiếu. Bảng 4.3 có thể bỏ sót sai kích thước của từng vật. Camera cần để kiểm đầu–đuôi, vật bị che, class và vật chưa có box.
- Trung vị lô đối chiếu có thể bỏ sót vấn đề chung của model. Dùng chỉ số tuyệt đối và bằng chứng CVAT để đối chiếu trước khi kết luận.
