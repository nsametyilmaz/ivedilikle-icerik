# POCUS şemaları için küçük SVG çizim kiti.
# Bütün görseller 800x600, koyu zemin (her iki temada göz yormaz), Türkçe etiketli.
import math, os

W, H = 800, 600
BG = '#14181C'
INK = '#E9E6DF'      # ana yazı
MUTED = '#9AA3AB'    # ikincil yazı
TEAL = '#7FC4BE'     # prob
ORANGE = '#F2A65A'   # prob işareti
RED = '#FF7A6E'      # patoloji etiketi
GREEN = '#86D49E'    # normal etiketi
YEL = '#F4D35E'      # ölçüm / dikkat
BODY = '#2C343B'     # vücut dolgusu
BODYL = '#6F7C87'    # vücut çizgisi

FONT = "font-family=\"Roboto, 'Noto Sans', system-ui, sans-serif\""


def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


class Svg:
    def __init__(self, w=W, h=H):
        self.w, self.h = w, h
        self.defs = []
        self.body = []
        self._id = 0

    def uid(self, p='i'):
        self._id += 1
        return '%s%d' % (p, self._id)

    def add(self, s):
        self.body.append(s)
        return self

    def d(self, s):
        self.defs.append(s)

    def out(self):
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" %s>' % (self.w, self.h, self.w, self.h, FONT) +
                '<defs>' + ''.join(self.defs) + '</defs>' +
                '<rect width="%d" height="%d" fill="%s"/>' % (self.w, self.h, BG) + ''.join(self.body) + '</svg>')

    def save(self, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(self.out())


# ---------------------------------------------------------------- yazı
def text(x, y, s, size=22, fill=INK, anchor='start', weight=400, halo=True, italic=False):
    st = ' stroke="%s" stroke-width="5" stroke-linejoin="round" paint-order="stroke"' % BG if halo else ''
    it = ' font-style="italic"' if italic else ''
    return '<text x="%.1f" y="%.1f" font-size="%s" fill="%s" text-anchor="%s" font-weight="%d"%s%s>%s</text>' % (x, y, size, fill, anchor, weight, st, it, esc(s))


def lines(x, y, rows, size=22, fill=INK, anchor='start', lh=1.3, weight=400):
    return ''.join(text(x, y + i * size * lh, r, size, fill, anchor, weight) for i, r in enumerate(rows))


def badge(sv, kind, title, sub=None):
    """Sol üstte tür rozeti + başlık. kind: prob | normal | patoloji | olcum | gercek"""
    col, lab = {'prob': (TEAL, 'PROB'), 'normal': (GREEN, 'NORMAL'), 'patoloji': (RED, 'PATOLOJİ'),
                'olcum': (YEL, 'ÖLÇÜM'), 'teknik': (TEAL, 'TEKNİK'), 'genel': (TEAL, 'GENEL BAKIŞ'), 'gercek': (YEL, 'GERÇEK GÖRÜNTÜ'), 'sema': (TEAL, 'ŞEMA')}[kind]
    wlab = 13.5 * len(lab) + 22
    sv.add('<rect x="18" y="16" width="%.0f" height="30" rx="15" fill="%s"/>' % (wlab, col))
    sv.add(text(18 + wlab / 2, 37, lab, 17, '#10241F' if kind != 'patoloji' else '#3A0D08', 'middle', 700, halo=False))
    sv.add(text(18 + wlab + 12, 38, title, 23, INK, 'start', 600))
    if sub:
        sv.add(text(20, 70, sub, 18, MUTED))


def callout(x, y, tx, ty, s, col=INK, size=21, anchor=None, dot=True, rows=None):
    """(tx,ty) hedef noktaya çizgi + (x,y) konumunda etiket."""
    anchor = 'end' if x < tx else 'start'
    tw = max(len(r) for r in (rows or [s])) * size * 0.56
    if anchor == 'start' and x + 6 + tw > 794:
        x = 794 - 6 - tw
    if anchor == 'end' and x - 6 - tw < 6:
        x = 12 + tw
    o = '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2" stroke-opacity=".9"/>' % (x, y - 6, tx, ty, col)
    if dot:
        o += '<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (tx, ty, col)
    dx = -6 if anchor == 'end' else 6
    if rows:
        o += lines(x + dx, y, rows, size, col, anchor)
    else:
        o += text(x + dx, y, s, size, col, anchor)
    return o


def arrow(x1, y1, x2, y2, col=YEL, w=3, head=12):
    a = math.atan2(y2 - y1, x2 - x1)
    hx1, hy1 = x2 - head * math.cos(a - 0.45), y2 - head * math.sin(a - 0.45)
    hx2, hy2 = x2 - head * math.cos(a + 0.45), y2 - head * math.sin(a + 0.45)
    return ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (x1, y1, x2 - 4 * math.cos(a), y2 - 4 * math.sin(a), col, w) +
            '<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z" fill="%s"/>' % (x2, y2, hx1, hy1, hx2, hy2, col))


