# İntraserebral kanama: kontrastsız BT'de hematom büyümesini öngören işaretler (şema).
# python3 araclar/gorsel/ich.py  -> content/images/noro/ich-*.svg
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import *

PANEL = '#1C2227'
EDGE = '#2C353D'
BONE = '#F4F1EA'
BRAIN = gray(0.40)
EDEMA = gray(0.31)
BLOOD = gray(0.86)
HYPO = gray(0.64)     # karışım işaretinin düşük yoğunluklu kısmı
HOLE = gray(0.50)     # kara delik: daha koyu
SWIRL = gray(0.60)


def _pts(cx, cy, s, fn, n=72):
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r = fn(t)
        out.append((cx + math.cos(t) * r * s, cy + math.sin(t) * r * s * 0.82))
    return out


def blob(cx, cy, s, fn, fill, extra=''):
    return '<path d="%s" fill="%s"%s/>' % (smooth(_pts(cx, cy, s, fn), close=True), fill, extra)


def circ(cx, cy, r, fill):
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (cx, cy, r, fill)


REG = lambda t: 1.0
IRR = lambda t: 0.86 + 0.16 * math.sin(3 * t + 0.4) + 0.10 * math.sin(5 * t + 1.3) + 0.05 * math.sin(8 * t)


def window(sv, x, y, w, h):
    """BT penceresi: koyu panel içinde beyin dokusu."""
    sv.add('<rect x="%d" y="%d" width="%d" height="%d" rx="14" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, w, h, PANEL, EDGE))
    cid = sv.uid('c')
    sv.d('<clipPath id="%s"><rect x="%d" y="%d" width="%d" height="%d" rx="12"/></clipPath>' % (cid, x + 2, y + 2, w - 4, h - 4))
    sv.add('<g clip-path="url(#%s)"><rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (cid, x, y, w, h, BRAIN))
    # birkaç sulkus izi (yalnız doku hissi için)
    for i in range(7):
        xx = x + w * (0.08 + 0.14 * i)
        sv.add('<path d="M%.1f %.1f q12 18 0 36" stroke="%s" stroke-width="2" fill="none" opacity=".55"/>' % (xx, y + 10 + (i % 2) * 6, gray(0.30)))
        sv.add('<path d="M%.1f %.1f q-12 -18 0 -36" stroke="%s" stroke-width="2" fill="none" opacity=".55"/>' % (xx + 10, y + h - 10, gray(0.30)))
    return '</g>'


# ---------------------------------------------------------------- işaretler (cx, cy, s: ölçek; etiketler için önemli noktaları döndürür)
def isaret(sv, kind, cx, cy, s):
    pts = {}
    if kind == 'duzenli':
        sv.add(blob(cx, cy, s * 1.14, REG, EDEMA))
        sv.add(blob(cx, cy, s, REG, BLOOD))
        pts['ana'] = (cx + s * 0.3, cy - s * 0.4)
    elif kind == 'duzensiz':
        sv.add(blob(cx, cy, s * 1.13, IRR, EDEMA))
        sv.add(blob(cx, cy, s, IRR, BLOOD))
        ts = [2 * math.pi * i / 360 for i in range(360)]
        tmin = min((t for t in ts if math.sin(t) < 0), key=IRR)
        tmax = max((t for t in ts if math.cos(t) > 0.3), key=IRR)
        pts['centik'] = (cx + math.cos(tmin) * IRR(tmin) * s, cy + math.sin(tmin) * IRR(tmin) * s * 0.82)
        pts['lob'] = (cx + math.cos(tmax) * IRR(tmax) * s, cy + math.sin(tmax) * IRR(tmax) * s * 0.82)
    elif kind == 'heterojen':
        sv.add(blob(cx, cy, s * 1.13, REG, EDEMA))
        sv.add(blob(cx, cy, s, REG, BLOOD))
        foci = [(-0.45, -0.25, 0.16), (0.25, -0.35, 0.12), (0.45, 0.2, 0.15), (-0.15, 0.32, 0.11), (-0.6, 0.25, 0.08)]
        for fx, fy, fr in foci:
            sv.add(circ(cx + fx * s, cy + fy * s * 0.82, fr * s, HYPO))
        pts['odak'] = (cx + 0.45 * s, cy + 0.2 * s * 0.82)
        pts['odak2'] = (cx + 0.25 * s, cy - 0.35 * s * 0.82)
    elif kind == 'ada':
        main = lambda t: 0.82 + 0.06 * math.sin(3 * t)
        sv.add(blob(cx, cy, s * 1.16, main, EDEMA))
        isl = [(1.08, -0.38, 0.15), (1.02, 0.42, 0.12), (-0.98, 0.52, 0.14), (-0.25, -1.08, 0.12), (0.45, 1.02, 0.1)]
        for ix, iy, ir in isl:
            sv.add(circ(cx + ix * s, cy + iy * s * 0.82, (ir + 0.06) * s, EDEMA))
        sv.add(blob(cx, cy, s, main, BLOOD))
        for ix, iy, ir in isl:
            sv.add(circ(cx + ix * s, cy + iy * s * 0.82, ir * s, BLOOD))
        pts['ada'] = (cx + 1.08 * s, cy - 0.38 * s * 0.82)
        pts['ada2'] = (cx + 1.02 * s, cy + 0.42 * s * 0.82)
        pts['ana'] = (cx - 0.2 * s, cy - 0.1 * s)
    elif kind == 'blend':
        sv.add(blob(cx, cy, s * 1.13, REG, EDEMA))
        cid = sv.uid('h')
        sv.d('<clipPath id="%s"><path d="%s"/></clipPath>' % (cid, smooth(_pts(cx, cy, s, REG), close=True)))
        sv.add(blob(cx, cy, s, REG, BLOOD))
        # sınırı belirgin düşük yoğunluklu kısım (sağ-alt)
        b = [(cx + 0.05 * s, cy - 1.2 * s), (cx + 0.18 * s, cy - 0.3 * s), (cx + 0.02 * s, cy + 0.25 * s), (cx + 0.15 * s, cy + 1.2 * s), (cx + 1.4 * s, cy + 1.2 * s), (cx + 1.4 * s, cy - 1.2 * s)]
        sv.add('<path d="%s" fill="%s" clip-path="url(#%s)"/>' % (poly(b), HYPO, cid))
        pts['hiper'] = (cx - 0.5 * s, cy - 0.1 * s)
        pts['hipo'] = (cx + 0.55 * s, cy + 0.1 * s)
        pts['sinir'] = (cx + 0.13 * s, cy - 0.45 * s)
    elif kind == 'karadelik':
        sv.add(blob(cx, cy, s * 1.13, REG, EDEMA))
        sv.add(blob(cx, cy, s, REG, BLOOD))
        hole = lambda t: 0.30 + 0.05 * math.sin(2 * t + 0.5)
        sv.add(blob(cx + 0.12 * s, cy - 0.02 * s, s, hole, HOLE))
        pts['delik'] = (cx + 0.12 * s, cy - 0.02 * s)
        pts['kan'] = (cx - 0.4 * s, cy + 0.42 * s)
    elif kind == 'swirl':
        sv.add(blob(cx, cy, s * 1.13, REG, EDEMA))
        sv.add(blob(cx, cy, s, REG, BLOOD))
        sw = [(-0.55, -0.1), (-0.35, -0.42), (0.05, -0.5), (0.4, -0.3), (0.42, 0.05), (0.15, 0.25), (-0.12, 0.12), (-0.05, -0.12), (0.18, -0.15),
              (0.25, 0.02), (0.08, 0.12), (-0.05, 0.0)]
        # girdap: kalınlığı azalan şerit
        w0 = 0.17
        left, right = [], []
        for i in range(len(sw) - 1):
            (x1, y1), (x2, y2) = sw[i], sw[i + 1]
            a = math.atan2(y2 - y1, x2 - x1)
            w = w0 * (1 - i / len(sw)) + 0.03
            left.append((cx + (x1 - math.sin(a) * w / 2) * s, cy + (y1 + math.cos(a) * w / 2) * s))
            right.append((cx + (x1 + math.sin(a) * w / 2) * s, cy + (y1 - math.cos(a) * w / 2) * s))
        sv.add('<path d="%s" fill="%s"/>' % (smooth(left + right[::-1], close=True), SWIRL))
        sv.add(circ(cx + 0.45 * s, cy + 0.45 * s, 0.1 * s, SWIRL))
        pts['girdap'] = (cx + 0.05 * s, cy - 0.5 * s)
    return pts


SIGNS = [
    ('duzensiz', 'Düzensiz şekil', ['Kenarı düzensiz, çok loblu', 'hematom; loblar arasında', 'çentikler.'],
     'Yuvarlak-oval, düzgün kenarlı hematom büyümeye daha az eğilimlidir.'),
    ('heterojen', 'Heterojen dansite', ['Hematom içinde ≥ 3 ayrı', 'hipodens odak (pıhtılaşmamış', 'taze kan).'],
     'Odaklar hematom içinde dağınıktır; kenara değebilir.'),
    ('ada', 'Ada işareti', ['Ana hematomdan ayrı, etrafına', 'saçılmış ≥ 3 küçük hematom', '("adacık").'],
     'Adalar ana kitleye değmez; arada beyin dokusu vardır.'),
    ('blend', 'Karışım (blend) işareti', ['Hiperdens kısmın yanında', '> 18 HU daha düşük, sınırı', 'keskin bölge.'],
     'İki bölge yan yana, sınır çıplak gözle net seçilir.'),
    ('karadelik', 'Kara delik işareti', ['Hematomun içinde, kenara', 'değmeyen, > 28 HU daha', 'düşük kapalı hipodens odak.'],
     'Kenara değerse kara delik değil, karışım işaretidir.'),
    ('swirl', 'Girdap (swirl) işareti', ['Hiperdens hematom içinde', 'hipo-izodens, girdap gibi', 'kıvrılan alan (aktif kanama).'],
     'Pıhtılaşmamış, hâlâ akan kanı gösterdiği düşünülür.'),
]


def label_points(sv, kind, p):
    c = YEL
    if kind == 'duzensiz':
        sv.add(callout(470, 275, *p['centik'], 'Çentik', c, 19))
        sv.add(callout(470, 400, *p['lob'], 'Lob', c, 19))
    elif kind == 'heterojen':
        sv.add(callout(470, 280, *p['odak2'], 'Hipodens odak', c, 19))
        sv.add(callout(470, 390, *p['odak'], 'Hipodens odak', c, 19))
    elif kind == 'ada':
        sv.add(callout(470, 275, *p['ada'], 'Ada', c, 19))
        sv.add(callout(470, 400, *p['ada2'], 'Ada', c, 19))
    elif kind == 'blend':
        sv.add(callout(470, 275, *p['sinir'], 'Keskin sınır', c, 19))
        sv.add(callout(470, 380, *p['hipo'], '≈ 45 HU', c, 19))
        sv.add(text(p['hiper'][0], p['hiper'][1] + 7, '≈ 70 HU', 19, '#1A1A1A', 'middle', 700, halo=False))
    elif kind == 'karadelik':
        sv.add(callout(470, 300, *p['delik'], '≈ 35 HU (kapalı)', c, 19))
        sv.add(text(p['kan'][0], p['kan'][1] + 7, '≈ 70 HU', 19, '#1A1A1A', 'middle', 700, halo=False))
    elif kind == 'swirl':
        sv.add(callout(470, 280, *p['girdap'], 'Girdap', c, 19))


def tek(out, kind, title, rows, note):
    sv = Svg()
    badge(sv, 'sema', title, 'Kontrastsız BT: hematom büyümesini öngören işaret')
    close = window(sv, 24, 92, 430, 420)
    p = isaret(sv, kind, 239, 302, 128)
    sv.add(close)
    label_points(sv, kind, p)
    sv.add(lines(482, 128, rows, 21, INK, 'start', 1.3, 600))
    # alt bilgi: not + lejant
    sv.add(lines(482, 470, _wrap(note, 26), 17, MUTED))
    for i, (col, t) in enumerate([(BLOOD, 'Hematom'), (HYPO if kind != 'karadelik' else HOLE, 'Hipodens kısım'), (EDEMA, 'Perihematom ödemi')]):
        sv.add('<rect x="%d" y="%d" width="18" height="18" rx="4" fill="%s" stroke="%s"/>' % (40 + i * 150, 540, col, gray(0.6)))
        sv.add(text(64 + i * 150, 555, t, 15, MUTED))
    sv.save(os.path.join(out, 'ich-bt-%s.svg' % kind))


def _wrap(s, n):
    out, cur = [], ''
    for w in s.split():
        if len(cur) + len(w) + 1 > n and cur:
            out.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    return out + [cur] if cur else out


def ozet(out):
    sv = Svg()
    badge(sv, 'sema', 'Kontrastsız BT büyüme işaretleri', 'Düzgün-homojen hematomla karşılaştır; işaretlerden her biri büyüme ve kötü sonuç riski')
    cells = [('duzenli', 'Düzgün, homojen')] + [(k, t) for k, t, _, _ in SIGNS]
    # 7 hücre: üstte 4, altta 3 (referans ilk hücrede, yeşil çerçeve)
    cw, ch = 186, 222
    for i, (k, t) in enumerate(cells):
        r = 0 if i < 4 else 1
        col = i if r == 0 else i - 4
        x0 = 14 + col * (cw + 10) + (0 if r == 0 else (cw + 10) / 2)
        y0 = 92 + r * (ch + 22)
        close = window(sv, x0, y0, cw, ch - 40)
        isaret(sv, k, x0 + cw / 2, y0 + (ch - 40) / 2, 52 if k != 'ada' else 44)
        sv.add(close)
        if k == 'duzenli':
            sv.add('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="14" fill="none" stroke="%s" stroke-width="3"/>' % (x0, y0, cw, ch - 40, GREEN))
        sv.add(text(x0 + cw / 2, y0 + ch - 14, t, 17, GREEN if k == 'duzenli' else INK, 'middle', 600))
    sv.save(os.path.join(out, 'ich-bt-buyume-isaretleri.svg'))


def build(out):
    os.makedirs(out, exist_ok=True)
    ozet(out)
    for k, t, rows, note in SIGNS:
        tek(out, k, t, rows, note)


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'images', 'noro'))
