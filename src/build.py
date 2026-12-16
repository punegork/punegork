"""Punegork statik site üreticisi: python3 src/build.py  ->  public/ (TR kök, EN /en/)"""
import json, pathlib, html as H
from content import (SPECS, SPEC_NOTES, WARRANTY_YEARS, STORY, EMAIL, PRICE_STD, PRICE_LAUNCH, SHOW_PRICE,
                     PRICE_STD_TR, PRICE_STD_EN, PRICE_LAUNCH_TR, PRICE_LAUNCH_EN, ADV_TR, ADV_EN, COLORS, COLOR_DEFAULT)

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
BASE = "https://punegork.com/"
VER = "20261216a"

SLUG = {
  "tr": dict(home="index.html", raven="raven.html", own="sahiplik.html", tech="teknoloji.html",
             about="hakkimizda.html", reserve="rezervasyon.html", contact="iletisim.html", faq="sss.html",
             privacy="gizlilik.html", portal="sahip.html"),
  "en": dict(home="index.html", raven="raven.html", own="ownership.html", tech="technology.html",
             about="about.html", reserve="reserve.html", contact="contact.html", faq="faq.html",
             privacy="privacy.html", portal="owner.html"),
}
LANG, ABS = "tr", False
def L(tr, en): return tr if LANG == "tr" else en
def pre(): return "/" if ABS else ("" if LANG == "tr" else "../")
def a(key, frag=""): return ("/" if ABS else "") + SLUG[LANG][key] + frag
def canon(lang, key):
    s = SLUG[lang][key]; s = "" if s == "index.html" else s[:-5]
    return BASE + ("" if lang == "tr" else "en/") + s
def other(key):
    if key == "404": return "/en/"
    return ("en/" if LANG == "tr" else "../") + SLUG["en" if LANG == "tr" else "tr"][key]
def img(name): return f"{pre()}assets/img/{name}"
RW = {"raven-supermoto": (1326, 836, [700, 1200, 1326]), "raven-offroad": (1326, 836, [700, 1200, 1326]),
      **{f"story-{k}": (1600, 1200, [900, 1600]) for k in ("raven", "drive", "linkage", "battery", "head", "top")}}
def rsrc(name, w=None):
    ws = RW[name][2]; return f"{pre()}assets/img/r/{name}-{w or ws[-1]}.webp?v={VER}"
def pic(name, alt, sizes="100vw", cls="", lazy=True, extra=""):
    W, Hh, ws = RW[name]
    srcset = ", ".join(f"{rsrc(name, w)} {w}w" for w in ws)
    c = f' class="{cls}"' if cls else ""
    load = " loading=lazy decoding=async" if lazy else " fetchpriority=high"
    return f'<img{c} src="{rsrc(name, ws[1] if len(ws) > 2 else ws[0])}" srcset="{srcset}" sizes="{sizes}" alt="{H.escape(alt)}" width="{W}" height="{Hh}"{load}{extra}>'
ARR = '<span class="arr" aria-hidden="true">→</span>'
STD = lambda: L(PRICE_STD_TR, PRICE_STD_EN)
LAUNCH = lambda: L(PRICE_LAUNCH_TR, PRICE_LAUNCH_EN)

# ---------------- iskelet ----------------
def header(key):
    items = [("raven", "Raven", "Raven"), ("own", "Sahiplik", "Ownership"), ("tech", "Teknoloji", "Technology"),
             ("about", "Hakkımızda", "About"), ("faq", "SSS", "FAQ"), ("contact", "İletişim", "Contact")]
    nav = "".join(f'<a href="{a(k)}"{" aria-current=page" if k == key else ""}>{L(t, e)}</a>' for k, t, e in items)
    nav += f'<a class="m-only" href="{a("reserve")}"{" aria-current=page" if key == "reserve" else ""}>{L("Rezervasyon", "Reserve")}</a>'
    return f'''<a class="skip" href="#main">{L("İçeriğe geç", "Skip to content")}</a>
<header class="hdr"><div class="wrap">
 <a class="brand" href="{a("home")}" aria-label="{L("Punegork ana sayfa", "Punegork home")}"><img src="{img("logo-light.svg")}" alt="Punegork" width="104" height="26"></a>
 <nav class="nav" id="nav" aria-label="{L("Ana menü", "Main menu")}">{nav}</nav>
 <div class="tools">
  <a class="lang" href="{other(key)}" hreflang="{L("en", "tr")}" lang="{L("en", "tr")}">{L("EN", "TR")}</a>
  <a class="btn" href="{a("reserve")}">{L("Rezervasyon", "Reserve")}</a>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{L("Menü", "Menu")}</button>
 </div>
</div></header>'''

def footer(key):
    def col(title, links):
        return f'<div><h4>{title}</h4><ul>' + "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in links) + '</ul></div>'
    return f'''<footer class="ftr"><div class="wrap">
 <div class="ftr-top">
  <div><img src="{img("logo-light.svg")}" alt="Punegork" width="120" height="30" loading="lazy">
   <p class="mute">{L("Yüksek performanslı elektrikli araçlar.", "High-performance electric vehicles.")}</p>
   <p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
  {col("Raven", [(a("raven"), L("Genel bakış", "Overview")), (a("raven", "#" + L("ozellikler", "specifications")), L("Teknik özellikler", "Specifications")), (a("reserve"), L("Lansman serisi", "Launch series"))])}
  {col(L("Sahiplik", "Ownership"), [(a("own"), L("Sahiplik", "Ownership")), (a("portal"), L("Sahip girişi", "Owner access")), (a("contact"), L("Servis ve destek", "Service and support"))])}
  {col("Punegork", [(a("tech"), L("Mühendislik ve teknoloji", "Engineering and technology")), (a("about"), L("Hakkımızda", "About")), (a("faq"), L("Sıkça sorulan sorular", "FAQ"))])}
  {col(L("Yasal", "Legal"), [(a("privacy"), L("Gizlilik ve KVKK", "Privacy and data protection"))])}
 </div>
 <div class="ftr-bot"><span>© <span data-year>2026</span> Punegork</span>
 <span>{L("Raven off-road ve özel kullanım içindir. Bu site çerez veya takip kodu kullanmaz.", "Raven is built for off-road and private use. This site uses no cookies or tracking.")}</span>
 <a href="{other(key)}" lang="{L("en", "tr")}">{L("English", "Türkçe")}</a></div>
</div></footer>'''

def org():
    return {"@context": "https://schema.org", "@type": "Organization", "@id": BASE + "#org", "name": "Punegork", "url": BASE,
            "logo": BASE + "assets/img/icon-512.png", "email": EMAIL,
            "description": L("Punegork, yüksek performanslı elektrikli araçlar tasarlayan ve üreten bir Türk markasıdır. Mühendislik altyapısı, kurucusunun custom elektrikli scooter, elektrikli tahrik, batarya ve güç elektroniği alanındaki Raven öncesine dayanan tecrübesine dayanır.",
                             "Punegork is a Turkish brand that designs and builds high-performance electric vehicles. Its engineering rests on its founder's experience in custom electric scooters, electric drive, batteries and power electronics, which predates Raven."),
            "knowsAbout": ["Electric drive systems", "Battery technology", "Power electronics", "Field-oriented control", "Custom electric vehicle development", "Off-road electric motorcycles"],
            "areaServed": "TR"}

def page(key, title, desc, body, extra_ld=None, robots="index,follow"):
    lds = [org()] + (extra_ld if isinstance(extra_ld, list) else [extra_ld] if extra_ld else [])
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    full = title if key == "home" else f"{title} | Punegork"
    alt = "" if key == "404" else f'''<link rel="canonical" href="{canon(LANG, key)}">
<link rel="alternate" hreflang="tr" href="{canon("tr", key)}"><link rel="alternate" hreflang="en" href="{canon("en", key)}"><link rel="alternate" hreflang="x-default" href="{canon("tr", key)}">
<meta property="og:url" content="{canon(LANG, key)}">'''
    return f'''<!DOCTYPE html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(full)}</title>
<meta name="description" content="{H.escape(desc)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#0a0a0b">
{alt}
<meta property="og:type" content="website"><meta property="og:site_name" content="Punegork">
<meta property="og:title" content="{H.escape(full)}"><meta property="og:description" content="{H.escape(desc)}">
<meta property="og:image" content="{BASE}assets/img/og-raven.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{L("tr_TR", "en_US")}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pre()}favicon-32.png?v={VER}" sizes="32x32" type="image/png"><link rel="icon" href="{pre()}favicon-192.png?v={VER}" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="{pre()}apple-touch-icon.png?v={VER}"><link rel="manifest" href="{pre()}site.webmanifest">
<link rel="preload" href="{pre()}assets/fonts/manrope-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre()}assets/site.css?v={VER}">
{ld}
</head>
<body>
{header(key)}
<main id="main">
{body}
</main>
{footer(key)}
<script src="{pre()}assets/site.js?v={VER}" defer></script>
</body>
</html>
'''

# ---------------- bileşenler ----------------
def units():
    cells = "".join(f'<div class="unit" data-no="{n}"><span class="sr">—</span></div>' for n in range(1, 10))
    return f'<div class="units bar" data-units aria-hidden="true" hidden>{cells}</div>'

def legend(items):
    return '<ul class="legend">' + "".join(f'<li><b>{k}</b><span>{v}</span></li>' for k, v in items) + "</ul>"

def figs(items):
    return '<div class="figs">' + "".join(f'<div><b>{b}</b><span>{s}</span></div>' for b, s in items) + "</div>"

def phead(label, h1, lead, extra=""):
    return f'<section class="phead"><div class="wrap"><p class="label">{label}</p><h1>{h1}</h1><p class="lead">{lead}</p>{extra}</div></section>'

def price_block(big=True):
    if not SHOW_PRICE:
        return ""
    return f'''<div class="pricebox">
 <div><span class="mute">{L("Lansman serisi", "Launch series")}</span><div class="price">{LAUNCH()}</div></div>
 <div class="pb-side"><span class="mute">{L("Standart fiyat", "Standard price")}</span><b>{STD()}</b>
 <span class="mute">{L("Lansman avantajı", "Launch advantage")}</span><b>{L(ADV_TR, ADV_EN)}</b></div>
</div>'''