def caliper(x1, y1, x2, y2, s=None, col=YEL, side=1):
    """Ölçüm çizgisi (iki uçta + işareti) ve değer."""
    a = math.atan2(y2 - y1, x2 - x1)
    nx, ny = -math.sin(a) * 8, math.cos(a) * 8
    o = '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.5" stroke-dasharray="7 5"/>' % (x1, y1, x2, y2, col)
    for (x, y) in ((x1, y1), (x2, y2)):
        o += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3"/>' % (x - nx, y - ny, x + nx, y + ny, col)
    if s:
        mx, my = (x1 + x2) / 2 + side * nx * 2.2, (y1 + y2) / 2 + side * ny * 2.2
        o += text(mx, my + 7, s, 21, col, 'middle', 600)
    return o


# ---------------------------------------------------------------- ultrason ekranı
class Screen:
    """Konveks/fazlı (sektör) veya lineer ekran. Doku şekilleri self.tissue() ile, sıvılar self.fluid() ile eklenir."""

    def __init__(self, sv, kind='convex', cx=400, top=-30, r0=130, r1=620, ang=38, rect=None, marker='left', noise=0.33, seed=7):
        self.sv, self.kind, self.cx, self.top, self.r0, self.r1, self.ang = sv, kind, cx, top, r0, r1, ang
        self.rect = rect or (160, 92, 480, 470)
        self.cid = sv.uid('clip')
        self.layers = {'base': [], 'tissue': [], 'noise': [], 'fluid': [], 'bright': [], 'shadow': [], 'top': []}
        self.marker, self.noise, self.seed = marker, noise, seed
        if kind == 'phased':
            self.top, self.r0, self.r1, self.ang = 84, 12, 500, 40
        sv.d('<clipPath id="%s"><path d="%s"/></clipPath>' % (self.cid, self.outline()))

    def P(self, r, deg):
        t = math.radians(deg)
        return self.cx + r * math.sin(t), self.top + r * math.cos(t)

    def outline(self):
        if self.kind == 'linear':
            x, y, w, h = self.rect
            return 'M%d %d h%d v%d h%d Z' % (x, y, w, h, -w)
        a = self.ang
        x1, y1 = self.P(self.r0, -a); x2, y2 = self.P(self.r0, a)
        x3, y3 = self.P(self.r1, a); x4, y4 = self.P(self.r1, -a)
        return 'M%.1f %.1f A%d %d 0 0 0 %.1f %.1f L%.1f %.1f A%d %d 0 0 1 %.1f %.1f Z' % (x1, y1, self.r0, self.r0, x2, y2, x3, y3, self.r1, self.r1, x4, y4)

    def bbox(self):
        if self.kind == 'linear':
            return self.rect
        x4, _ = self.P(self.r1, -self.ang); x3, _ = self.P(self.r1, self.ang)
        return (x4, self.top, x3 - x4, self.r1 + 4)

    xf = None

    def put(self, layer, s):
        if self.xf:
            s = '<g transform="%s">%s</g>' % (self.xf, s)
        self.layers[layer].append(s)

    def band(self, ra, rb, a0=None, a1=None):
        """Tepe noktası merkezli halka dilimi (sektör ekranda yüzeye paralel tabaka)."""
        if self.kind == 'linear':
            x, y, w, h = self.rect
            return 'M%d %.1f H%d V%.1f H%d Z' % (x - 5, y + ra, x + w + 5, y + rb, x - 5)
        a0 = -self.ang - 3 if a0 is None else a0
        a1 = self.ang + 3 if a1 is None else a1
        pts = [self.P(ra, a0 + (a1 - a0) * i / 30) for i in range(31)] + [self.P(rb, a1 - (a1 - a0) * i / 30) for i in range(31)]
        return poly(pts)

    def tissue(self, d, g=0.42, extra=''):
        self.put('tissue', '<path d="%s" fill="%s"%s/>' % (d, gray(g), extra))

    def fluid(self, d, g=0.03, extra=''):
        self.put('fluid', '<path d="%s" fill="%s"%s/>' % (d, gray(g), extra))

    def bright(self, d, w=5, g=0.92, extra=''):
        self.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"%s/>' % (d, gray(g), w, extra))

    def blob(self, d, g=0.9, extra=''):
        self.put('bright', '<path d="%s" fill="%s"%s/>' % (d, gray(g), extra))

    def shadow(self, x1, x2, ytop, soft=True):
        """Kemik/gaz arkasında akustik gölge: (x1..x2) genişliğinde, ışın yönünde aşağı."""
        if self.kind == 'linear':
            d = 'M%.1f %.1f L%.1f %.1f L%.1f 900 L%.1f 900 Z' % (x1, ytop, x2, ytop, x2, x1)
        else:
            # ışın tepe noktasından yayılır
            def ext(x, y):
                dx, dy = x - self.cx, y - self.top
                k = 900 / max(dy, 1)
                return self.cx + dx * k, self.top + dy * k
            ex1, ey1 = ext(x1, ytop); ex2, ey2 = ext(x2, ytop)
            d = 'M%.1f %.1f L%.1f %.1f L%.1f %.1f L%.1f %.1f Z' % (x1, ytop, x2, ytop, ex2, ey2, ex1, ey1)
        gid = self.sv.uid('sh')
        self.sv.d('<linearGradient id="%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".93"/><stop offset="1" stop-color="#000" stop-opacity=".97"/></linearGradient>' % gid)
        self.put('shadow', '<path d="%s" fill="url(#%s)"/>' % (d, gid))

    def render(self, base=0.30, depthfade=True):
        sv = self.sv
        nid = sv.uid('nz')
        sv.d('<filter id="%s" x="0" y="0" width="100%%" height="100%%"><feTurbulence type="fractalNoise" baseFrequency="0.55 0.22" numOctaves="2" seed="%d"/>'
             '<feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.9 -0.78"/></filter>' % (nid, self.seed))
        nid2 = sv.uid('nz')
        sv.d('<filter id="%s" x="0" y="0" width="100%%" height="100%%"><feTurbulence type="fractalNoise" baseFrequency="0.9 0.5" numOctaves="1" seed="%d"/>'
             '<feColorMatrix type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1.6 -0.6"/></filter>' % (nid2, self.seed + 3))
        bx, by, bw, bh = self.bbox()
        out = ['<g clip-path="url(#%s)">' % self.cid]
        out.append('<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" fill="%s"/>' % (bx - 5, by - 5, bw + 10, bh + 10, gray(base)))
        out += self.layers['base'] + self.layers['tissue']
        out.append('<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" filter="url(#%s)" opacity="%.2f"/>' % (bx - 5, by - 5, bw + 10, bh + 10, nid, self.noise))
        out.append('<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" filter="url(#%s)" opacity=".55"/>' % (bx - 5, by - 5, bw + 10, bh + 10, nid2))
        out += self.layers['noise'] + self.layers['fluid'] + self.layers['bright'] + self.layers['shadow']
        if depthfade:
            gid = sv.uid('df')
            sv.d('<linearGradient id="%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset=".65" stop-color="#000" stop-opacity=".05"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient>' % gid)
            out.append('<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" fill="url(#%s)"/>' % (bx - 5, by - 5, bw + 10, bh + 10, gid))
        out += self.layers['top']
        out.append('</g>')
        out.append('<path d="%s" fill="none" stroke="#3A444D" stroke-width="2"/>' % self.outline())
        # ekran işareti (prob işaretinin karşılığı)
        if self.marker:
            if self.kind == 'linear':
                x, y, w, h = self.rect
                mx = x - 14 if self.marker == 'left' else x + w + 14
                my = y + 10
            else:
                mx, my = self.P(self.r0 + 30, -self.ang - 7 if self.marker == 'left' else self.ang + 7)
            out.append('<circle cx="%.1f" cy="%.1f" r="8" fill="%s"/>' % (mx, my, ORANGE))
        sv.add(''.join(out))


