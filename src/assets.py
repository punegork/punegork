"""Görsel varlıkları üretir: logo, Raven yan görünüş, favicon, sosyal önizleme."""
import math, re, subprocess, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public" / "assets"
src = (ROOT / "src" / "logo-src.svg").read_text()
VB = re.search(r'viewBox="([^"]+)"', src).group(1)
D = re.search(r' d="([^"]+)"', src).group(1)

BONE = "#ecebe6"
INK = "#0a0a0b"

def logo(fill):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB}"><path fill="{fill}" fill-rule="evenodd" d="{D}"/></svg>'

(PUB / "img" / "logo-light.svg").write_text(logo(BONE))
(PUB / "img" / "logo-dark.svg").write_text(logo(INK))

# ---------- Raven yan görünüş (düz tonlar, gradient yok) ----------
TI = "#a9adb2"      # titanyum
TI_D = "#6d7176"    # titanyum gölge
TI_L = "#d3d6d9"    # titanyum ışık kenarı
AN = "#232427"      # antrasit
AN_D = "#151517"
TYRE = "#222326"

def wheel(cx, cy, k=1.0, knobby=False):
    R = 122 * k
    s = []
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{R:.1f}" fill="none" stroke="{TYRE}" stroke-width="{24*k:.1f}"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{R+12*k:.1f}" fill="none" stroke="#34353a" stroke-width="1.5"/>')
    if knobby:
        kn = []
        for i in range(64):
            a = i * math.pi / 32
            r0, r1 = R + 10*k, R + 17*k
            kn.append(f'M{cx+r0*math.cos(a):.1f} {cy+r0*math.sin(a):.1f}L{cx+r1*math.cos(a):.1f} {cy+r1*math.sin(a):.1f}')
        s.append(f'<path d="{"".join(kn)}" stroke="{TYRE}" stroke-width="{10*k:.1f}"/>')
    else:
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{R+11*k:.1f}" fill="none" stroke="#1d1d20" stroke-width="2" stroke-dasharray="5 8"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{105*k:.1f}" fill="none" stroke="{TI}" stroke-width="5"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{101*k:.1f}" fill="none" stroke="{TI_D}" stroke-width="1.5"/>')
    sp = []
    for i in range(36):
        a = i * math.pi / 18
        b = a + (0.5 if i % 2 else -0.5)
        sp.append(f'M{cx+19*math.cos(b):.1f} {cy+19*math.sin(b):.1f}L{cx+102*k*math.cos(a):.1f} {cy+102*k*math.sin(a):.1f}')
    s.append(f'<path d="{"".join(sp)}" stroke="{TI_D}" stroke-width="1.4"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="22" fill="{AN}" stroke="{TI}" stroke-width="3"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{TI_L}"/>')
    return f'<g class="wh" style="transform-origin:{cx}px {cy}px">' + "".join(s) + '</g>'

def body(k=1.0, knobby=False):
    # 17 inç: tekerler büyür, gövde aynı eksenlerde; zemin çizgisi aşağı iner
    ground = 430 + 122*k + (17*k if knobby else 12)
    fender = '<path d="M752 280 L890 262 L910 276 L776 296 Z" fill="#232427"/>' if knobby else '<path d="M752 296 L880 278 L900 292 L776 312 Z" fill="#232427"/>'
    return (f'<ellipse class="shadow" cx="520" cy="{ground:.0f}" rx="440" ry="7" fill="#000" opacity=".8"/>'
            + '<g class="bike" style="transform-origin:260px 430px">'
            + wheel(260, 430, k, knobby) + wheel(790, 430, k, knobby)
            + BODY.replace('__FENDER__', fender) + '</g>')

