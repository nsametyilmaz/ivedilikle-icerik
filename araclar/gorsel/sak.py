# Subaraknoid kanama: Fisher ve modifiye Fisher şemaları (aksiyel BT, suprasellar sisterna düzeyi).
from svgkit import *

OUT = None
PANEL = '#1C2227'
EDGE = '#2C353D'
BONE = '#F4F1EA'
BRAIN = gray(0.40)
CSF = gray(0.10)
BLOOD = gray(0.86)


def save(sv, name):
    sv.save(os.path.join(OUT, name + '.svg'))


def panel(sv, x, y, w, h):
    sv.add('<rect x="%d" y="%d" width="%d" height="%d" rx="14" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, w, h, PANEL, EDGE))


def _p(cx, cy, s, pts):
    return ' '.join('%.1f,%.1f' % (cx + x * s, cy + y * s) for x, y in pts)


def _path(cx, cy, s, pts, close=True):
    d = 'M' + ' L'.join('%.1f %.1f' % (cx + x * s, cy + y * s) for x, y in pts)
    return d + (' Z' if close else '')


def head(sv, cx, cy, s, sah=None, ivh=False, ich=False, labels=False):
    """Aksiyel BT şeması. Ön taraf yukarıda. sah: None | 'thin' | 'thick'."""
    sv.add('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" stroke="%s" stroke-width="%.1f"/>' % (cx, cy, s * 0.98, s * 1.2, BRAIN, BONE, max(3, s * 0.06)))
    # sulkuslar (ince koyu çizgiler, kenarda)
    for a in range(0, 360, 24):
        r1, r2 = 0.80, 0.90
        x1, y1 = math.cos(math.radians(a)) * r1, math.sin(math.radians(a)) * r1 * 1.2
        x2, y2 = math.cos(math.radians(a)) * r2, math.sin(math.radians(a)) * r2 * 1.2
        sv.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>' % (cx + x1 * s, cy + y1 * s, cx + x2 * s, cy + y2 * s, BLOOD if sah == 'thick' and a in (192, 216, 336, 312) else CSF, max(1.5, s * 0.018)))
    # sisterna şekilleri: suprasellar beşgen + kollar
    pent = [(math.cos(math.radians(-90 + 72 * i)) * 0.2, -0.08 + math.sin(math.radians(-90 + 72 * i)) * 0.2) for i in range(5)]
    inter = [(-0.025, -0.25), (0.025, -0.25), (0.02, -0.98), (-0.02, -0.98)]
    sylL = [(-0.17, -0.16), (-0.12, -0.24), (-0.55, -0.44), (-0.80, -0.40), (-0.78, -0.34), (-0.55, -0.36)]
    sylR = [(-x, y) for x, y in sylL]
    mid_c = (0, 0.32)
    w = {None: 1.0, 'thin': 1.0, 'thick': 1.9}[sah]
    if sah == 'thick':
        inter = [(-0.05, -0.25), (0.05, -0.25), (0.04, -0.98), (-0.04, -0.98)]
        sylL = [(-0.18, -0.14), (-0.11, -0.27), (-0.55, -0.49), (-0.82, -0.44), (-0.80, -0.29), (-0.55, -0.31)]
        sylR = [(-x, y) for x, y in sylL]
    shapes = [pent, inter, sylL, sylR]
    fill = BLOOD if sah == 'thick' else CSF
    # perimezensefalik halka
    sv.add('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (cx + mid_c[0] * s, cy + mid_c[1] * s, s * (0.25 if sah == 'thick' else 0.235), fill))
    for sh in shapes:
        sv.add('<polygon points="%s" fill="%s"/>' % (_p(cx, cy, s, sh), fill))
    if sah == 'thin':
        for sh in shapes:
            sv.add('<polygon points="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linejoin="round"/>' % (_p(cx, cy, s, sh), BLOOD, max(1.6, s * 0.022)))
        sv.add('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="%.1f"/>' % (cx, cy + mid_c[1] * s, s * 0.235, BLOOD, max(1.6, s * 0.022)))
    # mezensefalon
    sv.add('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (cx, cy + mid_c[1] * s, s * 0.19, s * 0.17, BRAIN))
    sv.add('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (cx, cy + 0.42 * s, s * 0.025, CSF))
    # temporal boynuzlar ve oksipital boynuzlar (ventrikül)
    for sx in (-1, 1):
        th = [(sx * 0.40, 0.10), (sx * 0.47, 0.05), (sx * 0.52, 0.16), (sx * 0.46, 0.22)]
        sv.add('<polygon points="%s" fill="%s"/>' % (_p(cx, cy, s, th), BLOOD if ivh else CSF))
        oc = [(sx * 0.12, 0.62), (sx * 0.24, 0.60), (sx * 0.30, 0.86), (sx * 0.20, 0.90)]
        sv.add('<polygon points="%s" fill="%s"/>' % (_p(cx, cy, s, oc), CSF))
        if ivh:
            # oksipital boynuzda sıvı-kan seviyesi (bağımlı kısım arkada)
            ocb = [(sx * 0.15, 0.78), (sx * 0.28, 0.78), (sx * 0.30, 0.86), (sx * 0.20, 0.90)]
            sv.add('<polygon points="%s" fill="%s"/>' % (_p(cx, cy, s, ocb), BLOOD))
    if ich:
        sv.add('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" transform="rotate(-25 %.1f %.1f)"/>' % (cx - 0.42 * s, cy - 0.62 * s, s * 0.2, s * 0.14, BLOOD, cx - 0.42 * s, cy - 0.62 * s))
        sv.add('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="%s" stroke-width="%.1f" stroke-dasharray="3 3" transform="rotate(-25 %.1f %.1f)"/>' % (cx - 0.42 * s, cy - 0.62 * s, s * 0.27, s * 0.2, gray(0.25), max(1.5, s * 0.02), cx - 0.42 * s, cy - 0.62 * s))
    if labels:
        sv.add(callout(cx + 1.25 * s, cy - 0.95 * s, cx, cy - 0.7 * s, 'İnterhemisferik fissür', INK, 18, 'start'))
        sv.add(callout(cx + 1.25 * s, cy - 0.45 * s, cx + 0.6 * s, cy - 0.41 * s, 'Sylvian fissür', INK, 18, 'start'))
        sv.add(callout(cx + 1.25 * s, cy - 0.05 * s, cx + 0.1 * s, cy - 0.08 * s, 'Suprasellar sisterna', INK, 18, 'start'))
        sv.add(callout(cx + 1.25 * s, cy + 0.35 * s, cx + 0.22 * s, cy + 0.36 * s, 'Ambiyens / perimezensefalik', INK, 18, 'start'))
        sv.add(callout(cx + 1.25 * s, cy + 0.75 * s, cx + 0.47 * s, cy + 0.16 * s, 'Temporal boynuz', INK, 18, 'start'))
        sv.add(callout(cx + 1.25 * s, cy + 1.05 * s, cx + 0.25 * s, cy + 0.8 * s, 'Oksipital boynuz (IVH burada çöker)', INK, 18, 'start'))
        sv.add(text(cx, cy - 1.32 * s, 'ÖN', 16, MUTED, 'middle', 700))


def legend(sv, x, y):
    for i, (c, t) in enumerate([(BLOOD, 'Kan (hiperdens)'), (CSF, 'BOS (hipodens)'), (BRAIN, 'Beyin')]):
        sv.add('<rect x="%d" y="%d" width="20" height="20" rx="4" fill="%s" stroke="%s"/>' % (x + i * 205, y - 15, c, gray(0.6)))
        sv.add(text(x + 28 + i * 205, y + 1, t, 16, MUTED))


def anatomi():
    sv = Svg(); T = "BT'de SAK: nereye bakılır"
    badge(sv, 'sema', T)
    head(sv, 230, 320, 175, sah='thin', labels=True)
    panel(sv, 24, 540, 752, 50)
    legend(sv, 44, 571)
    save(sv, 'sak-bt-anatomi')


def fisher():
    sv = Svg(); T = 'Fisher ölçeği (1980)'
    badge(sv, 'sema', T)
    hint(sv, 'BT\'deki kan, vazospazm riski', T)
    cells = [(1, 'Kan görülmüyor', None, False, False, 'Risk düşük', GREEN),
             (2, 'Yaygın ince tabaka (< 1 mm)', 'thin', False, False, 'Risk düşük', GREEN),
             (3, 'Lokal pıhtı ya da kalın tabaka (≥ 1 mm)', 'thick', False, False, 'Risk EN YÜKSEK', RED),
             (4, 'ICH ya da IVH; SAK yok veya ince', 'thin', True, True, 'Risk düşük-orta', YEL)]
    for i, (n, t, sah, ivh, ich, risk, col) in enumerate(cells):
        x = 24 + (i % 2) * 382
        y = 62 + (i // 2) * 262
        panel(sv, x, y, 370, 250)
        head(sv, x + 92, y + 128, 82, sah=sah, ivh=ivh, ich=ich)
        sv.add(text(x + 190, y + 50, 'Fisher %d' % n, 26, col, 'start', 700))
        rows = []
        words, line = t.split(), ''
        for wd in words:
            if len(line) + len(wd) > 17:
                rows.append(line); line = wd
            else:
                line = (line + ' ' + wd).strip()
        rows.append(line)
        for j, r in enumerate(rows):
            sv.add(text(x + 190, y + 86 + j * 24, r, 17, INK))
        sv.add(text(x + 190, y + 210, risk, 16, col, 'start', 600))
    save(sv, 'sak-fisher')


def mfisher():
    sv = Svg(); T = 'Modifiye Fisher ölçeği (2006)'
    badge(sv, 'sema', T)
    cells = [(0, 'SAK yok, IVH yok', None, False, '%0'),
             (1, 'İnce SAK, IVH yok', 'thin', False, '%24'),
             (2, 'İnce SAK + IVH', 'thin', True, '%33'),
             (3, 'Kalın SAK, IVH yok', 'thick', False, '%33'),
             (4, 'Kalın SAK + IVH', 'thick', True, '%40')]
    pos = [(24, 62), (280, 62), (536, 62), (152, 300), (408, 300)]
    for (n, t, sah, ivh, risk), (x, y) in zip(cells, pos):
        panel(sv, x, y, 240, 226)
        head(sv, x + 120, y + 112, 56, sah=sah, ivh=ivh)
        col = GREEN if n == 0 else (YEL if n < 3 else RED)
        sv.add(text(x + 14, y + 30, 'mFisher %d' % n, 21, col, 'start', 700))
        sv.add(text(x + 120, y + 214, t, 16, INK, 'middle'))
        sv.add(text(x + 226, y + 30, risk, 20, col, 'end', 700))
    panel(sv, 24, 540, 752, 50)
    sv.add(text(400, 571, 'Kalın = en az bir sisterna ya da fissürü tamamen dolduran kan. Yüzde: semptomatik vazospazm.', 15, MUTED, 'middle'))
    save(sv, 'sak-modifiye-fisher')


def build(out):
    global OUT
    OUT = out
    anatomi(); fisher(); mfisher()
