# Ghi chú script · BFTS · Gói d25-lots-v1

- Báo cáo chính thức đo 1.060 box trong 50 m. Có 516 cờ box gồm 400 E2, 66 E3 và 50 E6. Cờ cấp lô gồm L-SIZE/L-XY ở lo2, L-SIZE ở lo4 và L-Z ở lo5/lo6.
- Ngưỡng kích thước từng chiều ban đầu bỏ sót Car lo4. Cả ba trung vị đều nhỏ, và 0/135 box đạt đồng thời các khoảng dài, rộng, cao của Bảng 4.3. Thêm tiêu chí tỷ lệ đạt bảng và hai chiều lệch cùng dấu, ghi trong kế hoạch.
- Cảnh báo L-XY ở lo2 có độ lệch trục x đổi dấu theo frame. Cờ L-Z Pedestrian ở lo5 cũng có độ lệch trái dấu. Cả hai có thể do độ phủ điểm, nền hoặc khác biệt cảnh, cần kiểm trực quan trước khi áp dụng phép dịch.
- L-YAW cần đủ cặp Cyclist–Car trong 8 m. Lo2 chỉ có ba cặp, dưới ngưỡng. Cần camera để phân biệt quay đầu, đi ngược chiều hợp lệ và lỗi yaw.
- E6 sàng lọc theo mật độ điểm. E5, chi tiết che khuất và vật thật ở vùng LiDAR thưa cần xác minh qua ảnh. Day 24 từng cho thấy nền có thể dính tán cây và tâm điểm có thể lệch về phía cảm biến.