def gray(g):
    v = max(0, min(255, int(round(g * 255))))
    return '#%02x%02x%02x' % (v, v, v)


def depth_scale(sv, x, y0, y1, cm):
    """Sağda derinlik cetveli; cm: toplam derinlik."""
    o = '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#56616B" stroke-width="2"/>' % (x, y0, x, y1)
    for i in range(cm + 1):
        yy = y0 + (y1 - y0) * i / cm
        o += '<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#56616B" stroke-width="2"/>' % (x, yy, x + (10 if i % 5 == 0 else 6), yy)
    o += text(x + 4, y1 + 24, '%d cm' % cm, 16, MUTED)
    sv.add(o)


# ---------------------------------------------------------------- prob ve vücut
def probe(kind, x, y, rot=0, scale=1.0, marker='up', label=None):
    """Vücut üzerinde prob (üstten görünüm: temas yüzeyi). rot: derece (0 = uzun eksen dikey).
    marker: 'up' işaret probun üst ucunda (rot 0 iken baş tarafı), 'down'."""
    L = {'convex': 74, 'linear': 70, 'phased': 46}[kind] * scale
    Wd = {'convex': 26, 'linear': 18, 'phased': 26}[kind] * scale
    my = -L / 2 - 7 * scale if marker == 'up' else L / 2 + 7 * scale
    g = '<g transform="translate(%.1f %.1f) rotate(%.1f)">' % (x, y, rot)
    g += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s" stroke="#0E2F2C" stroke-width="2.5"/>' % (-Wd / 2, -L / 2, Wd, L, Wd / 2.6, TEAL)
    g += '<line x1="0" y1="%.1f" x2="0" y2="%.1f" stroke="#0E2F2C" stroke-width="2" stroke-opacity=".5"/>' % (-L / 2 + 8, L / 2 - 8)
    g += '<circle cx="0" cy="%.1f" r="%.1f" fill="%s" stroke="#4A2A0A" stroke-width="1.5"/>' % (my, 6.5 * scale, ORANGE)
    g += '</g>'
    return g


