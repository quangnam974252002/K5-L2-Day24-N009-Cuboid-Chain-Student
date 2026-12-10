# Báo cáo Đối chiếu Gold & Hiệu suất · Day 24 · Nhóm N009

- **Bộ snapshot v1 khóa cho Gold:** `r2_L1_K2.csv` (79 hộp), `r2_L2_K2.csv` (64 hộp ≤ 50 m), `r2_L3_K2.csv` (70 hộp ≤ 50 m), `r2_L4_K2.csv` (43 hộp ≤ 50 m) — tổng **`256` cuboid** trong 50 m trên **24 frame**.
- **Trạng thái đối chiếu Gold của Coach:** *Chưa có tệp/bảng Gold công bố trong môi trường nộp (theo RULES.md, Gold ẩn chỉ do Coach giữ và chấm từ đúng bộ `r2_L1..L4_K2.csv` ở trên; bảng dưới ghi sẵn khung số liệu để điền từ bảng chiếu của Coach và kèm số đo hình học nội bộ đã xác minh trên LiDAR).*

## 1. Bảng kết quả Gold do Coach công bố (trên bộ v1 `r2_L1..L4_K2.csv`)

| Hạng mục Gold (Rubric 23đ) | Giá trị từ bảng Coach | Ngưỡng đạt tối đa | Ghi chú |
| --- | --- | --- | --- |
| F1 có trọng số theo lớp (`BEV-IoU ≥ 0,50`) | *(Chờ Coach chiếu bảng chấm)* | `≥ 0,85` (15đ) | Khóa đúng bộ CSV v1 đã dùng cho QC 5 |
| Số ca ngược đầu (`yaw > 90°`) | *(Chờ Coach chiếu bảng chấm)* | `0` ca (4đ) | Đã ghi nhận 1 ca `R_YAW_NEIGHBOR` chờ phân xử (`Hold` ở QC 5) |
| Sai số đáy trung bình (`m`) | *(Chờ Coach chiếu; nội bộ so LiDAR: `0.060 m`)* | `≤ 0,20 m` (2đ) | Giảm mạnh từ `0.125 m` ở v0 xuống `0.060 m` ở v1 |
| Sai số kích thước trung bình (`%`) | *(Chờ Coach chiếu; `0/256` hộp vi phạm Bảng 4.3 ± 5%)* | `≤ 15%` (2đ) | Đã dọn `0` cờ `R_SIZE` và `R_SIZE_STRICT` trên bản v1 |

## 2. Số liệu hiệu suất & kiểm chứng nội bộ (`r0` → `v0` → `v1`)

| Phần việc | Pre-label `r0` | Bản v1 `r2_K2` | Giữ nguyên | Sửa | Xóa | Thêm | Chi phí sửa | Tiết kiệm |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `L1` (`TA`) | 86 | 79 | 41 | 22 | 23 | 16 | `33.9` | `57.1%` |
| `L2` (`TB`) | 150 | 66 | 34 | 20 | 96 | 12 | `50.8` | `23.0%` |
| `L3` (`TC`) | 197 | 72 | 44 | 22 | 131 | 6 | `56.3` | `21.8%` |
| `L4` (`TD`) | 189 | 43 | 28 | 14 | 147 | 1 | `52.1` | `-21.2%` |

- **Hiệu suất gán & kiểm (mục 9.3):** `256 cuboid × 60 / 85 phút` (45' vòng 1 + 40' vòng 2) = **`180.7` cuboid/giờ**.
- **Số hộp trong bán kính `≤ 30 m` (trước → sau):** `r0 = 391` hộp → `v0 (r1_K2) = 209` hộp → `v1 (r2_K2) = 204` hộp (chủ yếu xóa hộp ma `E6` từ PointPillars ở tầm gần và trung).

## 3. Ba nhận xét có số liệu từ dây chuyền & bài học đồng thuận
1. **Lỗi còn sót lớn nhất sau vòng 1 nằm ở độ chạm đáy (`E2`) và hướng đầu (`E1`) do cả 3 lượt cùng giữ nguyên pre-label:** Ở cuối vòng 1 (`r1_K2`), vẫn còn `29` hộp có đáy lệch `> 0,30 m` (sai số đáy trung bình `0.125 m`) dù đã qua cả `T`, `K1`, `K2`; sang vòng 2 dùng cổng `checks.py` kéo sai số đáy trung bình xuống **`0.060 m`** (`0` cờ `R_DAY` còn lại).
2. **Thao tác kiểm cần phòng tránh để không gây thêm lỗi (đúng → sai):** Ở vòng 1 `L2` (`s01f08 #421`) và `L3` (`s01f32 #2526` → `#2835`), thao tác kéo lại cạnh hộp mà không đối chiếu Bảng 4.3 đã đẩy kích thước vượt ngưỡng `R_SIZE`; sang vòng 2, bắt buộc kiểm cổng `R_SIZE_STRICT` giúp giữ `0` lỗi gây thêm (`nguon_loi=K1`) và `0` cờ kích thước ở bản v1.
3. **Điểm yếu kế thừa từ pre-label (`PL`) mà đồng thuận nội bộ không tự phát hiện hết:** Trong `55` dòng audit vòng 1, có tới **`39/55` (`70,9%`)** lỗi bắt nguồn trực tiếp từ `PL` (PointPillars sinh `622` hộp ban đầu trên 24 frame và phải xóa hơn `380` hộp ma); riêng hướng đầu (`E1`) có `4` cờ `R_YAW_NEIGHBOR` không có dòng audit nào ở vòng 1 nên nhóm đã giữ trạng thái **`Hold`** ở QC 5 (`1` ca `ambiguous_pending=yes` lọt vào mẫu 64 hộp) thay vì tự ý `Release`.
