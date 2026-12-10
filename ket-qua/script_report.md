# Báo cáo Sprint Script · Day 24 · Nhóm N009

- **Script:** `ket-qua/checks.py` (7 luật: 3 luật starter + 4 luật mới của nhóm)
- **Nguồn đo Vòng 1:** `ket-qua/script_eval_r1.json` & `ket-qua/flags_eval_r1.csv`, chạy bằng `scripts/script_eval.py` trên đủ 8 snapshot trước lượt kiểm (`r1_L1..L4_T.csv` cho lượt 2 và `r1_L1..L4_K1.csv` cho lượt 3) so với `ket-qua/audit_log_r1.csv` (55 dòng audit; 52 dòng đối chiếu được theo `box_id`, 3 dòng `E5` ngoài mẫu vì chưa có hộp ở snapshot trước sửa).

## 1. Danh sách 7 luật trong `ket-qua/checks.py`

| Luật | Mã lỗi | Loại | Mô tả tiêu chí đo |
| --- | --- | --- | --- |
| `R_DAY` | `E2` | Starter | Khoảng hở/chìm đáy hộp so với mặt đất cục bộ (`ground_z`) > 0,30 m |
| `R_SIZE` | `E3` | Starter | `l`, `w` hoặc `h` nằm ngoài Bảng 4.3 ± 15% |
| `R_PTS` | `E6` | Starter | Số điểm LiDAR trong hộp < 5 điểm |
| `R_OVERLAP` | `E6` | **Mới** | Hai hộp trong cùng frame chồng lấn `BEV-IoU > 0,30` (hộp trùng/ma) |
| `R_FAR_SPARSE` | `E6` | **Mới** | Hộp ma thưa/phẳng: tầm xa (`> 30 m`) có `< 55` điểm, hoặc gần (`≤ 30 m`) có `< 20` điểm hoặc `z_span < 0,35 m` |
| `R_SIZE_STRICT` | `E3` | **Mới** | Siết kích thước ngoài Bảng 4.3 ± 5% để bắt sớm ca sai kích thước nhẹ |
| `R_YAW_NEIGHBOR` | `E1` | **Mới** | Xe (`Car`/`Truck`/`Bus`) ngược hướng (`> 140°`) với ≥ 2 xe sát cạnh (`< 8 m`) và 0 xe cùng hướng |

## 2. Kết quả đo Vòng 1 (`script_eval_r1.json`)

- **Tổng hợp:** `khop = 17`, `audit_so_duoc = 52`, `co = 206` (`audit_ngoai_mau = {"E5": 3}`).
  - **Recall tổng:** `17 / 52 = 32,7%` (`0.327`)
  - **Precision tối thiểu tổng:** `17 / 206 = 8,3%` (`0.083`)

### Bảng theo mã lỗi

| Mã lỗi | Dòng audit so được | Số cờ duy nhất | Khớp | Recall (`tử/mẫu`) | Precision tối thiểu (`tử/mẫu`) | Giải thích |
| --- | ---: | ---: | ---: | --- | --- | --- |
| `E1` | 0 | 6 | 0 | `null` (`0/0`) | `0,0%` (`0/6`) | Mẫu số audit = 0 nên recall là `null`; 6 cờ nghi ngược đầu chưa có dòng audit r1 |
| `E2` | 5 | 53 | 0 | `0,0%` (`0/5`) | `0,0%` (`0/53`) | 5 dòng audit E2 đều chỉnh nhỏ (`0,06–0,13 m`), còn 53 cờ lệch đáy `> 0,30 m` chưa được K1/K2 sửa ở vòng 1 |
| `E3` | 19 | 67 | 4 | `21,1%` (`4/19`) | `6,0%` (`4/67`) | `R_SIZE_STRICT` tăng gấp 4 lần số ca khớp so với `R_SIZE` (`4` vs `1`) |
| `E6` | 24 | 80 | 13 | `54,2%` (`13/24`) | `16,3%` (`13/80`) | `R_FAR_SPARSE` bắt tốt nhất, khớp hơn một nửa số hộp ma bị xóa ở vòng 1 |
| `E7` | 4 | 0 | 0 | `0,0%` (`0/4`) | `null` (`0/0`) | Chưa có luật gắn cờ `E7`, số cờ = 0 nên precision là `null` |

### Bảng theo từng luật

