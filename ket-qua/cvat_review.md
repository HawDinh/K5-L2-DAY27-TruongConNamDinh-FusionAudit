# Xác nhận kiểm tra CVAT online · P2 · 14/12/2026

## Task và dữ liệu

| Sequence | Task | Job | Nội dung |
| --- | --- | --- | --- |
| 02 | [2834431](https://app.cvat.ai/tasks/2834431) | [4822519](https://app.cvat.ai/tasks/2834431/jobs/4822519) | 20 frame 0–19, cam01/03/05, 10 cuboid track |
| 03 | [2834434](https://app.cvat.ai/tasks/2834434) | [4822522](https://app.cvat.ai/tasks/2834434/jobs/4822522) | 20 frame 0–19, cam01/03/05, 10 cuboid track |

ZIP tạo từ `Downloads/day27_practice/sequence_02` và `sequence_03` bằng `scripts/build_cvat_task.py`, không perturb calibration. Cuboid chuyển từ labels.json sang Datumaro 3D 1.0: position=[x,y,z], rotation=[0,0,yaw], scale=[l,w,h], thuộc tính track_id và keyframe theo từng frame; 200 cuboid/sequence. Nhập vào task mới trống. CVAT hiển thị 10 CUBOID TRACK, camera đủ ba tên và frame 0–19. Đã mở DETAILS xác minh thuộc tính track_id 4/6 và chiều dài đổi giữa 4,42/4,48 m qua f11–12. Số đo chuẩn báo cáo lấy từ dữ liệu gốc; không dùng giá trị làm tròn hiển thị trong CVAT để tính lại ngưỡng.

## Quan sát và kết luận

1. **02 / f5 / cam01 / T2:** phóng lớn camera, hộp khớp phần xe màu cam nhìn thấy. Số đo gốc residual 3,765 px, 356 điểm. **02 / f5 / cam03 / T7:** hộp khớp xe tím; residual 4,756 px, 589 điểm. **02 / f15 / cam05 / T9:** hộp khớp xe vàng; residual 2,135 px, 479 điểm. Không phát hiện lỗi ở ba mẫu; checker toàn sequence không phát sinh cờ. Đề nghị Release có phạm vi theo bộ luật/mẫu đã kiểm, không bảo đảm không có lỗi ở mọi frame.
2. **03 / cam05 / f0–1:** đã phóng lớn ảnh, so xe đỗ T1 với xe chạy T10 và các xe chạy khác. Xe đỗ tương đối khớp, xe chạy lệch hình chiếu; kết hợp trung vị toàn đoạn f0–9 (đỗ 1,93 px, chạy 12,48 px; chênh theo frame 9,7 px > 6) xác nhận `moving_only`. Đề nghị Rework đồng bộ PRC/SNS, chưa xác định độ trễ cụ thể hoặc khẳng định lỗi phần cứng.
3. **03 / T2 / f5, f6, f10 / cam01 và các mặt chiếu 3D:** đã bật Cuboid orientation, chọn track 2, xem footprint/điểm trong hộp trước–trong–sau đoạn cờ. Xe gần đứng yên, hình hộp vẫn khớp; dữ liệu gốc đổi yaw −180°→0°→−180° tương ứng f5/f6/f10. Xác nhận `yaw_flip` đúng về bước nhảy hướng nhãn. Hình hộp và ảnh mô phỏng đối xứng, không đủ chứng minh đầu xe tuyệt đối; cần sửa theo tính liên tục và quy ước heading, không tuyên bố nhìn thấy xe thật quay đầu 180°.
4. **03 / T4, T6 / f11–12 / cam01:** chọn từng track trên sidebar, mở DETAILS để xác minh track_id. T4 đổi từ hộp dài khoảng 4,42 sang 4,48 m, T6 đổi ngược lại; đối chiếu vị trí nguồn x=23,0302→31,4759 m (T4) và 31,5363→23,0919 m (T6) trong 0,1 s. Tốc độ bước 84,46/84,44 m/s, hai hộp đổi đối tượng. Xác nhận hai cờ `implied_speed`, cùng nguyên nhân LBL tráo ID. Nối lại ID từ f12 rồi kiểm toàn track.

Không chỉnh hình hộp/track trong task audit. Chỉ nhập bản gốc và sử dụng lựa chọn đối tượng, DETAILS, đổi frame, phóng lớn/ẩn camera và Cuboid orientation để xem.

## Nhật ký và giới hạn

10/11 mẫu P2 ban đầu được xem lại đúng tuple trên CVAT; mẫu 03/f11/T6/cam03 giữ làm bằng chứng offline bổ sung, sự kiện T6 đã kiểm trên cam01 f11–12. Ngoài ra có 6 tuple ngữ cảnh mới: 02/f0/cam01,03,05; 02/f5/cam05; 03/f0/cam01,03. Các ảnh ngữ cảnh có ghi rõ là tổng quan/ảnh thu nhỏ, không coi là xác nhận chi tiết từng đối tượng.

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
