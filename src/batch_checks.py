"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
Box rules are retained from Day 24. Lot thresholds are documented in audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def peers(self, cls, count):
        return [rows[cls] for name, rows in self.all_metrics.items()
                if name != self.name and cls in rows and rows[cls][count] >= MIN_SAMPLE]

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def batch_rule_base(lot, ctx):
    evidence = {}
    for cls, row in ctx.metrics.items():
        peers = ctx.peers(cls, "n_ground")
        if row["n_ground"] < MIN_SAMPLE or len(peers) < MIN_PEERS:
            continue
        median = row["median_base_minus_ground_m"]
        reference = statistics.median(p["median_base_minus_ground_m"] for p in peers)
        if abs(median) > 0.25 and abs(median - reference) > 0.25:
            evidence[f"median_base_{cls.lower()}"] = row["median_base_m"]
            evidence[cls] = {"peer_base_minus_ground_m": reference}
    return {"flag": bool(evidence), "type": "L-Z" if evidence else "L-NONE", "evidence": evidence}


MIN_SAMPLE = 5
MIN_PEERS = 2


def class_metrics(boxes, ctx, flags):
    counts = {}
    for _, frame, box_id, label, code, _ in flags:
        counts.setdefault(label, set()).add((frame, box_id, code))
    result = {}
    for cls, bounds in SIZES.items():
        group = [box for box in boxes if box["label"] == cls]
        if not group:
            continue
        ground_offsets, point_xy, point_xyz, yaw_differences = [], [], [], []
        for box in group:
            ground = ctx.ground_z(box)
            if ground is not None:
                ground_offsets.append(base(box) - ground)
            points = ctx.points_in(box)
            if len(points) >= 20:
                delta = points[:, :3].mean(axis=0) - [box[k] for k in "xyz"]
                point_xy.append(delta[:2].tolist())
                point_xyz.append(float(np.linalg.norm(delta)))
            if cls == "Cyclist":
                cars = [car for car in ctx.neighbors(box, 8) if car["label"] == "Car"]
                if cars:
                    car = min(cars, key=lambda c: math.hypot(c["x"] - box["x"], c["y"] - box["y"]))
                    yaw_differences.append(abs(math.remainder(box["yaw"] - car["yaw"], math.tau)))
        n = len(group)
        result[cls] = {
            "n": n,
            "median_size_m": [statistics.median(box[key] for box in group) for key in "lwh"],
            "within_table_4_3": sum(
                all(low <= box[k] <= high for k, (low, high) in zip("lwh", bounds))
                for box in group
            ) / n,
            "median_base_m": statistics.median(map(base, group)),
            "reference_base_m": REF_BASE[cls],
            "n_ground": len(ground_offsets),
            "median_base_minus_ground_m": statistics.median(ground_offsets) if ground_offsets else None,
            "n_point_centers": len(point_xyz),
            "median_point_distance_m": statistics.median(point_xyz) if point_xyz else None,
            "median_point_xy_offset_m": np.median(point_xy, axis=0).tolist() if point_xy else None,
            "n_near_car": len(yaw_differences),
            "opposite_yaw_fraction": (
                sum(angle > math.radians(135) for angle in yaw_differences) / len(yaw_differences)
                if yaw_differences else None
            ),
            "box_flag_rates": {
                code: sum(flag == code for _, _, flag in counts.get(cls, ())) / n
                for code in ("E2", "E3", "E6")
            },
        }
    return result


def batch_rule_size(lot, ctx):
    evidence = {}
    for cls, row in ctx.metrics.items():
        peers = ctx.peers(cls, "n")
        if row["n"] < MIN_SAMPLE or len(peers) < MIN_PEERS:
            continue
        reference = [statistics.median(p["median_size_m"][i] for p in peers) for i in range(3)]
        ratios = [value / ref for value, ref in zip(row["median_size_m"], reference)]
        peer_in43 = statistics.median(p["within_table_4_3"] for p in peers)
        collapsed_table_4_3 = (
            row["box_flag_rates"]["E3"] >= 0.25
            and row["within_table_4_3"] <= 0.10
            and peer_in43 - row["within_table_4_3"] >= 0.30
        )
        if any(abs(ratio - 1) >= 0.15 for ratio in ratios) or collapsed_table_4_3:
            evidence[cls] = {
                "peer_median_size_m": reference,
                "size_ratios": ratios,
                "within_table_4_3": row["within_table_4_3"],
                "e3_rate": row["box_flag_rates"]["E3"],
            }
    return {"flag": bool(evidence), "type": "L-SIZE", "evidence": evidence}


def batch_rule_xy(lot, ctx):
    evidence = {}
    for cls, row in ctx.metrics.items():
        peers = ctx.peers(cls, "n_point_centers")
        if row["n_point_centers"] < MIN_SAMPLE or len(peers) < MIN_PEERS:
            continue
        reference = np.median([p["median_point_xy_offset_m"] for p in peers], axis=0)
        offset = np.asarray(row["median_point_xy_offset_m"])
        if np.linalg.norm(offset) > 0.3 and np.linalg.norm(offset - reference) > 0.3:
            evidence[cls] = {"peer_point_xy_offset_m": reference.tolist()}
    return {"flag": bool(evidence), "type": "L-XY", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    row = ctx.metrics.get("Cyclist", {})
    peers = ctx.peers("Cyclist", "n_near_car")
    evidence = {}
    if row.get("n_near_car", 0) >= MIN_SAMPLE and len(peers) >= MIN_PEERS:
        reference = statistics.median(p["opposite_yaw_fraction"] for p in peers)
        if row["opposite_yaw_fraction"] >= 0.6 and row["opposite_yaw_fraction"] - reference >= 0.3:
            evidence["Cyclist"] = {"peer_opposite_yaw_fraction": reference}
    return {"flag": bool(evidence), "type": "L-YAW", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    contexts, all_metrics = {}, {}
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        first_flag = len(flags)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        ctx.metrics = all_metrics[name] = class_metrics(boxes, ctx, flags[first_flag:])
        ctx.name = name
        ctx.all_metrics = all_metrics
        contexts[name] = boxes, ctx
        table.extend(class_table(name, boxes))
    for name, (boxes, ctx) in contexts.items():
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name,
                                "class_metrics": ctx.metrics})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {},
                                   "class_metrics": ctx.metrics}])
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
