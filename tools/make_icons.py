#!/usr/bin/env python3
"""Generate Android launcher icons from assets/icon512.png (Ali Moez AM logo)."""
from PIL import Image, ImageDraw
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "icon512.png"
if not SRC.exists():
    SRC = ROOT / "assets" / "logo.png"
if not SRC.exists():
    print("icon source not found", file=sys.stderr); sys.exit(1)

src = Image.open(SRC).convert("RGB")
# src is already square white-background logo; use it directly
def make_square(img, size, bg=(255,255,255)):
    iw, ih = img.size
    scale = min(size/iw, size/ih)
    nw, nh = max(1,int(iw*scale)), max(1,int(ih*scale))
    resized = img.resize((nw,nh), Image.LANCZOS)
    canvas = Image.new("RGB", (size,size), bg)
    canvas.paste(resized, ((size-nw)//2, (size-nh)//2))
    return canvas

def make_foreground(size):
    canvas = Image.new("RGBA", (size,size), (0,0,0,0))
    target = int(size*0.72)
    bg = Image.new("RGB", (target,target), (255,255,255))
    sq = make_square(src, target)
    canvas.paste(sq, ((size-target)//2, (size-target)//2))
    return canvas

def make_round(square_img):
    size = square_img.size[0]
    mask = Image.new("L", (size,size), 0)
    ImageDraw.Draw(mask).ellipse((0,0,size,size), fill=255)
    out = Image.new("RGBA", (size,size), (0,0,0,0))
    out.paste(square_img.convert("RGBA"), (0,0))
    out.putalpha(mask)
    return out

densities = {"mipmap-mdpi":48,"mipmap-hdpi":72,"mipmap-xhdpi":96,"mipmap-xxhdpi":144,"mipmap-xxxhdpi":192}
base = ROOT / "android" / "app" / "src" / "main" / "res"
for d, sz in densities.items():
    sq = make_square(src, sz).convert("RGBA")
    fg_size = int(sz*432/192)
    fg = make_foreground(fg_size)
    rd = make_round(sq)
    out = base / d
    out.mkdir(parents=True, exist_ok=True)
    sq.save(out/"ic_launcher.png")
    fg.save(out/"ic_launcher_foreground.png")
    rd.save(out/"ic_launcher_round.png")
    print(d, sz, "fg", fg_size)
print("icons written to", base)
