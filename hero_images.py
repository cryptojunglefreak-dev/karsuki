# -*- coding: utf-8 -*-
"""Prepares the homepage "restoration" hero images.

Usage:  python3 hero_images.py before.jpg after.jpg
Needs:  pip install opencv-python numpy pillow

Both photos must have the same size and framing (same camera, car in the same
place). The script removes 1-3 px drift, then writes to ../assets/hero/:
  before/after .webp + .jpg     desktop (full frame)
  before-m/after-m .webp + .jpg phones (crop around the car)
  map.webp                      top half = car mask, bottom half = dissolve order
"""
import sys, os
import cv2, numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets", "hero")
MAX_W = 2400
# car bounding box, as a fraction of the frame (left, top, right, bottom)
CAR = (0.440, 0.385, 0.960, 0.745)
# phone crop: left edge and width, as a fraction of the frame width
MOBILE = (0.392, 0.608)
Q_DESK, Q_MOB = 74, 72


def main(fb, fa):
    b, a = cv2.imread(fb), cv2.imread(fa)
    if a.shape != b.shape:
        raise SystemExit("Different sizes: %s vs %s" % (b.shape, a.shape))
    h, w = a.shape[:2]
    box = [int(CAR[0]*w), int(CAR[1]*h), int(CAR[2]*w), int(CAR[3]*h)]

    # 1. align the background of "after" to "before"
    ga, gb = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)
    bg = np.full((h, w), 255, np.uint8)
    bg[box[1]:box[3], box[0]:box[2]] = 0
    M = np.eye(2, 3, dtype=np.float32)
    cc, M = cv2.findTransformECC(gb, ga, M, cv2.MOTION_AFFINE,
                                 (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-7), bg, 5)
    a = cv2.warpAffine(a, M, (w, h), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    print("alignment score %.4f" % cc, M.round(4).tolist())
    if cc < 0.9:
        print("WARNING: the two photos do not line up well; the effect will show a double image.")

    # 2. car mask = everything that differs between the photos, holes filled
    d = cv2.absdiff(cv2.GaussianBlur(a, (0, 0), 2.0), cv2.GaussianBlur(b, (0, 0), 2.0)).max(2)
    m = np.zeros((h, w), np.uint8)
    m[box[1]:box[3], box[0]:box[2]] = (d > 13)[box[1]:box[3], box[0]:box[2]]
    k = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, k(15))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, k(7))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    m = (lab == 1 + st[1:, cv2.CC_STAT_AREA].argmax()).astype(np.uint8)
    inv, lab, st, _ = cv2.connectedComponentsWithStats(1 - m)          # fill holes
    for i in range(1, inv):
        if st[i, cv2.CC_STAT_AREA] < 0.01*w*h: m[lab == i] = 1
    m = cv2.dilate(m, k(7))
    mask = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2.2)

    # 3. dissolve order: organic noise + slight front-to-back drift + rust goes last
    rng = np.random.default_rng(22)
    f = np.zeros((h, w), np.float32); amp = 1.0
    for cells in (7, 14, 28, 60, 130):
        g = rng.random((int(cells*h/w)+3, cells+3)).astype(np.float32)
        f += amp*cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC); amp *= 0.52
    hsv = cv2.cvtColor(b, cv2.COLOR_BGR2HSV).astype(np.float32)
    rust = ((hsv[..., 0] < 18) & (hsv[..., 1] > 70)).astype(np.float32)
    rust = cv2.GaussianBlur(rust, (0, 0), 9)
    on = m > 0
    z = lambda v: (v - v[on].mean()) / (v[on].std() + 1e-6)
    xx = np.tile(np.linspace(0, 1, w, dtype=np.float32), (h, 1))
    f = z(f) + 0.55*z(xx) + 0.35*z(rust)
    # equalise, so the restored area grows evenly with the mouse
    s = np.sort(f[on]); T = np.interp(f, s, np.linspace(0, 1, s.size)).astype(np.float32)
    T = cv2.GaussianBlur(T, (0, 0), 1.2)

    # 4. export
    os.makedirs(OUT, exist_ok=True)
    def save(img, name, q):
        im = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        im.save(os.path.join(OUT, name+".webp"), quality=q, method=6)
        im.save(os.path.join(OUT, name+".jpg"), quality=q+4, optimize=True, progressive=True)
    for img, nm in ((b, "before"), (a, "after")):
        x0, x1 = int(round(MOBILE[0]*w)), int(round((MOBILE[0]+MOBILE[1])*w))
        mob = img[:, x0:x1]
        s = min(1.0, 900.0/mob.shape[1])
        save(cv2.resize(mob, None, fx=s, fy=s, interpolation=cv2.INTER_AREA), nm+"-m", Q_MOB)
        s = min(1.0, float(MAX_W)/w)
        save(cv2.resize(img, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else img, nm, Q_DESK)
    mw, mh = 896, int(round(896*h/w/2)*2)
    top = cv2.resize(mask, (mw, mh), interpolation=cv2.INTER_AREA)
    bot = cv2.resize(T, (mw, mh), interpolation=cv2.INTER_AREA)
    Image.fromarray((np.vstack([top, bot]).clip(0, 1)*255).astype(np.uint8)).convert("RGB").save(
        os.path.join(OUT, "map.webp"), quality=88, method=6)
    for n in sorted(os.listdir(OUT)):
        print("%-18s %4d KB" % (n, os.path.getsize(os.path.join(OUT, n))//1024))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