def config(heading=True):
    data = [
      ("supermoto", "Supermoto", '16"', "raven-supermoto",
       L("Asfalt pist, karting, sert zemin. Anında tepki, keskin yön değişimi.", "Tarmac tracks, kart circuits, hard ground. Instant response, razor-sharp direction changes."),
       [("16″", L("Telli jant", "Spoked rims")), ("1.60 / 1.85", L("Ön / arka jant genişliği", "Front / rear rim width")), (L("Asfalt", "Tarmac"), L("Ana zemin", "Main surface"))]),
      ("offroad", "Off-Road", '17"', "raven-offroad",
       L("Toprak, çakıl, patika. Büyük teker, dişli lastik, tam tutuş.", "Dirt, gravel, singletrack. Bigger wheels, knobby tyres, total grip."),
       [("17″", L("Telli jant", "Spoked rims")), (L("Dişli", "Knobby"), L("Arazi lastiği", "Off-road tyres")), (L("Toprak", "Dirt"), L("Ana zemin", "Main surface"))]),
    ]
    tabs = "".join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if i == 0 else "false"}" data-c="{k}">{n} <span>{s}</span></button>' for i, (k, n, s, *_r) in enumerate(data))
    imgs = '<span class="gshadow" aria-hidden="true"></span>' + "".join(pic(f, "Raven " + n, "(max-width:1120px) 100vw, 1120px", extra=f' data-c="{k}"') for i, (k, n, s, f, *_r) in enumerate(data))
    panels = "".join(f'<div class="cfg-panel" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}" data-c="{k}"><h3>Raven {n} <span class="mute">{s}</span></h3><p class="mute">{t}</p>{figs(fs)}</div>' for k, n, s, f, t, fs in data)
    head = f'<div class="cfg-head"><div><p class="label">{L("Konfigürasyon", "Configuration")}</p><h2>{L("Bir şasi. İki karakter.", "One chassis. Two characters.")}</h2></div></div>' if heading else ""
    return f'''<section class="band cfg" data-cfg="supermoto" aria-label="{L("Konfigürasyon seçici", "Configuration selector")}"><div class="wrap">
 {head}
 <div class="cfg-tabs" role="tablist">{tabs}</div>
 <div class="cfg-stage">{imgs}</div>
 <div class="cfg-info">{panels}</div>
</div></section>'''

RENK_W = {"yan": (2197, 1332, [720, 1200, 1800]), "capraz": (1876, 1454, [720, 1200, 1800])}

def colors_band(cls="band rule"):
    """Renk seçenekleri: görünüm (yan/çapraz) + renk örnekleri; JS iki katmanla geçiş yapar."""
    v0 = "yan"
    def srcs(c, v):
        ws = RENK_W[v][2]; b = f"{pre()}assets/img/r/renk-{c}-{v}"
        return f"{b}-{ws[1]}.webp?v={VER}", ", ".join(f"{b}-{w}.webp?v={VER} {w}w" for w in ws)
    name = {c: L(tr, en) for c, tr, en, _ in COLORS}
    sw = "".join(f'<button type="button" class="sw" role="radio" aria-checked="{"true" if c == COLOR_DEFAULT else "false"}" '
                 f'tabindex="{0 if c == COLOR_DEFAULT else -1}" data-c="{c}" data-n="{H.escape(name[c])}" style="--c:{hx}" '
                 f'aria-label="{H.escape(name[c])}"><i></i></button>' for c, tr, en, hx in COLORS)
    data = {v: {c: srcs(c, v) for c, *_ in COLORS} for v in RENK_W}
    s, ss = data[v0][COLOR_DEFAULT]; W, Hh, _ = RENK_W[v0]
    views = "".join(f'<button type="button" role="tab" aria-selected="{"true" if v == v0 else "false"}" data-v="{v}">{t}</button>'
                    for v, t in (("yan", L("Yan", "Side")), ("capraz", L("Çapraz", "Three-quarter"))))
    return f'''<section class="{cls} colors" id="{L("renkler", "colours")}" aria-labelledby="h-colors" data-colors=\'{H.escape(json.dumps(data), quote=True)}\' data-v="{v0}"><div class="wrap">
 <div class="col-head"><div><p class="label">{L("Renk seçenekleri", "Colour options")}</p><h2 id="h-colors">{L("Dokuz renk. Tek Raven.", "Nine colours. One Raven.")}</h2></div>
  <div class="col-views" role="tablist" aria-label="{L("Görünüm", "View")}">{views}</div></div>
 <div class="col-stage"><span class="gshadow" aria-hidden="true"></span>
  <img class="col-img on" src="{s}" srcset="{ss}" sizes="(max-width:1120px) 100vw, 1120px" width="{W}" height="{Hh}" alt="Raven {H.escape(name[COLOR_DEFAULT])}" loading="lazy" decoding="async">
  <img class="col-img" alt="" aria-hidden="true" sizes="(max-width:1120px) 100vw, 1120px" width="{W}" height="{Hh}" decoding="async">
 </div>
 <div class="col-bar">
  <div class="col-sw" role="radiogroup" aria-label="{L("Renk", "Colour")}">{sw}</div>
  <p class="col-name" aria-live="polite">{H.escape(name[COLOR_DEFAULT])}</p>
 </div>
 <p class="mute col-note">{L("Görseller temsilidir; renk tonu ekrana göre farklı görünebilir.", "Images are illustrative; shades may look different depending on your screen.")}</p>
</div></section>'''

def spec_tables():
    out = []
    for idtr, iden, ttr, ten, rows in SPECS:
        trs = "".join(f'<tr><th scope="row">{L(k1, k2)}</th><td>{L(v1, v2)}</td></tr>' for k1, k2, v1, v2 in rows)
        out.append(f'<table class="spec" id="spec-{L(idtr, iden)}"><caption>{L(ttr, ten)}</caption><tbody>{trs}</tbody></table>')
    notes = "".join(f'<li value="{i}">{L(t, e)}</li>' for i, (t, e) in enumerate(SPEC_NOTES, 1))
    return '<div class="specs">' + "".join(out) + f'</div><ol class="spec-notes">{notes}</ol>'




def story():
    imgs = "".join(pic(f, L(ttr, ten), "(max-width:900px) 100vw, 55vw", extra=f' data-i="{i}"' + (' class="on"' if i == 0 else "")) for i, (f, ttr, ten, *_r) in enumerate(STORY))
    steps = "".join(f'<div class="st-step" data-i="{i}"><div class="st-m">{pic(f, L(ttr, ten), "100vw")}</div><h3>{L(ttr, ten)}</h3><p class="mute">{L(xtr, xen)}</p></div>' for i, (f, ttr, ten, xtr, xen) in enumerate(STORY))
    return f'''<section class="story" aria-label="{L("Raven özellikleri", "Raven features")}"><div class="wrap st-g">
 <div class="st-vis" aria-hidden="true"><div class="st-frame">{imgs}</div></div>
 <div class="st-steps">{steps}</div>
</div></section>'''

def launch_band():
    return f'''<section class="band rule launch" aria-labelledby="h-launch"><div class="wrap">
 <div class="split">
  <div><p class="label">{L("Lansman serisi", "Launch series")}</p>
   <h2 id="h-launch" class="serial">9<span> {L("adet", "units")}</span></h2>
   <p class="lead">{L("Raven lansman serisi 9 adetle sınırlıdır. Lansman fiyatı yalnızca bu seriye aittir.", "The Raven launch series is limited to 9 units. The launch price belongs to this series alone.") if SHOW_PRICE else L("Raven lansman serisi 9 adetle sınırlıdır.", "The Raven launch series is limited to 9 units.")}</p></div>
  <div>{price_block()}</div>
 </div>
 <div style="margin-top:44px">{units()}</div>
 <p class="status-line" data-launch-line aria-live="polite">{L("Güncel durum yükleniyor.", "Loading current status.")}</p>
 <div class="row" style="margin-top:26px"><a class="btn" href="{a("reserve")}">{L("Rezervasyon", "Reserve")} {ARR}</a><a class="btn line" href="{a("raven")}">Raven {ARR}</a></div>
</div></section>'''

def fig(s):
    if s["img"].endswith(".svg"):
        return f'<figure class="sys-fig" style="margin:0"><img src="{img(s["img"])}" alt="{s["label"]}" width="800" height="440" loading="lazy">{legend(s["lg"])}</figure>'
    return f'<figure class="sys-photo" style="margin:0">{pic(s["img"], s["label"], "(max-width:900px) 100vw, 58vw")}</figure>'

