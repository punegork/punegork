"""Raven alt sistem şemaları — metinsiz çizgi çizimler, harf işaretleri HTML açıklamasıyla eşleşir."""
import pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "public" / "assets" / "img"

TI, TI_D, TI_L, AN, BONE, LINE = "#a9adb2", "#6d7176", "#d3d6d9", "#232427", "#ecebe6", "#3a3b40"
FONT = "font-family=\"Archivo, 'Helvetica Neue', Arial, sans-serif\" font-weight=\"700\""

def mark(x, y, t):
    return (f'<circle cx="{x}" cy="{y}" r="15" fill="{BONE}"/>'
            f'<text x="{x}" y="{y+5.5}" text-anchor="middle" font-size="16" fill="#0a0a0b" {FONT}>{t}</text>')

def lead(x1, y1, x2, y2):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{TI_D}" stroke-width="1.5"/>'

def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{body}</svg>'

# ---------- Batarya ----------
cells = []
for r in range(5):
    for c in range(10):
        cells.append(f'<circle cx="{150+c*38}" cy="{170+r*38}" r="15" fill="none" stroke="{TI_D}" stroke-width="2"/>')
battery = svg(800, 480, f'''
<path d="M110 120 L650 120 L690 160 L690 400 L110 400 Z" fill="{AN}" stroke="{TI}" stroke-width="3"/>
<path d="M110 120 L650 120 L654 126 L114 126 Z" fill="{TI_L}"/>
{''.join(cells)}
<rect x="560" y="160" width="100" height="90" fill="#1a1b1e" stroke="{TI}" stroke-width="2"/>
<rect x="578" y="182" width="64" height="20" fill="{TI}"/><rect x="578" y="210" width="64" height="20" fill="{TI}"/>
<rect x="566" y="290" width="44" height="26" fill="#1a1b1e" stroke="{TI}" stroke-width="2"/>
<rect x="620" y="290" width="44" height="26" fill="#1a1b1e" stroke="{TI}" stroke-width="2"/>
<path d="M540 140 L680 140" stroke="{TI_L}" stroke-width="3" stroke-dasharray="10 6"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="none" stroke="{TI_L}" stroke-width="2.5"/>' for x,y in [(130,140),(130,380),(670,380),(130,260)])}
{lead(320,95,320,150)}{mark(320,80,'A')}
{lead(110,430,160,400)}{mark(95,440,'B')}
{lead(610,120,610,160)}{mark(610,95,'C')}
{lead(640,316,700,440)}{mark(715,450,'D')}
{lead(690,140,740,110)}{mark(755,100,'E')}
''')

# ---------- Güç elektroniği ----------
power = svg(800, 420, f'''
<rect x="60" y="130" width="190" height="160" fill="{AN}" stroke="{TI}" stroke-width="3"/>
<rect x="80" y="150" width="150" height="10" fill="{TI_D}"/>
<rect x="320" y="150" width="170" height="120" fill="{AN}" stroke="{TI}" stroke-width="3"/>
{''.join(f'<path d="M{330+i*16} 150 L{330+i*16} 120" stroke="{TI_D}" stroke-width="6"/>' for i in range(10))}
<circle cx="650" cy="210" r="82" fill="{AN}" stroke="{TI}" stroke-width="3"/>
<circle cx="650" cy="210" r="28" fill="#1a1b1e" stroke="{TI_D}" stroke-width="3"/>
<path d="M250 190 L320 190" stroke="{TI_L}" stroke-width="5"/><path d="M250 230 L320 230" stroke="{TI_D}" stroke-width="5"/>
<path d="M490 180 L570 180 M490 210 L568 210 M490 240 L570 240" stroke="{TI_L}" stroke-width="4"/>
<path d="M405 270 L405 340 L120 340 L120 290" fill="none" stroke="{TI_D}" stroke-width="2" stroke-dasharray="6 5"/>
{mark(155,100,'A')}{lead(155,115,155,130)}
{mark(405,85,'B')}{lead(405,100,405,118)}
{mark(530,150,'C')}{lead(530,165,530,180)}
{mark(650,95,'D')}{lead(650,110,650,128)}
{mark(260,370,'E')}{lead(260,355,260,340)}
''')

