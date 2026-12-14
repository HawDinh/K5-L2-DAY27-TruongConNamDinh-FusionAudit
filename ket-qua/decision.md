# Quyết định kiểm định · Day 27

Cập nhật kết quả đã xác minh CVAT cho **sequence 01** (Minh) và **sequence 04** (Vũ). Các đơn vị thuộc **sequence 02, 03** giữ ở `Hold` chờ bằng chứng xác minh từ Văn.

| Phạm vi (Đơn vị nhỏ nhất) | Bằng chứng | Mã gốc | Quyết định | Điều kiện mở / Pass lại |
| --- | --- | --- | --- | --- |
| 01 cam03 f8–19 | Lệch 1,10° > 0,5°; xe đỗ 18,71 px, chạy 20,53 px (Minh đã xác nhận) | `SNS` | **Rework** | Hiệu chỉnh calibration `cam03` từ f8 và đo lại góc lệch < 0,5° |
| 01 T3 f10–19 | Chiều dài tăng 25% (CV = 0,1111 > 0,05) (Minh đã xác nhận) | `LBL` | **Rework** | Sửa kích thước cuboid T3 từ f10–19 và kiểm lại CV ≤ 0,05 |
| 02 cả 3 camera | 0 cờ trên 10 track; sai số 1,60–3,06 px | — | **Hold** | Văn kiểm xe đỗ và chạy ở mẫu đối chứng (f5, f15) trước khi phát hành |
| 03 cam05 f0–9 | Chạy trừ đỗ 9,7 px (xe đỗ 1,93 vs xe chạy 12,48 px) | `PRC`/`SNS` | **Hold** | Văn kiểm CVAT/timestamp và xác nhận chênh lệch ≤ 6 px sau sửa |
| 03 T2 f6–9 | Yaw nhảy 180° (> 120°) | `LBL` | **Hold** | Văn đối chiếu đầu xe với f5 và f10 trên CVAT |
| 03 T4 và T6 f11–12 | Cả hai cùng implied_speed = 84 m/s (> 50 m/s) | `LBL` | **Hold** | Văn kiểm tráo ID, nối lại và đo tốc độ từng bước ≤ 50 m/s |
| 04 T5 f0–19 | Xe con (~4,5 m) nhưng cuboid kéo dài 9,50 m > trần 6,0 m (Vũ đã xác nhận `cam01`/`cam05`) | `LBL` | **Rework** | Thu gọn kích thước cuboid T5 đúng xe con và đo lại residual ≤ 6 px |
| 04 T90 f4–11 | 0 điểm LiDAR, không có xe thật trên ảnh (box ma, dù T7 tiến lên che khuất một phần) (Vũ đã xác nhận `cam01`) | `MDL`/`LBL` | **Rework** | Xóa box ma T90 khỏi `sequence_04` |
| 04 T8 & T10 f0–19 | Phát hiện thêm ngoài bộ luật: hai track chồng lấn trên cùng làn `y ≈ 1,8 m` (tâm cách 0,06 m ở f8, 0,40 m ở f10) | `LBL` | **Rework** | Rà và tách/gộp đúng đối tượng thực tế cho T8 và T10 |