def systems():
    S = [
     dict(id=L("batarya", "battery"), label=L("Batarya", "Battery"), img="story-battery",
      h=L("72 V, şasinin kalbinde.", "72 V, at the heart of the chassis."),
      p=[L("200 adet EVE 50E 21700 hücreden oluşan 20S10P paket, JK BD6A20S10P akıllı BMS ile yönetilmektedir ve şasiye entegre cıvatalı alüminyum muhafazaya yerleştirilmiştir. Kütle alçakta ve merkezde toplanmıştır.", "A 20S10P pack of 200 EVE 50E 21700 cells, managed by a JK BD6A20S10P smart BMS, is carried in a bolted aluminium enclosure integrated into the chassis. Mass sits low and central."),
         L("Paketteki tüm hücre bağlantıları bakır-nikel sandviçtir: 0,15 mm bakır akımı taşır, 0,2 mm nikel kaynak yüzeyini oluşturur. Bakırın özdirenci nikelin yaklaşık dörtte biridir; yük altında daha az ısı, daha az gerilim düşümü.", "Every cell interconnect in the pack is a copper-nickel sandwich: 0.15 mm copper carries the current, 0.2 mm nickel forms the weld face. Copper has roughly a quarter of nickel's resistivity, so there is less heat and less voltage sag under load."),
         L("Anderson SB50 konnektörle tam şarj 5 saattir. USB-C ve USB-A çıkışları muhafazanın üzerindedir.", "A full charge through the Anderson SB50 connector takes 5 hours. USB-C and USB-A outputs are built into the enclosure.")],
      f=[("72 V", L("Nominal, 84 V maks.", "Nominal, 84 V max")), ("3,6 kWh" if LANG == "tr" else "3.6 kWh", L("Enerji", "Energy")), ("200", L("EVE 50E hücre", "EVE 50E cells"))],
      lg=[("A", L("Hücre paketi", "Cell pack")), ("B", L("Alüminyum muhafaza", "Aluminium enclosure")), ("C", L("Anderson SB50 şarj girişi", "Anderson SB50 charge inlet")), ("D", "USB-C, USB-A"), ("E", L("Servis kapağı", "Service hatch"))]),
     dict(id=L("guc-elektronigi", "power-electronics"), label=L("Güç elektroniği", "Power electronics"), img="sys-power.svg",
      h=L("Fardriver ND72260. FOC.", "Fardriver ND72260. FOC."),
      p=[L("Motor, Fardriver ND72260 sürücüyle alan yönelimli kontrol (FOC) altında sinüs akımla sürülmektedir. 260 A faz akımı ve 80 A batarya akımıyla 6,72 kW tepe elektriksel güç: kesintisiz tork, sessiz güç.", "The Fardriver ND72260 controller drives the motor with field-oriented control and sinusoidal current. 260 A phase current and 80 A battery current deliver 6.72 kW of peak electrical power: seamless torque, silent power.")],
      f=[("6,72 kW" if LANG == "tr" else "6.72 kW", L("Tepe güç", "Peak power")), ("260 A", L("Faz akımı", "Phase current")), ("80 A", L("Batarya akımı", "Battery current"))],
      lg=[("A", L("Batarya", "Battery")), ("B", L("Motor sürücüsü", "Motor controller")), ("C", L("Üç faz hattı", "Three-phase leads")), ("D", L("BLDC motor", "BLDC motor")), ("E", L("Kontrol ve sinyal hattı", "Control and signal wiring"))]),
     dict(id=L("tahrik", "drive"), label=L("Tahrik", "Drive"), img="story-drive",
      h=L("Kayış, jackshaft, zincir.", "Belt, jackshaft, chain."),
      p=[L("BLDC motorun gücü arka tekere iki kademede aktarılmıştır: sessiz, yağsız bir kayış ve ardından 428 zincir. 5,76 : 1 toplam redüksiyon, arka tekerde 253 Nm tork.", "Power from the BLDC motor reaches the rear wheel in two stages: a silent, lubrication-free belt, then a 428 chain. 5.76 : 1 overall reduction, 253 Nm at the rear wheel."),
         L("Jackshaft salıncak pivotuyla eş eksenlidir. Süspansiyon çalışırken zincir boyu sabittir.", "The jackshaft is coaxial with the swingarm pivot. Chain length never changes as the suspension works.")],
      f=[("253 Nm", L("Arka teker torku", "Rear wheel torque")), ("5,76 : 1" if LANG == "tr" else "5.76 : 1", L("Redüksiyon", "Reduction")), ("22·40·12·38", L("Diş sayıları", "Tooth counts"))],
      lg=[("A", L("Motor, 22T kasnak", "Motor, 22T pulley")), ("B", L("Kayış", "Belt")), ("C", L("Jackshaft: 40T kasnak, 12T dişli", "Jackshaft: 40T pulley, 12T sprocket")), ("D", L("428 zincir", "428 chain")), ("E", L("Arka teker, 38T", "Rear wheel, 38T"))]),
     dict(id=L("sasi", "chassis"), label=L("Şasi", "Chassis"), img="story-head",
      h=L("Modüler alüminyum şasi.", "Modular aluminium chassis."),
      p=[L("Ana gövde iki adet 8 mm 6061-T6 alüminyum plakadan oluşur. Plakalar bükülmeden işlenmiştir; ne açı hatası ne de şekillendirme gerilmesi taşır. Salıncak 10 mm 6061-T6.", "The main frame is two 8 mm 6061-T6 aluminium plates, machined flat and never bent. No angle error, no forming stress. The swingarm is 10 mm 6061-T6."),
         L("Kafa borusu bölgesi, ana gövdeye cıvatayla bağlanan kaynaklı çelik bir modüldür. Şasi tamamen cıvatalıdır; her parça tek başına sökülüp değiştirilebilecek şekilde tasarlanmıştır.", "The head-tube area is a welded steel module bolted to the main frame. The chassis is fully bolted; every part removes and replaces on its own.")],
      f=[("8 mm", L("Ana plakalar", "Main plates")), ("10 mm", L("Salıncak", "Swingarm")), ("Ø48", L("Kafa borusu, mm", "Head tube, mm"))],
      lg=[("A", L("Çift 8 mm ana plaka", "Twin 8 mm main plates")), ("B", L("Cıvatalı modül bağlantısı", "Bolted module joint")), ("C", L("Çelik ön modül, Ø48 kafa borusu", "Steel front module, Ø48 head tube")), ("D", L("10 mm salıncak", "10 mm swingarm")), ("E", L("Cıvatalı birleşimler", "Bolted joints"))]),
     dict(id=L("suspansiyon", "suspension"), label=L("Süspansiyon", "Suspension"), img="story-linkage",
      h=L("Progresif arka süspansiyon.", "Progressive rear suspension."),
      p=[L("280 mm amortisör, salıncağa rocker ve dogbone üzerinden bağlanmıştır. Strokun başında yumuşak, sonunda dirençli: gerçek progresif karakter.", "The 280 mm shock connects to the swingarm through a rocker and dogbone. Supple early in the stroke, firm at the end: a truly progressive character."),
         L("Link plakaları 10 mm 6061-T6, mafsallar M16.", "10 mm 6061-T6 link plates on M16 pivots.")],
      f=[("280 mm", L("Amortisör", "Shock")), ("M16", L("Mafsallar", "Pivots")), ("10 mm", L("Link plakaları", "Link plates"))],
      lg=[("A", L("Salıncak", "Swingarm")), ("B", L("Pivot", "Pivot")), ("C", "Rocker"), ("D", "Dogbone"), ("E", L("Amortisör", "Shock"))]),
    ]
    out = []
    for i, s in enumerate(S):
        out.append(f'''<section class="band{" an" if i % 2 else ""}" id="{s["id"]}" aria-labelledby="h-{s["id"]}">
<div class="wrap sys{" flip" if i % 2 else ""}">
 <div><p class="label">{s["label"]}</p><h2 id="h-{s["id"]}">{s["h"]}</h2>{"".join(f'<p class="mute">{x}</p>' for x in s["p"])}{figs(s["f"])}</div>
 {fig(s)}
</div></section>''')
    return "\n".join(out)

SUSP_TR = [0.0, 0.019, 0.044, 0.078, 0.121, 0.18, 0.238, 0.306, 0.379, 0.451, 0.524, 0.602, 0.675, 0.743, 0.806, 0.869, 0.913, 0.956, 0.981, 1.0]

def susp_section(home=False):
    base = f"{pre()}assets/img/susp/link-r"
    hid = L("arka-suspansiyon", "rear-suspension")
    k = "h" if home else "r"
    return f'''<section class="band susp-x{" an" if home else " rule"}" id="{hid}" aria-labelledby="h-susp-{k}"><div class="wrap sx-g">
 <div class="sx-txt">
  <p class="label">{L("Progresif arka süspansiyon", "Progressive rear suspension")}</p>
  <h2 id="h-susp-{k}">{L("Bas. Bırak. Hisset.", "Push. Release. Feel it.")}</h2>
  <p class="lead">{L("Rocker ve dogbone link, 280 mm amortisörü artan bir oranla sıkıştıracak şekilde tasarlanmıştır. İlk darbede yumuşak, sert inişte kontrollü.", "The rocker and dogbone linkage has been engineered to compress the 280 mm shock at a rising rate. Supple on the first hit, controlled on hard landings.")}</p>
  {figs([("280 mm", L("Amortisör", "Shock")), ("M16", L("Mafsallar", "Pivots")), ("10 mm", L("6061-T6 link plakaları", "6061-T6 link plates"))])}
 </div>
 <div class="sx-stage" data-sx="{base}" data-tr="{",".join(str(x) for x in SUSP_TR)}">
  <img class="sx-a" src="{base}-00.webp" srcset="{base}-s-00.webp 640w, {base}-00.webp 1160w" sizes="(max-width:900px) 100vw, 60vw" width="1160" height="1050" alt="{L("Raven arka süspansiyonu: salıncak, rocker, dogbone ve amortisör", "Raven rear suspension: swingarm, rocker, dogbone and shock")}" loading="lazy" draggable="false">
 </div>
</div></section>'''

def fardriver_logo():
    for ext in ("svg", "png", "webp"):
        if (PUB / "assets" / "img" / f"fardriver-logo.{ext}").exists():
            return f'<img class="fd-logo" src="{img("fardriver-logo." + ext)}" alt="Fardriver" width="1446" height="406" loading="lazy">'
    return "Fardriver"

def fardriver_band():
    return f'''<section class="band rule fd" aria-labelledby="h-fd"><div class="wrap">
 <div class="fd-g">
  <div><p class="label">{L("Güç elektroniği", "Power electronics")}</p>
   <h2 id="h-fd" class="fd-h">{fardriver_logo()} <span>ND72260</span></h2>
   <p class="lead">{L("Raven\'ın kalbinde Fardriver ND72260 sürücü yer alır. Motor, alan yönelimli kontrolle (FOC) sinüs akımla sürülmektedir: gazın ilk milimetresinden itibaren kesintisiz tork, vızıltısız ve sessiz güç.", "At the heart of Raven runs a Fardriver ND72260 controller. Field-oriented control drives the motor with sinusoidal current: seamless torque from the first millimetre of throttle, silent power with no whine.")}</p>
   <p class="mute">{L("Faz akımı, batarya akımı, gaz haritası ve termal sınırlar Raven için kalibre edilmiştir.", "Phase current, battery current, throttle map and thermal limits have been calibrated for Raven.")}</p>
   <a class="btn line" href="{a("raven", "#" + L("guc-elektronigi", "power-electronics"))}">{L("Güç elektroniği", "Power electronics")} {ARR}</a></div>
  <div class="fd-stats">
   <div><b>FOC</b><span>{L("Alan yönelimli kontrol", "Field-oriented control")}</span></div>
   <div><b>260 A</b><span>{L("Faz akımı", "Phase current")}</span></div>
   <div><b>80 A</b><span>{L("Batarya akımı", "Battery current")}</span></div>
   <div><b>{L("6,72 kW", "6.72 kW")}</b><span>{L("Tepe güç", "Peak power")}</span></div>
   <div><b>72 V</b><span>{L("Sistem gerilimi", "System voltage")}</span></div>
   <div><b>44 Nm</b><span>{L("Motor torku", "Motor torque")}</span></div>
  </div>
 </div>
</div></section>'''

