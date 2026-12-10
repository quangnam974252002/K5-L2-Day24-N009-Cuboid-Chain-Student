# TEAM · Day 24

- Mã nhóm: N009
- Lớp: Chuyên sâu A

Dùng bí danh hoặc mã vai. Điền lịch theo từng vòng. T là tác giả, K1 và K2 là hai người kiểm khác nhau.

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | TA | TB | TC | TC | TB |
| L2 | TB | TC | TD | TD | TC |
| L3 | TC | TD | TA | TA | TD |
| L4 | TD | TA | TB | TB | TA |

| Trách nhiệm | Thành viên |
| --- | --- |
| Guideline và mã lỗi | Đào Vũ Ngọc Anh (TA) |
| Gom audit và snapshot | Trần Đức Hải (TB) |
| Sprint script | Nguyễn Sơn Tùng (TC) |
| Nghiệm thu QC 5 | Phạm Quang Nam (TD) |

## Việc đã làm và thay đổi áp dụng ở vòng 2 (mỗi thành viên)

| Mã vai | Thành viên | Việc chính đã làm | Thay đổi đã áp dụng ở vòng 2 |
| --- | --- | --- | --- |
| `TA` | Đào Vũ Ngọc Anh | Tác giả `L1` (86→79 hộp), soạn `guideline_v0/v1.md` & `cr_form.csv` (`ĐX-01..04`) | Chạy cổng `R_SIZE_STRICT` trước khi lưu `L1`, giảm lỗi `E3` tác giả từ `0,57` xuống `0,125`/10 hộp (`98,9%` mục tiêu) |
| `TB` | Trần Đức Hải | Tác giả `L2` (150→66 hộp), gom `audit_log_r1/r2.csv` & lập `member_report_v0/v1.md` | Quét kỹ `E5` và kiểm view Side qua `R_DAY`, giảm tổng lỗi tác giả ở `L2` từ `0,77` xuống `0,303`/10 hộp (`75,3%` mục tiêu) |
| `TC` | Nguyễn Sơn Tùng | Tác giả `L3` (197→72 hộp), xây `checks.py` (7 luật) & đo `script_eval` r1/r2 | Sửa trực tiếp cùng ID trên 1 task và chạy cổng QC, giảm cờ starter ở `L3_K2` từ `12` xuống `0` (`100%` mục tiêu) |
| `TD` | Phạm Quang Nam | Tác giả `L4` (189→43 hộp), bốc mẫu 64 hộp & 4 frame lập QC 5 (`Hold`) | Dùng cổng `R_FAR_SPARSE` lọc hộp ma tầm xa khi làm `K1`, giảm lỗi bỏ lọt từ `1,61` xuống `0,606`/10 hộp (`79,7%` mục tiêu) |
