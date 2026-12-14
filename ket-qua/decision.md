# Quyết định kiểm định · Sequence 01–04

Mỗi cờ được tính một lần theo camera đối chiếu trong qc6.csv. Quyết định sửa nhãn chỉ áp dụng cho track và đoạn nêu dưới đây. Các cặp chồng hình nằm ngoài tám cờ tự động.

| Phạm vi | Bằng chứng | Mã gốc | Quyết định | Điều kiện bàn giao |
| --- | --- | --- | --- | --- |
| 01 cam03 f8–19 | Lệch 1,10° > 0,5°; xe đỗ 18,71 px, chạy 20,53 px (Minh đã xác nhận) | `SNS` | **Rework** | Hiệu chỉnh calibration `cam03` từ f8 và đo lại góc lệch < 0,5° |
| 01 T3 f10–19 | Chiều dài tăng 25% (CV = 0,1111 > 0,05) (Minh đã xác nhận) | `LBL` | **Rework** | Sửa kích thước cuboid T3 từ f10–19 và kiểm lại CV ≤ 0,05 |
| 01 cam05 | 0 lượt trên cam05 | Chưa kiểm | Hold | Đối chiếu sau khi sửa T3 |
| 02 cam01 | T2 f5 sai số 3,765 px, 356 điểm | — | Release | Giữ ngoại lệ T7/T9 bên dưới |
| 02 T7 và T9 | Khoảng cách dọc làn 2,21 m tại f5 và 4,05 m tại f15, xe che nhau trên cam03 và cam05 | Chưa rõ | Hold | Rà riêng hai quỹ đạo và biên xe, tránh kết luận nhãn trùng chỉ từ hình chiếu |
| 03 cam05 f0–9 | Trung vị chênh lệch theo frame 9,7 px, vượt 6 px | PRC hoặc SNS | Rework | Kiểm ghép timestamp và đồng hồ cảm biến, đo lại ≤ 6 px |
| 03 T2 f6–9 | Yaw đổi −180° sang 0° rồi trở lại −180° ở f10 | LBL | Rework | Xác minh hướng chuẩn theo track và loại bước lật bất thường |
| 03 T4 và T6 f11–12 | Hai ID đổi vị trí với tốc độ 84,46 và 84,44 m/s | LBL | Rework | Nối lại ID từ f12, đo tốc độ từng bước ≤ 50 m/s |
| 04 T5 f0–19 | Xe con (~4,5 m) nhưng cuboid kéo dài 9,50 m > trần 6,0 m (Vũ đã xác nhận `cam01`/`cam05`) | `LBL` | **Rework** | Thu gọn kích thước cuboid T5 đúng xe con và đo lại residual ≤ 6 px |
| 04 T90 f4–11 | 0 điểm LiDAR, không có xe thật trên ảnh (box ma, dù T7 tiến lên che khuất một phần) (Vũ đã xác nhận `cam01`) | `MDL`/`LBL` | **Rework** | Xóa box ma T90 khỏi `sequence_04` |
| 04 T8 và T10 | Tâm cách nhau khoảng 0,40 m dọc làn tại f10 | Chưa rõ | Hold | Rà dấu hiệu chồng lấn trước khi quyết định tách hoặc gộp |
| 04 cam03 | 0 lượt kiểm ảnh | Chưa kiểm | Hold | Đối chiếu sau khi sửa T5 và T90 |
