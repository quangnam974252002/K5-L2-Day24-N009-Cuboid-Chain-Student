# Guideline v0 · Day 24 · Nhóm N009 (Lớp Chuyên sâu A)

- **Phiên bản:** v0 (áp dụng cho Vòng 1 · T3)
- **Phạm vi:** 5 lớp cuboid chế độ **Shape** (không track/nội suy) trong bán kính ngang **≤ 50 m** tính theo tâm hộp (`hypot(x, y) <= 50`). Hệ trục VF: `+x` sang trái, `+y` ra sau, `+z` hướng lên; `yaw` tính từ `+x` ngược chiều kim đồng hồ (rad).

## 1. Năm lớp cố định & khoảng kích thước tham chiếu (Bảng 4.3 · mét)

| Lớp | Dài `l` (m) | Rộng `w` (m) | Cao `h` (m) | Quy ước phân loại nhanh |
| --- | --- | --- | --- | --- |
| `Car` | 3,8–5,3 | 1,7–2,1 | 1,4–2,1 | Ô tô con, SUV, bán tải/van chở người không thùng hàng rời |
| `Truck` | 2,0–16,0 | 1,5–2,6 | 0,8–4,1 | Xe tải thùng kín/hở, xe chở hàng chuyên dụng, đầu kéo |
| `Bus` | 10,0–18,5 | 2,5–3,1 | 3,0–3,5 | Xe buýt, xe khách cỡ lớn (lưu ý Bus VF rộng ~2,9 m) |
| `Cyclist` | 1,6–3,5 | 0,5–1,5 | 1,4–2,0 | Người **đang ngồi điều khiển** xe đạp / xe máy (1 hộp ôm cả người và xe) |
| `Pedestrian` | 0,3–0,9 | 0,3–0,9 | 0,9–1,95 | Người đi bộ, đứng, hoặc **đang dắt xe** (chân ở mặt đường) |

## 2. Quy tắc gán & kiểm đo được (Rule ID)

- **`[R-N009-01]` Che khuất (`occluded`):** Bật `occluded = 1` khi **≥ 15–20%** thân vật bị che khuất trên camera/LiDAR; dưới ngưỡng đó để `occluded = 0`. Phần bị che ước lượng theo kích thước chuẩn cùng lớp, không cắt cụt hộp.
- **`[R-N009-02]` Thưa điểm & vật bỏ sót:** Mọi vật hợp lệ trong bán kính **≤ 50 m** có **≥ 5 điểm LiDAR** (hoặc nhìn thấy rõ trên ảnh camera) đều phải có cuboid. Cụm **< 5 điểm** và không xác nhận được trên camera thì **không gán** (xóa nếu là pre-label ma).
- **`[R-N009-03]` Hướng đầu xe (`yaw`):** Mũi tên hướng hộp bắt buộc chỉ về **đầu vật**, luôn đối chiếu ảnh camera (đèn pha = đầu, đèn hậu = đuôi; xe đỗ theo đầu xe). Sai lệch góc mục tiêu **≤ 30°**; lệch **30°–90°** là lỗi chính, lệch **> 90°** (ngược đầu) là **lỗi nặng**.
- **`[R-N009-04]` Đáy hộp chạm mặt đường (`z`):** Kiểm tra ở góc nhìn **Side**, hạ/nâng **cả hộp** (không kéo riêng cạnh đáy làm méo chiều cao `h`). Khoảng hở hoặc chìm đáy so với hàng điểm mặt đường phải **≤ 0,30 m** (mục tiêu chuẩn **≤ 0,20 m**).
- **`[R-N009-05]` Kích thước & tâm hộp (`l, w, h, x, y`):** Sai số từng chiều dài/rộng/cao **≤ 15%** so với vật thật và nằm trong khoảng Bảng 4.3 ± 15%. Tâm hộp ôm sát cụm điểm, lệch tâm không quá **0,30 m** (đảm bảo BEV-IoU **≥ 0,70**).
- **`[R-N009-06]` Ranh giới lớp & ca mơ hồ:** Phân biệt `Car`/`Truck` theo cấu trúc thùng hàng; phân biệt `Pedestrian`/`Cyclist` theo tư thế ngồi lái hay dắt xe (nhầm `Pedestrian ↔ Cyclist` là **lỗi nặng**). Với ca thiếu bằng chứng để quyết định, giữ nguyên trạng thái hiện tại, ghi bằng chứng cụ thể vào `ghi_chu` và chuyển phân xử; **mọi thay đổi quy tắc phải đi qua `cr_form.csv` và chỉ áp dụng sau khi Coach duyệt (`da_duyet`)**.

## 3. Bảng mã lỗi chốt (áp dụng chung cho Audit r1 & r2)

| Mã | Tên lỗi | Tiêu chí nhận biết | Mức mặc định | Rule ID |
| --- | --- | --- | --- | --- |
| `E1` | Sai hướng | Yaw lệch > 90° = **ngược đầu** (nặng); lệch 30°–90° = lệch hướng (chính) | nặng / chính | `R-N009-03` |
| `E2` | Sai đáy `z` | Đáy hộp lơ lửng hoặc chìm > 0,30 m so với mặt đường | chính | `R-N009-04` |
| `E3` | Sai kích thước | Dài, rộng hoặc cao lệch > 15% so với vật hoặc ngoài Bảng 4.3 ± 15% | chính | `R-N009-05` |
| `E4` | Sai lớp | Nhầm lớp (`Pedestrian ↔ Cyclist` là **nặng**; các cặp khác là chính) | nặng / chính | `R-N009-06` |
| `E5` | Thiếu vật | Vật đủ điều kiện trong ≤ 50 m nhưng chưa có hộp (**nặng** nếu ≤ 30 m) | nặng / chính | `R-N009-02` |
| `E6` | Hộp ma | Hộp không có vật thật (< 5 điểm không rõ camera, trùng đất/tường/cây, hộp trùng) | chính | `R-N009-02` |
| `E7` | Lệch tâm | Tâm lệch rõ > 0,30 m so với cụm điểm (so Gold: BEV-IoU ∈ [0,5; 0,7)) | chính | `R-N009-05` |
| `E8` | Sai `occluded` | Bật/tắt `occluded` sai so với ngưỡng che khuất 15–20% | nhẹ | `R-N009-01` |
