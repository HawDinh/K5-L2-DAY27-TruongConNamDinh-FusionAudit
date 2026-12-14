# Bảng đúng/sai của bộ kiểm tra · Day 27

Ngày tổng hợp: 14/12/2026 (GMT+7). Nhánh A; giữ nguyên `thresholds.yaml` và mã sáu luật. `yaw_flip` là đầu ra bổ sung của hàm `size_drift`, vì vậy cần một dòng riêng để không bỏ sót cờ.

## 1. Kết quả đối chiếu

| Luật đầu ra | Sequence | Cờ báo | Đã đối chiếu | Đúng theo bằng chứng hiện có | Sai | Precision trên mẫu đã đối chiếu | Nguồn |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | 1 | 1 | 0 | 1/1 | P1 CVAT |
| moving_only | 03 | 1 | 1 | 1 | 0 | 1/1 | P2 và CVAT Job 3 |
| size_plausible | 04 | 1 | 1 | 1 | 0 | 1/1 | P3 CVAT |
| size_drift | 01 | 1 | 1 | 1 | 0 | 1/1 | P1 CVAT |
| yaw_flip | 03 | 1 | 1 | 1 | 0 | 1/1 | P2 và CVAT Job 3 |
| implied_speed | 03 | 2 | 2 | 2 | 0 | 2/2 | P2 và CVAT Job 3 |
| no_support | 04 | 1 | 1 | 1 | 0 | 1/1 | P3 CVAT |
| **Tổng** | **01–04** | **8** | **8** | **8** | **0** | **8/8** | 8 cờ đã kiểm |

Đây là precision trên cờ đã chọn và đối chiếu, không phải tỷ lệ chính xác toàn bộ dữ liệu. Chưa có nhãn chuẩn, không suy ra recall. Hai cờ implied_speed là hai đầu ra nhưng cùng một sự kiện tráo ID T4/T6. T8/T10 sequence 04 là phát hiện ngoài luật do P3 báo, không cộng vào tử số precision. Không tính ba mẫu đối chứng sequence 02 là cờ đúng.

Đã cập nhật checked=yes và correct=yes cho cả 8 cờ trong flags_01, flags_03 và flags_04. Sequence 02 không có cờ. Xem flags_review.csv để tra nguồn từng cờ.

## 2. Bốn cờ sequence 03

- **moving_only · cam05 · f0–9:** trung vị residual của xe đỗ 1,93 px; xe chạy 12,48 px. Trung vị chênh lệch tính riêng từng frame là 9,7 px > 6 px (khác với lấy 12,48 − 1,93). Mẫu T1 f0: 3,859 px, 361 điểm; T10 f1: 71,143 px, 392 điểm. Xe chạy lệch ảnh nhưng vẫn có LiDAR trong cuboid, xe đỗ tương đối khớp. Phù hợp lỗi đồng bộ `PRC`/`SNS`; chưa đo được độ trễ thời gian chính xác, không tự kết luận giá trị timestamp sai.
- **yaw_flip · T2 · f6–9:** yaw f5 = −180°, f6–9 = 0°, f10 = −180°; tốc độ trung vị 0,483 m/s. Residual ở f5/f6/f10 là 5,515/5,182/2,435 px, số điểm 385/383/359. Xác nhận nhãn quay đột ngột 180° trong khi vị trí gần cố định (`LBL`). Cuboid đối xứng qua phép quay 180°: độ khớp hình hộp không đủ chứng minh hướng đầu xe; CVAT xác nhận bước lật nhãn, ảnh không đủ phân biệt đầu và đuôi xe.
- **implied_speed · T4 · f11–12:** x đổi 23,0302 → 31,4759 m trong 0,1 s; tốc độ 84,46 m/s > 50 m/s.
- **implied_speed · T6 · f11–12:** x đổi 31,5363 → 23,0919 m trong 0,1 s; tốc độ 84,44 m/s. Hai track đổi vị trí qua cùng ranh giới frame, trong khi T6 bị che một phần trên ảnh. Tại f12, T6 trở về vị trí trước đó của T4. Nguyên nhân phù hợp là tráo ID (`LBL`), không phải hai xe đỗ cùng tăng tốc. Sửa liên kết từ f12 trở đi rồi đo lại toàn track.

## 3. Sequence 02 đối chứng

Chạy lại đúng ngưỡng hiện tại: **0 cờ trên 10 track**. Ba lượt ảnh phủ đủ ba camera: f5 T2/cam01 (xe đỗ, 3,765 px, 356 điểm), f5 T7/cam03 (xe chạy, 4,756 px, 589 điểm), f15 T9/cam05 (xe chạy, 2,135 px, 479 điểm). Hình chiếu T2 bám phần xe nhìn thấy. T7 và T9 che nhau một phần nên không thể xác nhận đầy đủ ranh giới từ một góc nhìn.

| Camera | f0–9: đỗ / chạy (px) | f10–19: đỗ / chạy (px) |
| --- | --- | --- |
| cam01 | 1,794 / 2,842 | 1,670 / 1,776 |
| cam03 | 1,963 / 3,586 | 1,469 / 1,852 |
| cam05 | 1,961 / 3,598 | 2,167 / 2,150 |

