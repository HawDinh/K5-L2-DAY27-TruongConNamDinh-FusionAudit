# Bảng đúng/sai của bộ kiểm tra · Day 27

Ngày tổng hợp: 14/12/2026 (GMT+7). Nhánh A; giữ nguyên `thresholds.yaml` và mã sáu luật. `yaw_flip` là đầu ra bổ sung của hàm `size_drift`, vì vậy cần một dòng riêng để không bỏ sót cờ.

## 1. Kết quả đối chiếu

| Luật đầu ra | Sequence | Cờ báo | Đã đối chiếu | Đúng theo bằng chứng hiện có | Sai | Precision trên mẫu đã đối chiếu | Nguồn |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | 1 | 1 | 0 | 1/1 = 100% | P1 CVAT |
| moving_only | 03 | 1 | 1 | 1 | 0 | 1/1 = 100% | P2 offline; cần duyệt CVAT |
| size_plausible | 04 | 1 | 1 | 1 | 0 | 1/1 = 100% | P3 CVAT |
| size_drift | 01 | 1 | 1 | 1 | 0 | 1/1 = 100% | P1 CVAT |
| yaw_flip | 03 | 1 | 1 | 1 | 0 | 1/1 = 100% | P2: xác nhận bất liên tục yaw; cần đối chiếu đầu xe CVAT |
| implied_speed | 03 | 2 | 2 | 2 | 0 | 2/2 = 100% | P2 offline; cần duyệt CVAT |
| no_support | 04 | 1 | 1 | 1 | 0 | 1/1 = 100% | P3 CVAT |
| **Tổng** | **01–04** | **8** | **8** | **8** | **0** | **8/8 = 100%** | **4 cờ CVAT do P1/P3 cung cấp; 4 cờ offline P2** |

Đây là precision trên cờ đã chọn và đối chiếu, không phải tỷ lệ chính xác toàn bộ dữ liệu. Chưa có nhãn chuẩn, không suy ra recall. Hai cờ implied_speed là hai đầu ra nhưng cùng một sự kiện tráo ID T4/T6. T8/T10 sequence 04 là phát hiện ngoài luật do P3 báo, không cộng vào tử số precision. Không tính ba mẫu đối chứng sequence 02 là cờ đúng.

`flags_01.csv` hiện có 2 cờ checked=yes/correct=yes. Sáu dòng trong `flags_03.csv` và `flags_04.csv` còn trống các cột này: Minh là người phụ trách cập nhật. `flags_review.csv` ghi kết quả đề nghị và nguồn kiểm cho đủ 8 cờ; không được hiểu 8/8 ở bảng trên là đã hoàn tất xác nhận CVAT hay đã cập nhật toàn bộ flags gốc.

## 2. Bốn cờ sequence 03

- **moving_only · cam05 · f0–9:** trung vị residual của xe đỗ 1,93 px; xe chạy 12,48 px. Trung vị chênh lệch tính riêng từng frame là 9,7 px > 6 px (khác với lấy 12,48 − 1,93). Mẫu T1 f0: 3,859 px, 361 điểm; T10 f1: 71,143 px, 392 điểm. Xe chạy lệch ảnh nhưng vẫn có LiDAR trong cuboid, xe đỗ tương đối khớp. Phù hợp lỗi đồng bộ `PRC`/`SNS`; chưa đo được độ trễ thời gian chính xác, không tự kết luận giá trị timestamp sai.
- **yaw_flip · T2 · f6–9:** yaw f5 = −180°, f6–9 = 0°, f10 = −180°; tốc độ trung vị 0,483 m/s. Residual ở f5/f6/f10 là 5,515/5,182/2,435 px, số điểm 385/383/359. Xác nhận nhãn quay đột ngột 180° trong khi vị trí gần cố định (`LBL`). Cuboid đối xứng qua phép quay 180°: độ khớp hình hộp không đủ chứng minh hướng đầu xe; cần người kiểm xác nhận hướng xe trên CVAT.
- **implied_speed · T4 · f11–12:** x đổi 23,0302 → 31,4759 m trong 0,1 s; tốc độ 84,46 m/s > 50 m/s.
- **implied_speed · T6 · f11–12:** x đổi 31,5363 → 23,0919 m trong 0,1 s; tốc độ 84,44 m/s. Hai track đổi vị trí qua cùng ranh giới frame, trong khi hộp vẫn bám hai xe đỗ trên ảnh và điểm LiDAR. Nguyên nhân phù hợp là tráo ID (`LBL`), không phải hai xe đỗ cùng tăng tốc. Sửa liên kết từ f12 trở đi rồi đo lại toàn track.

