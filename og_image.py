#!/usr/bin/env python3
"""Genera la imagen Open Graph por defecto (1200x630) y el logo (512x512)."""
import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "assets", "img")
os.makedirs(OUT, exist_ok=True)

BG = "#0d0f12"
CARD = "#151a20"
TX = "#e8edf2"
MUT = "#8d99a6"
ACC = "#e8b93b"
BD = "#232b33"
FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def fuente(nombre, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, nombre), size)


def og_default():
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)

    # marco y barra de acento
    d.rectangle([0, 0, W - 1, H - 1], outline=BD, width=2)
    d.rectangle([0, 0, 14, H], fill=ACC)

    f_tit = fuente("DejaVuSans-Bold.ttf", 104)
    f_sub = fuente("DejaVuSans.ttf", 34)
    f_pill = fuente("DejaVuSans-Bold.ttf", 26)
    f_url = fuente("DejaVuSans-Bold.ttf", 30)

    x = 80
    y = 120
    d.text((x, y), "Autos", font=f_tit, fill=TX)
    w1 = d.textlength("Autos ", font=f_tit)
    d.text((x + w1, y), "Ecuador", font=f_tit, fill=ACC)

    d.text((x, y + 150), "Costos, trámites y comparativas", font=f_sub, fill=MUT)
    d.text((x, y + 196), "reales de autos en Ecuador", font=f_sub, fill=MUT)

    # pills
    px, py = x, y + 290
    for etiqueta in ("Costos reales", "Trámites", "Comparativas"):
        ancho = int(d.textlength(etiqueta, font=f_pill)) + 44
        d.rounded_rectangle([px, py, px + ancho, py + 58], radius=12,
                            fill=CARD, outline=BD, width=2)
        d.text((px + 22, py + 14), etiqueta, font=f_pill, fill=TX)
        px += ancho + 18

    # pie
    d.text((x, H - 90), "cuantocuesta.xyz", font=f_url, fill=ACC)
    pie = "Datos con fuente oficial"
    w_pie = d.textlength(pie, font=f_sub)
    d.text((W - 80 - w_pie, H - 88), pie, font=f_sub, fill=MUT)

    ruta = os.path.join(OUT, "og-default.png")
    im.save(ruta, "PNG", optimize=True)
    print("og-default.png", os.path.getsize(ruta) // 1024, "KB")


def logo():
    S = 512
    im = Image.new("RGB", (S, S), BG)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, S - 1, S - 1], outline=BD, width=4)

    f1 = fuente("DejaVuSans-Bold.ttf", 128)
    f2 = fuente("DejaVuSans-Bold.ttf", 84)

    t1 = "Autos"
    t2 = "Ecuador"
    w1 = d.textlength(t1, font=f1)
    w2 = d.textlength(t2, font=f2)
    d.text(((S - w1) / 2, 150), t1, font=f1, fill=TX)
    d.text(((S - w2) / 2, 290), t2, font=f2, fill=ACC)
    d.rectangle([(S - 120) / 2, 400, (S + 120) / 2, 410], fill=ACC)

    ruta = os.path.join(OUT, "logo.png")
    im.save(ruta, "PNG", optimize=True)
    print("logo.png", os.path.getsize(ruta) // 1024, "KB")


if __name__ == "__main__":
    og_default()
    logo()
