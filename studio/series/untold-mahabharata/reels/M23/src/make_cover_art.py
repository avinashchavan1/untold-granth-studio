"""Cover art of M23: the clean picture at 0.6 s with the hanging fish lowered to the arrow tip, so the title does not cover it.
python3 make_cover_art.py <clean picture> <out.png>"""
import sys, cv2, numpy as np
a = cv2.imread(sys.argv[1])[..., :3].astype("f"); DY = 235; X0, Y1 = 590, 445
b, g, r = [a[:Y1, X0:, k] for k in range(3)]; m = (r - b > -4).astype("u1"); k, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(m, np.ones((5, 5), "u1")))
m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype("u1") if k > 1 else m
al = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), "u1")).astype("f"), (0, 0), 1.0)[..., None]; fish = a[:Y1, X0:].copy()
sky = a.copy(); hole = np.zeros(a.shape[:2], "u1"); hole[:Y1, X0:] = cv2.dilate(m, np.ones((9, 9), "u1"))
for y in range(Y1):   # clean sky: each row takes its own colour from the free sky beside the fish
    h = hole[y] > 0
    if h.any(): free = ~h; xs = np.flatnonzero(free & (np.arange(1080) > 420)); sky[y, h] = np.stack([np.interp(np.flatnonzero(h), xs, cv2.GaussianBlur(sky[y:y + 1, xs, c], (0, 0), 12)[0]) for c in range(3)], 1)
sky[:Y1, X0:] = np.where(cv2.dilate(hole[:Y1, X0:], np.ones((15, 15), "u1"))[..., None] > 0, cv2.GaussianBlur(sky[:Y1, X0:], (0, 0), 5), sky[:Y1, X0:])
o = sky.copy(); o[DY:DY + Y1, X0:] = o[DY:DY + Y1, X0:] * (1 - al) + fish * al
rod = al[4:5].repeat(DY + 6, 0); o[:DY + 6, X0:] = o[:DY + 6, X0:] * (1 - rod) + fish[4:5].repeat(DY + 6, 0) * rod
cv2.imwrite(sys.argv[2], o.clip(0, 255).astype("u1"))