def trust_cols():
    return f'''<div class="cols trust">
  <div><p class="label">{L("Yerli üretim", "Made in Türkiye")}</p><h3>{L("Parça için beklemezsin.", "No waiting on parts.")}</h3><p class="mute">{L("Raven'a özel parçalar Türkiye'de üretilir. Cıvatalı, modüler şasi sayesinde her parça tek başına değiştirilir.", "Raven-specific parts are made in Türkiye. The bolted, modular chassis lets every part be replaced on its own.")}</p></div>
  <div><p class="label">{L("Güvence", "Assurance")}</p><h3>{L("1 yıl üretici garantisi.", "1-year manufacturer warranty.")}</h3><p class="mute">{L("Yasal tüketici haklarına ek olarak sunulur.", "Offered in addition to your statutory consumer rights.")}</p></div>
  <div><p class="label">{L("Kişiselleştirme", "Personalisation")}</p><h3>{L("Sahibine özgü.", "Yours alone.")}</h3><p class="mute">{L("Gövde kapakları, isme özel grafikler ve Raven'a özel parçalar.", "Side covers, personalised graphics and Raven-specific parts.")}</p></div>
 </div>'''

def personal_band():
    items = [L("Kişiselleştirilebilir sağ ve sol gövde kapakları", "Personalisable left and right side covers"),
             L("İsme özel yazı ve grafikler", "Personalised lettering and graphics"),
             L("FOX 40 maşa dönüşüm kiti", "FOX 40 fork conversion kit"),
             L("Raven'a özel performans ve estetik parçalar", "Raven-specific performance and styling parts")]
    return f'''<section class="band an" id="{L("kisisellestirme", "personalisation")}" aria-labelledby="h-pers"><div class="wrap split">
 <div><p class="label">{L("Kişiselleştirme", "Personalisation")}</p><h2 id="h-pers">{L("Raven'ın karakteri. Senin imzan.", "Raven's character. Your signature.")}</h2>
  <p class="lead">{L("Raven'ı değiştirmeden, sahibine ait kılan seçkin detaylar.", "Refined details that make a Raven yours, without changing what it is.")}</p></div>
 <div><ul class="ticks">{"".join(f"<li>{x}</li>" for x in items)}</ul>
  <p class="mute">{L("Bunun ötesindeki talepler; özel bir renk, tasarım ya da parça, Raven'ın tasarım dili ve mühendislik standartları çerçevesinde değerlendirilir. Her talebi kabul etmeyiz; kabul ettiğimiz her detay Raven'ın kalitesini taşır.", "Requests beyond these, a particular colour, design or part, are considered within Raven's design language and engineering standards. Not every request is accepted; every detail we do accept carries Raven's standard.")}</p>
  <a class="btn line" href="{a("contact")}">{L("Talebini ilet", "Make a request")} {ARR}</a></div>
</div></section>'''

def heritage_band(cls="band"):
    return f'''<section class="{cls}" aria-labelledby="h-her"><div class="wrap split">
 <div><p class="label">{L("Köken", "Origins")}</p><h2 id="h-her">{L("Raven yeni. Arkasındaki tecrübe değil.", "Raven is new. The experience behind it is not.")}</h2></div>
 <div><p class="lead">{L("Punegork yeni bir marka. Kurucusu ise Türkiye'deki custom elektrikli scooter camiasının geçmişte öne çıkan isimlerinden biri.", "Punegork is a new brand. Its founder is one of the names that stood out in Türkiye's custom electric scooter scene.")}</p>
  <p class="mute">{L("Elektrikli tahrik sistemleri, batarya teknolojileri, güç elektroniği ve özel araç geliştirme üzerine Raven'dan çok önce başlayan çalışmalar, bugün Raven'ın her katmanında karşılığını buluyor.", "Work on electric drive systems, battery technology, power electronics and custom vehicle development began long before Raven, and it shows in every layer of it.")}</p></div>
</div></section>'''

# ---------------- sayfalar ----------------
def hero_bikes():
    def rider(cls, pfx, ring_ws, alt, hidden):
        r = f"{pre()}assets/img/r/raven-{pfx}"
        def ring(side):
            ss = ", ".join(f"{r}-ring-{side}-{w}.webp?v={VER} {w}w" for w in ring_ws)
            return f'<img class="wh {side}" src="{r}-ring-{side}-420.webp?v={VER}" srcset="{ss}" sizes="(max-width:820px) 38vw, 20vw" alt="" width="{ring_ws[-1]}" height="{ring_ws[-1]}"{"" if hidden else " fetchpriority=\"high\""}>'
        bs = ", ".join(f"{r}-body-{w}.webp?v={VER} {w}w" for w in (700, 1200, 1608))
        # Süspansiyon animasyonu: aynı gövde render'ı üç clip-path katmanı (sa = salıncak, gövde, fl = maşa); site.js hareket ettirir
        def layer(c, a, aria=""):
            return f'<img class="{c}" src="{r}-body-1200.webp?v={VER}" srcset="{bs}" sizes="(max-width:820px) 118vw, 62vw" alt="{a}"{aria} width="1608" height="967"{" loading=\"lazy\"" if hidden else " fetchpriority=\"high\""}>'
        hid = ' aria-hidden="true"'
        body = layer("body sa", "", hid) + layer("body", alt) + layer("body fl", "", hid)
        return f'<div class="rider {cls}"{" aria-hidden=\"true\"" if hidden else ""}><span class="gshadow" aria-hidden="true"></span><div class="bike">{ring("rear")}{ring("front")}{body}</div></div>'
    road = '<div class="road" aria-hidden="true"><div class="asph"><i class="lane"></i></div><div class="dirt"></div></div>'
    return ('<div class="bk">' + road
            + rider("sm", "sm", (240, 420, 481), L("Raven Supermoto, yan görünüş", "Raven Supermoto, side view"), False)
            + rider("or", "or", (240, 420, 501), "", True) + '</div>')

def p_home():
    body = f'''<section class="hero" aria-labelledby="h-hero">
 <div class="wrap hero-stage">
  <div class="hero-copy">
   <p class="label">{L("Off-road e-bike", "Off-road e-bike")}</p>
   <h1 id="h-hero" class="rl-h"><img class="rlogo" src="{img("raven-logo-light.svg")}" alt="Raven" width="3381" height="673"></h1>
   <p class="sub">{L("72 V. Fardriver FOC. Progresif link süspansiyon.", "72 V. Fardriver FOC. Progressive linkage suspension.")}</p>
   <div class="row"><a class="btn" href="{a("raven")}">{L("Raven'ı keşfet", "Explore Raven")} {ARR}</a><a class="btn line" href="{a("reserve")}">{L("Rezervasyon", "Reserve")}</a></div>
  </div>
  <div class="hero-bike">{hero_bikes()}</div>
 </div>
</section>
{config()}
{colors_band()}
{susp_section(home=True)}
{fardriver_band()}
<section class="band"><div class="wrap">
 <div class="hl">
  <div><b>{L("Modüler alüminyum şasi", "Modular aluminium chassis")}</b><span>{L("Bükülmeden işlenmiş 6061-T6 plaka, tamamen cıvatalı.", "Flat-machined 6061-T6 plate, fully bolted.")}</span></div>
  <div><b>Fardriver FOC</b><span>{L("ND72260 sürücü, 260 A faz akımı.", "ND72260 controller, 260 A phase current.")}</span></div>
  <div><b>{L("Entegre 72 V batarya", "Integrated 72 V battery")}</b><span>{L("Şasinin merkezinde, alçakta.", "Low, at the centre of the chassis.")}</span></div>
  <div><b>{L("İki kademeli aktarma", "Two-stage drive")}</b><span>{L("Kayış ve zincir, pivotta jackshaft.", "Belt and chain, jackshaft at the pivot.")}</span></div>
  <div><b>{L("Progresif arka süspansiyon", "Progressive rear suspension")}</b><span>{L("Rocker ve dogbone link.", "Rocker and dogbone linkage.")}</span></div>
  <div><b>{L("İki konfigürasyon", "Two configurations")}</b><span>{L("Supermoto 16″ veya Off-Road 17″.", "Supermoto 16″ or Off-Road 17″.")}</span></div>
 </div>
 <p style="margin-top:34px"><a class="btn line" href="{a("raven")}">{L("Mühendislik ayrıntıları", "Engineering details")} {ARR}</a></p>
</div></section>
<section class="band an" aria-labelledby="h-brand"><div class="wrap">
 <div class="split" style="margin-bottom:44px">
  <div><p class="label">Punegork</p><h2 id="h-brand">{L("İkinci bakış için tasarlandı.", "Designed for the second look.")}</h2></div>
  <div><p class="lead">{L("Rakamlar kararı destekler. Raven'ı istemenin sebebi ise başka: tasarımı, karakteri ve sahibine kattığı ayrıcalık.", "The figures support the decision. The reason you want a Raven is something else: its design, its character, and what it says about whoever rides it.")}</p></div>
 </div>
 {trust_cols()}
</div></section>
{story()}
{launch_band()}'''
    return page("home", L("Punegork Raven — off-road e-bike", "Punegork Raven — off-road e-bike"),
                L("Raven: 72 V off-road e-bike. Modüler alüminyum şasi, progresif süspansiyon. Supermoto 16″ ve Off-Road 17″.",
                  "Raven: 72 V off-road e-bike. Modular aluminium chassis, progressive suspension. Supermoto 16″ and Off-Road 17″."), body)