## 3. Sequence 02 đối chứng

Chạy lại đúng ngưỡng hiện tại: **0 cờ trên 10 track**. Ba lượt ảnh phủ đủ ba camera: f5 T2/cam01 (xe đỗ, 3,765 px, 356 điểm), f5 T7/cam03 (xe chạy, 4,756 px, 589 điểm), f15 T9/cam05 (xe chạy, 2,135 px, 479 điểm). Phần xe nhìn thấy khớp hình chiếu; chưa phát hiện lỗi trong mẫu.

| Camera | f0–9: đỗ / chạy (px) | f10–19: đỗ / chạy (px) |
| --- | --- | --- |
| cam01 | 1,794 / 2,842 | 1,670 / 1,776 |
| cam03 | 1,963 / 3,586 | 1,469 / 1,852 |
| cam05 | 1,961 / 3,598 | 2,167 / 2,150 |

Không chỉnh ngưỡng sau đối chứng. Đề nghị Release về mặt số liệu và mẫu offline; trạng thái bàn giao chính thức vẫn Hold cho đến khi được duyệt phương pháp offline hoặc kiểm lại CVAT. Không tuyên bố toàn sequence sạch chỉ từ ba mẫu ảnh.

## 4. Phân biệt calibration và đồng bộ

Sequence 01 cam03 từ f8: cả xe đỗ và xe chạy lệch (P1: T2 f8 15,79 px; T7 f8 23,64 px), phù hợp calibration `SNS`. Sequence 03 cam05 f0–9: xe đỗ 1,93 px, xe chạy 12,48 px, phù hợp đồng bộ. Các số này dùng cùng phép chiếu trong `scripts/day27_geometry.py`, cùng gate 120 px và tách xe chạy tại 1 m/s. Detection 2D mô phỏng và ghép gần nhất có thể gây nhập nhằng khi xe chồng nhau; không dùng residual một mình để kết luận ID hoặc hướng xe.

## 5. Nguồn, phương pháp và quỹ ảnh

- P1: giữ nguyên 5 dòng `minh_audit.csv`.
- P3: giữ nguyên nội dung 5 dòng PHIEU.csv được gửi, lưu thành `vu_audit.csv`; cột correct được giữ trong phiếu nguồn.
- P2: 11 lượt đối chiếu ảnh cục bộ, cuboid chiếu lại bằng mã hình học của đề và điểm LiDAR, ghi trong `PHIEU.csv`; bảng đo `van_measure.csv`. CVAT localhost:8080 không truy cập được tại thời điểm kiểm. Không ghi các lượt này là thao tác CVAT. Các giá trị points đã loại điểm mặt đường theo bộ kiểm tra.
- `audit_log.csv` dùng đúng 7 cột mẫu, nhập các phiếu một lần: 01=5, 02=3, 03=8, 04=5; tổng **21/30**, còn **9**. Mỗi track tối đa 3 lượt, mỗi sequence tối đa 10. 11 tuple ảnh P2 đều khác nhau. Toàn nhật ký có 20 tuple ảnh khác nhau: P1 ghi hai track T2/T7 trên cùng ảnh 01/f8/cam03; giữ đủ 5 dòng phiếu Minh theo yêu cầu và dự trù bảo thủ 21 lượt (không tự cộng thêm lượt cho ảnh xem lại); ảnh dựng/chụp và dữ liệu gốc chỉ nằm ngoài Git hoặc trong `local/`.
- AI hỗ trợ đo và đọc ảnh thực hành theo yêu cầu người dùng. Xác nhận Coach ghi sẵn trong TEAM.md chỉ nói sequence 01; chưa có bằng chứng mở rộng cho 02–03. Cần người học kiểm lại trên CVAT và xác nhận phương pháp được chấp nhận trước khóa; không coi kết quả AI là xác nhận cá nhân đã thao tác.
- Không mở, đo, chạy bộ kiểm tra hoặc điều chỉnh ngưỡng theo sequence 05. Chưa có tag `lock-d27`; phần khóa ngưỡng và hold-out bàn giao Minh.