Giữ nguyên ngưỡng. Tại f5, hai tâm T7 và T9 có cùng y xấp xỉ −1,78 m và cách nhau 2,21 m theo trục x. Tại f15 khoảng cách dọc tăng lên 4,05 m. Giữ riêng hai track để rà chồng lấn, không tính là cờ tự động.

## 4. Phân biệt calibration và đồng bộ

Sequence 01 cam03 từ f8: cả xe đỗ và xe chạy lệch (P1: T2 f8 15,79 px; T7 f8 23,64 px), phù hợp calibration `SNS`. Sequence 03 cam05 f0–9: xe đỗ 1,93 px, xe chạy 12,48 px, phù hợp đồng bộ. Các số này dùng cùng phép chiếu trong `scripts/day27_geometry.py`, cùng gate 120 px và tách xe chạy tại 1 m/s. Detection 2D mô phỏng và ghép gần nhất có thể gây nhập nhằng khi xe chồng nhau; không dùng residual một mình để kết luận ID hoặc hướng xe.

## 5. Nguồn, phương pháp và quỹ ảnh

- P1: giữ nguyên 5 dòng `minh_audit.csv`.
- P3: giữ nguyên nội dung 5 dòng PHIEU.csv được gửi, lưu thành `vu_audit.csv`; cột correct được giữ trong phiếu nguồn.
- Phiếu P2 có 11 mẫu ban đầu và 6 ảnh ngữ cảnh. Bước kiểm chéo dùng đúng 11 mẫu đó từ CVAT Job 2 và 3. Hình chiếu dùng cuboid từ CVAT và calibration của từng frame. Đã chạy lại van_evidence.py để kiểm van_measure.csv. Ảnh thực hành không đưa vào Git.
Mỗi bộ sequence, frame và camera chỉ tính một lần theo README. [Nhật ký](audit_log.csv) có 32 ảnh khác nhau, gồm 26 ảnh kiểm chi tiết và 6 ảnh ngữ cảnh thu nhỏ. Nếu tính cả ảnh thu nhỏ, nhóm vượt 2 lượt so với ngân sách 30. Nếu Coach miễn 6 ảnh này, nhóm dùng 26/30 lượt. Nhóm chưa ghi nhận ngoại lệ cho ảnh thu nhỏ.

| Sequence | Kiểm chi tiết | Ảnh thu nhỏ mới | Tổng ảnh | Dòng theo track |
|---|---:|---:|---:|---:|
| 01 | 4 | 0 | 4 | 5 |
| 02 | 3 | 4 | 7 | 7 |
| 03 | 8 | 2 | 10 | 10 |
| 04 | 5 | 0 | 5 | 5 |
| 05 | 6 | 0 | 6 | 8 |
| Tổng | 26 | 6 | 32 | 35 |

[Chi tiết theo track](audit_by_track.csv) giữ cả 35 quan sát. Ba ảnh có hai track gồm 01/f8/cam03 và 05/f11–12/cam01. Trong nhật ký theo ảnh, cột track_id ghi track đầu tiên, còn reason và finding ghi cả hai. Tối đa 3 lượt cho mỗi track trong một sequence và 10 lượt cho mỗi sequence. Lượt làm quen 01/f0 không tính theo đề.
- Với T2, kiểm thêm yaw trong annotation. Với T4/T6, kiểm vị trí hai tâm tại f11 và f12. Các phiếu nguồn giữ nguyên người phụ trách, không ghi nhận Văn trực tiếp thao tác CVAT.

## 6. Đối chiếu [sequence 05](flags_holdout.csv) sau khi khóa ngưỡng

Nhóm xác nhận **3/3 cờ**, tương ứng **hai sự cố**. Trên cam01, từ f11 sang f12, sai số tâm của T2 đỗ tăng từ 2,55 lên 19,33 px và T7 chạy tăng từ 2,82 lên 10,87 px. Hình chiếu cả hai cùng lệch trái trong khi hộp còn chứa 372 và 382 điểm LiDAR. Đề xuất hiệu chuẩn lại cam01 từ f12 (SNS).

Trên cam05, xe vàng xanh giữ vị trí gần như cố định nhưng đổi từ T3 sang T8. Trên cam03, xe tím dịch khoảng 0,65 m và đổi từ T8 sang T3. Đây là một lần tráo ID (LBL) tại f14–15. Đề xuất nối lại ID từ f15.

Ảnh và cuboid từ CVAT Job 4 được đối chiếu với tâm 3D và điểm LiDAR. Các mốc quan sát là f11, f12, f14 và f15. Khoảng cảnh báo lấy từ lần chạy duy nhất tại commit 6b4fd0e. Nhóm giữ nguyên tệp kết quả gốc, ghi xác nhận vào nhật ký và QC6. Tám quan sát trên sáu ảnh đã tính trong bảng ngân sách ở mục 5.
