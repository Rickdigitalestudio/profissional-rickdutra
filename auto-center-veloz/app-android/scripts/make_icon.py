#!/usr/bin/env python3
"""Gera os ícones do app Auto Center Veloz (quadrado vermelho + 'V' branco).
Saídas: res/mipmap-*/ic_launcher*.png e assets/www/icon-*.png.
Os PNGs não são versionados no GitHub — rode este script antes do 1º build."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "res")
WWW = os.path.join(ROOT, "assets", "www")
RED1, RED2, BG = (0xE8, 0x29, 0x0B), (0xFF, 0x3B, 0x1F), (0x05, 0x06, 0x0A)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def art(size, bg_transparent=False):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0) if bg_transparent else BG + (255,))
    sq = int(size * 0.78)
    off = (size - sq) // 2
    grad = Image.new("RGBA", (sq, sq))
    px = grad.load()
    for y in range(sq):
        for x in range(sq):
            px[x, y] = lerp(RED1, RED2, (x + y) / (2 * sq)) + (255,)
    mask = Image.new("L", (sq, sq), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, sq - 1, sq - 1], radius=int(sq * 0.22), fill=255)
    img.paste(grad, (off, off), mask)
    fs = int(sq * 0.62)
    font = ImageFont.truetype(FONT, fs)
    layer = Image.new("RGBA", (sq, sq), (0, 0, 0, 0))
    ImageDraw.Draw(layer).text((sq / 2, sq * 0.52), "V", font=font,
                               fill=(255, 255, 255, 255), anchor="mm")
    layer = layer.transform((sq, sq), Image.AFFINE, (1, -0.18, 0, 0, 1, 0), resample=Image.BICUBIC)
    img.paste(layer, (off, off), layer)
    return img

os.makedirs(WWW, exist_ok=True)
master = art(1024)
master.convert("RGB").save(os.path.join(WWW, "icon-1024.png"))
master.resize((512, 512), Image.LANCZOS).convert("RGB").save(os.path.join(WWW, "icon-512.png"))
master.resize((192, 192), Image.LANCZOS).convert("RGB").save(os.path.join(WWW, "icon-192.png"))

sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
fg = {"mdpi": 108, "hdpi": 162, "xhdpi": 216, "xxhdpi": 324, "xxxhdpi": 432}
for dens, sz in sizes.items():
    d = os.path.join(RES, f"mipmap-{dens}")
    os.makedirs(d, exist_ok=True)
    art(sz).convert("RGB").save(os.path.join(d, "ic_launcher.png"))
    sq = art(sz).convert("RGB")
    m = Image.new("L", (sz, sz), 0)
    ImageDraw.Draw(m).ellipse([0, 0, sz - 1, sz - 1], fill=255)
    out = Image.new("RGB", (sz, sz), BG)
    out.paste(sq, (0, 0), m)
    out.save(os.path.join(d, "ic_launcher_round.png"))
    art(fg[dens], bg_transparent=True).save(os.path.join(d, "ic_launcher_foreground.png"))
    if dens == "xxxhdpi":
        Image.new("RGB", (432, 432), BG).save(os.path.join(d, "ic_launcher_background.png"))
    print("mipmap", dens, "ok")
print("ALL OK")