def p_raven():
    sec = [(L("batarya", "battery"), L("Batarya", "Battery")), (L("guc-elektronigi", "power-electronics"), L("Güç elektroniği", "Power electronics")),
           (L("tahrik", "drive"), L("Tahrik", "Drive")), (L("sasi", "chassis"), L("Şasi", "Chassis")), (L("suspansiyon", "suspension"), L("Süspansiyon", "Suspension")),
           (L("arka-suspansiyon", "rear-suspension"), L("Link animasyonu", "Linkage in motion")),
           (L("renkler", "colours"), L("Renkler", "Colours")),
           (L("kisisellestirme", "personalisation"), L("Kişiselleştirme", "Personalisation")),
           (L("ozellikler", "specifications"), L("Teknik özellikler", "Specifications"))]
    sub = '<nav class="subnav" aria-label="' + L("Sayfa bölümleri", "Page sections") + '"><div class="wrap">' + "".join(f'<a href="#{i}">{t}</a>' for i, t in sec) + "</div></nav>"
    body = f'''<section class="phead" style="border:0;padding-bottom:0"><div class="wrap">
 <p class="label">{L("Off-road e-bike", "Off-road e-bike")}</p>
 <div class="cta"><div><h1 class="giant rl-h"><img class="rlogo" src="{img("raven-logo-light.svg")}" alt="Raven" width="3381" height="673"></h1>
 <p class="lead">{L("Modüler alüminyum şasi, entegre 72 V batarya, iki kademeli aktarma, progresif arka süspansiyon. Supermoto ya da Off-Road.", "Modular aluminium chassis, integrated 72 V battery, two-stage drive, progressive rear suspension. Supermoto or Off-Road.")}</p></div>
 <div>{price_block()}<p class="mute" style="margin:12px 0 0;font-size:15px">{L("1 yıl üretici garantisi · Raven'a özel parçalar Türkiye'de üretilir", "1-year manufacturer warranty · Raven-specific parts made in Türkiye")}</p><div class="row" style="margin-top:18px"><a class="btn" href="{a("reserve")}">{L("Rezervasyon", "Reserve")} {ARR}</a><a class="btn line" href="#{L("ozellikler", "specifications")}">{L("Özellikler", "Specifications")}</a></div></div></div>
</div></section>
{config(heading=False)}
{colors_band()}
{susp_section()}
{sub}
{systems()}
{personal_band()}
<section class="band rule" id="{L("ozellikler", "specifications")}" aria-labelledby="h-spec"><div class="wrap">
 <div class="cta"><div><p class="label">{L("Teknik özellikler", "Specifications")}</p><h2 id="h-spec">{L("Tüm değerler.", "Every figure.")}</h2></div>
 </div>
 {spec_tables()}
 <p class="mute" style="margin-top:26px;font-size:15px">{L("6061-T6: 276 MPa akma dayanımı, 310 MPa çekme dayanımı, 68,9 GPa elastisite modülü. Raven, arazi, pist ve özel alan kullanımına yönelik off-road sınıfındadır.", "6061-T6: 276 MPa yield strength, 310 MPa tensile strength, 68.9 GPa modulus. Raven belongs to the off-road category, built for terrain, tracks and private land.")}</p>
</div></section>
{launch_band()}'''
    warranty = {"@type": "WarrantyPromise", "durationOfWarranty": {"@type": "QuantitativeValue", "value": WARRANTY_YEARS, "unitCode": "ANN"}}
    prop = lambda n, v, u=None: {"@type": "PropertyValue", "name": n, "value": v, **({"unitCode": u} if u else {})}
    ld = {"@context": "https://schema.org", "@type": "Product", "name": "Punegork Raven", "brand": {"@type": "Brand", "name": "Punegork"},
          "manufacturer": {"@id": BASE + "#org"},
          "description": L("Off-road e-bike: 72 V batarya, modüler cıvatalı 6061-T6 alüminyum şasi, progresif arka süspansiyon. 1 yıl üretici garantisi; Raven'a özel parçalar Türkiye'de üretilir ve yedek parçalar yurt içinden temin edilir. Gövde kapakları, isme özel grafikler, FOX 40 maşa kiti ve Raven'a özel parçalarla kişiselleştirilebilir.",
                          "Off-road e-bike: 72 V battery, modular bolted 6061-T6 aluminium chassis, progressive rear suspension. 1-year manufacturer warranty; Raven-specific parts are made in Türkiye and spare parts are supplied domestically. Personalisable with side covers, personalised graphics, a FOX 40 fork kit and Raven-specific parts."),
          "image": BASE + "assets/img/og-raven.png", "category": "Off-road electric motorcycle",
          "countryOfAssembly": "TR",
          "additionalProperty": [prop(L("Azami hız", "Top speed"), 82, "KMH"), prop(L("Batarya gerilimi", "Battery voltage"), 72, "VLT"),
                                 prop(L("Batarya enerjisi", "Battery energy"), 3.6, "KWH"), prop(L("Toplam ağırlık", "Total weight"), 65, "KGM"),
                                 prop(L("Kullanım sınıfı", "Use category"), L("Off-road; arazi, pist ve özel alan", "Off-road; terrain, tracks and private land"))],
          **({"offers": {"@type": "Offer", "price": str(PRICE_LAUNCH), "priceCurrency": "TRY", "availability": "https://schema.org/PreOrder", "url": canon(LANG, "reserve"),
                     "warranty": warranty,
                     "priceSpecification": {"@type": "PriceSpecification", "price": str(PRICE_LAUNCH), "priceCurrency": "TRY"}}} if SHOW_PRICE else {})}
    return page("raven", L("Raven — teknik özellikler ve konfigürasyonlar", "Raven — specifications and configurations"),
                L("Raven off-road e-bike: 72 V 50 Ah, FOC, 82 km/sa azami hız, 8 mm 6061-T6 modüler şasi, progresif link. 1 yıl üretici garantisi, Türkiye'de üretilen parçalar, kişiselleştirme.",
                  "Raven off-road e-bike: 72 V 50 Ah, FOC, 82 km/h top speed, 8 mm 6061-T6 modular chassis, progressive linkage. 1-year manufacturer warranty, parts made in Türkiye, personalisation."), body, ld)

def p_own():
    steps = [
     (L("Rezervasyon", "Reservation"), L("Başvurunu yaparsın. Ücretsiz ve bağlayıcı değildir.", "You apply. Free and non-binding.")),
     (L("Sözleşme", "Agreement"), L("Konfigürasyon, teslim tarihi ve koşullar yazılı sözleşmeyle kesinleşir.", "Configuration, delivery date and terms are confirmed in a written agreement.")),
     (L("Üretim takibi", "Build tracking"), L("Raven'ının şasi, montaj, elektrik ve son kontrol aşamalarını dijital profilinden izlersin.", "Follow chassis, assembly, electrical and final inspection in your digital profile.")),
     (L("Teslim", "Handover"), L("Raven'ın son kontrolden geçirilmiş, sürüşe hazır olarak teslim edilecek.", "Your Raven is handed over inspected and ready to ride.")),
     (L("Servis", "Service"), L("Her bakım aracının profiline işlenecek. Raven el değiştirdiğinde geçmişi de onunla gider.", "Every service is logged in your vehicle's profile. When your Raven changes hands, its history goes with it.")),
    ]
    body = phead(L("Sahiplik", "Ownership"), L("Rezervasyondan servise.", "From reservation to service."),
                 L("Raven'ın üretimini, teslimini ve servis geçmişini tek bir yerden takip edersin.", "Follow your Raven's build, handover and service history in one place.")) + f'''
<section class="band"><div class="wrap split">
 <div><p class="label">{L("Dijital araç profili", "Digital vehicle profile")}</p><h2>{L("Üretimden servise, tek yerde.", "From build to service, in one place.")}</h2>
 <p class="lead">{L("Her sahibe özel bir erişim kodu verilecek. Bu kodla aracının profiline girersin.", "Every owner receives a private access code that opens their vehicle's profile.")}</p>
 <ul class="ticks"><li>{L("Üretim aşaması ve tarihleri", "Build stage and dates")}</li><li>{L("Servis ve bakım geçmişi", "Service and maintenance history")}</li><li>{L("Topluluk ve sürüş etkinlikleri için tercih", "Opt-in for community and riding events")}</li></ul>
 <a class="btn line" href="{a("portal")}">{L("Sahip girişi", "Owner access")} {ARR}</a></div>
 <div><ol class="steps">{"".join(f"<li><h4>{t}</h4><p>{d}</p></li>" for t, d in steps)}</ol></div>
</div></section>
<section class="band rule"><div class="wrap">
 <div class="split" style="margin-bottom:44px">
  <div><p class="label">{L("Güvence", "Assurance")}</p><h2>{L("Sahip olmak, arkasında durulan bir araçla başlar.", "Ownership starts with a machine someone stands behind.")}</h2></div>
  <div><p class="lead">{L("Raven 1 yıl üretici garantisiyle teslim edilir. Raven'a özel parçalar Türkiye'de üretildiği için onarım, yurt dışından parça beklemeden yapılır.", "Raven is delivered with a 1-year manufacturer warranty. Raven-specific parts are made in Türkiye, so repairs never wait on imports.")}</p></div>
 </div>
 {trust_cols()}
</div></section>
<section class="band an"><div class="wrap split">
 <div><p class="label">{L("Topluluk", "Community")}</p><h2>{L("Raven sahipleri.", "Raven owners.")}</h2></div>
 <div><p class="lead">{L("Sahiplere özel sürüş günleri ve buluşmalar. Profilinden katılım tercihini açan sahipler ilk davet edilecek.", "Owner-only ride days and meet-ups. Owners who opt in from their profile are invited first.")}</p></div>
</div></section>
{launch_band()}'''
    return page("own", L("Sahiplik", "Ownership"),
                L("Raven sahipliği: 1 yıl üretici garantisi, Türkiye'de üretilen yedek parçalar, kişiselleştirme ve üretim takibi ile servis geçmişini içeren dijital araç profili.", "Raven ownership: a 1-year manufacturer warranty, spare parts made in Türkiye, personalisation, and a digital vehicle profile with build tracking and service history."), body)

def p_portal():
    body = phead(L("Sahip girişi", "Owner access"), L("Dijital araç profili.", "Digital vehicle profile."),
                 L("Teslimat sürecinde sana verilen erişim kodunu gir.", "Enter the access code you received with your order.")) + f'''
<section class="band tight" data-owner><div class="wrap">
 <form class="formcard owner-form" id="of" novalidate>
  <div class="fld"><label for="code">{L("Erişim kodu", "Access code")}</label><input id="code" name="code" autocomplete="off" spellcheck="false" required maxlength="80"></div>
  <button class="btn" type="submit">{L("Profili aç", "Open profile")}</button>
  <div class="msg" role="status" tabindex="-1"></div>
 </form>
 <div id="profile" hidden></div>
</div></section>'''
    return page("portal", L("Sahip girişi", "Owner access"), L("Raven sahipleri için dijital araç profili.", "Digital vehicle profile for Raven owners."), body, robots="noindex,nofollow")