| Luật | Số cờ | Khớp audit | Precision tối thiểu (`tử/mẫu`) | Nhận xét |
| --- | ---: | ---: | --- | --- |
| `R_FAR_SPARSE` | 80 | 13 | `16,3%` (`13/80`) | **Luật tốt nhất vòng 1** — bắt đúng 13 hộp ma tầm xa/thưa điểm ở `L1`, `L3`, `L4` |
| `R_SIZE_STRICT` | 67 | 4 | `6,0%` (`4/67`) | Bắt tốt ca `Car`/`Cyclist` hụt chuẩn Bảng 4.3; hỗ trợ mạnh cho vòng 2 |
| `R_SIZE` | 22 | 1 | `4,5%` (`1/22`) | Chỉ bắt được ca lệch nặng (`> 15%`), bỏ sót các ca lệch 5–15% |
| `R_DAY` | 53 | 0 | `0,0%` (`0/53`) | Precision cận dưới bị kéo về 0 vì người kiểm vòng 1 bỏ sót hầu hết lỗi lệch đáy `> 0,30 m` |
| `R_YAW_NEIGHBOR` | 6 | 0 | `0,0%` (`0/6`) | Chưa có dòng audit `E1` vòng 1 để đối chiếu; cần kiểm camera ở vòng 2 |
| `R_PTS` | 0 | 0 | `null` (`0/0`) | Không có hộp `< 5` điểm trong snapshot `_T`/`_K1` vòng 1 |
| `R_OVERLAP` | 0 | 0 | `null` (`0/0`) | Không có cặp hộp trùng `IoU > 0,30` sau bước Tác giả lọc pre-label |

## 3. Minh họa ca thật & ca tự tạo

### 3 ví dụ cờ đúng (`khop_audit = 1`) trên dữ liệu thật
1. **`r1_L1_T.csv` · `s04f08` · `box_id=6604` (`Car`) · `E3` (`R_SIZE` & `R_SIZE_STRICT`):** Rộng `w = 1,33 m` nhỏ hơn ngưỡng chuẩn `Car` (`1,7–2,1 m`), khớp audit `K1 (TB)` đã nới chiều rộng `+8,1%`.
2. **`r1_L1_K1.csv` · `s01f56` · `box_id=6531` (`Cyclist`) · `E6` (`R_FAR_SPARSE`):** Khoảng cách `47,1 m`, chỉ có `36` điểm LiDAR (`< 55`), khớp audit `K2 (TC)` đã xóa hộp ma.
3. **`r1_L3_K1.csv` · `s01f32` · `box_id=2519` (`Car`) · `E6` (`R_FAR_SPARSE`):** Khoảng cách `25,5 m`, chỉ có `18` điểm và cụm điểm phẳng `z_span = 0,28 m < 0,35 m`, khớp audit `K2 (TA)` đã xóa hộp ma.

### 2 ví dụ cờ không khớp audit (`khop_audit = 0`, đã mở kiểm bằng `scripts/bev_viz.py` tại `ket-qua/bev/r1_L1_T/`)
1. **`r1_L1_T.csv` · `s01f52` · `box_id=6514` (`Cyclist`) · `E3` (`R_SIZE`/`R_SIZE_STRICT`) & `E6` (`R_FAR_SPARSE`):** Thực tế đây là **lỗi thật bị người kiểm vòng 1 bỏ sót** (chiều dài `l = 1,20 m < 1,36 m`), không phải cờ nhầm — minh chứng precision đo theo audit chỉ là cận dưới.
2. **`r1_L1_T.csv` · `s01f52` · `box_id=6511` (`Car`) · `E3` (`R_SIZE_STRICT`):** Cờ nhầm nhẹ (false alarm) do xe con cỡ nhỏ hơi ngắn hơn biên 95% của 3,8 m (`~3,6 m`) nhưng ôm đúng thân xe trên BEV.

### Minh họa ca tự tạo cho luật chưa kích hoạt trên dữ liệu thật (`R_OVERLAP`)
- **Ca tự tạo (ngoài số đo trên):** Hai hộp `Car` tại cùng tọa độ `(x=10.0, y=0.0, z=-0.95, l=4.4, w=1.8, h=1.5, yaw=0.0)` và `(x=10.5, y=0.1, ...)` có `BEV-IoU = 0,74 > 0,30` → `R_OVERLAP` gắn cờ `["E6"]` chính xác cho cả hai hộp.
- **Kế hoạch Vòng 2:** Dùng `ket-qua/checks.py` làm **cổng QC** trước khi chuyền từng lượt; tập trung xử lý hết 53 cờ `R_DAY` (`E2`), 22 cờ `R_SIZE` (`E3`) và xác minh 6 cờ `R_YAW_NEIGHBOR` (`E1`).
