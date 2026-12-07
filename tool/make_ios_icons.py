#!/usr/bin/env python3
"""Generate a complete iOS AppIcon.appiconset from one source image."""
import json
import os
import sys

from PIL import Image

SRC = sys.argv[1]
BASE = "ios/Runner/Assets.xcassets/AppIcon.appiconset"
os.makedirs(BASE, exist_ok=True)

src = Image.open(SRC).convert("RGBA")
side = max(src.size)
# Center the source on an opaque square canvas (iOS marketing icon forbids alpha).
canvas = Image.new("RGB", (side, side), (255, 255, 255))
if src.size != (side, side):
    x = (side - src.size[0]) // 2
    y = (side - src.size[1]) // 2
    canvas.paste(src, (x, y), src)
else:
    canvas = src.convert("RGB")

# (idiom, size_pt, scale) -> pixel size
SPEC = [
    ("iphone", 20, 2), ("iphone", 20, 3),
    ("iphone", 29, 2), ("iphone", 29, 3),
    ("iphone", 40, 2), ("iphone", 40, 3),
    ("iphone", 60, 2), ("iphone", 60, 3),
    ("ipad", 29, 1), ("ipad", 29, 2),
    ("ipad", 40, 1), ("ipad", 40, 2),
    ("ipad", 76, 1), ("ipad", 76, 2),
    ("ipad", 83.5, 2),
    ("ios-marketing", 1024, 1),
]

images = []
for idiom, size_pt, scale in SPEC:
    px = int(size_pt * scale)
    name = "AppIcon-%s-%s@%sx.png" % (idiom, size_pt, scale)
    img = canvas.resize((px, px), Image.LANCZOS)
    img.save(os.path.join(BASE, name))
    images.append({
        "filename": name,
        "idiom": idiom,
        "scale": "%sx" % scale,
        "size": "%sx%s" % (size_pt, size_pt),
    })

contents = {"images": images, "info": {"author": "xcode", "version": 1}}
with open(os.path.join(BASE, "Contents.json"), "w") as f:
    json.dump(contents, f, indent=2)
print("generated %d icons in %s" % (len(images), BASE))
