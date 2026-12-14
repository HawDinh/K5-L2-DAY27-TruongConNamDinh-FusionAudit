"""Reproduce P2 numeric evidence only; does not open images or read sequence 05.
Run: python3 ket-qua/van_evidence.py --pack /path/to/day27_practice
Prints CSV to stdout. Does not modify flags, thresholds or the audit log.
"""
import argparse
import csv
import math
from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from fusion_checks_l2 import load_context
from day27_geometry import read_pcd_xyz, points_in_box

PLAN = [(2,5,2,'cam01'),(2,5,7,'cam03'),(2,15,9,'cam05'),
        (3,0,1,'cam05'),(3,1,10,'cam05'),(3,5,2,'cam01'),
        (3,6,2,'cam01'),(3,10,2,'cam01'),(3,11,4,'cam01'),
        (3,12,4,'cam01'),(3,11,6,'cam03')]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pack', type=Path, required=True)
    args = parser.parse_args()
    th = yaml.safe_load((ROOT / 'ket-qua/thresholds.yaml').read_text())
    contexts = {n: load_context(args.pack / f'sequence_{n:02d}', th) for n in (2,3)}
    writer = csv.writer(sys.stdout)
    writer.writerow(['seq','frame','track_id','cam','speed_ms','x','y','yaw_deg','points','residual_px'])
    for n, frame, tid, cam in PLAN:
        ctx = contexts[n]
        obj = next(o for f in ctx['labels'] if f['frame'] == frame
                   for o in f['objects'] if o['track_id'] == tid)
        cloud = read_pcd_xyz(ctx['dir'] / f'lidar/{frame:06d}.pcd')
        above = cloud[cloud[:,2] > obj['z'] - obj['h']/2 + 0.2]
        px = next((r['px'] for r in ctx['residuals'] if
                   (r['frame'],r['track_id'],r['cam']) == (frame,tid,cam)), None)
        writer.writerow([ctx['seq'],frame,tid,cam,round(ctx['speeds'][tid],3),
                         round(obj['x'],4),round(obj['y'],4),round(math.degrees(obj['yaw']),2),
                         points_in_box(above,obj),round(px,3) if px is not None else ''])

if __name__ == '__main__':
    main()
