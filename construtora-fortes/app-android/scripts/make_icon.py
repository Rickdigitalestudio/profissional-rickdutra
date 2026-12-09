#!/usr/bin/env python3

"""Gera os ícones do app Construtora Fortes (quadrado terracota + 'F' branco).

Saídas: res/mipmap-*/ic_launcher*.png e assets/www/icon-*.png.

Os PNGs não são versionados no GitHub — rode este script antes do 1º build."""

import os

from PIL import Image, ImageDraw, ImageFont


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RES = os.path.join(ROOT, "res")

WWW = os.path.join(ROOT, "assets", "www")


TERRA1, TERRA2 = (0xC2, 0x5E, 0x1E), (0xE0, 0x8A, 0x3C)
GOLD = (0xD9, 0xA4, 0x41)
BG = (0x1C, 0x17, 0x10)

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
            px[x, y] = lerp(TERRA1, TERRA2, (x + y) / (2 * sq)) + (255,)

    mask = Image.new("L", (sq, sq), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, sq - 1, sq - 1], radius=int(sq * 0.22), fill=255)
    img.paste(grad, (off, off), mask)

    fs = int(sq * 0.60)
    font = ImageFont.truetype(FONT, fs)
    layer = Image.new("RGBA", (sq, sq), (0, 0, 0, 0))
    ImageDraw.Draw(layer).text((sq / 2, sq * 0.50), "F", font=font,
                               fill=(255, 255, 255, 255), anchor="mm")
    img.paste(layer, (off, off), layer)

    d = ImageDraw.Draw(img)
    d.rounded_rectangle([off + sq * 0.28, off + sq * 0.74, off + sq * 0.72, off + sq * 0.79],
                        radius=int(sq * 0.03), fill=GOLD + (255,))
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
