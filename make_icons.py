"""Generate PWA icons with a music note on a warm yellow background."""
import os
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(__file__), "icons")
os.makedirs(OUT, exist_ok=True)

for size in (192, 512):
    img = Image.new("RGB", (size, size), (245, 200, 76))
    d = ImageDraw.Draw(img)
    # rounded inner panel
    m = int(size * 0.12)
    d.rounded_rectangle([m, m, size - m, size - m], radius=int(size * 0.18),
                        fill=(2, 3, 10))
    # note head
    cx, cy = int(size * 0.46), int(size * 0.66)
    r = int(size * 0.10)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 200, 76))
    # note stem
    sx = cx + r - int(size * 0.02)
    d.rectangle([sx - int(size * 0.025), int(size * 0.30), sx + int(size * 0.025), cy],
                fill=(245, 200, 76))
    # flag
    d.polygon([(sx, int(size * 0.30)), (sx + int(size * 0.20), int(size * 0.36)),
               (sx, int(size * 0.44))], fill=(245, 200, 76))
    img.save(os.path.join(OUT, f"icon-{size}.png"))
    print(f"wrote icon-{size}.png")