def p_tech():
    body = phead(L("Mühendislik ve teknoloji", "Engineering and technology"), L("Platformun her katmanı bize ait.", "Every layer of the platform is ours."),
                 L("Batarya, güç elektroniği, aktarma, şasi ve süspansiyon kinematiği tek bir bütün olarak tasarlanmıştır.", "Battery, power electronics, drivetrain, chassis and suspension kinematics are engineered as one system.")) + f'''
<section class="band"><div class="wrap">
 <div class="cols">
  <div><p class="label">{L("Enerji", "Energy")}</p><h3>{L("Batarya sistemleri", "Battery systems")}</h3><p class="mute">{L("Güvenlik, ömür ve düşük iç direnç. Paket şasinin yapısal bir parçasıdır; muhafaza darbeye ve titreşime karşı korumak için tasarlanmıştır, şarj yüksek akımlı konnektörle yapılmaktadır.", "Safety, service life, low internal resistance. The pack is part of the chassis structure; the enclosure shields it from impact and vibration, and charging runs through a high-current connector.")}</p></div>
  <div><p class="label">{L("Kontrol", "Control")}</p><h3>{L("Güç elektroniği ve FOC", "Power electronics and FOC")}</h3><p class="mute">{L("Faz akımı, batarya akımı, gaz haritası ve termal sınırlar Raven'a özel kalibre edilmiştir. Motor, sürücü ve yarı iletkenler tek bir sistem olarak, ısıl sınırları içinde çalışacak şekilde eşleştirilmiştir.", "Phase current, battery current, throttle map and thermal limits are calibrated for Raven alone. Motor, controller and semiconductors work as one system, within their thermal limits.")}</p></div>
  <div><p class="label">{L("Yapı", "Structure")}</p><h3>{L("Şasi ve kinematik", "Chassis and kinematics")}</h3><p class="mute">{L("Şasi düz alüminyum plakadan kesilmiş ve cıvatayla birleştirilmiştir. Her parça tek başına değiştirilebilir. Mafsallarda cıvata ön yükü dönen parçaya değil, sabit gövdeye bindirilmiştir.", "The chassis is cut from flat aluminium plate and bolted together. Every part replaces on its own. At every pivot, bolt preload is carried by the fixed structure, never by the moving part.")}</p></div>
 </div>
 <p style="margin-top:40px"><a class="btn line" href="{a("raven", "#" + L("ozellikler", "specifications"))}">{L("Teknik özellikler", "Specifications")} {ARR}</a></p>
</div></section>
<section class="band an" id="{L("yerli-uretim", "made-in-turkiye")}" aria-labelledby="h-prod"><div class="wrap split">
 <div><p class="label">{L("Yerli üretim ve onarılabilirlik", "Local production and serviceability")}</p><h2 id="h-prod">{L("Tasarımı bize ait. Parçası burada.", "Designed by us. Made here.")}</h2></div>
 <div><p class="lead">{L("Raven'ın özgün mekanik tasarımı Punegork'a aittir. Raven'a özel tasarlanan parçalar Türkiye'de üretilir.", "Raven's original mechanical design belongs to Punegork. Every part designed specifically for Raven is made in Türkiye.")}</p>
  <p class="mute">{L("Tamamen cıvatalı ve modüler şasi mimarisi sayesinde parçalar birbirinden bağımsız değiştirilir. Raven'a özel bir yedek parça için yurt dışından ithalat beklemezsin: onarım hızlı, parça erişimi kolay.", "A fully bolted, modular chassis architecture means parts are replaced independently. A Raven-specific spare never waits on an import: repairs are quick and parts are close at hand.")}</p></div>
</div></section>
{heritage_band("band rule")}'''
    return page("tech", L("Mühendislik ve teknoloji", "Engineering and technology"),
                L("Raven'ın batarya sistemi, güç elektroniği ve FOC, şasi ve süspansiyon kinematiği; Türkiye'de üretilen parçalar ve onarılabilir modüler mimari.", "Raven's battery system, power electronics and FOC, chassis and suspension kinematics; parts made in Türkiye and a serviceable modular architecture."), body)


def p_about():
    body = phead(L("Hakkımızda", "About"), L("Punegork.", "Punegork."),
                 L("Yüksek performanslı elektrikli araçlar tasarlıyor ve üretiyoruz.", "We design and build high-performance electric vehicles.")) + f'''
{heritage_band()}
<section class="band rule" aria-labelledby="h-id"><div class="wrap split">
 <div><p class="label">{L("Kimlik", "Identity")}</p><h2 id="h-id">{L("Kimseye benzemek zorunda değil.", "It doesn't have to look like anything else.")}</h2></div>
 <div><p class="lead">{L("Raven, dönüp ikinci kez bakılan ve hakkında soru sorulan bir araç olarak tasarlandı.", "Raven was designed to earn a second look and start a conversation.")}</p>
  <p class="mute">{L("Onu bir yaş grubu ya da meslek değil, kendi tarzını seçen insanlar sürer. Arkadaşlarıyla patikaya çıkan da, haftasonunu kendine ayıran bir yönetici de Raven'da aynı şeyi bulur: tasarım, karakter ve kimseyle paylaşmak zorunda olmadığı bir zevk.", "It isn't ridden by an age group or a profession, but by people who choose their own way. Whether you're on the trail with friends or a CEO keeping the weekend for yourself, Raven offers the same thing: design, character, and a taste you don't have to share with anyone.")}</p></div>
</div></section>
<section class="band an"><div class="wrap">
 <h2>{L("İlkelerimiz.", "Our principles.")}</h2>
 <div class="cols" style="margin-top:30px">
  <div><h3>{L("Rakamların arkasındayız", "We stand behind every figure")}</h3><p class="mute">{L("Yayınladığımız her değer Raven'ın kendisine aittir.", "Every figure we publish belongs to Raven itself.")}</p></div>
  <div><h3>{L("Sökülebilir, onarılabilir", "Serviceable by design")}</h3><p class="mute">{L("Cıvatalı yapı, Türkiye'de üretilen Raven'a özel parçalar. Hasar gören parça tek başına değiştirilir.", "Bolted construction and Raven-specific parts made in Türkiye. A damaged part replaces on its own.")}</p></div>
  <div><h3>{L("Veri sende kalır", "Your data stays yours")}</h3><p class="mute">{L("Sitemiz çerez veya takip kodu kullanmaz.", "Our site uses no cookies or tracking.")}</p></div>
 </div>
</div></section>
<section class="band"><div class="wrap cta">
 <div><h2>{L("Bize yazın.", "Write to us.")}</h2><p class="lead">{L("Müşteri, tedarikçi, yatırımcı ya da iş ortağı olarak.", "As a customer, supplier, investor or partner.")}</p></div>
 <div class="row"><a class="btn" href="{a("contact")}">{L("İletişim", "Contact")} {ARR}</a></div>
</div></section>'''
    return page("about", L("Hakkımızda", "About"), L("Punegork, yüksek performanslı elektrikli araçlar tasarlıyor ve üretiyor. Mühendisliği, kurucusunun custom elektrikli scooter, tahrik, batarya ve güç elektroniği alanındaki tecrübesine dayanır.", "Punegork designs and builds high-performance electric vehicles, drawing on its founder's experience in custom electric scooters, drive systems, batteries and power electronics."), body)

def fld(id_, label, kind="text", req=True, opts=None, ac=None):
    r = " required" if req else ""
    lab = f'{label}{"" if req else " <span class=opt>(" + L("isteğe bağlı", "optional") + ")</span>"}'
    acs = f' autocomplete="{ac}"' if ac else ""
    if kind == "select":
        ctl = f'<select id="{id_}" name="{id_}"{r}>' + "".join(f'<option value="{v}">{t}</option>' for v, t in opts) + "</select>"
    elif kind == "textarea":
        ctl = f'<textarea id="{id_}" name="{id_}" maxlength="2000"{r}></textarea>'
    else:
        ctl = f'<input id="{id_}" name="{id_}" type="{kind}" maxlength="160"{acs}{r}>'
    return f'<div class="fld"><label for="{id_}">{lab}</label>{ctl}<span class="err" id="{id_}-err" aria-live="polite"></span></div>'

def consent(id_):
    return f'''<label class="chk" for="{id_}"><input type="checkbox" id="{id_}" name="kvkk" required><span>{L(f'<a href="{a("privacy")}" target="_blank" rel="noopener">Aydınlatma metnini</a> okudum; bilgilerimin bu başvuru için işlenmesini anlıyorum.', f'I have read the <a href="{a("privacy")}" target="_blank" rel="noopener">privacy notice</a> and understand how my data will be processed for this request.')}</span></label><span class="err" id="{id_}-err" aria-live="polite"></span>'''

HONEYPOT = '<div class="hp" aria-hidden="true"><label for="website">Website</label><input id="website" name="website" tabindex="-1" autocomplete="off"></div>'

def p_reserve():
    form = f'''<form class="formcard" data-form="reservation" novalidate>
 <h2 style="font-size:clamp(28px,3vw,40px)">{L("Rezervasyon başvurusu", "Reservation application")}</h2>
 <p class="mute">{L("Ücretsiz ve bağlayıcı değildir. Ekibimiz sizinle iletişime geçer ve ayrıntıları birlikte belirleriz.", "Free and non-binding. Our team contacts you and we finalise the details together.")}</p>
 <div class="grid2">{fld("name", L("Ad soyad", "Full name"), ac="name")}{fld("email", L("E-posta", "Email"), "email", ac="email")}</div>
 <div class="grid2">{fld("phone", L("Telefon", "Phone"), "tel", ac="tel")}{fld("city", L("Şehir", "City"), ac="address-level2")}</div>
 <div class="grid2">{fld("config", L("Konfigürasyon", "Configuration"), "select", opts=[("supermoto", "Supermoto 16″"), ("offroad17", "Off-Road 17″"), ("undecided", L("Henüz karar vermedim", "Not decided yet"))])}
 {fld("usage", L("Ağırlıklı kullanım", "Main use"), "select", opts=[("offroad", L("Arazi ve patika", "Trails and terrain")), ("track", L("Pist", "Track")), ("private", L("Özel mülk, tesis", "Private land, site")), ("other", L("Diğer", "Other"))])}</div>
 {fld("contact_pref", L("Tercih ettiğiniz iletişim", "Preferred contact"), "select", opts=[("phone", L("Telefon", "Phone")), ("email", L("E-posta", "Email")), ("whatsapp", "WhatsApp")])}
 {fld("note", L("Notunuz", "Your note"), "textarea", req=False)}
 {HONEYPOT}
 {consent("kvkk-r")}
 <button class="btn" type="submit" style="margin-top:8px;width:100%">{L("Başvuruyu gönder", "Submit application")}</button>
 <div class="msg" tabindex="-1" role="status"></div>
</form>'''
    body = phead(L("Rezervasyon", "Reservation"), L("Raven lansman serisi.", "Raven launch series."),
                 L("Lansman serisi 9 adetle sınırlı.", "The launch series is limited to 9 units.")) + f'''
<section class="band tight"><div class="wrap split">
 <div>
  {price_block()}
  <p class="mute" style="margin:14px 0 30px;font-size:15px">{L("Lansman fiyatı yalnızca bu dokuz araca aittir. Vergi, ödeme planı ve teslim koşulları yazılı sözleşmede yer alır.", "The launch price belongs to these nine units alone. Tax, payment schedule and delivery terms are set out in the written agreement.") if SHOW_PRICE else L("Fiyat, ödeme planı ve teslim koşulları yazılı sözleşmede yer alır.", "Price, payment schedule and delivery terms are set out in the written agreement.")}</p>
  {units()}
  <p class="status-line" data-launch-line aria-live="polite">{L("Güncel durum yükleniyor.", "Loading current status.")}</p>
  <h3 style="margin-top:44px">{L("Her lansman Raven'ı ile", "Every launch Raven comes with")}</h3>
  <ul class="ticks"><li>{L("1 yıl üretici garantisi", "A 1-year manufacturer warranty")}</li><li>{L("Türkiye'de üretilen, ithalat beklemeyen Raven'a özel yedek parçalar", "Raven-specific spare parts made in Türkiye, with no import wait")}</li><li>{L("Üretim takibi ve servis geçmişiyle dijital araç profili", "A digital vehicle profile with build tracking and service history")}</li></ul>
  <p class="mute" style="font-size:15px">{L("Raven, arazi, pist ve özel alan kullanımına yönelik off-road sınıfındadır.", "Raven belongs to the off-road category, built for terrain, tracks and private land.")}</p>
 </div>
 <div>{form}</div>
</div></section>'''
    return page("reserve", L("Rezervasyon — Raven lansman serisi", "Reserve — Raven launch series"),
                (L(f"Raven lansman serisi: 9 adet. Lansman fiyatı {PRICE_LAUNCH_TR}, standart fiyat {PRICE_STD_TR}. Ücretsiz ve bağlayıcı olmayan başvuru.",
                  f"Raven launch series: 9 units. Launch price {PRICE_LAUNCH_EN}, standard price {PRICE_STD_EN}. Free, non-binding application.") if SHOW_PRICE else
                 L("Raven lansman serisi: 9 adet. Ücretsiz ve bağlayıcı olmayan başvuru.", "Raven launch series: 9 units. Free, non-binding application.")), body)

