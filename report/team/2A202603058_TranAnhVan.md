# Báo cáo cá nhân — Trần Anh Văn · 2A202603058

## 1. Thông tin

- Họ tên: Trần Anh Văn
- MSSV: 2A202603058
- Email: 26ai.vanta3@vinuni.edu.vn
- Bí danh: P2. Phụ trách sequence 02–03, audit_log.csv, check_report.md và group_report.md.

## 2. Công việc và căn cứ

Giữ nguyên 5 lượt Minh và 5 lượt Vũ trong nhật ký chung. P2 có 17 dòng: 11 mẫu đo/ảnh ban đầu và 6 ảnh ngữ cảnh mới khi mở CVAT online. Đã xem lại 10/11 mẫu ban đầu trên CVAT; mẫu 03/f11/T6/cam03 giữ làm bằng chứng offline, còn T6 đã được đối chiếu trên cam01 f11–12. Tổng nhóm dự trù 27/30, còn 3 lượt; sequence 03 chạm trần 10 lượt. Xem lại cùng tuple không cộng thêm lượt.

CVAT local không chạy ở phiên đầu. Theo yêu cầu người dùng, AI hỗ trợ tạo hai task CVAT online, nhập cuboid gốc và kiểm tra trực tiếp qua giao diện, không sửa nhãn để che lỗi. Không khai sinh viên đã tự thao tác. [Job 02](https://app.cvat.ai/tasks/2834431/jobs/4822519), [Job 03](https://app.cvat.ai/tasks/2834434/jobs/4822522); mỗi task có 20 frame và 10 track, ba camera.

Giữ moving_px=6,0: sequence 02 không có cờ, residual đỗ/chạy theo camera/nửa sequence ở khoảng 1,469–3,598 px; sequence 03 cam05 f0–9 có chênh theo frame 9,7 px. Không tinh chỉnh theo sequence 05. Ngưỡng 50 m/s tách hai bước nhảy 84,46/84,44 m/s; yaw 120° bắt thay đổi 180° của T2.

### Kết quả kiểm

- **02:** đã xem CVAT f5/T2/cam01, f5/T7/cam03, f15/T9/cam05; phần xe nhìn thấy khớp hình chiếu. Checker toàn sequence không có cờ. Đề nghị Release theo mẫu và bộ luật, không chứng minh sạch mọi frame.
- **03 cam05 f0–9:** đã xem xe đỗ T1 f0 và xe chạy T10 f1. Đỗ tương đối khớp, chạy lệch; trung vị 1,93/12,48 px, phù hợp đồng bộ PRC/SNS; chưa xác định độ trễ cụ thể.
- **03 T2:** đã xem cam01 và mặt chiếu 3D f5/f6/f10, bật Cuboid orientation và chọn track 2. Dữ liệu gốc yaw −180°/0°/−180°, vị trí gần giữ nguyên. Cờ đúng về bất liên tục hướng nhãn; hộp/ảnh mô phỏng đối xứng không đủ xác định đầu xe tuyệt đối. Rà quy ước heading khi sửa.
- **03 T4/T6:** đã chọn từng track và mở DETAILS ở f11–12/cam01 để kiểm ID. T4 đổi chiều dài hiển thị 4,42→4,48 m, T6 đổi ngược; x T4 23,0302→31,4759 m và T6 31,5363→23,0919 m trong 0,1 s. Hai cờ implied_speed đúng, cùng sự kiện LBL tráo ID. Cần nối lại từ f12.

Điểm điều chỉnh giả thuyết: tốc độ trung vị T4/T6 chỉ 0,554/0,452 m/s có thể khiến bỏ sót. Kiểm bước f11–12 cho thấy hai vị trí đổi ID cùng lúc; CVAT xác minh thuộc tính track_id và kích thước đối tượng đổi ngược nhau. Vì vậy chuyển từ nghi một box nhảy tâm sang sự kiện tráo hai ID.

Phân biệt calibration/đồng bộ bằng xe đỗ và chạy cùng camera: calibration làm cả hai lệch (phiếu P1: 01 cam03); đồng bộ làm xe chạy lệch nhiều hơn đỗ (03 cam05). Residual dùng detection mô phỏng và đối sánh gần nhất; không dùng riêng nó để xác định ID hoặc hướng đầu xe.

## 3. Bằng chứng bàn giao

- [PHIEU.csv](../../ket-qua/PHIEU.csv): 17 dòng P2; các dòng ngữ cảnh không gán correct vì không phải kiểm một cờ.
- [van_measure.csv](../../ket-qua/van_measure.csv): 11 số đo từ dữ liệu gốc; tái lập bằng `python3 ket-qua/van_evidence.py --pack /đường/dẫn/day27_practice`.
- [audit_log.csv](../../ket-qua/audit_log.csv): 27 dòng, 7 cột chuẩn; P1 dòng 2–6, P2 dòng 7–23, P3 dòng 24–28.
- [cvat_review.md](../../ket-qua/cvat_review.md): task/job, phương pháp nhập, các quan sát và giới hạn.
- [check_report.md](../../ket-qua/check_report.md), [group_report.md](group_report.md), [ban-giao_P2.md](../../ket-qua/ban-giao_P2.md): kết luận, quỹ và nội dung gửi nhóm.
- `flags_03.csv` đã cập nhật 4 cờ yes/yes; Minh duyệt tổng thể và cập nhật sequence 04. Không khóa tag hoặc chạy hold-out thay Minh.

## 4. Exit ticket

1. **Xe đỗ khớp nhưng xe chạy lệch 10 px?** Nghi lệch đồng bộ thời gian ảnh/LiDAR. Mã PRC nếu ở quy trình timestamp/ghép frame, SNS nếu ở thời gian cảm biến; kiểm timestamp để phân định. Calibration thường làm cả xe đỗ lệch.
2. **Vì sao khóa ngưỡng trước sequence 05?** Giữ hold-out độc lập, tránh chỉnh ngưỡng theo kết quả kiểm tra. Commit/tag lock-d27 ghi đúng bộ ngưỡng dùng cho lần chạy duy nhất.
3. **Cờ implied_speed 80 m/s có thể do gì, mở ảnh nào?** Có thể tráo ID hoặc box nhảy vị trí. Chọn frame sau bước nhảy trên camera thấy cả hai xe, so frame trước đã có: nếu ID sang xe khác thì tráo ID; nếu vẫn một xe nhưng box lệch cụm điểm/thân xe thì nghi sai tâm box. Mỗi tuple mới phải ghi và nằm trong quỹ.
