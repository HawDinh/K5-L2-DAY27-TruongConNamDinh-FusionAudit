# Báo cáo cá nhân — Tạ Xuân Anh Vũ · 2A202603173

## 1. Thông tin thành viên

- Họ tên: Tạ Xuân Anh Vũ
- MSSV: 2A202603173
- Email: 26ai.vutxa@vinuni.edu.vn
- Bí danh & vai trò trong nhóm: P3 · CVAT 04 · `qc6.csv`, `decision.md` và `present.pdf`

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Tham gia rà soát phân bố 41 track trên `track_health_01..04.csv` và kiểm định trên `sequence_04` (11 track): cụm xe đỗ `0.42–0.75 m/s` tách biệt với cụm xe chạy `8.37–13.14 m/s` làm căn cứ cho `moving_speed_ms: 1.0`; ngoại lệ `04/T5` có `l_mean = 9.50 m` (vượt trần xe con `6.0 m`, `median_residual_px = 8.5 px`) và `04/T90` tồn tại `8 frame` (`< 10 pts`) làm căn cứ cho `no_support_frames: 3`.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao):
  - `sequence_04 / f0 / T5 / cam01` (và đối chiếu `f10 / cam05`): cờ `size_plausible` là **đúng (`correct = yes`)**, vì trên ảnh và point cloud đối tượng là xe con bình thường (~4.5 m) nhưng cuboid bị kéo dài thừa ra `9.50 m` (lỗi gán nhãn `LBL`).
  - `sequence_04 / f4, f8, f11 / T90 (#11 trên CVAT) / cam01`: cờ `no_support` là **đúng (`correct = yes`)**, vì cuboid không chứa điểm LiDAR nào; dù về sau `T7` tiến lên che khuất một phần góc nhìn nhưng bản chất `T90` là box ma (`MDL`/`LBL`).
  - Phát hiện thêm ngoài bộ luật: `T8` và `T10` ở `sequence_04` chồng lấn/cắt qua nhau trên cùng làn `y ≈ 1.8 m` (tâm cách `0.06 m` tại `f8` và `0.40 m` tại `f10`).
- Một lần đổi ý khi thấy số liệu mới: Ban đầu giữ giả thuyết `T5` có thể là xe tải/buýt bị gán nhầm lớp `Car` và `T90` có thể do `T7` che khuất; sau khi đối chiếu trực tiếp point cloud và ảnh `cam01`/`cam05` trên CVAT, xác nhận `T5` là xe con bị kéo dài box (`LBL`) và `T90` là box ma (`MDL`/`LBL`), từ đó chốt đúng mã nguyên nhân gốc trong `qc6.csv` và `decision.md`.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh trung vị sai số tâm hình chiếu (`px`) giữa xe đỗ (`≤ 1.0 m/s`) và xe chạy (`> 1.0 m/s`) trên cùng camera:
  - **Lệch calibration (`SNS`)**: cả xe đỗ và xe chạy đều lệch tương đương nhau kể từ một frame bước nhảy (ví dụ `01 cam03 f8–19`: xe đỗ tăng `1.37 → 18.71 px`, xe chạy tăng `2.89 → 20.53 px`).
  - **Lệch đồng bộ thời gian (`PRC`/`SNS`)**: xe đỗ vẫn khớp ảnh còn xe chạy lệch mạnh theo tốc độ (ví dụ `03 cam05 f0–9`: xe đỗ `1.93 px` trong khi xe chạy `12.48 px`, chênh từng frame `9.7 px`).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`):
  - Kiểm tra CVAT `sequence_04` (5 lượt trong `PHIEU.csv` cho `T5` và `T90`, phát hiện thêm `T8/T10` chồng lấn) gửi Văn (`P2`) cập nhật `ket-qua/audit_log.csv` và Minh (`P1`) cập nhật `ket-qua/flags_04.csv`.
  - Phụ trách 12 dòng đánh giá camera × sequence trong `ket-qua/qc6.csv`.
  - Phụ trách 8 phạm vi quyết định theo đơn vị nhỏ nhất và điều kiện bỏ Hold trong `ket-qua/decision.md`.
  - Phụ trách 5 slide báo cáo số liệu `ket-qua/present.pdf`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nằm ở **đồng bộ thời gian (time synchronization)** giữa LiDAR và camera. Khi có độ trễ thời gian $\Delta t$, sai số hình chiếu tỉ lệ với vận tốc ($\Delta x \approx v \cdot \Delta t$), nên xe đứng yên ($v \approx 0$) vẫn khớp ảnh còn xe đang chạy bị lệch `10 px` (khác với lỗi calibration khiến cả xe đỗ và xe chạy cùng lệch). Mã nguyên nhân gốc: **`PRC`** (quy trình/xử lý đồng bộ) hoặc **`SNS`** (cảm biến).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để bảo đảm `sequence_05` thực sự là tập kiểm tra độc lập (**hold-out**), tránh việc nhìn kết quả tập kiểm tra rồi chỉnh lại ngưỡng cho khớp (data leakage / overfitting). Khóa `thresholds.yaml` bằng tag `lock-d27` tại phút 80 giúp đánh giá khách quan độ tổng quát của bộ ngưỡng khi chạy một lần trên dữ liệu mới.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời:
     - **Hai nguyên nhân có thể:** (1) **Tráo ID (ID switch)** giữa hai xe ở hai vị trí khác nhau qua hai frame liên tiếp; hoặc (2) **Đặt sai vị trí cuboid / nhảy tâm box** đột ngột trong một frame (hoặc lỗi timestamp làm $\Delta t$ quá nhỏ).
     - **Một lượt mở ảnh để phân biệt:** Mở đúng frame chuyển tiếp nơi tốc độ nhảy lên `80 m/s` trên camera nhìn rõ nhất: nếu thấy hai xe thật bị đổi nhãn ID cho nhau thì là **tráo ID**; nếu chỉ có một xe nhưng cuboid bị kéo lệch khỏi cụm điểm LiDAR và hình xe trên ảnh thì là **lỗi đặt vị trí box**.
