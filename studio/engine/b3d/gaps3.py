# gaps3.py <set folder> <out folder> [0000,0128]: pure black gaps in finished place pictures become the soft brown shadow of the stone (lighten only, copies; YMAX=230 keeps to the part above the heads)
import cv2, numpy as np, os, sys
d, o = sys.argv[1:3]; os.makedirs(o, exist_ok=True); n = 0
only = sys.argv[3].split(",") if len(sys.argv) > 3 else None
YMAX = int(os.environ.get("YMAX", 9999)); T = np.array([52, 66, 84], "f")
for f in sorted(x for x in os.listdir(d) if x.endswith(".png") and "tmp" not in x):
    if only and f[:4] not in only: continue
    a = cv2.imread(d + "/" + f, -1); rgb = a[..., :3].astype("f"); hi = rgb.max(2)
    k, lab, st, _ = cv2.connectedComponentsWithStats((hi < 16).astype("u1"), connectivity=8)
    keep = np.isin(lab, [i for i in range(1, k) if 12 <= st[i, 4] <= 900 and st[i, 1] + st[i, 3] < YMAX]).astype("u1")
    near = cv2.dilate(keep, np.ones((7, 7), "u1")) & (hi < 70)
    w = cv2.GaussianBlur(cv2.dilate(near.astype("u1"), np.ones((3, 3), "u1")).astype("f"), (0, 0), .8)[..., None]
    a[..., :3] = (rgb + np.clip(T - rgb, 0, None) * w).clip(0, 255).astype("u1"); n += int(keep.sum())
    cv2.imwrite(o + "/" + f, a)
print(os.path.basename(d), "black pixels lifted:", n)
