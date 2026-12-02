#!/usr/bin/env python3
"""Göktürk balbalı + arkada Orhun yazıtı sütunları; halkalar hâlinde; 'Türk' kelimesi belirgin.

Kullanım: python3 balbal_duvar.py <renk> [çıktı.png]   (renkler: metehan_stipple.PALETTES)
Kaynaklar:
  ref/balbal-biyikli.jpg     depo sahibinin kendi görseli (447px)
  orhun-satirlar.txt         en.wikipedia "Old Turkic script" maddesindeki Orhun yazıtı satırları
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from metehan_stipple import HERE, OUT, PALETTES, SS, H, W, stipple

FONT = "/usr/share/fonts/noto/NotoSansOldTurkic-Regular.ttf"
TURK = {"𐱅𐰇𐰼𐰰", "𐱅𐰇𐰼𐰜"}  # yazıtlarda "Türk" bu iki yazımla geçer


# Heykelin dış hattı, ref/balbal-biyikli.jpg (447x447) üstünde elle izlendi; fon çimen ve gökyüzü
OUTLINE = [(240, 42), (290, 50), (322, 72), (345, 110), (360, 160), (368, 215), (372, 260),
           (380, 320), (386, 380), (390, 447), (82, 447), (86, 380), (96, 320), (112, 280),
           (132, 245), (138, 190), (140, 140), (150, 100), (172, 68), (200, 50)]


def balbal_mask(img):
    sx, sy = img.width / 447, img.height / 447
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).polygon([(x * sx, y * sy) for x, y in OUTLINE], fill=255)
    return m.filter(ImageFilter.GaussianBlur(2 * sx))


def glyph(ch, font, color, angle):
    l, t, r, b = font.getbbox(ch)
    im = Image.new("RGBA", (r - l + 6, b - t + 6), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((3 - l, 3 - t), ch, font=font, fill=color)
    return im.rotate(angle, expand=True, resample=Image.BICUBIC)


def runes(canvas, name):
    """Orhun satırları figürün çevresinde iç içe halkalarda; 'Türk' büyük ve parlak."""
    bg, dark, light, ring = PALETTES[name]
    words = (HERE / "orhun-satirlar.txt").read_text().replace(":", " ").split()
    faint = tuple(int(bg[i] + (ring[i] - bg[i]) * 0.75) for i in range(3)) + (255,)
    turk_col = tuple(int(bg[i] + (light[i] - bg[i]) * 0.95) for i in range(3)) + (255,)
    cx, cy = canvas.width / 2, canvas.height / 2
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    glow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    k = 0
    for i, rf in enumerate((0.40, 0.47, 0.54, 0.61)):
        r = H * SS * rf
        size = int((22 + 2 * i) * SS)
        font, big = ImageFont.truetype(FONT, size), ImageFont.truetype(FONT, int(size * 1.5))
        band = size * 0.85  # halkanın iki yanında ince çizgi, taştaki satır çerçevesi gibi
        for rr in (r - band, r + band):
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=faint[:3] + (90,), width=SS)
        # sağdan sola okunur: tepeden başlayıp saat yönünün tersine ilerle
        a = np.pi / 2 + i * 1.9
        k = i * len(words) // 4  # her halka metnin başka yerinden: 'Türk'ler tek yayda toplanmasın
        stop = a + 2 * np.pi - 0.05
        while a < stop:
            w = words[k % len(words)]
            k += 1
            is_turk = w in TURK
            f, col = (big, turk_col) if is_turk else (font, faint)
            for ch in w:
                adv = f.getlength(ch) + size * 0.12
                a += adv / r / 2
                x, y = cx + r * np.cos(a), cy - r * np.sin(a)
                g = glyph(ch, f, col, np.degrees(a) - 90)
                (glow if is_turk else layer).alpha_composite(g, (int(x - g.width / 2), int(y - g.height / 2)))
                a += adv / r / 2
            a += size * 0.35 / r  # kelime ayırıcı iki nokta
            for off in (-size * 0.15, size * 0.15):
                x, y = cx + (r + off) * np.cos(a), cy - (r + off) * np.sin(a)
                d.ellipse((x - 2 * SS, y - 2 * SS, x + 2 * SS, y + 2 * SS), fill=faint)
            a += size * 0.35 / r
    canvas.paste(layer, (0, 0), layer)
    halo = glow.filter(ImageFilter.GaussianBlur(8 * SS))
    canvas.paste(halo, (0, 0), halo)
    canvas.paste(glow, (0, 0), glow)


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "altin"
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / f"balbal-{name}.png"
    src = Image.open(HERE / "ref" / "balbal-biyikli.jpg").convert("RGB")
    canvas = Image.new("RGB", (W * SS, H * SS), PALETTES[name][0])
    runes(canvas, name)
    stipple(canvas, src, balbal_mask(src), name, height=0.74, fade_left=False, equalize=True)
    canvas.resize(OUT, Image.LANCZOS).save(out)
    print(out)


if __name__ == "__main__":
    main()
