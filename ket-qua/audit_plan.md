# Kế hoạch kiểm định · BFTS

## 1. Giả thuyết và cách bác bỏ

| Giả thuyết áp dụng cho lo1–lo6 | Điều kiện bác bỏ dấu hiệu |
| --- | --- |
| H1 · L-Z, một class bị dịch độ cao | Trung vị đáy trừ nền có trị tuyệt đối ≤ 0,25 m hoặc chênh các lô đối chiếu ≤ 0,25 m |
| H2 · L-SIZE, một class bị co giãn | Cả ba tỷ số trung vị dài, rộng, cao so với các lô đối chiếu lệch dưới 15% |
| H3 · L-XY, một class bị dịch tâm cùng hướng | Vectơ trung vị từ tâm box đến tâm điểm có độ lớn ≤ 0,30 m hoặc lệch vectơ đối chiếu ≤ 0,30 m |
| H4 · L-YAW, Cyclist quay ngược | Tỷ lệ lệch hơn 135° so với Car gần nhất trong 8 m dưới 60% hoặc cao hơn các lô đối chiếu dưới 30 điểm phần trăm |

Chỉ xét box trong 50 m. Mỗi so sánh cần ít nhất 5 quan sát hữu dụng trong lô và 2 lô đối chiếu có ít nhất 5 quan sát hữu dụng mỗi lô. L-XY dùng box có ít nhất 20 điểm.

## 2. Chỉ số

Tính theo class và lô. Ghi trung vị từng kích thước và tỷ lệ đạt Bảng 4.3, trung vị đáy tuyệt đối và đáy trừ nền, trung vị độ lệch tâm 3D và vectơ XY, tỷ lệ Cyclist ngược hướng, tỷ lệ cờ E2/E3/E6, cùng số mẫu có thể đo.

## 3. Ngân sách 40 lượt

| Lô | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 2 | 7 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

Ưu tiên box có dấu hiệu rõ và box gần trung vị ở các frame khác nhau. Lô không có cờ lấy ít nhất một box ngẫu nhiên với seed BFTS khi đủ box. Mỗi lần mở ghi `opened=Y`. Dùng dự phòng để xác minh khi cần và ghi lý do nếu chuyển giữa các lô. QC T6 có đợt lấy mẫu riêng.

## 4. Xác minh và dừng

Nghi lỗi cả lô thì mở thêm tối đa 3 box để kiểm. Xem Side/Front với L-Z, xem biên vật và Bảng 4.3 với L-SIZE, xem BEV và kiểm ảnh để phân biệt sai tâm với LiDAR quét một mặt. L-YAW cần xác nhận đầu–đuôi trên camera ít nhất hai lượt. Giữ phép sửa khi dấu hiệu lặp trên class, số trước–sau cải thiện và ít nhất hai box khác đạt khi kiểm lại. Hoàn tác nếu kết quả xấu đi. Thiếu bằng chứng thì ghi rõ phần chưa kiểm để xét Hold.

## 5. Thay đổi sau khóa

Kế hoạch ban đầu lập trước khi có số đếm của gói chính thức.

- Thay đổi 11:09 (GMT+7) ngày 11/12: chuyển sang gói chính thức d25-lots-v1. Giữ ngân sách 40 lượt. L-SIZE thêm điều kiện có ít nhất hai chiều lệch cùng chiều từ 10%, tỷ lệ trong Bảng 4.3 không quá 10% và trung vị của các lô đối chiếu ít nhất 50%. Nhánh 15% vẫn giữ. Lý do là ngưỡng từng chiều bỏ sót Car lo4 dù 0/135 box nằm đồng thời trong cả ba khoảng.
