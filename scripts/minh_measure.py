"""Đo lại các mốc của Minh bằng số liệu, không mở ảnh hay ghi audit log."""
from pathlib import Path
import csv
import sys
from statistics import median

import numpy as np
import yaml

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "scripts"))
import fusion_checks_l2 as checks


def measure():
    config = yaml.safe_load((root / "ket-qua/thresholds.yaml").read_text(encoding="utf-8"))
    ctx = checks.load_context(root / "data/sequence_01", config)
    for frame, cam, tracks in [(0, "cam01", [1, 7]), (7, "cam03", [2, 7]),
                               (8, "cam03", [2, 7]), (9, "cam01", [3]), (10, "cam01", [3])]:
        rotations = np.asarray(ctx["calib"]["cam_to_velo_by_frame"][cam])[:, :3, :3]
        delta = rotations[frame] @ np.linalg.inv(rotations[max(frame - 1, 0)])
        angle = np.degrees(np.arccos(np.clip((np.trace(delta) - 1) / 2, -1, 1)))
        cloud = checks.read_pcd_xyz(ctx["dir"] / f"lidar/{frame:06d}.pcd")
        matches = [r for r in ctx["residuals"] if r["frame"] == frame and r["cam"] == cam]
        for tid in tracks:
            box = next(b for b in ctx["tracks"][tid] if b["frame"] == frame)
            points = cloud[cloud[:, 2] > box["z"] - box["h"]/2 + 0.2]
            px = next(r["px"] for r in matches if r["track_id"] == tid)
            yield [frame, cam, tid, round(ctx["speeds"][tid], 2), round(box["l"], 3),
                   checks.points_in_box(points, box), round(px, 2),
                   round(median(r["px"] for r in matches), 2), round(float(angle), 3)]


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["frame","cam","track_id","speed_ms","length_m","points","residual_px","camera_median_px","extrinsic_step_deg"])
    writer.writerows(measure())
