# -*- coding: utf-8 -*-
"""Makes light WebP copies of the site photos (originals in /KARSUKI/ stay untouched).

Usage:  python3 web_images.py /path/to/site/KARSUKI      (needs: pip install pillow)
Run it after adding a new photo to build.py or script.js, then run build.py.
Writes ../assets/img/<name>-<size>.webp :  t = 176 px thumbnail, 400, 800, l = full size (max 1920 px)
"""
import os, re, sys
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets", "img")
SIZES = {"t": (176, 78), "400": (400, 82), "800": (800, 83), "l": (1920, 84)}


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", os.path.splitext(os.path.basename(name))[0].lower()).strip("-")


def used():
    """photo -> which sizes the site needs"""
    import build
    need = {}
    def add(n, *tags): need.setdefault(os.path.basename(n), set()).update(tags)
    for k in build.KITS.values():
        for p in k["images"]: add(p, "t", "l")
        add(k["card"], "400", "800")
    for n in build.EXTRA_IMAGES: add(n, "l")
    for n in ("1.jpg", "2.jpeg", "3.jpg", "4.jpg", "wrc-1.jpg"): add(n, "800")
    return sorted(need.items())


def main(src):
    os.makedirs(OUT, exist_ok=True)
    seen, before, after = {}, 0, 0
    for n, tags in used():
        p, s = os.path.join(src, n), slug(n)
        if not os.path.exists(p):
            print("missing:", n); continue
        if s in seen: raise SystemExit("two photos share one name: %s / %s" % (n, seen[s]))
        seen[s] = n
        im = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
        orig = os.path.getsize(p); before += orig if "l" in tags else 0
        for tag, (w, q) in SIZES.items():
            if tag not in tags: continue
            v = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            f = os.path.join(OUT, "%s-%s.webp" % (s, tag))
            v.save(f, quality=q, method=6)
            if tag == "l":
                while os.path.getsize(f) > orig * 0.97 and q > 70:      # already strongly compressed source
                    q -= 4; v.save(f, quality=q, method=6)
                after += os.path.getsize(f)
    print("%d photos, full size: %.1f MB -> %.1f MB" % (len(seen), before / 1e6, after / 1e6))


if __name__ == "__main__":
    if len(sys.argv) != 2: raise SystemExit(__doc__)
    main(sys.argv[1])
