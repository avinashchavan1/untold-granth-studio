"""The faces large, before a film is joined: eyes.py <layers folder> <out.jpg> <shot_who>:x,y,w ... [n=10]   (x,y,w = the box around the face, 720x1280) -> one row per shot, the face enlarged at n moments.
Look at every eye: iris seen, both eyes to one point, no white-only eye (M23 shot 1: 205 pictures passed at sheet size, the eye was only white)."""
import sys, os, cv2, numpy as np
root, out = sys.argv[1:3]; N = int(sys.argv[-1]) if sys.argv[-1].isdigit() else 10; rows = []
for q in [a for a in sys.argv[3:] if ":" in a]:
    d, b = q.split(":"); x, y, w = [int(v) for v in b.split(",")]; F = sorted(f for f in os.listdir(root + "/" + d) if f.endswith(".png") and "tmp" not in f); row = []
    for i in np.linspace(0, len(F) - 1, N).astype(int):
        a = cv2.imread(root + "/" + d + "/" + F[i], -1).astype("f") / 65535; im = np.where(a[..., 3:] > .6, a[..., :3], .6)[y:y + w, x:x + w]
        p = (np.clip(cv2.resize(im, (300, 300), interpolation=cv2.INTER_CUBIC), 0, 1) * 255).astype("u1"); cv2.putText(p, d[:3] + F[i][:4], (6, 24), 0, .7, (0, 0, 255), 2); row.append(p)
    rows.append(np.hstack(row))
cv2.imwrite(out, np.vstack(rows))