def p_contact():
    form = f'''<form class="formcard" data-form="contact" novalidate>
 <h2 style="font-size:clamp(28px,3vw,40px)">{L("Mesaj gönderin", "Send a message")}</h2>
 <div class="grid2">{fld("name", L("Ad soyad", "Full name"), ac="name")}{fld("email", L("E-posta", "Email"), "email", ac="email")}</div>
 <div class="grid2">{fld("phone", L("Telefon", "Phone"), "tel", req=False, ac="tel")}
 {fld("topic", L("Konu", "Topic"), "select", opts=[("sales", L("Raven ve satış", "Raven and sales")), ("service", L("Servis ve bakım", "Service and maintenance")), ("parts", L("Yedek parça", "Spare parts")), ("custom", L("Kişiselleştirme", "Personalisation")), ("investor", L("Yatırım ve iş birliği", "Investment and partnership")), ("press", L("Basın", "Press")), ("other", L("Diğer", "Other"))])}</div>
 {fld("message", L("Mesajınız", "Your message"), "textarea")}
 {HONEYPOT}
 {consent("kvkk-c")}
 <button class="btn" type="submit" style="margin-top:8px;width:100%">{L("Gönder", "Send")}</button>
 <div class="msg" tabindex="-1" role="status"></div>
</form>'''
    body = phead(L("İletişim ve destek", "Contact and support"), L("Konuşalım.", "Let's talk."),
                 L("Satış, servis, yedek parça, kişiselleştirme, yatırım ve basın.", "Sales, service, spare parts, personalisation, investment and press.")) + f'''
<section class="band tight"><div class="wrap split">
 <div>
  <h3>{L("E-posta", "Email")}</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
  <h3 style="margin-top:34px">{L("Sahipler için", "For owners")}</h3>
  <p class="mute">{L("Bakım, ayar ve parça talepleri için “Servis ve bakım” konusunu seçin ve adınızı yazın. Servis kayıtları dijital araç profilinize eklenir.", "For maintenance, setup and parts, choose “Service and maintenance” and include your name. Service records are added to your digital vehicle profile.")}</p>
  <p><a href="{a("portal")}">{L("Sahip girişi", "Owner access")} →</a></p>
 </div>
 <div>{form}</div>
</div></section>'''
    return page("contact", L("İletişim ve destek", "Contact and support"), L("Punegork ile iletişim: satış, servis, yedek parça, yatırım ve basın.", "Contact Punegork: sales, service, spare parts, investment and press."), body)

FAQ = [
 (("Rezervasyon nasıl işler?", "How does reservation work?"),
  ("Başvuru formunu doldurursunuz; ücretsiz ve bağlayıcı değildir. Görüşmede konfigürasyonu ve teslim takvimini belirleriz. Fiyat, ödeme planı ve teslim koşulları yazılı sözleşmeyle kesinleşir.",
   "You submit the application; it is free and non-binding. In a consultation we set the configuration and delivery schedule. Price, payment schedule and delivery terms are fixed in a written agreement.")),
 (("Lansman serisi nedir, fiyatı nedir?", "What is the launch series and its price?"),
  (f"Lansman serisi 9 adetle sınırlıdır. Lansman fiyatı {PRICE_LAUNCH_TR}, standart fiyat {PRICE_STD_TR}. Lansman fiyatı yalnızca bu dokuz araca aittir.",
   f"The launch series is limited to 9 units. Launch price {PRICE_LAUNCH_EN}, standard price {PRICE_STD_EN}. The launch price belongs to these nine units alone.")) if SHOW_PRICE else
 (("Lansman serisi nedir?", "What is the launch series?"),
  ("Lansman serisi 9 adetle sınırlıdır. Fiyat bilgisi için bizimle iletişime geçin.",
   "The launch series is limited to 9 units. Contact us for pricing.")),
 (("Supermoto ile Off-Road arasındaki fark nedir?", "What is the difference between Supermoto and Off-Road?"),
  ("Şasi, batarya ve aktarma aynıdır. Supermoto; 1.60×16 ön ve 1.85×16 arka telli jantları ve supermoto lastikleriyle sert zemin ve pist için. Off-Road; 17 inç telli jantları ve dişli lastikleriyle toprak, çakıl ve patika için.",
   "Chassis, battery and drivetrain are identical. Supermoto runs 1.60×16 front and 1.85×16 rear spoked rims with supermoto tyres, for hard ground and track. Off-Road runs 17-inch spoked rims with knobby tyres, for dirt, gravel and trail.")),
 (("Raven hangi kullanım sınıfında? Trafiğe çıkabilir mi?", "What category is Raven in? Can it be ridden on public roads?"),
  ("Raven, arazi, pist ve özel alan kullanımı için tasarlanmış bir off-road e-bike'tır. Bu sınıftaki off-road araçlar gibi trafik tescili kapsamında değildir; kamuya açık yollarda değil, arazide, pistte ve izinli özel alanlarda, kask ve koruyucu ekipmanla sürülür.",
   "Raven is an off-road e-bike designed for terrain, tracks and private land. Like other machines in the off-road category, it falls outside road registration; it is ridden off-road, on track and on permitted private land rather than on public roads, with a helmet and protective gear.")),
 (("Menzil ve azami hız nedir?", "What are the range and top speed?"),
  ("Menzil ekonomik sürüşte 160–220 km, asfaltta 85–105 km, arazide 45–80 km. Azami hız 82 km/sa; bu değer sürücü ağırlığına ve sürüş koşullarına bağlı olarak artabilir veya azalabilir.",
   "Range is 160–220 km in economy riding, 85–105 km on tarmac and 45–80 km off-road. Top speed is 82 km/h; this may rise or fall depending on rider weight and riding conditions.")),
 (("Dijital araç profili nedir?", "What is the digital vehicle profile?"),
  ("Size özel bir erişim koduyla açılan sayfadır. Aracınızın üretim aşamasını, araç bilgilerini ve servis geçmişini gösterir. Topluluk etkinlikleri için katılım tercihinizi de buradan yönetirsiniz.",
   "A page opened with your private access code. It shows your vehicle's build stage, vehicle details and service history, and lets you manage your opt-in for community events.")),
 (("Raven nerede üretiliyor? Yedek parça bulmak zor mu?", "Where is Raven made? Are spare parts hard to get?"),
  ("Raven'ın özgün mekanik tasarımı Punegork'a aittir ve Raven'a özel tasarlanan parçalar Türkiye'de üretilir. Bu parçalar için yurt dışından ithalat beklemeniz gerekmez. Tamamen cıvatalı ve modüler şasi sayesinde her parça bağımsız olarak değiştirilir; rulman, bağlantı elemanı ve zincir gibi parçalar standarttır. Servis kayıtları dijital araç profilinize işlenir.",
   "Raven's original mechanical design belongs to Punegork, and every part designed specifically for Raven is made in Türkiye, so there is no import wait for them. The fully bolted, modular chassis lets each part be replaced independently, and bearings, fasteners and chain are standard. Service records are logged in your digital vehicle profile.")),
 (("Garanti var mı?", "Is there a warranty?"),
  ("Evet. Raven 1 yıl üretici garantisiyle sunulur. Garanti koşulları satış sözleşmesinde ve garanti belgesinde yazılıdır. Bu garanti, tüketici mevzuatından doğan yasal haklarınıza ek olarak verilir ve bu hakları sınırlamaz.",
   "Yes. Raven comes with a 1-year manufacturer warranty. Its terms are set out in the sales agreement and warranty certificate. The warranty is given in addition to your statutory consumer rights and does not limit them.")),
 (("Raven kişiselleştirilebilir mi?", "Can Raven be personalised?"),
  ("Evet. Sağ ve sol gövde kapakları, isme özel yazı ve grafikler, FOX 40 maşa dönüşüm kiti ve Raven'a özel performans ve estetik parçalar sunulur. Bunların ötesindeki özel renk, tasarım veya parça talepleri, Raven'ın tasarım dili ve mühendislik standartları çerçevesinde değerlendirilir; her talebin karşılanması taahhüt edilmez.",
   "Yes. Left and right side covers, personalised lettering and graphics, a FOX 40 fork conversion kit and Raven-specific performance and styling parts are available. Requests beyond these, for a particular colour, design or part, are considered within Raven's design language and engineering standards; not every request can be accepted.")),
 (("Punegork kimdir?", "Who is Punegork?"),
  ("Punegork, yüksek performanslı elektrikli araçlar tasarlayan ve üreten yeni bir markadır. Kurucusu, Türkiye'deki custom elektrikli scooter camiasının geçmişte öne çıkan isimlerinden biridir; elektrikli tahrik sistemleri, batarya teknolojileri, güç elektroniği ve özel araç geliştirme alanındaki tecrübesi Raven'dan öncesine dayanır.",
   "Punegork is a new brand that designs and builds high-performance electric vehicles. Its founder is one of the names that stood out in Türkiye's custom electric scooter scene, with experience in electric drive systems, battery technology, power electronics and custom vehicle development that predates Raven.")),
 (("Kişisel verilerim nasıl kullanılıyor?", "How is my personal data used?"),
  ("Yalnızca başvurunuzu değerlendirmek, sizinle iletişim kurmak ve araç profilinizi yürütmek için. Çerez, analitik veya takip kodu kullanılmaz. Ayrıntılar Gizlilik ve KVKK sayfasındadır.",
   "Only to assess your request, contact you and, if you are an owner, run your vehicle profile. No cookies, analytics or tracking. Details on the privacy page.")),
]

