#!/usr/bin/env python3
"""Mete Han büst fotoğrafından noktalı gravür (stipple) duvar kâğıdı.

Kullanım: python3 metehan_stipple.py <renk> [çıktı.png]
renk: altin | turkuaz | kizil | gumus | beyaz
Kaynak: ref/metehan-pinarbasi-orijinal.jpg (Wikimedia, Vikiçizer, CC BY-SA 4.0)
"""
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
SRC = HERE / "ref" / "metehan-pinarbasi-orijinal.jpg"
W, H = 1920, 1080
SS = int(os.environ.get("SS", 2))  # süper örnekleme; SS=4 → 4K çıktı (3840x2160)
OUT = (W * SS // 2, H * SS // 2)  # tuval her zaman 2 kat çizilip küçültülür

# (zemin, koyu ton, parlak ton, çember)
PALETTES = {
    "altin":   ((11, 11, 12),  (120, 82, 22),  (255, 222, 140), (90, 70, 30)),
    "turkuaz": ((6, 18, 36),   (20, 110, 120), (150, 255, 240), (40, 90, 110)),
    "kizil":   ((26, 5, 8),    (130, 80, 30),  (255, 210, 130), (90, 40, 30)),
    "gumus":   ((12, 34, 38),  (110, 130, 130), (245, 245, 235), (50, 80, 85)),
    "beyaz":   ((8, 8, 10),    (90, 90, 95),   (250, 250, 250), (60, 60, 65)),
}


# Büstün dış hattı, 960x1280 ölçeğinde elle izlendi. Gölgedeki yüz ve saç duvar
# kadar doygun turuncu olduğu için renkle ayırma çalışmıyor.
OUTLINE = [
    (415, 163), (480, 175), (540, 205), (585, 260), (603, 330), (598, 410),
    (578, 468), (562, 520), (560, 610), (572, 700), (600, 760), (690, 815),
    (748, 870), (768, 950), (762, 1025), (725, 1080), (645, 1130), (560, 1165),
    (0, 1165), (0, 790), (70, 755), (150, 733), (192, 715), (212, 640),
    (222, 560), (228, 480), (218, 390), (224, 300), (258, 232), (325, 186),
]


def bust_mask(img):
    sx, sy = img.width / 960, img.height / 1280
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).polygon([(x * sx, y * sy) for x, y in OUTLINE], fill=255)
    return m.filter(ImageFilter.GaussianBlur(4 * sx))


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "altin"
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / f"metehan-{name}.png"
    src = Image.open(SRC).convert("RGB")
    bg, _, _, ring = PALETTES[name]
    canvas = Image.new("RGB", (W * SS, H * SS), bg)
    stipple(canvas, src, bust_mask(src), name, ring=True)
    canvas.resize(OUT, Image.LANCZOS).save(out)
    print(out)


def stipple(canvas, src, mask, name, height=0.68, ring=False, fade_left=True, seed=7, equalize=False):
    """Maskelenen figürü noktalı gravür olarak tuvalin tam ortasına çizer."""
    bg, dark, light, ring_col = PALETTES[name]
    box = mask.point(lambda p: 255 if p > 128 else 0).getbbox()
    src, mask = src.crop(box), mask.crop(box)

    bh = int(H * SS * height)
    bw = int(src.width * bh / src.height)
    src = src.resize((bw, bh), Image.LANCZOS)
    mask = mask.resize((bw, bh), Image.LANCZOS)

    # alt ve sol kesik kenarı yumuşak sön: büst karanlıkta eriyormuş gibi
    yy, xx = np.mgrid[0:bh, 0:bw].astype(np.float32)
    fade = np.clip((bh - yy) / (bh * 0.30), 0, 1)
    if fade_left:
        fade = fade * np.clip(xx / (bw * 0.12), 0, 1)
    alpha = np.asarray(mask, np.float32) / 255 * fade

    lum = np.asarray(src.convert("L").filter(ImageFilter.UnsharpMask(4, 160, 2)), np.float32) / 255
    if equalize:  # açık renkli taşta ayrıntı kaybolmasın: tonları yalnız figür içinde eşitle
        inside = alpha > 0.5
        ranks = np.searchsorted(np.sort(lum[inside]), lum) / inside.sum()
        lum = 0.18 + 0.72 * np.clip(ranks, 0, 1) ** 1.6
    # kontrast: gölgeler boş, ışıklar yoğun nokta
    tone = np.clip((lum - 0.18) / 0.72, 0, 1) ** 1.35 * alpha

    rng = np.random.default_rng(seed)  # sabit tohum: her çalıştırma aynı görsel
    n = 260_000 * SS * SS
    px = rng.uniform(0, bw, n)
    py = rng.uniform(0, bh, n)
    t = tone[py.astype(int), px.astype(int)]
    keep = rng.random(n) < t
    px, py, t = px[keep], py[keep], t[keep]

    d = ImageDraw.Draw(canvas)
    cx, cy = W * SS / 2, H * SS / 2
    ox, oy = cx - bw / 2, cy - bh / 2

    if ring:  # arka plandaki silik ince çember (çift hat)
        for r, wdt in ((bh * 0.56, 2), (bh * 0.575, 1)):
            d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=ring_col, width=wdt * SS)

    # figürün arkasını zemin rengiyle yumuşakça kapat: arka plan deseni noktaların arasından görünmesin
    halo = Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(12 * SS))
    canvas.paste(Image.new("RGB", halo.size, bg), (int(ox), int(oy)), halo)

    dark_a, light_a = np.array(dark, np.float32), np.array(light, np.float32)
    rad = (0.55 + 0.9 * t) * SS  # parlak yerde nokta biraz büyür
    col = (dark_a + (light_a - dark_a) * t[:, None] ** 0.8).astype(int)
    for x, y, r, c in zip(px + ox, py + oy, rad, col):
        d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(c))
    return len(px)


if __name__ == "__main__":
    main()
