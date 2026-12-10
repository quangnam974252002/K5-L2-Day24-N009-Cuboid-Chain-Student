# Guideline v1 · Day 24 · Nhóm N009 (Lớp Chuyên sâu A)

- **Phiên bản:** v1 (áp dụng cho Vòng 2 · T6 và Nghiệm thu QC 5 · T7)
- **Phạm vi:** 5 lớp cuboid chế độ **Shape** (không track/nội suy) trong bán kính ngang **≤ 50 m** tính theo tâm hộp (`hypot(x, y) <= 50`). Hệ trục VF: `+x` sang trái, `+y` ra sau, `+z` hướng lên; `yaw` tính từ `+x` ngược chiều kim đồng hồ (rad).

## Changelog v0 → v1 (chỉ áp dụng đề xuất `da_duyet` trong `ket-qua/cr_form.csv`)

| Mã ĐX | Rule ID | Thay đổi đã áp dụng ở v1 | Trạng thái |
| --- | --- | --- | --- |
| `ĐX-01` | `R-N009-02` | Bổ sung cổng lọc hộp ma tầm xa: mọi hộp `> 30 m` có `< 55` điểm hoặc `≤ 30 m` có `z_span < 0,35 m` (`R_FAR_SPARSE`) bắt buộc đối chiếu camera và xóa nếu không xác nhận được vật thật. | `da_duyet` |
| `ĐX-02` | `R-N009-05` | Bắt buộc đạt `0` cờ `R_SIZE` (Bảng 4.3 ± 15%) và ưu tiên siết dung sai theo `R_SIZE_STRICT` (± 5% với Car/Truck/Bus, ± 10% với Pedestrian/Cyclist) trước khi chuyền. | `da_duyet` |
| `ĐX-03` | `R-N009-04` | Bắt buộc kiểm view Side và chạy cổng `R_DAY` (`≤ 0,30 m`, mục tiêu `≤ 0,20 m`) trước khi xuất snapshot chuyền lượt; cờ giữ lại phải ghi lý do rõ vào `audit_log_r2.csv`. | `da_duyet` |
| `ĐX-04` | `R-N009-03` | *(Chưa áp dụng cứng ở v1 — giữ nguyên `R-N009-03` bản v0; hộp nghi vấn đánh dấu `ambiguous_pending=yes` nếu lọt vào mẫu QC 5).* | `cho_duyet` |

## 1. Năm lớp cố định & khoảng kích thước tham chiếu (Bảng 4.3 · mét)

| Lớp | Dài `l` (m) | Rộng `w` (m) | Cao `h` (m) | Quy ước phân loại nhanh |
| --- | --- | --- | --- | --- |
| `Car` | 3,8–5,3 | 1,7–2,1 | 1,4–2,1 | Ô tô con, SUV, bán tải/van chở người không thùng hàng rời |
| `Truck` | 2,0–16,0 | 1,5–2,6 | 0,8–4,1 | Xe tải thùng kín/hở, xe chở hàng chuyên dụng, đầu kéo |
| `Bus` | 10,0–18,5 | 2,5–3,1 | 3,0–3,5 | Xe buýt, xe khách cỡ lớn (lưu ý Bus VF rộng ~2,9 m) |
| `Cyclist` | 1,6–3,5 | 0,5–1,5 | 1,4–2,0 | Người **đang ngồi điều khiển** xe đạp / xe máy (1 hộp ôm cả người và xe) |
| `Pedestrian` | 0,3–0,9 | 0,3–0,9 | 0,9–1,95 | Người đi bộ, đứng, hoặc **đang dắt xe** (chân ở mặt đường) |

## 2. Quy tắc gán & cổng QC vòng 2 (Rule ID)

- **`[R-N009-01]` Che khuất (`occluded`):** Bật `occluded = 1` khi **≥ 15–20%** thân vật bị che khuất trên camera/LiDAR; dưới ngưỡng đó để `occluded = 0`.
- **`[R-N009-02]` Thưa điểm & lọc hộp ma (`ĐX-01`):** Vật hợp lệ trong `≤ 50 m` có `≥ 5` điểm LiDAR (hoặc thấy rõ trên camera) phải có hộp. Hộp ở `> 30 m` có `< 55` điểm hoặc `≤ 30 m` có `< 20` điểm / `z_span < 0,35 m` bị `R_FAR_SPARSE` gắn cờ phải xác minh bằng camera; không thấy vật thật thì xóa ngay.
- **`[R-N009-03]` Hướng đầu xe (`yaw`):** Mũi tên hướng hộp chỉ về **đầu vật** theo ảnh camera (đèn pha = đầu, đèn hậu = đuôi). Sai lệch mục tiêu `≤ 30°`; lệch `30°–90°` là lỗi chính, `> 90°` (ngược đầu) là **lỗi nặng**.
- **`[R-N009-04]` Đáy hộp chạm mặt đường (`ĐX-03`):** Bắt buộc kiểm view **Side** và chạy cổng `R_DAY` trước khi chuyền. Hạ/nâng **cả hộp** để khoảng hở/chìm đáy **≤ 0,30 m** (mục tiêu chuẩn **≤ 0,20 m**).
- **`[R-N009-05]` Kích thước & tâm hộp (`ĐX-02`):** Không để sót cờ `R_SIZE` (Bảng 4.3 ± 15%), ưu tiên siết `± 5%` cho `Car`/`Truck`/`Bus` và `± 10%` cho `Pedestrian`/`Cyclist`; tâm ôm cụm điểm đạt `BEV-IoU ≥ 0,70` (lệch tâm `≤ 0,30 m`).
- **`[R-N009-06]` Cổng QC bắt buộc & ca mơ hồ:** Trước khi chuyền mỗi lượt ở vòng 2, bắt buộc chạy `python ket-qua/checks.py <snapshot> --data-vf <Data-VF>` trên đúng task CVAT gốc (không tạo task mới làm đổi `box_id`). Mọi cờ còn lại phải sửa hết hoặc ghi rõ lý do giữ lại vào `ket-qua/audit_log_r2.csv` (có cột `co_bi_script_co` = `co`/`khong`).

## 3. Bảng mã lỗi chốt (E1–E8)

Giữ nguyên 8 mã lỗi `E1–E8` từ bản v0 (`E1` hướng, `E2` đáy `z`, `E3` kích thước, `E4` lớp, `E5` thiếu vật, `E6` hộp ma, `E7` lệch tâm, `E8` `occluded`).
