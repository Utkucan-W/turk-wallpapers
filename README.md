# Türk Wallpapers

Türk tarihinden figürlerle 4K (3840×2160) masaüstü duvar kâğıtları: siyah zemin, noktalı gravür (stipple), farklı renk temaları.

## Balbal + Orhun yazıtı

Göktürk balbalı; arkasında Orhun yazıtlarından gerçek satırlar halkalar hâlinde döner. Göktürkçe sağdan sola okunduğu için yazı saat yönünün tersine akar. "Türk" kelimesi (𐱅𐰇𐰼𐰰) büyük ve parlaktır.

![Balbal](onizleme/balbal.jpg)

## Mete Han

Pınarbaşı Türklük Anıtı'ndaki Mete Han büstünden noktalı gravür.

![Mete Han](onizleme/metehan.jpg)

## Kül Tigin

Gemini ile üretildi; 1920×1080 asıldan 4K'ya büyütüldü.

![Kül Tigin](onizleme/kultigin.jpg)

## Kendin üret

Gereken: Python 3, `numpy`, `Pillow`, Noto Sans Old Turkic yazı tipi (`/usr/share/fonts/noto/NotoSansOldTurkic-Regular.ttf`).

```bash
cd scripts
python3 balbal_duvar.py turkuaz            # 1920×1080
SS=4 python3 balbal_duvar.py turkuaz 4k.png  # 3840×2160
python3 metehan_stipple.py altin
```

Renkler: `altin`, `turkuaz`, `kizil`, `gumus`, `beyaz`.
