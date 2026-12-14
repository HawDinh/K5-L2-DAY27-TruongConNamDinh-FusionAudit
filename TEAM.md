# Day 27 · TruongConNamDinh

K5 / L2 · Nhánh A · [K5-L2-DAY27-TruongConNamDinh-FusionAudit](https://github.com/HawDinh/K5-L2-DAY27-TruongConNamDinh-FusionAudit)

Nhóm 3 người đã được Coach cho phép theo xác nhận của Minh. Bộ kiểm tra gốc labkit yêu cầu tối thiểu 4 MSSV.

| STT | Họ tên | MSSV | Email | Bí danh | Sequence CVAT | Tệp và công việc phụ trách |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Đinh Hữu Minh | 2A202603129 | | P1 | 01 | T1, track_health, thresholds.yaml, flags, Git và hold-out |
| 2 | Trần Anh Văn | 2A202603058 | 26ai.vanta3@vinuni.edu.vn | P2 | 02, 03 | audit_log.csv, check_report.md và group_report.md |
| 3 | Tạ Xuân Anh Vũ | 2A202603173 | | P3 | 04 | qc6.csv, decision.md và present.pdf |

## Làm song song

1. Mỗi người tạo task trên máy mình theo bảng. Minh đo cả 4 sequence, Văn chuẩn bị bảng precision theo luật, Vũ dựng bảng QC và khung 5 slide. Mỗi người chỉ sửa báo cáo cá nhân của mình và các tệp được phân công.
2. Sau khi Minh xuất cờ, Văn chọn ít nhất 3 cờ mỗi luật hoặc tất cả nếu ít hơn. Dự kiến 5, 3, 8, 5 lượt cho 01–04, giữ 9 lượt cho hold-out. Văn duyệt điều chuyển trong giới hạn 10 lượt/sequence, 3 lượt/track và 30 lượt toàn nhóm.
3. Chủ task gửi Văn seq, frame, track_id, cam, reviewer, reason, finding và kết luận đúng/sai. Chỉ Văn ghi audit_log.csv. Chỉ Minh cập nhật checked và correct. Vũ nhận số liệu để chốt QC theo camera và sequence.
4. Minh kiểm tra checkpoint flags và đẩy tag lock-d27 trước khi chạy sequence_05 đúng một lần. Văn và Vũ cập nhật báo cáo và slide, mỗi người hoàn thiện exit ticket rồi tự nộp URL sau khi kiểm tra submit.

## Ghi nhận T1 · Sequence 01, frame 0

Trên cam01, hai track đều có điểm LiDAR bên trong cuboid và sai số tâm dưới 1 px so với detection 2D gần nhất.

- Track 1 (xe đỗ) có tốc độ trung vị 0,58 m/s, 371 điểm LiDAR sau lọc mặt đường và sai số tâm 0,96 px.
- Track 7 (xe chạy) có tốc độ trung vị 13,05 m/s, 380 điểm LiDAR sau lọc mặt đường và sai số tâm 0,78 px.

Trên ảnh cam01 của Job 1, hình chiếu T1 bám sát đường viền xe đỏ. T7 màu xanh bị xe tím che một phần, nhưng mép trái và phần nóc còn nhìn thấy khớp hình chiếu. Ở phần quan sát được, ảnh, cuboid và LiDAR nhất quán. Đây là lượt làm quen miễn phí. Xem [bảng đo](ket-qua/minh_measure.csv).

Theo xác nhận của Minh, Coach cho phép AI xem ảnh thực hành sequence 01. AI đối chiếu ảnh từ CVAT với cuboid chiếu lại bằng mã của đề, nhật ký calibration và điểm LiDAR. [Phiếu P1](ket-qua/minh_audit.csv) ghi 5 lượt có tính phí để Văn tổng hợp một lần vào nhật ký chung.

## Cập nhật P2 · 14/12/2026

Văn đã kiểm CVAT online sequence 02–03 với AI hỗ trợ theo yêu cầu người dùng; task 2834431/2834434, job 4822519/4822522. Phiếu P2 gồm 17 dòng (11 mẫu ban đầu và 6 ảnh ngữ cảnh mới); nhật ký chung giữ đủ 5 dòng Minh + 5 dòng Vũ, tổng dự trù 27/30, còn 3 lượt. Xem [biên bản CVAT](ket-qua/cvat_review.md) và [bàn giao P2](ket-qua/ban-giao_P2.md). Bốn cờ flags_03.csv đã cập nhật yes/yes; Minh duyệt trước khóa.
