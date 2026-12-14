# Báo cáo cá nhân — Trần Anh Văn · 2A202603058

## 1. Thông tin

- Họ tên: Trần Anh Văn
- MSSV: 2A202603058
- Email: 26ai.vanta3@vinuni.edu.vn
- Bí danh: P2. Phụ trách sequence 02–03, audit_log.csv, check_report.md, group_report.md.

## 2. Công việc và căn cứ

Tổng hợp 5 lượt Minh và 5 lượt Vũ; thêm 11 lượt offline của P2 (3 ở sequence 02, 8 ở sequence 03). Nhật ký chung có 21 lượt, còn 9/30; kiểm số lượt theo track và sequence trước bàn giao. CVAT localhost:8080 không chạy khi thực hiện phần này, nên không khai đã thao tác CVAT. AI hỗ trợ chiếu cuboid lên ảnh thực hành và đo LiDAR; cần tự kiểm lại trong CVAT trước khi xác nhận phần thực hành và phạm vi Coach cho phép AI.

Giữ ngưỡng moving_px=6,0: sequence 02 không có cờ, residual đỗ/chạy theo camera và nửa sequence ở khoảng 1,469–3,598 px; sequence 03 cam05 f0–9 có chênh theo frame 9,7 px. Không tinh chỉnh theo sequence 05. Ngưỡng 50 m/s tách hai bước nhảy 84,46/84,44 m/s khỏi tốc độ trung vị xe chạy; ngưỡng yaw 120° bắt thay đổi 180° ở T2.

Đối chiếu 03/T4 f11–12/cam01: T4 đổi x=23,0302→31,4759 m trong 0,1 s, trong khi T6 đổi về vị trí cũ của T4. Hộp vẫn bám xe nhưng ID đổi, phù hợp LBL tráo ID. T2 f5/f6/f10 có yaw −180°/0°/−180° ở xe gần đứng yên; residual thấp vì hình hộp đối xứng, cần kiểm hướng đầu xe khi vào CVAT. Cam05 f0–9: đỗ 1,93 px, chạy 12,48 px, phù hợp đồng bộ PRC/SNS. Ba mẫu đối chứng sequence 02 không thấy lỗi trong phần nhìn thấy, không chứng minh sạch toàn sequence.

Điểm điều chỉnh giả thuyết: tốc độ trung vị T4/T6 chỉ 0,554/0,452 m/s có thể khiến bỏ sót lỗi. Đo bước riêng tại f11–12 cho thấy cả hai cùng đạt khoảng 84 m/s và đổi vị trí; vì vậy chuyển từ nghi nhảy vị trí một box sang giả thuyết tráo hai ID. Đây là diễn giải phân tích số liệu, không khai là trải nghiệm quan sát CVAT đã xảy ra.

Phân biệt calibration/đồng bộ bằng xe đỗ và xe chạy trên cùng camera: calibration làm cả hai lệch cùng lúc (P1 sequence 01 cam03); đồng bộ làm xe chạy lệch nhiều hơn xe đỗ (03 cam05). Residual dùng đối sánh gần nhất, cần kiểm ảnh và LiDAR để tránh ghép nhầm khi các xe chồng nhau.

## 3. Bằng chứng bàn giao

- [PHIEU.csv](../../ket-qua/PHIEU.csv): 11 dòng P2, ghi rõ offline và correct theo bằng chứng hiện có.
- [van_measure.csv](../../ket-qua/van_measure.csv): số đo từng mẫu; tái lập bằng `python3 ket-qua/van_evidence.py --pack /đường/dẫn/day27_practice`.
- [audit_log.csv](../../ket-qua/audit_log.csv): 21 dòng, giữ 7 cột chuẩn; P1 ở dòng 2–6, P2 dòng 7–17, P3 dòng 18–22.
- [check_report.md](../../ket-qua/check_report.md), [group_report.md](group_report.md): precision, đối chứng, hạn chế và bàn giao.
- [flags_review.csv](../../ket-qua/flags_review.csv): đề nghị kết quả để Minh cập nhật flags gốc. Không tự khóa tag hay chạy hold-out thay Minh.

## 4. Exit ticket

1. **Xe đỗ khớp nhưng xe chạy lệch 10 px?** Nghi lệch đồng bộ thời gian giữa ảnh và LiDAR. Mã PRC nếu ở quy trình timestamp/ghép frame, SNS nếu do thời gian cảm biến; cần kiểm timestamp để phân định. Calibration thường làm xe đỗ cũng lệch.
2. **Vì sao khóa ngưỡng trước sequence 05?** Giữ hold-out độc lập, tránh chỉnh ngưỡng theo kết quả kiểm tra. Commit/tag lock-d27 ghi lại chính xác bộ ngưỡng dùng cho lần chạy duy nhất.
3. **Cờ implied_speed 80 m/s có thể do gì, mở ảnh nào?** Có thể tráo ID hoặc box nhảy vị trí. Chọn frame ngay sau bước nhảy trên camera thấy rõ cả hai xe, so với frame trước đã có: nếu ID sang xe khác thì tráo ID; nếu ID vẫn gắn một xe nhưng box lệch khỏi xe và cụm điểm thì nghi sai tâm box. Mỗi tuple ảnh mới được ghi thêm một lượt trong ngân sách.