def beam_arrow(x, y, deg, length=60, col=TEAL):
    """Işın yönü: probdan dokuya doğru kesikli ok."""
    t = math.radians(deg)
    x2, y2 = x + length * math.cos(t), y + length * math.sin(t)
    return ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.5" stroke-dasharray="5 5"/>' % (x, y, x2, y2, col) + arrow(x2 - 0.01 * math.cos(t), y2, x2 + 1 * math.cos(t), y2 + 1 * math.sin(t), col, 2.5, 12))


def probe_icon(sv, kind, x, y):
    """Sağ paneldeki prob türü simgesi (yandan görünüm)."""
    o = '<g transform="translate(%d %d)">' % (x, y)
    if kind == 'convex':
        o += '<path d="M-14 -46 L14 -46 L20 8 Q0 26 -20 8 Z" fill="%s" stroke="#0E2F2C" stroke-width="2"/>' % TEAL
        o += '<path d="M-20 8 Q0 26 20 8" fill="none" stroke="#DFF3F0" stroke-width="4"/>'
    elif kind == 'linear':
        o += '<path d="M-10 -46 L10 -46 L24 6 L24 14 L-24 14 L-24 6 Z" fill="%s" stroke="#0E2F2C" stroke-width="2"/>' % TEAL
        o += '<line x1="-24" y1="14" x2="24" y2="14" stroke="#DFF3F0" stroke-width="4"/>'
    else:
        o += '<path d="M-12 -46 L12 -46 L15 10 L-15 10 Z" fill="%s" stroke="#0E2F2C" stroke-width="2"/>' % TEAL
        o += '<line x1="-15" y1="10" x2="15" y2="10" stroke="#DFF3F0" stroke-width="4"/>'
    o += '<line x1="0" y1="-46" x2="0" y2="-66" stroke="%s" stroke-width="4"/></g>' % MUTED
    sv.add(o)


