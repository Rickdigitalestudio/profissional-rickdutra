#!/usr/bin/env python3
"""Gera icon-192.png e icon-512.png do Bar do Zé (para o prompt de instalação do Chrome).

Uso, dentro de bar-do-ze/app/:
    python3 tools/generate-icons.py

Depois, adicione as entradas PNG no manifest.json. Os ícones SVG já
inclusos funcionam para "Adicionar à tela inicial" manual; os PNG
deixam o prompt automático de instalação do Chrome mais confiável.
Requer Pillow: pip install pillow
"""
from PIL import Image, ImageDraw, ImageFont

def draw_icon(size, out):
    img = Image.new("RGB", (size, size), "#0b3d2e")
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, size, size], radius=size // 5, fill="#0b3d2e")
    d.ellipse([size*0.12, size*0.12, size*0.88, size*0.88], fill="#0e4d38")
    # copo de chope
    x0, y0, x1, y1 = size*0.34, size*0.26, size*0.62, size*0.72
    d.polygon([(x0, y0), (x1, y0), (x1- size*0.03, y1), (x0+ size*0.03, y1)], fill="#f2b705")
    d.ellipse([x0- size*0.02, y0- size*0.02, x1+ size*0.02, y0+ size*0.04], fill="#fff8e6")
    d.arc([x1, y0+ size*0.06, x1+ size*0.09, y0+ size*0.20], 270, 90, fill="#d4a017", width=max(3, size//64))
    for (bx, by, r) in [(0.43, 0.45, 0.025), (0.52, 0.56, 0.02), (0.45, 0.63, 0.015)]:
        d.ellipse([size*(bx-r), size*(by-r), size*(bx+r), size*(by+r)], fill="#ffffff88")
    try:
        font = ImageFont.truetype("DejaVuSerif-Bold.ttf", size//28)
    except OSError:
        font = ImageFont.load_default()
    d.text((size/2, size*0.84), "BAR DO ZÉ", fill="#e8c15a", font=font, anchor="mm")
    img.save(out)
    print("gerado:", out)

if __name__ == "__main__":
    draw_icon(192, "icon-192.png")
    draw_icon(512, "icon-512.png")
