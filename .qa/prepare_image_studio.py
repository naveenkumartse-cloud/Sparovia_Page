"""Create the Image Studio sample pair.

One sample photograph (public/media/image-studio-original.jpg) is the source.
The 'before' frame is a deliberately degraded copy of that same photograph so
the comparison demonstrates the principle without inventing a new subject.
"""
from pathlib import Path
import random

from PIL import Image, ImageEnhance, ImageFilter

root = Path(__file__).resolve().parent.parent
media = root / "public" / "media"
media.mkdir(parents=True, exist_ok=True)

src = media / "image-studio-original.jpg"
before = media / "image-studio-before.jpg"

img = Image.open(src).convert("RGB")
# Normalise the delivered size: 1200 x 675 (16:9) keeps the pair light.
img = img.resize((1200, 675), Image.LANCZOS)
img.save(src, "JPEG", quality=88, optimize=True, progressive=True)

# Degrade: resize down then back up, soften, add grain, wash contrast.
small = img.resize((380, 214), Image.LANCZOS).resize((1200, 675), Image.LANCZOS)
small = small.filter(ImageFilter.GaussianBlur(2.1))
small = ImageEnhance.Contrast(small).enhance(0.76)
small = ImageEnhance.Color(small).enhance(0.72)
small = ImageEnhance.Brightness(small).enhance(1.05)

rng = random.Random(7)
px = small.load()
w, h = small.size
for y in range(h):
    for x in range(w):
        r, g, b = px[x, y]
        n = rng.randint(-17, 17)
        px[x, y] = (
            max(0, min(255, r + n)),
            max(0, min(255, g + n)),
            max(0, min(255, b + n)),
        )

small.save(before, "JPEG", quality=62, optimize=True, progressive=True)

print("original", img.size, src.stat().st_size)
print("before  ", small.size, before.stat().st_size)
