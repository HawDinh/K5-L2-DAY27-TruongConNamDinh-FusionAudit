# Quyết định kiểm định · Sequence 01–05

Mỗi cờ được tính một lần theo camera đối chiếu trong qc6.csv. Quyết định sửa nhãn chỉ áp dụng cho track và đoạn nêu dưới đây. Các cặp chồng hình nằm ngoài các cờ tự động.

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
| 05 cam01 f12–19 | 0,75° vượt 0,5°. Qua f11–12, sai số T2 tăng từ 2,55 lên 19,33 px và T7 từ 2,82 lên 10,87 px. Cả hai cùng lệch trái. | SNS | Rework | Hiệu chuẩn lại từ f12, kiểm cả xe đỗ và xe chạy đến f19, yêu cầu góc lệch dưới 0,5°. |
| 05 T3 và T8 qua f14–15 | T3 đạt 95 m/s và T8 đạt 91 m/s. Trên cam03 xe tím đổi từ T8 sang T3. Trên cam05 xe vàng xanh đổi từ T3 sang T8. | LBL | Rework | Nối lại từng ID từ f15 theo xe ở f14. Xác minh quỹ đạo liên tục và tốc độ bước ≤ 50 m/s. |

## Phạm vi quyết định

Trong 15 dòng QC có 10 Rework, 4 Hold và 1 Release. Hai dòng cam03 và cam05 của sequence 05 ghi nhận hai cờ của cùng một lần tráo ID. Chỉ sửa liên kết track ở đây. Lỗi hiệu chuẩn thuộc cam01. Các điều kiện trên dành cho bên sửa dữ liệu, nhóm giữ nguyên tập hold-out.
