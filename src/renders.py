"""Raven render'larından site görsellerini üretir (kaynak PNG'ler depoda değil).

  python3 src/renders.py hero  <supermoto_dir> <offroad_dir>   # *_govde.png + *_jantlar.png (2906x1600, aynı tuval)
  python3 src/renders.py menu  <tek_sasi_dir>                  # Raven_menu_supermoto.png, Raven_menu_offroad.png
  python3 src/renders.py renk  <render_dir>                    # renk-<slug>-<yan|capraz>.png (Fusion local render, şeffaf, 2400x1500)

Hero ölçüleri değişirse site.css (.hero-bike .wh / .or ...) ve site.js (r: yarıçap/genişlik) güncellenmeli;
komut yeni yüzdeleri ekrana yazar.
"""
import sys, glob, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
R = ROOT / "public" / "assets" / "img" / "r"

def webp(im, path, w, q=88):
    h = round(im.height * w / im.width)
    (im if im.width == w else im.resize((w, h), Image.LANCZOS)).save(path, "WEBP", quality=q, method=6)

def wheels(alpha):
    """jant katmanındaki iki tekerin (sol, sağ) kesin sınırları -> [(x0, y0, x1, y1)] (x1, y1 hariç)"""
    import numpy as np
    a = np.array(alpha) > 8
    cols = np.where(a.any(0))[0]; gap = np.where(np.diff(cols) > 1)[0][0]
    out = []
    for c0, c1 in ((cols[0], cols[gap]), (cols[gap + 1], cols[-1])):
        rows = np.where(a[:, c0:c1 + 1].any(1))[0]
        out.append((int(c0), int(rows[0]), int(c1) + 1, int(rows[-1]) + 1))
    return out

# ortak tuval: arka aks %17,5, aks aralığı %65 (eski yerleşimle aynı oran)
X0, Y0, CW, CH = 649, 113, 1608, 967

def hero(sm_dir, or_dir):
    info = {}
    for key, d in (("sm", sm_dir), ("or", or_dir)):
        g = Image.open(glob.glob(f"{d}/*govde.png")[0]).convert("RGBA")
        j = Image.open(glob.glob(f"{d}/*jantlar.png")[0]).convert("RGBA")
        body = g.crop((X0, Y0, X0 + CW, Y0 + CH))
        for w in (700, 1200, CW):
            webp(body, R / f"raven-{key}-body-{w}.webp", w)
        ws = wheels(j.getchannel("A"))
        side = max(max(x1 - x0, y1 - y0) for x0, y0, x1, y1 in ws) + 10
        side += side % 2 == 0 and 1 or 0
        rings = []
        for name, (x0, y0, x1, y1) in zip(("rear", "front"), ws):
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            bx, by = round(cx - side / 2), round(cy - side / 2)
            ring = j.crop((bx, by, bx + side, by + side))
            for w in (240, 420, side):
                webp(ring, R / f"raven-{key}-ring-{name}-{w}.webp", w, 90)
            rings.append((bx, by, cx, cy, (x1 - x0) / 2, y1))
        info[key] = (side, rings)
    for f in R.glob("raven-or-back-*.webp"):
        f.unlink()
    for key, (side, rings) in info.items():
        (rbx, rby, rcx, rcy, rad, rbot), (fbx, fby, fcx, fcy, _, fbot) = rings
        print(f"{key}: ring {side}px top {100*(rby-Y0)/CH:.3f}% width {100*side/CW:.3f}% rear {100*(rbx-X0)/CW:.3f}% front {100*(fbx-X0)/CW:.3f}%")
        print(f"    rear axle {100*(rcx-X0)/CW:.3f}% {100*(rcy-Y0)/CH:.3f}%  front contact {100*(fcx-X0)/CW:.3f}% {100*(fbot-Y0)/CH:.3f}%  ground {100*(rbot-Y0)/CH:.3f}%  r {rad}/{CW}")

def menu(d):
    # iki konfigürasyon aynı tuvalde; alt kenar = gölge çizgisi (%93,5)
    ims = {k: Image.open(f"{d}/Raven_menu_{k}.png").convert("RGBA") for k in ("supermoto", "offroad")}
    boxes = [im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox() for im in ims.values()]
    x0 = min(b[0] for b in boxes); x1 = max(b[2] for b in boxes); y0 = min(b[1] for b in boxes); y1 = max(b[3] for b in boxes)
    H = round((y1 - y0) / (0.935 - 0.04)); W = round(H * 1840 / 1160)
    cx = (x0 + x1) / 2; bx, by = round(cx - W / 2), round(y1 - 0.935 * H)
    for k, im in ims.items():
        c = Image.new("RGBA", (W, H)); c.alpha_composite(im.crop((bx, by, bx + W, by + H)))
        for w in (700, 1200, W):
            webp(c, R / f"raven-{k}-{w}.webp", w)
    print("menu", W, H)

def tone(im):
    """kaynak render'lar karanlık: orta tonları hafif aç, kontrastı biraz artır (alfa korunur)"""
    from PIL import ImageEnhance
    al = im.getchannel("A"); rgb = im.convert("RGB")
    rgb = ImageEnhance.Contrast(ImageEnhance.Brightness(rgb).enhance(1.16)).enhance(1.06)
    rgb.putalpha(al); return rgb

def renk(d):
    """temizlenmiş RGBA'ları görünüm başına ortak tuvale hizalar (alt kenar ve yatay merkez ortak, ölçek eşit)."""
    files = sorted(glob.glob(f"{d}/*.png"))
    for view in ("yan", "capraz"):
        fs = [f for f in files if f.endswith(f"-{view}.png")]
        # kaynak: Fusion local render (şeffaf arka plan) — ton düzeltmesi yok
        ims = {pathlib.Path(f).stem[len("renk-"):-len(view) - 1]: Image.open(f).convert("RGBA") for f in fs}
        bb = {k: im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox() for k, im in ims.items()}
        ref = sorted(b[2] - b[0] for b in bb.values())[len(bb) // 2]           # medyan genişlik
        crops = {}
        for k, im in ims.items():
            b = bb[k]; s = ref / (b[2] - b[0])
            c = im.crop(b)
            if abs(s - 1) > 0.01:
                c = c.resize((round(c.width * s), round(c.height * s)), Image.LANCZOS)
            crops[k] = c
        mh = max(c.height for c in crops.values())
        W = round(ref * 1.08); H = round(mh * 1.10)
        for k, c in crops.items():
            cv = Image.new("RGBA", (W, H)); cv.alpha_composite(c, ((W - c.width) // 2, round(H * 0.955) - c.height))
            for w in (720, 1200, min(W, 1800)):
                webp(cv, R / f"renk-{k}-{view}-{w}.webp", w, 90)
        print("renk", view, W, H, sorted(ims))

if __name__ == "__main__":
    {"hero": hero, "menu": menu, "renk": renk}[sys.argv[1]](*sys.argv[2:])
