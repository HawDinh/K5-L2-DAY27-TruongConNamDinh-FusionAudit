# Bàn giao Văn → Minh và Vũ · 14/12/2026

Nội dung để người dùng gửi nhóm; chưa tự gửi tin nhắn qua ứng dụng.

> Anh Minh, Vũ ơi, em đã tạo task và kiểm xong CVAT online sequence 02–03 với AI hỗ trợ. Job 02: https://app.cvat.ai/tasks/2834431/jobs/4822519 ; Job 03: https://app.cvat.ai/tasks/2834434/jobs/4822522 .
>
> Seq02 không có cờ; đã kiểm đối chứng f5/cam01, f5/cam03, f15/cam05, đề nghị Release theo mẫu đã xem. Seq03 xác nhận 4 cờ: moving_only cam05 f0–9, yaw_flip T2 f6–9, implied_speed T4/T6 f11–12 (cùng sự kiện tráo ID), đề nghị Rework. Riêng T2 xác nhận bước nhảy nhãn yaw 180°; ảnh mô phỏng đối xứng chưa đủ kết luận hướng đầu xe tuyệt đối.
>
> Em đã ghép đủ 5 lượt anh Minh và 5 lượt Vũ, cập nhật PHIEU.csv, audit_log.csv, check_report.md, group_report.md và flags_03.csv (4 cờ yes/yes). Tính cả ảnh ngữ cảnh mới, quỹ dự trù 27/30, còn 3 lượt; seq03 đủ 10 lượt nên không mở tuple mới ở seq03 nữa.
>
> Anh Minh duyệt nhánh codex/van-sequence02-03, cập nhật 2 cờ seq04 theo phiếu Vũ, xác nhận ngoại lệ nhóm 3 người, rồi khóa ngưỡng và chạy seq05 đúng một lần. Nhờ anh giữ quỹ hold-out trong 3 lượt còn lại, gửi flags_holdout.csv để em cập nhật báo cáo.
>
> Vũ nhận kết quả mới để cập nhật QC6/decision: seq02 Release, các phạm vi lỗi seq03 Rework và điều kiện đo lại. Chuẩn hóa enum QC6 về co/khong/chua_kiem và Release/Hold/Rework, rồi xuất lại present.pdf sau kết quả hold-out nhé.

Nhánh: https://github.com/HawDinh/K5-L2-DAY27-TruongConNamDinh-FusionAudit/tree/codex/van-sequence02-03
