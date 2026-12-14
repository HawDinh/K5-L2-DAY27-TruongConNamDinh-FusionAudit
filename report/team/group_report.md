# Báo cáo nhóm · Day 27

## 1. Nhóm và phạm vi

TruongConNamDinh · K5/L2 · Nhánh A. Minh (P1, 2A202603129): ngưỡng, sequence 01, flags, Git và hold-out. Văn (P2, 2A202603058): sequence 02–03, nhật ký chung và báo cáo. Vũ (P3, 2A202603173): sequence 04, QC6, quyết định và slide. Chi tiết: [TEAM.md](../../TEAM.md).

Nhóm có 3 thành viên; TEAM.md ghi Coach đã cho phép theo xác nhận của Minh. Bộ kiểm tra cấu trúc vẫn yêu cầu 4–5 MSSV, cần đối chiếu ngoại lệ này với Coach; không tạo thành viên giả hoặc sửa bộ kiểm tra.

## 2. Ngưỡng và kết quả practice

Giữ bộ ngưỡng ở [thresholds.yaml](../../ket-qua/thresholds.yaml): calibration 0,5°, moving-only 6 px, xe chạy >1 m/s, size_cv 0,05 (luật drift so mức đổi với 2×size_cv), yaw 120°, tốc độ bước 50 m/s, hỗ trợ dưới 10 điểm trong ít nhất 3 frame. Ngưỡng **chưa khóa tag lock-d27**.

| Sequence | Số cờ | Kết quả đối chiếu | Hướng xử lý |
| --- | ---: | --- | --- |
| 01 | 2 | P1 xác nhận CVAT: calibration cam03 f8–19; size drift T3 f10–19 | Rework theo camera/track |
| 02 | 0 | 3 mẫu ảnh offline trên cam01/03/05 không thấy bất thường; đo toàn sequence không phát sinh cờ | Đề nghị Release; Hold đến khi duyệt phương pháp hoặc kiểm CVAT |
| 03 | 4 | Offline: cam05 moving_only f0–9; T2 yaw_flip f6–9; T4/T6 cùng tráo ID f11–12 | Đề nghị Rework; chờ kiểm CVAT, đặc biệt hướng đầu T2 |
| 04 | 2 | P3 xác nhận CVAT: T5 dài 9,50 m; T90 box ma f4–11 | Rework; rà thêm T8/T10 chồng lấn ngoài luật |

[check_report.md](../../ket-qua/check_report.md) tách rõ 4 cờ có phiếu CVAT P1/P3 và 4 cờ có bằng chứng offline P2. Precision trên mẫu đối chiếu là 8/8; chưa phải precision xác nhận CVAT cho cả 8 cờ. Không có mẫu số lỗi chuẩn nên không báo recall. Hai cờ T4/T6 tương ứng một sự kiện tráo ID.

Đã ghép 5 lượt Minh, 11 lượt Văn và 5 lượt Vũ vào [audit_log.csv](../../ket-qua/audit_log.csv), tổng **21/30 lượt**, còn **9**. Phân bổ 01/02/03/04 = 5/3/8/5; không track nào quá 3, không sequence nào quá 10. Có 20 tuple ảnh khác nhau vì P1 ghi hai track trên cùng ảnh 01/f8/cam03; giữ 21 dòng nguồn và dự trù quỹ bảo thủ 21 lượt. Phiếu bàn giao của Văn: [PHIEU.csv](../../ket-qua/PHIEU.csv). Phiếu Vũ lưu riêng tại [vu_audit.csv](../../ket-qua/vu_audit.csv).

## 3. Sequence 05

Chưa chạy hold-out, chưa có `flags_holdout.csv`; không có kết quả nào để báo cáo. Thư mục sequence 05 được người dùng cung cấp nhưng không dùng trong phân tích này. Minh cần duyệt practice, khóa ngưỡng bằng tag `lock-d27`, rồi chạy đúng một lần. Văn cập nhật phần kết quả sau khi nhận tệp, không điền kết quả dự đoán thay dữ liệu đo.

## 4. Quyết định và bàn giao

Giữ quyết định chính thức trong [qc6.csv](../../ket-qua/qc6.csv) và [decision.md](../../ket-qua/decision.md) của Vũ: 02/03 còn Hold. Dữ liệu mới của P2 đủ để đề nghị các thay đổi sau sau khi duyệt:

- 02: Release có phạm vi theo mẫu, sau khi chấp nhận offline hoặc kiểm trực tiếp CVAT.
- 03 cam05 f0–9: xử lý đồng bộ (`PRC`/`SNS`), đo lại chênh lệch chạy–đỗ ≤6 px; chưa khẳng định độ trễ cụ thể.
- 03 T2 f6–9: rà heading với f5 và f10, sửa hướng nhãn (`LBL`) sau khi xác nhận đầu xe.
- 03 T4/T6: nối lại ID từ f12, đo lại toàn track để không còn bước >50 m/s. Hai cờ cùng một nguyên nhân.
- 01/04: giữ Rework theo phiếu P1/P3; P3 rà riêng T8/T10 và xác nhận sau sửa.

Minh nhận [flags_review.csv](../../ket-qua/flags_review.csv) để cập nhật 6 cờ còn trống trong flags_03/04; flags_01 đã có 2 cờ yes/yes, flags_02 chỉ có header đúng vì 0 cờ. Vũ nhận PHIEU/check_report để cập nhật QC6, decision và xuất lại present.pdf. PDF hiện tại chưa bao gồm kết quả offline mới của Văn hoặc hold-out; không dùng nó như bản cuối.

Trước khóa còn hai điểm cần giải quyết: duyệt CVAT/phương pháp kiểm cho 02–03 (và phạm vi AI được Coach cho phép), ngoại lệ nhóm 3 người. `qc6.csv` có sẵn các giá trị `ok`, `calib_step`, `Pass` không thuộc enum bộ kiểm tra; Vũ cần chuẩn hóa thành `co/khong/chua_kiem` và `Release/Hold/Rework` khi chốt. Không sửa các tệp thuộc người khác để tạo trạng thái hoàn tất giả.

## 5. Đóng góp và công cụ

Văn tổng hợp đủ 10 lượt P1/P3 không mất nội dung, bổ sung 11 lượt offline có bảng đo, đối chiếu cả 4 cờ sequence 03 và ba camera sequence 02, hoàn thiện hai báo cáo và [báo cáo cá nhân](2A202603058_TranAnhVan.md). AI hỗ trợ tính toán và đọc ảnh thực hành theo yêu cầu người dùng; cần người học kiểm lại kết quả và xác nhận quy định Coach trước khi nộp. Không thực hiện nhánh B/C hay khai báo điểm cộng CVAT khi chưa có sản phẩm tương ứng.