PROBE_NAME = {'convex': 'Konveks (2-5 MHz)', 'linear': 'Lineer (5-15 MHz)', 'phased': 'Fazlı dizi (1-5 MHz)'}


def info_panel(sv, x, y, kind, rows, w=330):
    """Sağ bilgi paneli: prob simgesi + madde satırları [(başlık, metin), ...]."""
    h = 600 - y - 20
    sv.add('<rect x="%d" y="%d" width="%d" height="%d" rx="16" fill="#1C2227" stroke="#2C353D" stroke-width="2"/>' % (x, y, w, h, ))
    probe_icon(sv, kind, x + 44, y + 84)
    sv.add(text(x + 84, y + 50, 'Prob', 17, MUTED))
    sv.add(text(x + 84, y + 76, PROBE_NAME[kind], 21, INK, weight=600))
    yy = y + 132
    for k, v in rows:
        sv.add(text(x + 20, yy, k, 17, MUTED))
        yy += 26
        for ln in v if isinstance(v, (list, tuple)) else [v]:
            sv.add(text(x + 20, yy, ln, 20, INK))
            yy += 26
        yy += 10


def marker_legend(sv, x, y):
    sv.add('<circle cx="%d" cy="%d" r="7" fill="%s"/>' % (x, y - 6, ORANGE) + text(x + 14, y, 'prob işareti', 17, MUTED))


