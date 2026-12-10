# Quyết định Nghiệm thu QC 5 · Day 24 · Nhóm N009

## 1. Thông tin lô đã khóa
- **Mã lô & nhóm:** `DAY24-N009-V1` (Lớp Chuyên sâu A)
- **Nguồn manifest & lịch:** `ket-qua/schedule_r2.csv` (SHA256 danh sách 24 frame: `b356d5603f36d378a31460f58e7a3060ce97ccc1289991a88719be90ba765452`)
- **Bộ snapshot v1 đã khóa:** `r2_L1_K2.csv` (79 hộp), `r2_L2_K2.csv` (64 hộp ≤ 50 m), `r2_L3_K2.csv` (70 hộp ≤ 50 m), `r2_L4_K2.csv` (43 hộp ≤ 50 m) — tổng **`256` cuboid** trong 50 m trên **24 frame**.
- **Phiên bản guideline:** `ket-qua/guideline_v1.md` (`ĐX-01`, `ĐX-02`, `ĐX-03` đã duyệt; `ĐX-04` đang `cho_duyet`).
- **Seed bốc mẫu ngẫu nhiên phân tầng:** `SEED = 24009`.
- **Người ký (QA lead):** `TD` (Phạm Quang Nam) · Đối chiếu phạm vi: **Đã đối chiếu (`yes`)**.

## 2. Kết quả Mẫu cuboid (`ket-qua/qc5.csv`)
- **Tổng cuboid duy nhất đã kiểm:** **`64`** (≥ 60 ✅)
- **Phân bổ theo phần việc:** `L1 = 16`, `L2 = 16`, `L3 = 16`, `L4 = 16` (ít nhất `16` ≥ 10/phần việc ✅)
- **Cuboid trong frame khó/bẫy (`s04f08, s05f16, s04f20, s03f00`):** **`23`** (≥ 6 ✅)
- **Độ phủ lớp & khoảng cách:** Có `Truck` (`True`) và dải `30–50 m` (`True`) ✅
- **Thống kê lỗi trong mẫu:**
  - Lỗi nặng: **`0`**
  - Lỗi chính: **`0/64` (`0.00%`, khoảng tin cậy Wilson 95%: `0.0–5.7%`)**
  - Lỗi nhẹ (hộp xa `≥ 40` điểm giữ lại có giải trình): **`7`**
  - Cuboid chờ phân xử (`ambiguous_pending=yes`): **`1`**

## 3. Kết quả Quét frame tìm `E5` (`ket-qua/qc5-frames.csv`)
- **Danh sách frame chốt trước:** `4` frame (≥ 1 frame mỗi phần việc: `s04f00` `L1`, `s05f16` `L2`, `s04f20` `L3`, `s03f00` `L4`) — đã quét **`4/4`** ✅
- **Số frame có `E5` xác minh:** **`0/4`** frame đã quét (`0` E5 nặng ≤ 30 m, `0` E5 chính 30–50 m, `0` ca chờ phân xử).

## 4. Quyết định chính thức (khớp 100% logic `docs/qc5.html`)

> **QUYẾT ĐỊNH: `Hold`**
>
> **Căn cứ:** Có 1 ca chờ phân xử (ambiguous_pending=yes theo ĐX-04 cho_duyet). Lỗi chính trong mẫu: `0/64` (`0.00%`, khoảng tin cậy Wilson 95%: `0.0–5.7%`). Frame có E5 xác minh: `0/4` frame đã quét.

### Hành động kế tiếp
- Mở ảnh camera xác minh các ca `ambiguous_pending=yes` bị `R_YAW_NEIGHBOR` gắn cờ (theo `ĐX-04` chờ duyệt) rồi ký lại quyết định `Release` sau khi đóng toàn bộ ca chờ.
