"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

Day 24 · Nhóm N009 (7 rules: 3 starter rules + 4 custom geometric rules).
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


def _corners(b):
    c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
    return [
        (b["x"] + c * u - s * v, b["y"] + s * u + c * v)
        for u, v in (
            (b["l"] / 2, b["w"] / 2),
            (-b["l"] / 2, b["w"] / 2),
            (-b["l"] / 2, -b["w"] / 2),
            (b["l"] / 2, -b["w"] / 2),
        )
    ]


def _poly_area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def _cross(p, q, a, b):
    dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], b[0] - a[0], b[1] - a[1]
    t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / (dx * ey - dy * ex)
    return p[0] + t * dx, p[1] + t * dy


def _clip(subject, clipper):
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        inside = lambda p: (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) >= 0
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    out.append(_cross(p, q, (ax, ay), (bx, by)))
                out.append(q)
            elif inside(p):
                out.append(_cross(p, q, (ax, ay), (bx, by)))
        if not out:
            return []
    return out


def bev_iou(a, b):
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > (a["l"] + b["l"]) / 2 + 1.0:
        return 0.0
    inter = _clip(_corners(a), _corners(b))
    inter_area = _poly_area(inter) if len(inter) >= 3 else 0.0
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter_area
    return inter_area / union if union > 0 else 0.0


def yaw_diff(a, b):
    d = abs(a - b) % math.tau
    return min(d, math.tau - d)


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[
            (u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(z - box["z"]) <= box["h"] / 2)
        ]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [
            other
            for other in self.boxes
            if other["id"] != box["id"]
            and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius
        ]


# --- 3 starter rules ---

def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(
        not low <= box[axis] <= high for axis, (low, high) in zip(("l", "w", "h"), bounds)
    ) else []


def rule_pts(box, ctx):
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# --- 4 custom rules (Nhóm N009) ---

def rule_overlap(box, ctx):
    """E6: hai hộp chồng lấn BEV-IoU > 0.30 trong cùng frame (hộp trùng/ma)."""
    for other in ctx.neighbors(box, (box["l"] + 16.0) / 2):
        if bev_iou(box, other) > 0.30:
            return ["E6"]
    return []


def rule_far_sparse(box, ctx):
    """E6: hộp ma thưa điểm/phẳng: ở tầm xa (>30 m) có < 55 điểm LiDAR,
    hoặc ở gần (<=30 m) có < 20 điểm hoặc cụm điểm phẳng (z_span < 0.35 m)."""
    pts = ctx.points_in_box(box)
    n = len(pts)
    if n < 5:
        return []  # đã được rule_pts bắt riêng
    dist = math.hypot(box["x"], box["y"])
    z_span = float(pts[:, 2].max() - pts[:, 2].min()) if n >= 2 else 0.0
    if (dist > 30.0 and n < 55) or (dist <= 30.0 and (n < 20 or z_span < 0.35)):
        return ["E6"]
    return []


def rule_size_strict(box, ctx):
    """E3: siết kích thước ngoài Bảng 4.3 ±5% (bắt sớm ca sai kích thước nhẹ hơn ngưỡng ±15%
    của rule_size và hỗ trợ chuẩn bị cho yêu cầu siết dung sai ở vòng 2)."""
    bounds = tuple((low * 0.95, high * 1.05) for low, high in SIZES[box["cls"]])
    return ["E3"] if any(
        not low <= box[axis] <= high for axis, (low, high) in zip(("l", "w", "h"), bounds)
    ) else []


def rule_yaw_neighbor(box, ctx):
    """E1: xe (Car/Truck/Bus) quay ngược hướng (>140°) so với >= 2 xe sát cạnh (<8 m)
    và không cùng hướng với xe nào lân cận — nghi ngược đầu 180°."""
    if box["cls"] not in {"Car", "Truck", "Bus"}:
        return []
    nb = [o for o in ctx.neighbors(box, 8.0) if o["cls"] in {"Car", "Truck", "Bus"}]
    if len(nb) < 2:
        return []
    opp = sum(1 for o in nb if math.degrees(yaw_diff(box["yaw"], o["yaw"])) > 140.0)
    same = sum(1 for o in nb if math.degrees(yaw_diff(box["yaw"], o["yaw"])) < 40.0)
    return ["E1"] if opp >= 2 and same == 0 else []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (
                key in seen
                or not ident
                or row["class"] not in SIZES
                or not all(map(math.isfinite, box.values()))
                or min(box["l"], box["w"], box["h"]) <= 0
                or row["occluded"] not in {"0", "1"}
            ):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(
                    dict(box, frame=f, id=ident, cls=row["class"], occluded=row["occluded"] == "1")
                )
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {
        "khop": hits,
        "audit_so_duoc": len(observed),
        "audit_ngoai_mau": len(keys - observed),
        "co_duy_nhat": len(raised),
        "recall": hits / len(observed) if observed else None,
        "precision": hits / len(raised) if raised else None,
    }


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument(
        "--audit",
        type=Path,
        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: dùng scripts/script_eval.py",
    )
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [
        (f"R_{name[5:].upper()}", rule)
        for name, rule in globals().items()
        if name.startswith("rule_") and callable(rule)
    ]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
