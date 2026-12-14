# Báo cáo nhóm · Day 27

## 1. Nhóm và phạm vi

TruongConNamDinh · K5/L2 · Nhánh A. Minh (P1, 2A202603129): ngưỡng, sequence 01, flags, Git và hold-out. Văn (P2, 2A202603058): sequence 02–03, nhật ký chung và báo cáo. Vũ (P3, 2A202603173): sequence 04, QC6, quyết định và slide. Chi tiết: [TEAM.md](../../TEAM.md).

Nhóm có 3 thành viên; TEAM.md ghi Coach đã cho phép theo xác nhận của Minh. Bộ kiểm tra cấu trúc vẫn yêu cầu 4–5 MSSV, cần đối chiếu ngoại lệ này với Coach; không tạo thành viên giả hoặc sửa bộ kiểm tra.

## 2. Ngưỡng và kết quả practice

Giữ bộ ngưỡng ở [thresholds.yaml](../../ket-qua/thresholds.yaml): calibration 0,5°, moving-only 6 px, xe chạy >1 m/s, size_cv 0,05 (luật drift so mức đổi với 2×size_cv), yaw 120°, tốc độ bước 50 m/s, hỗ trợ dưới 10 điểm trong ít nhất 3 frame. Nhóm đã khóa ngưỡng tại tag `lock-d27` (commit `5842f14`).

| Sequence | Số cờ | Kết quả đối chiếu | Hướng xử lý |
| --- | ---: | --- | --- |
| 01 | 2 | P1 xác nhận CVAT: calibration cam03 f8–19; size drift T3 f10–19 | Rework theo camera/track |
| 02 | 0 | CVAT Job 2, ba mẫu. T7/T9 chồng hình một phần và cách nhau 2,21 m dọc làn ở f5 | Release mẫu cam01, Hold riêng T7/T9 để rà |
| 03 | 4 | CVAT Job 3 xác nhận cam05 moving_only f0–9, T2 yaw_flip f6–9, T4/T6 đổi ID qua f11–12 | Rework theo camera và track |
| 04 | 2 | P3 xác nhận CVAT: T5 dài 9,50 m; T90 box ma f4–11 | Rework; rà thêm T8/T10 chồng lấn ngoài luật |

[Bảng kiểm](../../ket-qua/check_report.md) ghi nhận 8/8 cờ đúng trong mẫu. T4 và T6 là hai cờ cho một sự kiện. Không có nhãn chuẩn để tính recall. Nhóm giữ riêng nghi vấn chồng lấn ngoài bộ luật.

Đã ghép 5 lượt Minh, 11 lượt Văn và 5 lượt Vũ vào [audit_log.csv](../../ket-qua/audit_log.csv), tổng **21/30 lượt trước hold-out**. Phân bổ 01/02/03/04 = 5/3/8/5; không track nào quá 3, không sequence nào quá 10. Có 20 tuple ảnh khác nhau vì P1 ghi hai track trên cùng ảnh 01/f8/cam03; giữ 21 dòng nguồn và dự trù quỹ bảo thủ 21 lượt. Phiếu bàn giao của Văn: [PHIEU.csv](../../ket-qua/PHIEU.csv). Phiếu Vũ lưu riêng tại [vu_audit.csv](../../ket-qua/vu_audit.csv).

## 3. Kiểm chứng và bàn giao

Phiếu P2 gồm 11 mẫu offline được đối chiếu lại với ảnh và cuboid trên CVAT. Kết quả đo lại khớp van_measure.csv. Ảnh bị che một phần nên nhóm kiểm thêm vị trí hai tâm và góc yaw trong nhãn 3D. T2 đổi hướng 180° rồi quay lại, dù hình chiếu hộp đối xứng không thể hiện đầu xe.

[QC theo camera](../../ket-qua/qc6.csv) và [quyết định theo track](../../ket-qua/decision.md) ghi điều kiện kiểm lại. Mỗi cờ được tính một lần. [Bản trình bày](../../ket-qua/present.pdf) tổng hợp cả năm sequence.

## 4. Sequence 05

Ngày 14/12/2026, nhóm chạy hold-out đúng một lần sau khi đẩy tag `lock-d27`, dùng mã kiểm tra và ngưỡng lấy trực tiếp từ commit đã khóa. [Kết quả gốc](../../ket-qua/flags_holdout.csv) có ba cờ.

| Phạm vi | Frame | Luật | Giá trị đo | Ngưỡng |
|---|---|---|---:|---:|
| cam01 | 12–19 | calib_step | 0,75° | 0,5° |
| T3 | 14–15 | implied_speed | 95 m/s | 50 m/s |
| T8 | 14–15 | implied_speed | 91 m/s | 50 m/s |

Nhóm xác nhận **3/3 cờ**, tương ứng **hai sự cố**. Trên cam01, từ f11 sang f12, sai số tâm của T2 đỗ tăng từ 2,55 lên 19,33 px và T7 chạy tăng từ 2,82 lên 10,87 px. Hình chiếu cả hai cùng lệch trái trong khi hộp còn chứa 372 và 382 điểm LiDAR. Đề xuất hiệu chuẩn lại cam01 từ f12 (SNS).

Trên cam05, xe vàng xanh giữ vị trí gần như cố định nhưng đổi từ T3 sang T8. Trên cam03, xe tím dịch khoảng 0,65 m và đổi từ T8 sang T3. Đây là một lần tráo ID (LBL) tại f14–15. Đề xuất nối lại ID từ f15.

Ảnh và cuboid từ CVAT Job 4 được đối chiếu với tâm 3D và điểm LiDAR. Các mốc quan sát là f11, f12, f14 và f15. Khoảng cảnh báo lấy từ lần chạy duy nhất tại commit 6b4fd0e. Nhóm giữ nguyên tệp kết quả gốc, ghi xác nhận vào nhật ký và QC6. Tám lượt theo track trên sáu ảnh đưa tổng số lên **29/30**, còn một lượt.

Nhóm trực tiếp kiểm tra các cờ cảnh báo trên CVAT 3D, đối chiếu hình chiếu cuboid với ảnh camera và cụm điểm LiDAR. Các thành viên so sánh những frame trước và sau thời điểm phát sinh bất thường, kiểm tra tính liên tục của track ID, kích thước và hướng đối tượng. Kết quả được tổng hợp vào nhật ký kiểm định và phân loại nguyên nhân dựa trên số liệu đo được.