# Gövde (önden): hastanın sağı izleyicinin solunda.
def torso(sv, ox=0, oy=0, s=1.0, ribs=True, arms=True, marks=True):
    def T(px, py):
        return ox + px * s, oy + py * s
    g = '<g transform="translate(%.1f %.1f) scale(%.3f)">' % (ox, oy, s)
    # baş ve boyun
    g += '<ellipse cx="220" cy="58" rx="40" ry="48" fill="%s" stroke="%s" stroke-width="3"/>' % (BODY, BODYL)
    g += '<path d="M196 96 L196 122 L244 122 L244 96" fill="%s" stroke="%s" stroke-width="3"/>' % (BODY, BODYL)
    if arms:
        g += ('<path d="M92 150 Q70 160 62 220 L44 380 Q42 400 56 402 Q68 402 72 386 L98 250" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (BODY, BODYL))
        g += ('<path d="M348 150 Q370 160 378 220 L396 380 Q398 400 384 402 Q372 402 368 386 L342 250" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (BODY, BODYL))
    # gövde
    g += ('<path d="M196 120 Q140 124 100 142 Q86 150 90 176 L104 300 Q106 360 112 400 Q118 470 140 520 L300 520 Q322 470 328 400 Q334 360 336 300 L350 176 Q354 150 340 142 Q300 124 244 120 Z" '
          'fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (BODY, BODYL))
    if ribs:
        # klavikulalar, sternum, kosta kenarları
        g += '<path d="M128 150 Q170 140 212 152 M228 152 Q270 140 312 150" fill="none" stroke="#56636E" stroke-width="3" stroke-linecap="round"/>'
        g += '<path d="M220 154 L220 282" stroke="#56636E" stroke-width="5" stroke-linecap="round"/>'
        g += '<path d="M214 282 L220 298 L226 282" fill="none" stroke="#56636E" stroke-width="3"/>'
        for i in range(6):
            yy = 178 + i * 24
            g += '<path d="M214 %d Q170 %d 112 %d" fill="none" stroke="#3F4A54" stroke-width="2.5"/>' % (yy, yy + 4 + i * 3, yy + 14 + i * 5)
            g += '<path d="M226 %d Q270 %d 328 %d" fill="none" stroke="#3F4A54" stroke-width="2.5"/>' % (yy, yy + 4 + i * 3, yy + 14 + i * 5)
        g += '<path d="M220 298 Q180 318 140 370 M220 298 Q260 318 300 370" fill="none" stroke="#56636E" stroke-width="3" stroke-linecap="round"/>'
    if marks:
        g += '<circle cx="220" cy="410" r="5" fill="#56636E"/>'  # göbek
        g += '<path d="M150 470 Q220 500 290 470" fill="none" stroke="#3F4A54" stroke-width="2.5"/>'  # inguinal
        g += '<path d="M206 512 L234 512" stroke="#56636E" stroke-width="4" stroke-linecap="round"/>'  # simfiz
    g += '</g>'
    sv.add(g)
    sv.add(text(ox + 70 * s, oy + 560 * s, 'Sağ', 18, MUTED, 'middle'))
    sv.add(text(ox + 370 * s, oy + 560 * s, 'Sol', 18, MUTED, 'middle'))
    return T


def numbered(x, y, n, col=YEL):
    return '<circle cx="%.1f" cy="%.1f" r="15" fill="%s"/>' % (x, y, col) + text(x, y + 7, str(n), 19, '#1A1A1A', 'middle', 700, halo=False)


# ---------------------------------------------------------------- geometri yardımcıları
def ell_pt(cx, cy, rx, ry, rot, t):
    t, r = math.radians(t), math.radians(rot)
    x, y = rx * math.cos(t), ry * math.sin(t)
    return cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)


def ellipse(cx, cy, rx, ry, rot=0):
    pts = [ell_pt(cx, cy, rx, ry, rot, t) for t in range(0, 360, 6)]
    return poly(pts)


def poly(pts, close=True):
    return 'M' + ' L'.join('%.1f %.1f' % p for p in pts) + (' Z' if close else '')


def crescent(cx, cy, rx, ry, rot, t0, t1, thick, steps=40):
    """Elipsin t0..t1 yayının dışına, ortası 'thick' kalınlıkta incelen hilal (sıvı birikimi)."""
    inner, outer = [], []
    for i in range(steps + 1):
        t = t0 + (t1 - t0) * i / steps
        k = math.sin(math.pi * i / steps) ** 0.8
        inner.append(ell_pt(cx, cy, rx, ry, rot, t))
        outer.append(ell_pt(cx, cy, rx + thick * k, ry + thick * k, rot, t))
    return poly(inner + outer[::-1])


def smooth(pts, close=False):
    """Catmull-Rom -> kübik Bezier yumuşak yol."""
    if close:
        P = pts[-1:] + pts + pts[:2]
    else:
        P = pts[:1] + pts + pts[-1:]
    d = 'M%.1f %.1f' % pts[0]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += ' C%.1f %.1f %.1f %.1f %.1f %.1f' % (c1 + c2 + p2)
    return d + (' Z' if close else '')


def ring(cx, cy, rx, ry, rot, t):
    """Elips halka (evenodd ile doldur): dış rx+t, iç rx."""
    return ellipse(cx, cy, rx + t, ry + t, rot) + ' ' + ellipse(cx, cy, rx, ry, rot)


def rib(s, x, y, w=70):
    """Kaburga kesiti: parlak yay + akustik gölge."""
    s.blob(smooth([(x - w / 2, y + 8), (x, y - 6), (x + w / 2, y + 8), (x + w / 2, y + 14), (x - w / 2, y + 14)], close=True), 0.95)
    s.shadow(x - w / 2 + 3, x + w / 2 - 3, y + 14)


def hint(sv, s, title):
    """Başlığın sağına kısa not; sığmazsa başlığın altına (sağa yaslı) alır."""
    wt = 18 + 120 + 12 + len(title) * 23 * 0.55
    wh = len(s) * 17 * 0.53
    if wt + wh + 30 < 790:
        sv.add(text(790, 34, s, 17, MUTED, 'end'))
    else:
        sv.add(text(790, 70, s, 17, MUTED, 'end'))
