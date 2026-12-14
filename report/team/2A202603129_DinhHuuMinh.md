# Báo cáo cá nhân — Đinh Hữu Minh · 2A202603129

## 1. Thông tin thành viên

- Họ tên: Đinh Hữu Minh
- MSSV: 2A202603129
- Email liên hệ chưa được cung cấp.
- Bí danh & vai trò trong nhóm: P1 · CVAT 01 · T1, track_health, thresholds.yaml, flags, Git và hold-out

## 2. Phần việc của P1

Phần đo tự động gồm 41 track trên 4 sequence. Bộ kiểm tra phát hiện lần lượt 2, 0, 4 và 2 cờ. Phần kiểm ảnh của Minh tập trung vào hai cờ ở sequence 01. Cả hai đang chờ kiểm chứng trực tiếp trên CVAT.

### Chọn ngưỡng

Tốc độ trung vị của nhóm xe đỗ nằm trong khoảng 0–0,75 m/s. Xe chạy chậm nhất đạt 6,77 m/s. Ngưỡng 1 m/s nằm trong khoảng trống giữa hai nhóm. Với kích thước, các hệ số biến thiên khác 0 lần lượt là 0,0208, 0,021 và 0,1111. Chọn size_cv = 0,05 để tách trường hợp cuối. Luật size_drift trong mã so mức thay đổi với 2 × size_cv, tức 10% so với trung vị ba frame đầu.

### Hai cờ cần xác minh

| Cờ | Quan sát từ số liệu | Kiểm tra trên CVAT |
|---|---|---|
| calib_step, cam03, frame 8–19 | Qua frame 7→8, sai số xe đỗ T2 tăng từ 0,79 lên 15,79 px. Xe chạy T7 tăng từ 3,03 lên 23,64 px. Trung vị camera tăng từ 2,97 lên 20,27 px. | So đường viền T2 trước và sau bước nhảy, đối chiếu T7 tại frame 8. |
| size_drift, T3, frame 10–19 | Chiều dài tăng từ 4,352 lên 5,440 m, tương đương 25%. Số điểm LiDAR trong hộp giảm nhẹ từ 358 xuống 352. | So hai đầu xe với hộp trên cam01, frame 9 và 10. Kiểm tra hộp có trùm thêm nền hay không. |

### Điều chỉnh giả thuyết

Nếu chỉ nhìn T7 ở frame 8, sai số 23,64 px có thể gợi ý lệch đồng bộ. Khi xét thêm xe đỗ T2 và nhật ký calibration, giả thuyết phù hợp hơn là lỗi hiệu chuẩn camera (SNS). Ma trận quay của cam03 thay đổi 0,90° ở frame 8. Giá trị 1,10° trong flags_01 là trung vị góc quy đổi từ sai số ảnh ở đoạn 8–19. Hai số đo mô tả hai đại lượng khác nhau.

Đối chứng tại sequence 03, cam05, frame 0–9 cho thấy xe đỗ chỉ lệch 1,93 px trong khi xe chạy lệch 12,48 px. Đây là dấu hiệu cần kiểm tra đồng bộ thời gian.

## 3. Bằng chứng và giới hạn

- [Ngưỡng và lý do](../../ket-qua/thresholds.yaml) và [hai cờ sequence 01](../../ket-qua/flags_01.csv).
- [Bảng số đo](../../ket-qua/minh_measure.csv) có thể tái tạo bằng `python scripts/minh_measure.py` tại gốc repo. Mỗi sai số là khoảng cách tới tâm detection gần nhất, có thể ghép nhầm xe khi hai đối tượng ở sát nhau.
- AI hỗ trợ phân tích mã và số liệu. Minh cần kiểm lại trên CVAT và chuyển quan sát cho Văn ghi nhật ký. Chưa dùng kết quả tự động để điền checked hoặc correct.
- Chưa khóa ngưỡng và chưa chạy sequence 05.

## 4. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px.** Ưu tiên kiểm tra lệch thời gian giữa camera và LiDAR. Nếu timestamp bị ghép sai trong xử lý thì dùng PRC. Nếu hai cảm biến lệch đồng hồ thì dùng SNS. So thêm các xe có tốc độ khác nhau để kiểm tra độ lệch có tăng theo tốc độ không.
2. **Vì sao phải khóa ngưỡng trước sequence 05?** Khóa phiên bản bằng tag giúp tái lập phép đo và ngăn việc chọn lại ngưỡng theo kết quả của tập kiểm tra. Nhờ vậy kết quả phản ánh khả năng áp dụng cho dữ liệu mới.
3. **Cờ tốc độ 80 m/s.** Hai khả năng là tráo ID giữa hai xe hoặc đặt sai tâm cuboid trong một frame. Chọn frame đầu tiên sau bước nhảy, bật quỹ đạo và kiểm vị trí hộp so với xe và cụm điểm. Hộp bám đúng một xe khác trong khi hai quỹ đạo đổi chỗ gợi ý tráo ID. Hộp rời cụm điểm rồi trở lại ở frame kế tiếp gợi ý sai tâm.