def p_faq():
    items = "".join(f'<details><summary>{L(*q)}</summary><div><p>{L(*ans).replace(" : ", chr(160) + ":" + chr(160))}</p></div></details>' for q, ans in FAQ)
    body = phead(L("Destek", "Support"), L("Sıkça sorulan sorular.", "Frequently asked questions."), L("Raven, lansman serisi ve sahiplik hakkında.", "About Raven, the launch series and ownership.")) + \
        f'<section class="band tight"><div class="wrap split"><div class="faq">{items}</div><div><h3>{L("Yanıtını bulamadın mı?", "Didn’t find your answer?")}</h3><p class="mute">{L("Bize yazın, ekibimiz yanıtlasın.", "Write to us and our team will reply.")}</p><a class="btn" href="{a("contact")}">{L("İletişim", "Contact")} {ARR}</a></div></div></section>'
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": L(*q), "acceptedAnswer": {"@type": "Answer", "text": L(*ans)}} for q, ans in FAQ]}
    return page("faq", L("Sıkça sorulan sorular", "FAQ"), L("Raven rezervasyonu, lansman serisi, Supermoto ve Off-Road, 1 yıl garanti, yerli üretim ve yedek parça, kişiselleştirme ve Punegork hakkında sorular.", "Questions about Raven reservations, the launch series, Supermoto and Off-Road, the 1-year warranty, local production and spare parts, personalisation and Punegork."), body, ld)

PRIVACY_TR = f'''<p class="mute">Son güncelleme: 30 Kasım 2026</p>
<h2>Kısaca</h2><p>Bu site çerez, analitik, reklam veya takip kodu kullanmaz. Yazı tipleri dahil tüm dosyalar kendi sunucumuzdan yüklenir. Kişisel veri yalnızca formlara yazdıklarınızdan ve araç sahiplerinin dijital profillerinden oluşur.</p>
<h2>Veri sorumlusu</h2><p>6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) kapsamında veri sorumlusu Punegork'tur. İletişim: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>İşlenen veriler</h2><ul><li>Rezervasyon formu: ad soyad, e-posta, telefon, şehir, konfigürasyon ve kullanım tercihi, iletişim tercihi, isteğe bağlı not.</li><li>İletişim formu: ad soyad, e-posta, isteğe bağlı telefon, konu ve mesaj.</li><li>Araç sahipleri: ad, araç kaydı, konfigürasyon, üretim aşaması, araç bilgileri, servis kayıtları ve topluluk katılım tercihi.</li><li>Kötüye kullanımı önlemek için IP adresinin geri döndürülemez özeti (hash). IP adresinin kendisi saklanmaz.</li></ul>
<h2>Amaçlar ve hukuki sebepler</h2><p>Başvurunuzu değerlendirmek, sizinle iletişim kurmak, sözleşmeyi kurmak ve ifa etmek, araç profilini ve servis geçmişini yürütmek ve formların kötüye kullanımını önlemek. Hukuki sebepler: sözleşmenin kurulması veya ifası (KVKK m. 5/2-c) ve temel hak ve özgürlüklerinize zarar vermemek kaydıyla meşru menfaat (m. 5/2-f).</p>
<h2>Aktarım</h2><p>Verileriniz satılmaz ve pazarlama amacıyla paylaşılmaz. Site, form ve profil altyapısı Cloudflare, Inc. tarafından sağlanır; veriler bu sağlayıcının yurt dışındaki sunucularında barındırılabilir. Yurt dışı aktarım KVKK m. 9'a uygun olarak yapılır. Yasal zorunluluk hâlinde yetkili kurumlarla paylaşılabilir.</p>
<h2>Saklama süresi</h2><p>Sözleşmeyle sonuçlanmayan başvuru ve mesajlar en fazla 2 yıl saklanır. Araç sahiplerine ait profil ve servis kayıtları, sahiplik süresince ve ilgili mevzuattaki süreler boyunca tutulur.</p>
<h2>Haklarınız</h2><p>KVKK m. 11 uyarınca verilerinizin işlenip işlenmediğini öğrenme, bilgi talep etme, düzeltme veya silme isteme, aktarıldığı üçüncü kişileri öğrenme, itiraz etme ve zararın giderilmesini talep etme haklarına sahipsiniz. Taleplerinizi <a href="mailto:{EMAIL}">{EMAIL}</a> adresine iletebilirsiniz; en geç 30 gün içinde yanıtlanır.</p>
<h2>Çerezler</h2><p>Bu site çerez kullanmaz. Sahip girişinde erişim kodu yalnızca tarayıcı sekmeniz açıkken o sekmede tutulur.</p>'''
PRIVACY_EN = f'''<p class="mute">Last updated: 30 November 2026</p>
<h2>In short</h2><p>This site uses no cookies, analytics, advertising or tracking. All files, including fonts, are served from our own host. The only personal data we process is what you enter in the forms and the digital profiles of vehicle owners.</p>
<h2>Data controller</h2><p>The data controller under Turkish Personal Data Protection Law No. 6698 (KVKK) is Punegork. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Data we process</h2><ul><li>Reservation form: name, email, phone, city, configuration and use preference, contact preference, optional note.</li><li>Contact form: name, email, optional phone, topic and message.</li><li>Vehicle owners: name, vehicle record, configuration, build stage, vehicle details, service records and community opt-in.</li><li>An irreversible hash of your IP address to prevent abuse. The IP address itself is not stored.</li></ul>
<h2>Purposes and legal grounds</h2><p>To assess your request, contact you, conclude and perform the contract, run your vehicle profile and service history, and prevent abuse of the forms. Legal grounds: conclusion or performance of a contract (KVKK Art. 5/2-c) and legitimate interest, provided it does not harm your fundamental rights (Art. 5/2-f).</p>
<h2>Transfers</h2><p>Your data is never sold or shared for marketing. Site, form and profile infrastructure is provided by Cloudflare, Inc., and data may be hosted on its servers outside Türkiye, in line with KVKK Art. 9. Data may be disclosed to competent authorities where legally required.</p>
<h2>Retention</h2><p>Applications and messages that do not lead to a contract are kept for at most 2 years. Owner profiles and service records are kept for the period of ownership and as required by law.</p>
<h2>Your rights</h2><p>Under KVKK Art. 11 you may ask whether your data is processed, request information, correction or deletion, learn which third parties received it, object, and claim compensation. Send requests to <a href="mailto:{EMAIL}">{EMAIL}</a>; we reply within 30 days.</p>
<h2>Cookies</h2><p>This site sets no cookies. On owner access, your code is kept only in the open browser tab.</p>'''

def p_privacy():
    body = phead(L("Yasal", "Legal"), L("Gizlilik ve KVKK.", "Privacy and data protection."), L("Hangi verileri, neden ve ne kadar süreyle işlediğimiz.", "What data we process, why, and for how long.")) + \
        f'<section class="band tight"><div class="wrap"><div class="prose">{L(PRIVACY_TR, PRIVACY_EN)}</div></div></section>'
    return page("privacy", L("Gizlilik ve KVKK", "Privacy and data protection"), L("Punegork gizlilik politikası ve KVKK aydınlatma metni.", "Punegork privacy policy and KVKK notice."), body)

def p_404():
    body = phead("404", L("Sayfa bulunamadı.", "Page not found."), L("Aradığınız sayfa burada değil.", "The page you are looking for is not here."),
                 f'<div class="row" style="margin-top:20px"><a class="btn" href="/">{L("Ana sayfa", "Home")}</a><a class="btn line" href="/raven">Raven</a></div>')
    return page("404", L("Sayfa bulunamadı", "Page not found"), L("Sayfa bulunamadı.", "Page not found."), body, robots="noindex")

PAGES = dict(home=p_home, raven=p_raven, own=p_own, tech=p_tech, about=p_about, reserve=p_reserve,
             contact=p_contact, faq=p_faq, privacy=p_privacy, portal=p_portal)
NOINDEX = {"portal"}

def main():
    global LANG, ABS
    for lang in ("tr", "en"):
        LANG = lang
        d = PUB if lang == "tr" else PUB / "en"
        d.mkdir(parents=True, exist_ok=True)
        for k, fn in PAGES.items():
            (d / SLUG[lang][k]).write_text(fn())
    LANG, ABS = "tr", True
    (PUB / "404.html").write_text(p_404())
    ABS = False
    for old in ["raven-side.svg"]:
        (PUB / "assets" / "img" / old).unlink(missing_ok=True)
    urls = "".join(f'<url><loc>{canon(l, k)}</loc><xhtml:link rel="alternate" hreflang="tr" href="{canon("tr", k)}"/><xhtml:link rel="alternate" hreflang="en" href="{canon("en", k)}"/></url>' for k in PAGES if k not in NOINDEX for l in ("tr", "en"))
    (PUB / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>\n')
    (PUB / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /admin\nDisallow: /api/\nDisallow: /sahip\nDisallow: /en/owner\nSitemap: {BASE}sitemap.xml\n")
    (PUB / "site.webmanifest").write_text(json.dumps({"name": "Punegork", "short_name": "Punegork", "icons": [{"src": "/favicon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"}, {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}], "theme_color": "#0a0a0b", "background_color": "#0a0a0b", "display": "browser"}))
    import re as _re
    _sql = _re.sub(r"--[^\n]*", "", (ROOT / "schema.sql").read_text())
    (ROOT / "lib" / "schema.js").write_text("// schema.sql'den üretilir (python3 src/build.py)\nexport const SCHEMA = " + json.dumps([x.strip() for x in _sql.split(";") if x.strip()], ensure_ascii=False) + ";\n")
    print("built", sum(1 for _ in PUB.rglob("*.html")), "html")

if __name__ == "__main__":
    main()
