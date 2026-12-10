# Báo cáo điểm yếu v1 (Sau Vòng 2) · Nhóm N009

Nguồn: `ket-qua/audit_log_r1.csv` (55 dòng), `ket-qua/audit_log_r2.csv` (34 dòng), `ket-qua/audit_report_r1.json`, `ket-qua/audit_report_r2.json`, `ket-qua/script_eval_r1.json`, `ket-qua/script_eval_r2.json`.

## Bảng 1 · Mã lỗi × tác giả vòng 2 (`nguon_loi = T`, lịch vòng 2 `schedule_r2.csv`)

| Tác giả | Phần việc | Số hộp `r2_T` | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi tác giả r2 | So với r1 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `TA` (Ngọc Anh) | `L1` | 80 | 0 | 6 | 1 | 0 | 0 | 0 | 0 | 0 | **7** *(6 tinh chỉnh `E2` 0,20–0,24 m)* | `E3` giảm `5 → 1` |
| `TB` (Đức Hải) | `L2` | 66 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | **2** | Giảm `5 → 2` (`-60%`) |
| `TC` (Sơn Tùng) | `L3` | 74 | 0 | 6 | 1 | 0 | 0 | 0 | 0 | 0 | **7** *(0 cờ starter ở `r2_L3_K2`)* | Cờ starter `12 → 0` |
| `TD` (Quang Nam) | `L4` | 44 | 0 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | **4** *(0 lỗi `E6` tác giả)* | `E6` tác giả `2 → 0` |
| **Tổng** | **L1–L4** | **264** | **0** | **16** | **4** | **0** | **0** | **0** | **0** | **0** | **20** | **`E3`: 8 → 4, `E5`: 3 → 0** |

## Bảng 2 · Lỗi tồn sau `K1` vòng 2 (vai `K1` đã đảo theo `schedule_r2.csv`)

| Người kiểm `K1` | Phần kiểm r2 (đã đổi so với r1) | E2 (tinh chỉnh 0,20–0,24 m) | E6 (giữ lại có giải trình `da_sua=khong`) | Tổng dòng lượt 3 | Gây thêm (`nguon_loi=K1`) |
| --- | --- | ---: | ---: | ---: | ---: |
| `TA` (Ngọc Anh) | `L3` *(r1 là `L4`)* | 6 | 4 | **10** | 0 |
| `TB` (Đức Hải) | `L4` *(r1 là `L1`)* | 3 | 2 | **5** | 0 |
| `TC` (Sơn Tùng) | `L1` *(r1 là `L2`)* | 6 | 1 | **7** | 0 |
| `TD` (Quang Nam) | `L2` *(r1 là `L3`)* | 1 | 3 | **4** | 0 |
| **Tổng** | **L1–L4** | **16** | **10** | **26** | **0** |

## Bảng 3 · Đối chiếu mục tiêu cải thiện cá nhân (tính 7 điểm Rubric)

Công thức Rubric: `Tỷ lệ đạt = clamp((số vòng 2 − số vòng 1) / (mục tiêu − số vòng 1), 0, 1)`. Tất cả đo trên **cùng định nghĩa, đơn vị và cơ sở so sánh (trên 10 hộp)** như đã chốt trước vòng 2 trong `member_report_v0.md`.

| Thành viên | Chỉ số đã chốt (đơn vị: / 10 hộp) | Số vòng 1 | Mục tiêu r2 | Kết quả vòng 2 | Tỷ lệ đạt mục tiêu | Ghi chú đổi vai & quy tắc |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `TA` (Ngọc Anh) | Lỗi `E3` tác giả ở `L1` / 10 hộp | `0,57` (`5/88`) | `≤ 0,12` | **`0,125`** (`1/80`) | **`98,9%`** (`0,989`) | Giữ nguyên tác giả `L1`, áp dụng `ĐX-02` & cổng `R_SIZE_STRICT` |
| `TB` (Đức Hải) | Tổng lỗi tác giả ở `L2` / 10 hộp | `0,77` (`5/65`) | `≤ 0,15` | **`0,303`** (`2/66`) | **`75,3%`** (`0,753`) | Giữ nguyên tác giả `L2`, `E5` giảm `2 → 0`, `E3` giảm `3 → 1` |
| `TC` (Sơn Tùng) | Cờ starter tồn ở `L3_K2` / 10 hộp | `1,52` (`12/79`) | `≤ 0,25` | **`0,000`** (`0/70`) | **`100,0%`** (`1,000`) | Sửa trực tiếp cùng ID, xử lý sạch 100% cờ `R_DAY` & `R_SIZE` |
| `TD` (Quang Nam) | Lỗi bỏ lọt khi làm `K1` / 10 hộp | `1,61` (`14/87` ở `L3`) | `≤ 0,35` | **`0,606`** (`4/66` ở `L2`) | **`79,7%`** (`0,797`) | Đổi phần kiểm `K1` từ `L3` sang `L2`; chỉ còn 1 `E2` nhẹ + 3 `E6` giữ có giải trình |
| **Trung bình nhóm** | — | — | — | — | **`88,5%`** (`0,885`) | **Điểm cải thiện quy đổi: `7 × 0,885 = 6,19 / 7,0`** |

## 3 kết luận chính có số liệu sau Vòng 2
1. **Cổng QC `checks.py` xóa sạch 100% lỗi cứng hình học:** Tổng số cờ `R_DAY` + `R_SIZE` + `R_SIZE_STRICT` trên bản khóa v1 (`r2_L1..L4_K2.csv`, 256 hộp ≤ 50 m) giảm từ **`77` cờ** ở cuối vòng 1 (`r1_*_K2`) xuống **`0` cờ** ở cuối vòng 2 (`-100%`).
2. **Hiệu quả bắt lỗi của script tăng rõ rệt khi làm cổng QC:** Recall của `checks.py` tăng từ `32,7%` (`17/52` ở vòng 1) lên **`52,9%` (`18/34` ở vòng 2)**; Precision tối thiểu tăng từ `8,3%` (`17/206`) lên **`56,2%` (`18/32`)**, riêng `R_SIZE_STRICT` đạt **`100%` (`4/4`)**.
3. **Chất lượng cải thiện đồng đều ở cả 4 thành viên (`75,3%` đến `100%` mục tiêu):** Không có lỗi `nguon_loi = K1` nào được ghi nhận gây thêm ở cả hai vòng; 16 ca tinh chỉnh `E2` ở lượt 3 vòng 2 đều là siết đáy từ dải `0,20–0,24 m` về sát `0,00 m` nhằm đạt mục tiêu `≤ 0,20 m` khi đối chiếu Gold.

## Lưu ý
Báo cáo này là phản hồi nghề nghiệp nhằm đánh giá hiệu quả quy trình và hành động cải thiện giữa hai vòng, không dùng để xếp hạng thành viên.
