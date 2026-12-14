# Bảng đúng/sai của bộ kiểm tra · Day 27

Ngày tổng hợp: 14/12/2026 (GMT+7). Nhánh A; giữ nguyên `thresholds.yaml` và mã sáu luật. `yaw_flip` là đầu ra bổ sung của hàm `size_drift`, vì vậy cần một dòng riêng để không bỏ sót cờ.

## 1. Kết quả đối chiếu

| Luật đầu ra | Sequence | Cờ báo | Đã đối chiếu | Đúng theo bằng chứng hiện có | Sai | Precision trên mẫu đã đối chiếu | Nguồn |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | 1 | 1 | 0 | 1/1 = 100% | P1 CVAT |
| moving_only | 03 | 1 | 1 | 1 | 0 | 1/1 = 100% | P2 CVAT online + số đo gốc |
| size_plausible | 04 | 1 | 1 | 1 | 0 | 1/1 = 100% | P3 CVAT |
| size_drift | 01 | 1 | 1 | 1 | 0 | 1/1 = 100% | P1 CVAT |
| yaw_flip | 03 | 1 | 1 | 1 | 0 | 1/1 = 100% | P2 CVAT + số đo: xác nhận bất liên tục yaw; chưa kết luận hướng tuyệt đối |
| implied_speed | 03 | 2 | 2 | 2 | 0 | 2/2 = 100% | P2 CVAT online + số đo gốc |
| no_support | 04 | 1 | 1 | 1 | 0 | 1/1 = 100% | P3 CVAT |
| **Tổng** | **01–04** | **8** | **8** | **8** | **0** | **8/8 = 100%** | **4 cờ từ phiếu CVAT P1/P3; 4 cờ P2 kiểm CVAT + số đo** |

Đây là precision trên cờ đã chọn và đối chiếu, không phải tỷ lệ chính xác toàn bộ dữ liệu. Chưa có nhãn chuẩn, không suy ra recall. Hai cờ implied_speed là hai đầu ra nhưng cùng một sự kiện tráo ID T4/T6. T8/T10 sequence 04 là phát hiện ngoài luật do P3 báo, không cộng vào tử số precision. Không tính ba mẫu đối chứng sequence 02 là cờ đúng.

`flags_01.csv` có 2 cờ yes/yes; sau phiên CVAT online, `flags_03.csv` đã cập nhật 4 cờ checked=yes/correct=yes. Hai cờ `flags_04.csv` vẫn để Minh cập nhật từ phiếu CVAT P3. `flags_review.csv` giữ nguồn kiểm và trạng thái bàn giao cho đủ 8 cờ. Với yaw_flip, correct=yes xác nhận bước nhảy hướng nhãn, không xác nhận hướng đầu xe tuyệt đối.

## 2. Bốn cờ sequence 03

- **moving_only · cam05 · f0–9:** trung vị residual của xe đỗ 1,93 px; xe chạy 12,48 px. Trung vị chênh lệch tính riêng từng frame là 9,7 px > 6 px (khác với lấy 12,48 − 1,93). Mẫu T1 f0: 3,859 px, 361 điểm; T10 f1: 71,143 px, 392 điểm. Xe chạy lệch ảnh nhưng vẫn có LiDAR trong cuboid, xe đỗ tương đối khớp. Phù hợp lỗi đồng bộ `PRC`/`SNS`; chưa đo được độ trễ thời gian chính xác, không tự kết luận giá trị timestamp sai.
- **yaw_flip · T2 · f6–9:** yaw f5 = −180°, f6–9 = 0°, f10 = −180°; tốc độ trung vị 0,483 m/s. Residual ở f5/f6/f10 là 5,515/5,182/2,435 px, số điểm 385/383/359. Xác nhận nhãn quay đột ngột 180° trong khi vị trí gần cố định (`LBL`). Đã xem T2 trên CVAT tại f5/f6/f10, cả ảnh cam01 và các mặt chiếu 3D. Cuboid và ảnh mô phỏng đối xứng: độ khớp hình hộp không đủ xác định hướng đầu xe tuyệt đối. Cờ đúng về bất liên tục yaw; cần giữ hướng nhất quán theo mốc và rà quy ước heading khi sửa.
- **implied_speed · T4 · f11–12:** x đổi 23,0302 → 31,4759 m trong 0,1 s; tốc độ 84,46 m/s > 50 m/s.
- **implied_speed · T6 · f11–12:** x đổi 31,5363 → 23,0919 m trong 0,1 s; tốc độ 84,44 m/s. Hai track đổi vị trí qua cùng ranh giới frame, trong khi hộp vẫn bám hai xe đỗ trên ảnh và điểm LiDAR. Nguyên nhân phù hợp là tráo ID (`LBL`), không phải hai xe đỗ cùng tăng tốc. Sửa liên kết từ f12 trở đi rồi đo lại toàn track.

