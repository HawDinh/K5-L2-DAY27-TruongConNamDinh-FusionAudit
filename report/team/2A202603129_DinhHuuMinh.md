# Báo cáo cá nhân — Đinh Hữu Minh · 2A202603129

## 1. Thông tin thành viên

- Họ tên: Đinh Hữu Minh
- MSSV: 2A202603129
- Bí danh & vai trò trong nhóm: P1 · CVAT 01 · T1, track_health, thresholds.yaml, flags, Git và hold-out

## 2. Phần việc của P1

Phần đo tự động gồm 41 track trên 4 sequence. Bộ kiểm tra phát hiện lần lượt 2, 0, 4 và 2 cờ. Phần kiểm ảnh của Minh tập trung vào hai cờ ở sequence 01. Đã xác nhận 2/2 cờ qua 5 lượt kiểm theo track, ngoài lượt làm quen ở frame 0.

### Chọn ngưỡng

Tốc độ trung vị của nhóm xe đỗ nằm trong khoảng 0–0,75 m/s. Xe chạy chậm nhất đạt 6,77 m/s. Ngưỡng 1 m/s nằm trong khoảng trống giữa hai nhóm. Với kích thước, các hệ số biến thiên khác 0 lần lượt là 0,0208, 0,021 và 0,1111. Chọn size_cv = 0,05 để tách trường hợp cuối. Luật size_drift trong mã so mức thay đổi với 2 × size_cv, tức 10% so với trung vị ba frame đầu.

### Hai cờ đã xác nhận

| Cờ | Quan sát từ số liệu | Kiểm tra trên CVAT |
|---|---|---|
| calib_step, cam03, frame 8–19 | Qua frame 7→8, sai số xe đỗ T2 tăng từ 0,79 lên 15,79 px. Xe chạy T7 tăng từ 3,03 lên 23,64 px. Trung vị camera tăng từ 2,97 lên 20,27 px. | Ở f7, hộp T2 khớp với cạnh trái xe. Tại f8, hộp của cả T2 và T7 đều lệch sang trái. T2 vẫn chứa 378 điểm. Đề xuất Rework riêng cam03 từ f8 (SNS). |
| size_drift, T3, frame 10–19 | Chiều dài tăng từ 4,352 lên 5,440 m, tương đương 25%. Số điểm LiDAR trong hộp giảm nhẹ từ 358 xuống 352. | Ở f9, hình chiếu bám hai đầu xe. Tại f10, hình chiếu trùm sang hai xe bên cạnh, trong khi cụm điểm vẫn dài 4,352 m. Đề xuất Rework T3 từ f10 (LBL). |

### Điều chỉnh giả thuyết

Nếu chỉ nhìn T7 ở frame 8, sai số 23,64 px có thể gợi ý lệch đồng bộ. Khi xét thêm xe đỗ T2 và nhật ký calibration, giả thuyết phù hợp hơn là lỗi hiệu chuẩn camera (SNS). Ma trận quay của cam03 thay đổi 0,90° ở frame 8. Giá trị 1,10° trong flags_01 là trung vị góc quy đổi từ sai số ảnh ở đoạn 8–19. Hai số đo mô tả hai đại lượng khác nhau.

Đối chứng tại sequence 03, cam05, frame 0–9 cho thấy xe đỗ chỉ lệch 1,93 px trong khi xe chạy lệch 12,48 px. Đây là dấu hiệu cần kiểm tra đồng bộ thời gian.

## 3. Bằng chứng và giới hạn

- [Ngưỡng và lý do](../../ket-qua/thresholds.yaml) và [hai cờ sequence 01](../../ket-qua/flags_01.csv).
- [Bảng số đo](../../ket-qua/minh_measure.csv) có thể tái tạo bằng `python scripts/minh_measure.py` tại gốc repo. Mỗi sai số là khoảng cách tới tâm detection gần nhất, có thể ghép nhầm xe khi hai đối tượng ở sát nhau.
- [Phiếu bàn giao P1](../../ket-qua/minh_audit.csv) ghi 5 lượt theo track. Precision trên mẫu sequence 01 là 1/1 cho calib_step và 1/1 cho size_drift. Khoảng lỗi do script xác định, ảnh chỉ được kiểm ở các mốc ghi trong phiếu.
- Theo xác nhận của Minh về quyền xem ảnh thực hành, AI lấy ảnh và cuboid của Job 1 qua CVAT API, dùng day27_geometry.py chiếu 8 đỉnh lên ảnh rồi so với đường viền nhìn thấy. Đối chứng độc lập bằng bước quay ngoại tham số và độ dài cụm điểm LiDAR. Độ dài này là khoảng phân vị 1–99% dọc trục xe trong cửa sổ cố định ±3,3 m quanh tâm, sau lọc mặt đường và giới hạn theo chiều rộng, chiều cao hộp.
- Kiểm sau sửa bằng cách đo lại cam03 ở frame 8–19 với ngưỡng 0,5° và kiểm T3 ở frame 10–19 với mức thay đổi kích thước tối đa 10% so với ba frame đầu. Giữ nguyên dữ liệu gốc để nhóm đối chiếu.
- Nhóm khóa ngưỡng tại lock-d27 và chạy sequence 05 một lần. AI hỗ trợ P1 kiểm 8 lượt qua CVAT Job 4, xác nhận cam01 lệch từ f12 và T3/T8 tráo ID qua f14–15. Xem [nhật ký chung](../../ket-qua/audit_log.csv).

## 4. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px.** Ưu tiên kiểm tra lệch thời gian giữa camera và LiDAR. Nếu timestamp bị ghép sai trong xử lý thì dùng PRC. Nếu hai cảm biến lệch đồng hồ thì dùng SNS. So thêm các xe có tốc độ khác nhau để kiểm tra độ lệch có tăng theo tốc độ không.
2. **Vì sao phải khóa ngưỡng trước sequence 05?** Khóa phiên bản bằng tag giúp tái lập phép đo và ngăn việc chọn lại ngưỡng theo kết quả của tập kiểm tra. Nhờ vậy kết quả phản ánh khả năng áp dụng cho dữ liệu mới.
3. **Cờ tốc độ 80 m/s.** Hai khả năng là tráo ID giữa hai xe hoặc đặt sai tâm cuboid trong một frame. Chọn frame đầu tiên sau bước nhảy, bật quỹ đạo và kiểm vị trí hộp so với xe và cụm điểm. Hộp bám đúng một xe khác trong khi hai quỹ đạo đổi chỗ gợi ý tráo ID. Hộp rời cụm điểm rồi trở lại ở frame kế tiếp gợi ý sai tâm.
