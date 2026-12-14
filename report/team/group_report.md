# Báo cáo nhóm · Day 27

## 1. Nhóm và phân công

TruongConNamDinh · K5/L2 · Nhánh A. Minh (P1, 2A202603129): ngưỡng, sequence 01, flags, Git và hold-out. Văn (P2, 2A202603058): sequence 02–03, nhật ký chung và báo cáo. Vũ (P3, 2A202603173): sequence 04, QC6, quyết định và slide. Chi tiết: [TEAM.md](../../TEAM.md).

Nhóm có 3 thành viên; TEAM.md ghi Coach đã cho phép theo xác nhận của Minh. Bộ kiểm tra cấu trúc vẫn yêu cầu 4–5 MSSV; Minh đối chiếu ngoại lệ này trước khóa. Không tạo thành viên giả hoặc sửa bộ kiểm tra.

## 2. Ngưỡng và kết quả practice

Giữ [thresholds.yaml](../../ket-qua/thresholds.yaml): calibration 0,5°, moving-only 6 px, xe chạy >1 m/s, size_cv 0,05 (drift so mức đổi với 2×size_cv), yaw 120°, tốc độ bước 50 m/s, hỗ trợ dưới 10 điểm ít nhất 3 frame. Ngưỡng **chưa khóa tag lock-d27**.

| Sequence | Cờ | Xác minh | Kết luận bàn giao |
| --- | ---: | --- | --- |
| 01 | 2 | P1 CVAT: calibration cam03 f8–19; size drift T3 f10–19 | Rework theo camera/track |
| 02 | 0 | P2 đã kiểm CVAT f5/cam01, f5/cam03, f15/cam05 và số đo toàn sequence | Đề nghị Release theo mẫu/bộ luật đã kiểm |
| 03 | 4 | P2 CVAT + dữ liệu gốc: moving_only cam05, yaw_flip T2, implied_speed T4/T6 | Rework; hai cờ tốc độ thuộc cùng một sự kiện tráo ID |
| 04 | 2 | P3 CVAT: T5 dài 9,50 m; T90 box ma f4–11 | Rework; rà thêm T8/T10 chồng lấn ngoài luật |

[check_report.md](../../ket-qua/check_report.md): precision trên mẫu đối chiếu 8/8; chưa có mẫu số lỗi chuẩn nên không báo recall. Với yaw_flip, xác nhận bước nhảy nhãn 180° trên xe gần đứng yên; ảnh mô phỏng đối xứng chưa xác định hướng đầu xe tuyệt đối. Không đồng nhất “hình hộp khớp ảnh” với “heading đúng”.

## 3. CVAT và ngân sách

Hai job của P2: [sequence 02](https://app.cvat.ai/tasks/2834431/jobs/4822519), [sequence 03](https://app.cvat.ai/tasks/2834434/jobs/4822522). Mỗi task 20 frame, ba camera, 10 track, cuboid nhập từ dữ liệu gốc. Quan sát và giới hạn ghi tại [cvat_review.md](../../ket-qua/cvat_review.md).

[audit_log.csv](../../ket-qua/audit_log.csv) ghép đúng 5 lượt Minh + 17 dòng Văn + 5 lượt Vũ = **27/30**, còn **3**. P2 gồm 11 mẫu ban đầu, xem lại 10 trên CVAT (không cộng thêm), và 6 ảnh ngữ cảnh mới được tính phí. Phân bổ 01/02/03/04 = **5/7/10/5**; tối đa 3 dòng/track, 10/sequence. Có 26 tuple ảnh khác nhau vì P1 ghi hai track trên cùng ảnh 01/f8/cam03; giữ đủ nguồn và dự trù bảo thủ 27.

Phiếu P2: [PHIEU.csv](../../ket-qua/PHIEU.csv); phiếu Vũ giữ nguyên: [vu_audit.csv](../../ket-qua/vu_audit.csv). Các bản sao lưu ba task cũ được tải và kiểm trước khi xóa theo xác nhận người dùng; dữ liệu gốc/ZIP/ảnh không đưa vào Git.

## 4. Hold-out và việc cần chốt

Chưa chạy sequence 05, chưa có flags_holdout.csv; không dùng dữ liệu hold-out để đo/chỉnh ngưỡng. Minh duyệt practice, xác nhận ngoại lệ nhóm 3 người, khóa tag lock-d27 rồi chạy đúng một lần. Chỉ còn **3 lượt ảnh** theo dự trù hiện tại.

`flags_03.csv` đã có 4 cờ checked=yes/correct=yes sau phiên CVAT; `flags_01.csv` có sẵn 2 cờ yes/yes; Minh còn cập nhật 2 cờ sequence 04 theo phiếu Vũ. `flags_review.csv` giữ nguồn và trạng thái.

Vũ nhận kết quả P2 để cập nhật qc6.csv/decision.md: 02 đề nghị Release; 03 chuyển các phạm vi lỗi từ Hold sang Rework. Tệp QC6/decision hiện còn trạng thái chờ từ phiên trước, cần đồng bộ trước nộp. QC6 cũng có enum chưa hợp lệ (`ok`, `calib_step`, `Pass`): chuẩn hóa sync_signature sang `co/khong/chua_kiem`, verdict sang `Release/Hold/Rework` theo ý nghĩa từng dòng. PDF hiện tại cần xuất lại sau khi nhận kết quả cuối và hold-out.

Điều kiện sửa: 03 cam05 f0–9 đo lại chênh chạy–đỗ ≤6 px sau xử lý đồng bộ; T2 f6–9 rà/sửa tính liên tục heading; T4/T6 nối lại ID từ f12 và đo lại toàn track ≤50 m/s mỗi bước. 01/04 giữ Rework và điều kiện trong phiếu P1/P3; T8/T10 là phát hiện ngoài luật, không cộng vào tử số precision.

## 5. Đóng góp và công cụ

Văn giữ đủ 10 lượt nguồn P1/P3, thực hiện đối chiếu số liệu và kiểm CVAT 02–03 với AI hỗ trợ theo yêu cầu trực tiếp của người dùng, hoàn thiện nhật ký, bảng đúng/sai, báo cáo nhóm và [báo cáo cá nhân](2A202603058_TranAnhVan.md). Báo cáo phân biệt thao tác AI hỗ trợ với thao tác sinh viên tự thực hiện. Không khai nhánh B/C hoặc điểm cộng tính năng CVAT khi chưa có sản phẩm.