## 3. Sequence 02 đối chứng

Chạy lại đúng ngưỡng hiện tại: **0 cờ trên 10 track**. Ba lượt ảnh phủ đủ ba camera: f5 T2/cam01 (xe đỗ, 3,765 px, 356 điểm), f5 T7/cam03 (xe chạy, 4,756 px, 589 điểm), f15 T9/cam05 (xe chạy, 2,135 px, 479 điểm). Phần xe nhìn thấy khớp hình chiếu; chưa phát hiện lỗi trong mẫu.

| Camera | f0–9: đỗ / chạy (px) | f10–19: đỗ / chạy (px) |
| --- | --- | --- |
| cam01 | 1,794 / 2,842 | 1,670 / 1,776 |
| cam03 | 1,963 / 3,586 | 1,469 / 1,852 |
| cam05 | 1,961 / 3,598 | 2,167 / 2,150 |

Không chỉnh ngưỡng sau đối chứng. Đã xem lại cả ba mẫu f5/cam01, f5/cam03, f15/cam05 trên CVAT online. Đề nghị **Release** theo bộ kiểm tra và mẫu đã xem; Vũ cập nhật trạng thái trong QC6/decision. Không tuyên bố toàn sequence sạch chỉ từ ba mẫu ảnh.

## 4. Phân biệt calibration và đồng bộ

Sequence 01 cam03 từ f8: cả xe đỗ và xe chạy lệch (P1: T2 f8 15,79 px; T7 f8 23,64 px), phù hợp calibration `SNS`. Sequence 03 cam05 f0–9: xe đỗ 1,93 px, xe chạy 12,48 px, phù hợp đồng bộ. Các số này dùng cùng phép chiếu trong `scripts/day27_geometry.py`, cùng gate 120 px và tách xe chạy tại 1 m/s. Detection 2D mô phỏng và ghép gần nhất có thể gây nhập nhằng khi xe chồng nhau; không dùng residual một mình để kết luận ID hoặc hướng xe.

## 5. Nguồn, phương pháp và quỹ ảnh

- P1: giữ nguyên 5 dòng `minh_audit.csv`. P3: giữ nguyên nội dung 5 dòng phiếu đã gửi trong `vu_audit.csv`.
- P2: đối chiếu offline trước, sau đó tạo task 3D và xem lại trên CVAT online theo yêu cầu người dùng ngày 14/12/2026. Task 02: **2834431**, job **4822519**; task 03: **2834434**, job **4822522**. Mỗi task có 20 frame, 3 camera và 10 track, nhập 200 cuboid từ labels.json qua Datumaro 3D. Xem [cvat_review.md](cvat_review.md).
- `PHIEU.csv` có 17 dòng P2: 11 mẫu ban đầu (10 đã xem lại trên CVAT, 1 mẫu offline cam03 f11 bổ sung) và 6 ảnh ngữ cảnh mới trên CVAT. Các số đo `van_measure.csv` lấy từ dữ liệu gốc, không đọc ngược từ màn hình hoặc từ dữ liệu đã làm tròn khi nhập CVAT.
- `audit_log.csv` giữ 7 cột mẫu, tổng **27 dòng/30**, dự trù còn **3**. Phân bổ **01=5, 02=7, 03=10, 04=5**. Tối đa 3 dòng/track. Có 26 tuple ảnh khác nhau vì P1 ghi T2/T7 trên cùng ảnh 01/f8/cam03; giữ đủ phiếu nguồn và tính quỹ bảo thủ 27. Ảnh xem lại trong CVAT không thêm dòng, các ảnh ngữ cảnh mới được tính phí rõ ràng; sequence 03 đã chạm trần 10 lượt.
- AI hỗ trợ thao tác CVAT, đọc ảnh thực hành và tính toán theo yêu cầu trực tiếp của người dùng. Không khai người học đã tự thao tác. Không sửa cuboid để làm mất dấu lỗi. Dữ liệu gốc, ZIP và ảnh chụp không được commit.
- Không mở/đo/chạy checker cho sequence 05; chưa có tag `lock-d27`. Minh duyệt kết quả, xác nhận ngoại lệ nhóm 3 người, khóa ngưỡng rồi chạy hold-out đúng một lần; chỉ còn 3 lượt ảnh trong dự trù hiện tại.