# ---------- Elektrikli tahrik (aktarma) ----------
drive = svg(800, 380, f'''
<path d="M120 152 L380 104 M120 228 L380 276" stroke="#2e2f33" stroke-width="10"/>
<path d="M380 152 L650 122 M380 228 L650 262" stroke="{TI_D}" stroke-width="4" stroke-dasharray="9 5"/>
<circle cx="120" cy="190" r="38" fill="{AN}" stroke="{TI}" stroke-width="3"/>
<circle cx="380" cy="190" r="86" fill="{AN}" stroke="{TI}" stroke-width="3"/>
<circle cx="380" cy="190" r="38" fill="#1a1b1e" stroke="{TI_L}" stroke-width="3"/>
<circle cx="380" cy="190" r="8" fill="{BONE}"/>
<circle cx="650" cy="192" r="70" fill="{AN}" stroke="{TI_L}" stroke-width="3"/>
<circle cx="650" cy="192" r="12" fill="{TI}"/>
<circle cx="120" cy="190" r="10" fill="{TI}"/>
{mark(120,60,'A')}{lead(120,75,120,152)}
{mark(250,330,'B')}{lead(250,315,250,252)}
{mark(380,50,'C')}{lead(380,65,380,104)}
{mark(470,330,'D')}{lead(470,315,470,245)}
{mark(650,60,'E')}{lead(650,75,650,122)}
''')

# ---------- Şasi (patlatılmış yan görünüş) ----------
chassis = svg(800, 460, f'''
<path d="M160 150 L520 96 L552 120 L562 236 L396 400 L250 408 L176 344 L150 230 Z" fill="none" stroke="{TI_D}" stroke-width="2" stroke-dasharray="7 5" transform="translate(26 -18)"/>
<path d="M160 150 L520 96 L552 120 L562 236 L396 400 L250 408 L176 344 L150 230 Z" fill="{TI}"/>
<path d="M196 192 L500 146 L510 232 L380 352 L262 356 L214 312 Z" fill="#0a0a0b"/>
<path d="M160 150 L520 96 L524 102 L162 156 Z" fill="{TI_L}"/>
<path d="M610 70 L668 34 L692 48 L688 220 L640 232 Z" fill="#2c2d31" stroke="{TI}" stroke-width="2.5"/>
<path d="M664 20 L690 16 L716 210 L690 216 Z" fill="#48494e"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#0a0a0b" stroke="{TI_L}" stroke-width="2"/>' for x,y in [(540,128),(548,206),(184,232),(204,330),(300,384),(390,380)])}
{''.join(f'<path d="M{x} {y} L{x+62} {y-6}" stroke="{TI_D}" stroke-width="1.5" stroke-dasharray="4 4"/>' for x,y in [(548,128),(556,206)])}
<path d="M290 404 L80 424" stroke="{TI}" stroke-width="20" stroke-linecap="round" transform="translate(0 0)"/>
{mark(330,70,'A')}{lead(330,85,330,122)}
{mark(560,50,'B')}{lead(575,57,620,66)}
{mark(740,120,'C')}{lead(725,120,705,120)}
{mark(110,380,'D')}{lead(118,394,140,410)}
{mark(430,430,'E')}{lead(415,425,392,388)}
''')

# ---------- Süspansiyon (link) ----------
link = svg(800, 420, f'''
<path d="M70 320 L470 240" stroke="{TI}" stroke-width="22" stroke-linecap="round"/>
<circle cx="70" cy="320" r="44" fill="none" stroke="#2e2f33" stroke-width="10"/>
<circle cx="470" cy="240" r="17" fill="#0a0a0b" stroke="{TI_L}" stroke-width="3"/>
<path d="M430 250 L512 340 L380 352 Z" fill="{TI_D}" stroke="{TI}" stroke-width="2" stroke-linejoin="round"/>
<path d="M512 340 L640 322" stroke="{TI_L}" stroke-width="12" stroke-linecap="round"/>
<circle cx="640" cy="322" r="11" fill="#0a0a0b" stroke="{TI_L}" stroke-width="3"/>
<path d="M380 352 L470 70" stroke="{TI_L}" stroke-width="22" stroke-linecap="round"/>
<path d="M380 352 L470 70" stroke="#0a0a0b" stroke-width="12" stroke-dasharray="4 5"/>
<circle cx="470" cy="70" r="11" fill="#0a0a0b" stroke="{TI_L}" stroke-width="3"/>
<circle cx="380" cy="352" r="9" fill="#0a0a0b" stroke="{TI_L}" stroke-width="3"/>
<circle cx="512" cy="340" r="9" fill="#0a0a0b" stroke="{TI_L}" stroke-width="3"/>
{mark(230,250,'A')}
{mark(540,240,'B')}{lead(525,240,488,240)}
{mark(420,400,'C')}{lead(425,385,440,320)}
{mark(600,380,'D')}{lead(590,368,575,334)}
{mark(540,110,'E')}{lead(525,110,446,150)}
''')

for n, s in [("sys-battery", battery), ("sys-power", power), ("sys-drive", drive), ("sys-chassis", chassis), ("sys-suspension", link)]:
    (OUT / f"{n}.svg").write_text(s)
print("diagrams ok")
