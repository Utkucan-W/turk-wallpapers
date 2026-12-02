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

## Kaynaklar ve lisans

- **Orhun satırları:** İngilizce Vikipedi, "Old Turkic script" maddesi (`scripts/orhun-satirlar.txt`).
- **Mete Han büstü fotoğrafı:** Vikiçizer, Wikimedia Commons, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Bundan türeyen `metehan-*` görselleri de CC BY-SA 4.0 lisanslıdır.
- **Kül Tigin:** Gemini ile üretildi. İkinci turda (`kultigin2-*`) Wikimedia Commons'taki Kül Tigin başı fotoğrafları referans alındı (CC BY-SA 4.0 ve CC0).
- **Balbal fotoğrafı ve geri kalan her şey:** depo sahibine ait. Kod ve diğer görseller [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) ile paylaşılır.
