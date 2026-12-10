# Báo cáo điểm yếu v0 · Nhóm N009

Nguồn: `ket-qua/audit_log_r1.csv` (55 dòng lỗi: 26 dòng ở lượt 2, 29 dòng ở lượt 3; gồm 16 dòng `nguon_loi=T` và 39 dòng `nguon_loi=PL`) và `ket-qua/audit_report_r1.json`.

## Bảng 1 · Mã lỗi × tác giả (`nguon_loi = T`)

| Tác giả | Phần việc | Số hộp `r1_T` | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi tác giả | Tỷ lệ (lỗi / 10 hộp) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `TA` (Ngọc Anh) | `L1` | 88 | 0 | 1 | 5 | 0 | 0 | 0 | 1 | 0 | **7** | `0,80` |
| `TB` (Đức Hải) | `L2` | 65 | 0 | 0 | 3 | 0 | 2 | 0 | 0 | 0 | **5** | `0,77` |
| `TC` (Sơn Tùng) | `L3` | 87 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | **2** | `0,23` |
| `TD` (Quang Nam) | `L4` | 59 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | **2** | `0,34` |
| **Tổng** | **L1–L4** | **299** | **0** | **1** | **8** | **0** | **3** | **2** | **2** | **0** | **16** | **`0,54`** |

*(Ngoài 16 lỗi `nguon_loi=T`, còn 39 lỗi `nguon_loi=PL` xuất phát từ pre-label PointPillars chưa được tác giả lọc hết ở lượt 1 — trong đó `E6` chiếm 22/39 và `E3` chiếm 11/39.)*

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm `K1` (K1 bỏ qua, K2 mới bắt ở lượt 3)

| Người kiểm `K1` | Phần kiểm vòng 1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`nguon_loi=K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `TA` (Ngọc Anh) | `L4` | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | **8** | 0 |
| `TB` (Đức Hải) | `L1` | 0 | 3 | 0 | 0 | 0 | 1 | 1 | 0 | **5** | 0 |
| `TC` (Sơn Tùng) | `L2` | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | **2** | 0 |
| `TD` (Quang Nam) | `L3` | 0 | 0 | 5 | 0 | 0 | 8 | 1 | 0 | **14** | 0 |
| **Tổng** | **L1–L4** | **0** | **3** | **6** | **0** | **1** | **17** | **2** | **0** | **29** | **0** |

## Mỗi người một điểm yếu, một hành động và mục tiêu vòng 2

*(Định nghĩa chung để so sánh vòng 1 vs vòng 2 theo Rubric: đo trên cùng chỉ số và đơn vị của từng thành viên, mục tiêu khác số vòng 1.)*

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số vòng 1 | Mục tiêu vòng 2 |
| --- | --- | --- | --- | --- |
| `TA` (Ngọc Anh) | Lỗi kích thước `E3` chiếm `5/7` lỗi tác giả ở `L1` (`0,57` lỗi E3 / 10 hộp) và bỏ lọt `8` hộp ma `E6` khi làm `K1` ở `L4` | Chạy `checks.py` (`R_SIZE`, `R_SIZE_STRICT`) kiểm tra toàn bộ kích thước `l/w/h` theo Bảng 4.3 trước khi lưu `L1` và kiểm kỹ hộp xa `> 30 m` bằng `R_FAR_SPARSE` | `5` lỗi `E3` tác giả ở `L1` (`0,57` / 10 hộp) | Giảm còn **`≤ 1`** lỗi `E3` (`≤ 0,12` / 10 hộp) |
| `TB` (Đức Hải) | Lỗi tác giả `E3` (`3/5`) + `E5` (`2/5`) ở `L2` và bỏ lọt `3/5` lỗi đáy `E2` khi làm `K1` ở `L1` | Quét kỹ 4 góc camera tìm `Truck`/`Bus` thiếu (`E5`) và bắt buộc kiểm đáy `z` bằng view Side + `R_DAY` trước khi chuyền | `5` lỗi tác giả ở `L2` (`0,77` / 10 hộp) | Giảm còn **`≤ 1`** lỗi (`≤ 0,15` / 10 hộp) |
| `TC` (Sơn Tùng) | Phần `L3` còn `12` cờ starter (`9 E2`, `3 E3`) chưa xử lý ở vòng 1 và bỏ lọt `2` lỗi (`1 E3`, `1 E5`) khi làm `K1` ở `L2` | Bắt buộc sửa trên cùng 1 task CVAT và chạy cổng QC `checks.py` xử lý hết cờ `R_DAY`/`R_SIZE` trước khi chuyền `L3` | `12` cờ starter tồn ở `r1_L3_K2` (`1,52` cờ / 10 hộp) | Giảm còn **`≤ 2`** cờ (`≤ 0,25` / 10 hộp) |
| `TD` (Quang Nam) | Bỏ lọt `14` lỗi khi làm `K1` ở `L3` (`8 E6` hộp ma tầm xa + `5 E3` + `1 E7`) và `L4` còn `9` cờ `E2` lệch đáy | Dùng cổng `R_FAR_SPARSE` lọc mọi hộp tầm xa `> 30 m` có `< 55` điểm và hạ đáy bằng view Side theo `R_DAY` | `14` lỗi bỏ lọt khi làm `K1` (`1,61` lỗi / 10 hộp) | Giảm còn **`≤ 3`** lỗi bỏ lọt (`≤ 0,35` / 10 hộp) |

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi (`ket-qua/cr_form.csv`)

| Mã lỗi | Số lần (audit r1) | Số cờ tồn (script r1) | Quy tắc liên quan | Mã đề xuất |
| --- | ---: | ---: | --- | --- |
| `E6` (Hộp ma tầm xa) | 24 / 55 (43,6%) | 80 cờ `R_FAR_SPARSE` | `R-N009-02` | `ĐX-01` |
| `E3` (Sai kích thước) | 19 / 55 (34,5%) | 67 cờ `R_SIZE_STRICT` / 22 `R_SIZE` | `R-N009-05` | `ĐX-02` |
| `E2` (Sai đáy `z`) | 5 / 55 (9,1%) | 53 cờ `R_DAY` | `R-N009-04` | `ĐX-03` |
| `E1` (Nghi ngược đầu) | 0 / 55 (0,0%) | 6 cờ `R_YAW_NEIGHBOR` | `R-N009-03` | `ĐX-04` |

## Lưu ý
Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình và chất lượng nhãn ở vòng 2, không dùng để xếp hạng thành viên.