BODY = f'''
<path d="M260 430 L438 352" stroke="#4c4f53" stroke-width="5"/>
<path d="M260 446 L440 372" stroke="#4c4f53" stroke-width="5"/>
<path d="M432 362 L505 392" stroke="{AN}" stroke-width="11" stroke-linecap="round"/>
<path d="M250 418 L430 340 L462 352 L458 378 L262 448 Z" fill="{TI}"/>
<path d="M262 448 L458 378 L458 371 L262 440 Z" fill="{TI_D}"/>
<path d="M250 418 L430 340 L434 344 L254 422 Z" fill="{TI_L}"/>
<circle cx="440" cy="362" r="18" fill="{AN_D}" stroke="{TI_L}" stroke-width="3"/>
<circle cx="260" cy="430" r="27" fill="{AN}" stroke="{TI_D}" stroke-width="3"/>
<path d="M452 218 L478 334" stroke="{TI_L}" stroke-width="14"/>
<path d="M452 218 L478 334" stroke="{AN_D}" stroke-width="10" stroke-dasharray="3 4"/>
<path d="M466 330 L512 340 L500 372 L470 360 Z" fill="{TI_D}"/>
<circle cx="505" cy="392" r="37" fill="{AN}" stroke="#55585d" stroke-width="3"/>
<circle cx="505" cy="392" r="13" fill="#38393d"/>
<path d="M402 196 L676 152 L700 170 L708 258 L582 380 L470 386 L414 338 L396 248 Z" fill="{TI}"/>
<path d="M402 196 L676 152 L680 158 L404 202 Z" fill="{TI_L}"/>
<path d="M582 380 L470 386 L466 380 L578 374 Z" fill="{TI_D}"/>
<path d="M430 230 L660 196 L668 262 L570 352 L476 356 L440 322 Z" fill="#0b0b0c"/>
<path d="M444 238 L652 206 L656 262 L566 342 L482 346 L452 318 Z" fill="{AN}" stroke="#36373b" stroke-width="2"/>
<path d="M444 238 L652 206 L653 214 L446 246 Z" fill="#303135"/>
<path d="M402 196 L232 214 L226 232 L410 226 Z" fill="{TI}"/>
<path d="M210 190 L560 172 L600 186 L590 200 L250 214 L196 206 Z" fill="{AN_D}" stroke="#2f3034" stroke-width="2"/>
<path d="M196 206 L120 236 L132 244 L232 224 Z" fill="{AN}"/>
<path d="M676 152 L722 120 L744 132 L740 250 L708 258 Z" fill="#2c2d31" stroke="{TI_D}" stroke-width="2"/>
<path d="M714 104 L736 100 L760 236 L738 242 Z" fill="#48494e"/>
<path d="M736 120 L806 430" stroke="#26272a" stroke-width="22" stroke-linecap="round"/>
<path d="M760 228 L806 430" stroke="{TI}" stroke-width="14" stroke-linecap="round"/>
<path d="M712 150 L770 140 L774 156 L716 168 Z" fill="#5a5d62"/>
<path d="M770 132 L820 150 L832 214 L790 236 L772 190 Z" fill="{AN_D}" stroke="#38393e" stroke-width="2"/>
<path d="M790 168 L818 176 L822 200 L796 208 Z" fill="{BONE}"/>
<path d="M724 98 L700 62 L640 54" stroke="#1b1b1e" stroke-width="9" stroke-linecap="round" fill="none"/>
<path d="M646 54 L618 52" stroke="#000" stroke-width="13" stroke-linecap="round"/>
__FENDER__
<path d="M470 410 L520 408" stroke="{TI_D}" stroke-width="6" stroke-linecap="round"/>
'''
raven_body = body()
for name, b in [("raven-supermoto.svg", body()), ("raven-offroad.svg", body(17/16 * 0.985, True))]:
    (PUB / "img" / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 600">{b}</svg>')

# ---------- Favicon: logodaki "p" ----------
fav = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-114 116 500 500">
<rect x="-114" y="116" width="500" height="500" fill="{INK}"/>
<clipPath id="c"><rect x="-114" y="0" width="408" height="700"/></clipPath>
<path clip-path="url(#c)" fill="{BONE}" fill-rule="evenodd" d="{D}"/></svg>'''
(PUB.parent / "favicon.svg").write_text(fav)
tmp = ROOT / "src" / "_fav.svg"; tmp.write_text(fav)
for size, name in [(32, "favicon-32.png"), (180, "apple-touch-icon.png"), (512, "icon-512.png")]:
    out = PUB.parent / name if name != "icon-512.png" else PUB / "img" / name
    subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), str(tmp), "-o", str(out)], check=True)
tmp.unlink()

# ---------- Sosyal önizleme 1200x630 ----------
lw = 560
lh = lw * 611 / 2428
og = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<rect width="1200" height="630" fill="{INK}"/>
<g transform="translate(70 78) scale({lw/2428:.5f})"><path fill="{BONE}" fill-rule="evenodd" d="{D}"/></g>
<rect x="70" y="{78+lh+34:.0f}" width="80" height="3" fill="{TI}"/>
<g transform="translate(380 118) scale(0.8)">{raven_body}</g>
<rect x="0" y="600" width="1200" height="30" fill="#141416"/>
</svg>'''
tmp = ROOT / "src" / "_og.svg"; tmp.write_text(og)
subprocess.run(["rsvg-convert", "-w", "1200", "-h", "630", str(tmp), "-o", str(PUB / "img" / "og-raven.png")], check=True)
tmp.unlink()
print("ok")

# ---------- Sekme ikonu: Raven Supermoto yan görünüş (icon-512 marka logosu olarak kalır) ----------
from PIL import Image as _I
_src = _I.open(ROOT.parent / "renders" / "raven-supermoto-side-noshadow.png").convert("RGBA")
_c = _src.crop(_src.split()[3].point(lambda v: 255 if v > 40 else 0).getbbox())
def _fav(size, bg=None, pad=0.0):
    S = int(max(_c.size) * (1 + 2 * pad)); cv = _I.new("RGBA", (S, S), bg or (0, 0, 0, 0))
    cv.alpha_composite(_c, ((S - _c.width) // 2, (S - _c.height) // 2)); return cv.resize((size, size), _I.LANCZOS)
_fav(32).save(PUB.parent / "favicon-32.png"); _fav(192, pad=0.02).save(PUB.parent / "favicon-192.png")
_fav(180, (10, 10, 11, 255), 0.08).save(PUB.parent / "apple-touch-icon.png")
(PUB.parent / "favicon.svg").unlink(missing_ok=True)
