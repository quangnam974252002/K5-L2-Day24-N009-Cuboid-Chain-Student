# Session · Day 24 · Nhóm N009

- **Mã nhóm:** N009
- **Lớp:** Chuyên sâu A
- **SEED:** `24009`
- **SHA256 danh sách frame (`local/frames.txt`):** `b356d5603f36d378a31460f58e7a3060ce97ccc1289991a88719be90ba765452`
- **Số thành viên:** 4 (24 frame, mỗi phần việc 6 frame)

## Thành viên và vai phụ trách cố định

| Mã vai | Thành viên | Vai phụ trách |
| --- | --- | --- |
| `TA` | Đào Vũ Ngọc Anh | Guideline owner (Guideline và mã lỗi) |
| `TB` | Trần Đức Hải | Audit lead (Gom audit và snapshot) |
| `TC` | Nguyễn Sơn Tùng | Script lead (Sprint script, kiêm điều phối lịch chuyền) |
| `TD` | Phạm Quang Nam | QA lead (Nghiệm thu QC 5) |

## Lịch phần việc · Vòng 1 (`ket-qua/schedule.csv`)

| Phần việc | 6 frame được giao | T | K1 | K2 | Task ID CVAT |
| --- | --- | --- | --- | --- | --- |
| `L1` | `s03f12 s01f52 s04f00 s02f28 s04f08 s01f56` | TA | TB | TC | `41` (CVAT local máy TA) |
| `L2` | `s05f16 s04f44 s01f16 s04f52 s01f08 s05f04` | TB | TC | TD | CVAT local máy TB |
| `L3` | `s05f24 s01f28 s01f32 s04f20 s02f32 s02f24` | TC | TD | TA | CVAT local máy TC |
| `L4` | `s04f12 s03f52 s04f32 s03f00 s02f00 s01f36` | TD | TA | TB | CVAT local máy TD |

## Nhật ký thay đổi vòng 2 (`ket-qua/schedule_r2.csv`)

- Đã chạy `python scripts/session.py local/frames.txt TA TB TC TD --round 2 --out ket-qua/schedule_r2.csv` (giữ nguyên tác giả và 6 frame, đổi chỗ `K1 ↔ K2`, SHA256 giữ nguyên `b356d5603f36d378a31460f58e7a3060ce97ccc1289991a88719be90ba765452`).
- Áp dụng `ket-qua/guideline_v1.md` (theo `ĐX-01`, `ĐX-02`, `ĐX-03` đã duyệt) và dùng `ket-qua/checks.py` (7 luật) làm cổng QC trước khi chuyền mỗi lượt.

| Phần việc | 6 frame được giao | T | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- |
| `L1` | `s03f12 s01f52 s04f00 s02f28 s04f08 s01f56` | TA | TC | TB |
| `L2` | `s05f16 s04f44 s01f16 s04f52 s01f08 s05f04` | TB | TD | TC |
| `L3` | `s05f24 s01f28 s01f32 s04f20 s02f32 s02f24` | TC | TA | TD |
| `L4` | `s04f12 s03f52 s04f32 s03f00 s02f00 s01f36` | TD | TB | TA |
