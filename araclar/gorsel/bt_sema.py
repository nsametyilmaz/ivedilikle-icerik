# Tomografi bölümü şemaları: HU ve pencere, kontrast fazları, kanama tipleri, ASPECTS,
# arkus aortadan MCA'ya damar haritası, Willis poligonu, abdominal aort dalları, mezenterik iskemi,
# aort diseksiyonu ve pulmoner emboli.
import os
from svgkit import *

PANEL = '#1C2227'
EDGE = '#2C353D'
ART = '#E4605A'      # ön dolaşım / arter
POST = '#F2A65A'     # arka dolaşım (vertebrobaziler)
ARTD = '#8E3430'
BONE = '#F4F1EA'
BRAIN = gray(0.40)
CSF = gray(0.12)
BLOOD = gray(0.86)
OUT = None


def save(sv, name):
    sv.save(os.path.join(OUT, name + '.svg'))


def panel(sv, x, y, w, h):
    sv.add('<rect x="%d" y="%d" width="%d" height="%d" rx="14" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, w, h, PANEL, EDGE))


def vessel(sv, pts, w, col=ART, dash=None):
    """Damar: koyu kenar + renkli iç, yumuşak eğri."""
    d = smooth(pts)
    sv.add('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round" stroke-linejoin="round"/>' % (d, '#0E1114', w + 3))
    extra = ' stroke-dasharray="%s"' % dash if dash else ''
    sv.add('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round" stroke-linejoin="round"%s/>' % (d, col, w, extra))


def tag(sv, x, y, s, col=INK, size=16, anchor='start', w=400):
    sv.add(text(x, y, s, size, col, anchor, w))


def level(sv, y, s, x0=40, x1=760, col=MUTED):
    sv.add('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="1.5" stroke-dasharray="5 6" stroke-opacity=".7"/>' % (x0, y, x1, y, col))
    sv.add(text(x1, y - 6, s, 14, col, 'end'))


# ---------------------------------------------------------------- HU skalası ve pencere
def hu():
    sv = Svg(); T = 'Hounsfield birimi (HU) ve pencere'
    badge(sv, 'sema', T)
    x0, x1, y = 60, 740, 150
    lo, hi = -1000, 1000
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    gid = sv.uid('g')
    sv.d('<linearGradient id="%s"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient>' % gid)
    sv.add('<rect x="%d" y="%d" width="%d" height="34" rx="6" fill="url(#%s)" stroke="%s"/>' % (x0, y, x1 - x0, gid, EDGE))
    for v in (-1000, -500, 0, 500, 1000):
        sv.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="2"/>' % (X(v), y + 34, X(v), y + 44, MUTED))
        sv.add(text(X(v), y + 64, ('+' if v > 0 else '') + str(v).replace('-', '−'), 16, MUTED, 'middle'))
    marks = [(-1000, 'Hava', 'up', 0, 'start'), (-100, 'Yağ −100', 'up', 1, 'end'), (0, 'Su, BOS 0', 'up', 0, 'middle'),
             (250, 'Damar içi kontrast 200-400', 'up', 1, 'start'), (800, 'Kemik 700+', 'up', 0, 'middle'),
             (30, 'Beyaz cevher 25', 'dn', 0, 'end'), (40, 'Gri cevher 40', 'dn', 1, 'middle'), (65, 'Akut kan 50-70', 'dn', 2, 'start')]
    for v, s_, side_, row, anc in marks:
        xx = X(v)
        if side_ == 'up':
            yy = y - 12 - row * 26
            sv.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.5"/>' % (xx, yy + 4, xx, y, YEL))
            sv.add(text(xx + (-4 if anc == 'end' else 0), yy, s_, 16, INK, anc))
        else:
            yy = y + 92 + row * 24
            sv.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.5"/>' % (xx, y + 34, xx, yy - 16, YEL))
            sv.add(text(xx, yy, s_, 15, INK, anc))
    # pencereler
    yy = 330
    sv.add(text(40, yy - 18, 'Pencere = gösterilen HU aralığı (L: merkez, W: genişlik). Aralık dışı siyah ya da beyaz.', 16, MUTED))
    wins = [('Beyin', 40, 80), ('Subdural', 75, 215), ('Mediasten / yumuşak doku', 40, 400), ('BT anjiyo', 150, 600),
            ('Akciğer', -600, 1500), ('Kemik', 600, 2800)]
    for i, (nm, L, Wd) in enumerate(wins):
        a, b = max(lo, L - Wd / 2), min(hi, L + Wd / 2)
        y2 = yy + 12 + i * 38
        sv.add('<rect x="%.1f" y="%d" width="%.1f" height="22" rx="5" fill="%s" fill-opacity=".85"/>' % (X(a), y2, max(4, X(b) - X(a)), TEAL))
        lab = '%s  L %s / W %s' % (nm, str(L).replace('-', '−'), Wd)
        if X(b) - X(a) > 300:
            sv.add(text(X(a) + 10, y2 + 17, lab, 16, '#0E2320', 'start', 600, halo=False))
        elif X(b) > 600:
            sv.add(text(X(a) - 8, y2 + 17, lab, 16, INK, 'end'))
        else:
            sv.add(text(X(b) + 8, y2 + 17, lab, 16, INK, 'start'))
    sv.add(text(40, 580, 'Kan 50-70 HU, beyin 25-40 HU: aradaki fark küçük olduğu için beyin penceresi dar (W 80) tutulur.', 15, YEL))
    save(sv, 'bt-hu-pencere')


# ---------------------------------------------------------------- kontrast fazları
def fazlar():
    sv = Svg(); T = 'Kontrast fazları: ne zaman ne parlar'
    badge(sv, 'sema', T)
    x0, x1, y0, y1 = 70, 760, 90, 380
    tmax = 200
    X = lambda t: x0 + t / tmax * (x1 - x0)
    Y = lambda hu: y1 - hu / 400 * (y1 - y0)
    sv.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (x0, y1, x1, y1, MUTED))
    sv.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (x0, y0, x0, y1, MUTED))
    for t in (0, 25, 70, 120, 180):
        sv.add(text(X(t), y1 + 22, '%d sn' % t, 14, MUTED, 'middle'))
    for h in (100, 200, 300, 400):
        sv.add(text(x0 - 8, Y(h) + 5, str(h), 13, MUTED, 'end'))
    sv.add(text(x0 - 8, y0 - 12, 'HU', 13, MUTED, 'end'))
    # faz bantları
    bands = [(12, 22, 'PE', TEAL, 0), (25, 40, 'Arteriyel', ART, 1), (60, 80, 'Portal venöz', GREEN, 0), (150, 200, 'Gecikmiş', YEL, 0)]
    for a, b, s_, c, r in bands:
        sv.add('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="%s" fill-opacity=".14"/>' % (X(a), y0, X(b) - X(a), y1 - y0, c))
        sv.add(text((X(a) + X(b)) / 2 + (22 if r else 0), y0 + 18 + r * 22, s_, 15, c, 'middle', 700))
    import math as m
    def curve(f, col, name, ly):
        pts = [(X(t), Y(f(t))) for t in range(0, tmax + 1, 3)]
        sv.add('<path d="%s" fill="none" stroke="%s" stroke-width="3.5"/>' % (smooth(pts), col))
        sv.add(text(x1 - 4, Y(f(tmax)) + ly, name, 15, col, 'end', 600))
    pa = lambda t: 40 + 340 * m.exp(-((t - 18) / 9) ** 2) + 60 * (1 - m.exp(-max(0, t - 15) / 40)) * (t > 15)
    ao = lambda t: 40 + 320 * m.exp(-((t - 28) / 11) ** 2) + 80 * (1 - m.exp(-max(0, t - 22) / 40)) * (t > 22)
    lv = lambda t: 55 + 55 * (1 - m.exp(-max(0, t - 25) / 22)) * m.exp(-max(0, t - 90) / 260)
    curve(pa, TEAL, 'Pulmoner arter', -8)
    curve(ao, ART, 'Aort', -26)
    curve(lv, GREEN, 'Karaciğer', 22)
    rows = [('Kontrastsız', 'Akut kan, taş, kalsifikasyon; kanama için başlangıç değeri'),
            ('BT pulmoner anjiyo', 'Pulmoner trunkta bolus takibi; aort sönük olabilir'),
            ('BT anjiyo (aort, mezenterik)', 'Aortta bolus takibi; diseksiyon, emboli, aktif kanama'),
            ('Portal venöz', 'Solid organ, apse, barsak duvarı, venöz tromboz'),
            ('Gecikmiş (3-5 dk)', 'Üriner sistem; aktif kanama büyür, psödoanevrizma solar')]
    for i, (a, b) in enumerate(rows):
        yy = 432 + i * 30
        sv.add(text(40, yy, a, 16, YEL, 'start', 600))
        sv.add(text(285, yy, b, 15, INK))
    save(sv, 'bt-kontrast-fazlari')


# ---------------------------------------------------------------- kanama tipleri
def head0(sv, cx, cy, s):
    sv.add('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (cx, cy, s * 1.08, s * 1.3, BONE))
    sv.add('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (cx, cy, s * 0.98, s * 1.2, BRAIN))
    sv.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>' % (cx, cy - s * 1.18, cx, cy - s * 0.25, CSF))
    for sx in (-1, 1):
        sv.add('<path d="%s" fill="%s"/>' % (smooth([(cx + sx * 0.06 * s, cy - 0.45 * s), (cx + sx * 0.28 * s, cy - 0.32 * s), (cx + sx * 0.2 * s, cy + 0.05 * s), (cx + sx * 0.26 * s, cy + 0.42 * s), (cx + sx * 0.08 * s, cy + 0.1 * s), (cx + sx * 0.05 * s, cy - 0.2 * s)], close=True), CSF))


def kanamalar():
    sv = Svg(); T = 'Kafa içi kanama tipleri: şekle bak'
    badge(sv, 'sema', T)
    cells = [('Epidural', 'Bikonveks (lens); sütür', 'hattını geçmez', 'edh'),
             ('Subdural', 'Hilal; sütürü geçer,', 'falksa uzanabilir', 'sdh'),
             ('Subaraknoid', 'Sulkus ve sisternlerde', 'ince, dallanan kan', 'sak'),
             ('İntraparankimal', 'Yuvarlak, çevresi', 'hipodens ödem', 'iph'),
             ('İntraventriküler', 'Oksipital boynuzda', 'kan-BOS seviyesi', 'ivh'),
             ('Kronik SDH', 'Hipodens hilal (>3 hafta);', 'subakut: izodens!', 'csdh')]
    for i, (t, a, b, k) in enumerate(cells):
        x = 24 + (i % 3) * 254
        y = 60 + (i // 3) * 262
        panel(sv, x, y, 244, 250)
        cx, cy, s = x + 122, y + 112, 64
        head0(sv, cx, cy, s)
        if k == 'edh':
            sv.add('<path d="%s" fill="%s"/>' % (smooth([ell_pt(cx, cy, s * 0.98, s * 1.2, 0, 160), ell_pt(cx, cy, s * 0.6, s * 0.75, 0, 182), ell_pt(cx, cy, s * 0.98, s * 1.2, 0, 205)], close=True), BLOOD))
            sv.add('<path d="%s" fill="%s"/>' % (smooth([ell_pt(cx, cy, s * 0.97, s * 1.19, 0, 158), ell_pt(cx, cy, s * 0.62, s * 0.78, 0, 182), ell_pt(cx, cy, s * 0.97, s * 1.19, 0, 207), ell_pt(cx, cy, s * 0.98, s * 1.2, 0, 182)], close=True), BLOOD))
        if k in ('sdh', 'csdh'):
            sv.add('<path d="%s" fill="%s"/>' % (crescent(cx, cy, s * 0.8, s * 1.0, 0, 130, 230, s * 0.17), BLOOD if k == 'sdh' else gray(0.22)))
            sv.add('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="%s" stroke-width="%.1f"/>' % (cx, cy, s * 0.89, s * 1.1, BRAIN, s * 0.18) if False else '')
        if k == 'sak':
            for a0 in range(0, 360, 30):
                p1 = ell_pt(cx, cy, s * 0.95, s * 1.17, 0, a0); p2 = ell_pt(cx, cy, s * 0.72, s * 0.9, 0, a0 + 4)
                sv.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (p1 + p2 + (BLOOD,)))
            sv.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="4"/>' % (cx, cy - s * 1.16, cx, cy - s * 0.5, BLOOD))
        if k == 'iph':
            sv.add('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (cx + s * 0.45, cy - s * 0.1, s * 0.3, s * 0.24, gray(0.3)))
            sv.add('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (cx + s * 0.45, cy - s * 0.1, s * 0.22, s * 0.17, BLOOD))
        if k == 'ivh':
            for sx in (-1, 1):
                sv.add('<path d="%s" fill="%s"/>' % (smooth([(cx + sx * 0.12 * s, cy + 0.28 * s), (cx + sx * 0.25 * s, cy + 0.3 * s), (cx + sx * 0.26 * s, cy + 0.42 * s), (cx + sx * 0.1 * s, cy + 0.36 * s)], close=True), BLOOD))
        sv.add(text(x + 122, y + 214, t, 19, YEL, 'middle', 700))
        sv.add(text(x + 122, y + 232, a + ' ' + b if len(a + b) < 28 else a, 14, INK, 'middle'))
        if len(a + b) >= 28:
            sv.add(text(x + 122, y + 247, b, 14, INK, 'middle'))
    save(sv, 'bt-kanama-tipleri')


# ---------------------------------------------------------------- ASPECTS
def aspects():
    sv = Svg(); T = 'ASPECTS: MCA alanının 10 bölgesi'
    badge(sv, 'sema', T)
    for i, (title, lvl) in enumerate([('Ganglionik düzey (talamus, bazal ganglion)', 0), ('Supraganglionik düzey (ventrikül üstü)', 1)]):
        x = 24 + i * 382
        panel(sv, x, 60, 370, 430)
        sv.add(text(x + 185, 88, title, 15, MUTED, 'middle'))
        cx, cy, s = x + 185, 282, 128
        sv.add('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (cx, cy, s * 0.95 * 1.1, s * 1.2 * 1.08, BONE))
        sv.add('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (cx, cy, s * 0.95, s * 1.2 * 0.95, gray(0.30)))
        sv.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>' % (cx, cy - s * 1.12, cx, cy + s * 1.12, CSF))
        # sol taraf (ekranın sağı) bölgeleri
        def reg(path_pts, lab, col, lx, ly):
            sv.add('<path d="%s" fill="%s" fill-opacity=".55" stroke="%s" stroke-width="2"/>' % (smooth(path_pts, close=True), col, '#0E1114'))
            sv.add(text(lx, ly + 7, lab, 20, '#10141A', 'middle', 700, halo=False))
        P = lambda u, v: (cx + u * s, cy + v * s)
        if lvl == 0:
            reg([P(0.08, -0.15), P(0.22, -0.3), P(0.3, -0.05), P(0.18, 0.02)], 'C', TEAL, *P(0.2, -0.13))
            reg([P(0.32, -0.15), P(0.45, -0.1), P(0.45, 0.22), P(0.3, 0.18)], 'L', TEAL, *P(0.39, 0.04))
            reg([P(0.18, 0.06), P(0.28, 0.18), P(0.22, 0.4), P(0.14, 0.3)], 'IC', GREEN, *P(0.21, 0.24))
            reg([P(0.52, -0.25), P(0.62, -0.2), P(0.62, 0.3), P(0.52, 0.32)], 'I', YEL, *P(0.57, 0.04))
            reg([P(0.2, -0.95), P(0.6, -0.75), P(0.72, -0.35), P(0.55, -0.32), P(0.3, -0.45), P(0.15, -0.6)], 'M1', ART, *P(0.42, -0.6))
            reg([P(0.68, -0.25), P(0.88, -0.25), P(0.9, 0.3), P(0.68, 0.32)], 'M2', ART, *P(0.79, 0.03))
            reg([P(0.6, 0.42), P(0.86, 0.45), P(0.62, 0.95), P(0.35, 0.8)], 'M3', ART, *P(0.6, 0.66))
            # ventrikül ve talamus (gösterim)
            for sx in (-1, 1):
                sv.add('<path d="%s" fill="%s"/>' % (smooth([P(sx * 0.03, -0.35), P(sx * 0.12, -0.3), P(sx * 0.08, -0.1), P(sx * 0.03, -0.12)], close=True), CSF))
            sv.add(text(cx - s * 0.45, cy + 0.05 * s, 'Sağ', 16, MUTED, 'middle'))
        else:
            reg([P(0.15, -0.95), P(0.55, -0.82), P(0.66, -0.35), P(0.3, -0.3)], 'M4', ART, *P(0.42, -0.6))
            reg([P(0.32, -0.22), P(0.72, -0.28), P(0.92, 0.15), P(0.4, 0.2)], 'M5', ART, *P(0.6, -0.02))
            reg([P(0.4, 0.3), P(0.88, 0.3), P(0.62, 0.95), P(0.32, 0.85)], 'M6', ART, *P(0.58, 0.6))
            for sx in (-1, 1):
                sv.add('<path d="%s" fill="%s"/>' % (smooth([P(sx * 0.04, -0.3), P(sx * 0.16, -0.25), P(sx * 0.14, 0.25), P(sx * 0.04, 0.2)], close=True), CSF))
        sv.add(text(cx, 478, 'ÖN yukarıda · hastanın solu ekranın sağında', 13, MUTED, 'middle'))
    sv.add(lines(30, 520, ['C kaudat · L lentiform · IC internal kapsül · I insula · M1-M6 MCA korteksi',
                           '10 puandan başla, erken iskemi bulgusu olan her bölge için 1 çıkar. ≤ 5: geniş infarkt.',
                           'Bu bölgeler tek taraflıdır; her hemisfer ayrı puanlanır.'], 16, INK))
    save(sv, 'bt-aspects')


# ---------------------------------------------------------------- arkus aortadan MCA'ya
def arkus_mca():
    sv = Svg(); T = "Arkus aortadan MCA'ya: BT anjiyoda izlenecek yol"
    badge(sv, 'sema', T)
    # seviye çizgileri (etiket solda)
    for y, s in ((128, 'Willis poligonu'), (205, 'Kafa tabanı'), (330, 'C4: karotis bifurkasyonu'), (462, 'Arkus (T4)')):
        sv.add('<line x1="20" y1="%d" x2="780" y2="%d" stroke="%s" stroke-width="1.2" stroke-dasharray="4 7" stroke-opacity=".6"/>' % (y, y, MUTED))
        sv.add(text(22, y - 5, s, 13, MUTED))
    # vertebraller önce (karotislerin arkasında kalır)
    vessel(sv, [(285, 428), (292, 340), (300, 260), (330, 205), (380, 182), (396, 176)], 6, POST)
    vessel(sv, [(515, 438), (508, 340), (500, 260), (470, 205), (420, 182), (404, 176)], 7, POST)
    vessel(sv, [(400, 178), (400, 136)], 8, POST)   # baziler
    vessel(sv, [(400, 136), (370, 142), (330, 152), (285, 160)], 5, POST)   # PCA
    vessel(sv, [(400, 136), (430, 142), (470, 152), (515, 160)], 5, POST)
    # aort
    vessel(sv, [(352, 600), (350, 530), (370, 482), (420, 466), (466, 484), (482, 530), (484, 600)], 34, ART)
    # brakiyosefalik trunkus -> sağ subklaviyan + sağ CCA
    vessel(sv, [(385, 472), (362, 445), (340, 420)], 16, ART)
    vessel(sv, [(340, 420), (290, 425), (220, 438), (140, 452)], 11, ART)
    vessel(sv, [(340, 420), (330, 380), (322, 330)], 10, ART)
    # sol CCA ve sol subklaviyan
    vessel(sv, [(420, 462), (434, 410), (460, 330)], 10, ART)
    vessel(sv, [(452, 468), (500, 438), (580, 436), (660, 450)], 11, ART)
    for sx, bx in ((-1, 322), (1, 460)):
        # ECA (önde-içte, dallı)
        eca = [(bx, 330), (bx + sx * 22, 290), (bx + sx * 32, 250), (bx + sx * 36, 212)]
        vessel(sv, eca, 5, ARTD)
        for a in (0.3, 0.55, 0.8):
            px = bx + sx * (22 + a * 12); py = 330 - a * 115
            sv.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (px, py, px + sx * 28, py - 10, ARTD))
        # ICA: servikal (dalsız) -> petröz -> kavernöz sifon -> terminal
        tx = bx - sx * 8
        ica = [(bx, 330), (bx - sx * 6, 280), (bx - sx * 4, 225), (bx + sx * 6, 200), (bx + sx * 20, 172), (bx + sx * 2, 150), (tx, 136)]
        vessel(sv, ica, 8, ART)
        # MCA: M1 yatay, bifurkasyon, M2
        m1end = (tx + sx * 160, 128)
        vessel(sv, [(tx, 136), (tx + sx * 80, 131), m1end], 6, ART)
        for dy in (-34, 10):
            vessel(sv, [m1end, (m1end[0] + sx * 30, m1end[1] + dy * 0.6), (m1end[0] + sx * 72, m1end[1] + dy)], 4, ART)
        # ACA: A1 içe, A2 yukarı
        vessel(sv, [(tx, 136), (400 + sx * 9, 118), (400 + sx * 7, 66)], 4.5, ART)
        # PComA
        sv.add('<line x1="%.1f" y1="139" x2="%.1f" y2="152" stroke="%s" stroke-width="3.5"/>' % (tx, tx - sx * 4, YEL))
    sv.add('<line x1="391" y1="114" x2="409" y2="114" stroke="%s" stroke-width="4"/>' % YEL)   # AComA
    L = lambda x, y, tx, ty, s, c=INK, sz=16: sv.add(callout(x, y, tx, ty, s, c, sz))
    L(150, 75, 230, 130, 'M1 (sağ MCA)', ART)
    L(150, 110, 118, 100, 'M2', ART)
    L(650, 70, 408, 76, 'A2 (ACA)', ART)
    L(650, 100, 409, 114, 'AComA', YEL)
    L(700, 150, 456, 146, 'PComA', YEL)
    L(700, 185, 505, 158, 'PCA', POST)
    L(700, 225, 400, 165, 'Baziler', POST)
    L(700, 265, 476, 175, 'Karotis sifonu', ART)
    L(700, 300, 500, 262, 'Vertebral (V2)', POST)
    L(700, 360, 448, 370, 'Sol CCA', ART)
    L(700, 420, 600, 437, 'Sol subklaviyan', ART)
    L(700, 520, 484, 545, 'Desendan aort', ART)
    L(150, 245, 352, 242, 'ECA (yüz, saçlı deri)', ARTD)
    L(150, 290, 316, 290, 'ICA servikal (dalsız)', ART)
    L(150, 370, 330, 375, 'Sağ CCA', ART)
    L(150, 415, 357, 442, 'Brakiyosefalik trunkus', ART)
    L(150, 490, 180, 446, 'Sağ subklaviyan', ART)
    L(150, 545, 351, 545, 'Asendan aort', ART)
    for i, (c, s) in enumerate([(ART, 'Ön dolaşım (karotis)'), (POST, 'Arka dolaşım (vertebrobaziler)'), (YEL, 'Bağlantı arterleri')]):
        sv.add('<rect x="%d" y="580" width="18" height="8" rx="3" fill="%s"/>' % (40 + i * 250, c))
        sv.add(text(64 + i * 250, 590, s, 14, MUTED))
    save(sv, 'bt-anjiyo-arkus-mca')


# ---------------------------------------------------------------- Willis poligonu ve LVO noktaları
def willis():
    sv = Svg(); T = 'Willis poligonu ve büyük damar tıkanıklığı (LVO) noktaları'
    badge(sv, 'sema', T)
    hint(sv, 'Alttan görünüm', T)
    cx = 400
    # ICA uçları
    iL, iR = (330, 250), (470, 250)
    # baziler ve vertebraller
    vessel(sv, [(400, 420), (400, 330)], 12, POST)
    vessel(sv, [(340, 560), (360, 480), (395, 425)], 8, POST)
    vessel(sv, [(460, 560), (440, 480), (405, 425)], 8, POST)
    # dallar: PICA, AICA, SCA
    for sx in (-1, 1):
        vessel(sv, [(400 + sx * 48, 488), (400 + sx * 100, 500), (400 + sx * 150, 530)], 3.5, POST)  # PICA
        vessel(sv, [(400 + sx * 4, 400), (400 + sx * 70, 405), (400 + sx * 130, 420)], 3.5, POST)  # AICA
        vessel(sv, [(400 + sx * 4, 345), (400 + sx * 70, 350), (400 + sx * 140, 365)], 4, POST)  # SCA
        # P1, P2
        vessel(sv, [(400, 330), (400 + sx * 45, 318), (400 + sx * 70, 312)], 6, POST)
        vessel(sv, [(400 + sx * 70, 312), (400 + sx * 130, 330), (400 + sx * 200, 370), (400 + sx * 230, 420)], 5.5, POST)
    # ICA kesitleri ve PComA
    for (ix, iy), sx in ((iL, -1), (iR, 1)):
        sv.add('<circle cx="%d" cy="%d" r="15" fill="%s" stroke="#0E1114" stroke-width="3"/>' % (ix, iy, ART))
        vessel(sv, [(ix, iy + 14), (ix + sx * 2, iy + 40), (400 + sx * 70, 312)], 3.5, YEL)
        # M1 -> bifurkasyon -> M2
        bif = (ix + sx * 165, iy - 10)
        vessel(sv, [(ix + sx * 12, iy), (ix + sx * 80, iy - 4), bif], 8, ART)
        vessel(sv, [bif, (bif[0] + sx * 40, bif[1] - 30), (bif[0] + sx * 60, bif[1] - 70)], 5, ART)
        vessel(sv, [bif, (bif[0] + sx * 45, bif[1] + 20), (bif[0] + sx * 60, bif[1] + 60)], 5, ART)
        # lentikülostriat dallar
        for k in range(3):
            px = ix + sx * (30 + k * 18)
            sv.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (px, iy - 3, px + sx * 3, iy - 28, ARTD))
        # A1 -> A2
        vessel(sv, [(ix, iy - 12), (400 + sx * 30, iy - 50), (400 + sx * 9, iy - 70)], 5.5, ART)
        vessel(sv, [(400 + sx * 9, iy - 70), (400 + sx * 10, iy - 140)], 5, ART)
    sv.add('<line x1="391" y1="180" x2="409" y2="180" stroke="%s" stroke-width="5"/>' % YEL)
    # LVO işaretleri
    occ = [(330, 250, '1'), (420 + 140, 242, '2'), (240 - 70 + 40, 200, '3'), (400, 340, '4'), (330, 520, '5')]
    occ = [(330, 250, 'ICA terminal (T)'), (545, 244, 'M1'), (165, 205, 'M2 (proksimal)'), (400, 326, 'Baziler tepe'), (410, 380, 'Baziler orta')]
    for i, (x, y, s) in enumerate(occ):
        sv.add('<circle cx="%d" cy="%d" r="11" fill="none" stroke="%s" stroke-width="3.5"/>' % (x, y, RED))
    L = lambda x, y, tx, ty, s, c=INK, sz=16: sv.add(callout(x, y, tx, ty, s, c, sz))
    L(110, 90, 391, 112, 'A2', ART)
    L(110, 140, 372, 205, 'A1', ART)
    L(700, 140, 409, 180, 'AComA', YEL)
    L(700, 200, 615, 245, 'M1 → bifurkasyon', ART)
    L(700, 100, 680, 180, 'M2 (üst/alt trunk)', ART)
    L(110, 290, 318, 262, 'ICA (kesit)', ART)
    L(110, 340, 333, 290, 'PComA', YEL)
    L(700, 300, 520, 330, 'P2 (PCA)', POST)
    L(700, 350, 540, 365, 'SCA', POST)
    L(700, 410, 530, 420, 'AICA', POST)
    L(700, 470, 400, 400, 'Baziler', POST)
    L(700, 530, 548, 529, 'PICA', POST)
    L(110, 520, 352, 505, 'Vertebral', POST)
    sv.add('<circle cx="120" cy="420" r="11" fill="none" stroke="%s" stroke-width="3.5"/>' % RED)
    sv.add(lines(140, 426, ['Trombektomi açısından', 'aranan LVO noktaları:', 'ICA-T, M1, proksimal M2,', 'baziler'], 15, RED))
    save(sv, 'bt-anjiyo-willis')


# ---------------------------------------------------------------- abdominal aort dalları
def aort_dallar():
    sv = Svg(); T = 'Aort ve dalları: çölyak trunkus, SMA, IMA'
    badge(sv, 'sema', T)
    ax = 400
    # böbrekler
    for sx in (-1, 1):
        sv.add('<path d="%s" fill="%s" stroke="%s" stroke-width="2"/>' % (ellipse(ax + sx * 165, 262, 40, 68, sx * -12), '#3A2E2E', '#6B4F4B'))
    sv.add('<ellipse cx="%d" cy="150" rx="52" ry="32" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="4 4"/>' % (ax + 262, MUTED))
    sv.add(text(ax + 262, 155, 'Dalak', 14, MUTED, 'middle'))
    sv.add('<path d="M140 92 Q260 70 330 100 M470 100 Q560 70 680 92" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="9 6"/>' % MUTED)
    # aort ve iliyakler
    vessel(sv, [(ax, 60), (ax, 200), (ax, 330), (ax, 410)], 30, ART)
    for sx in (-1, 1):
        vessel(sv, [(ax, 405), (ax + sx * 48, 452), (ax + sx * 78, 488)], 16, ART)
        vessel(sv, [(ax + sx * 78, 488), (ax + sx * 115, 540), (ax + sx * 140, 595)], 12, ART)
        vessel(sv, [(ax + sx * 78, 488), (ax + sx * 74, 540), (ax + sx * 56, 580)], 8, ARTD)
        vessel(sv, [(ax + sx * 10, 238), (ax + sx * 70, 242), (ax + sx * 128, 254)], 8, ART)   # renal
    # çölyak trunkus (T12)
    vessel(sv, [(ax, 162), (ax - 3, 150)], 10, YEL)
    vessel(sv, [(ax, 150), (ax - 60, 146), (ax - 130, 140), (ax - 175, 125)], 6, YEL)    # ortak hepatik
    vessel(sv, [(ax, 150), (ax + 70, 150), (ax + 150, 150), (ax + 212, 150)], 6.5, YEL)  # splenik
    vessel(sv, [(ax, 150), (ax + 8, 122), (ax + 34, 102)], 4, YEL)                       # sol gastrik
    # SMA (L1): gövde sağ alt kadrana, jejunal-ileal dallar sola, kolik dallar sağa
    vessel(sv, [(ax, 200), (ax - 6, 240), (ax - 18, 320), (ax - 40, 400), (ax - 70, 460)], 8, TEAL)
    for (u, v, dx, dy) in ((ax - 10, 275, 75, 12), (ax - 16, 305, 85, 20), (ax - 22, 335, 85, 28)):
        vessel(sv, [(u, v), (u + dx * 0.5, v + dy * 0.3), (u + dx, v + dy)], 3, TEAL)
    vessel(sv, [(ax - 6, 245), (ax - 70, 225), (ax - 150, 215)], 3.5, TEAL)    # orta kolik
    vessel(sv, [(ax - 20, 330), (ax - 90, 330), (ax - 165, 322)], 3.5, TEAL)   # sağ kolik
    vessel(sv, [(ax - 40, 400), (ax - 110, 420), (ax - 165, 450)], 3.5, TEAL)  # ileokolik
    # IMA (L3)
    vessel(sv, [(ax + 8, 360), (ax + 42, 385), (ax + 70, 420), (ax + 82, 470)], 5, GREEN)
    vessel(sv, [(ax + 42, 385), (ax + 110, 372), (ax + 170, 350)], 3, GREEN)   # sol kolik
    vessel(sv, [(ax + 70, 420), (ax + 120, 438), (ax + 150, 470)], 3, GREEN)   # sigmoid
    vessel(sv, [(ax + 82, 470), (ax + 55, 540), (ax + 20, 590)], 3.5, GREEN)   # superior rektal
    L = lambda x, y, tx, ty, s, c=INK, sz=16: sv.add(callout(x, y, tx, ty, s, c, sz))
    L(190, 75, 228, 126, 'Ortak hepatik', YEL)
    L(190, 175, 397, 158, 'Çölyak trunkus (T12)', YEL)
    L(190, 220, 250, 216, 'Orta kolik', TEAL)
    L(190, 270, 396, 222, 'SMA (L1)', TEAL)
    L(190, 335, 235, 323, 'Sağ kolik', TEAL)
    L(190, 445, 236, 450, 'İleokolik', TEAL)
    L(190, 520, 400, 412, 'Bifurkasyon (L4)', ART)
    L(190, 575, 528, 572, 'Eksternal iliyak', ART) if False else L(190, 575, 274, 560, 'Eksternal iliyak', ART)
    L(610, 70, 432, 104, 'Sol gastrik', YEL)
    L(610, 195, 560, 150, 'Splenik', YEL)
    L(610, 240, 525, 250, 'Renal arter (L1-L2)', ART)
    L(610, 300, 470, 316, 'Jejunal-ileal dallar', TEAL)
    L(610, 350, 565, 351, 'Sol kolik', GREEN)
    L(610, 400, 410, 362, 'IMA (L3)', GREEN)
    L(610, 460, 548, 468, 'Sigmoid', GREEN)
    L(610, 520, 462, 535, 'Superior rektal', GREEN)
    sv.add(text(400, 592, 'Önden görünüm · hastanın sağı ekranın solunda · kesikli çizgi: diyafram', 13, MUTED, 'middle'))
    save(sv, 'bt-anjiyo-aort-dallar')


# ---------------------------------------------------------------- sagittal: SMA, sol renal ven, emboli ve tromboz
def mezenterik():
    sv = Svg(); T = 'Sagittal kesit: çölyak, SMA ve mezenterik iskemi'
    badge(sv, 'sema', T)
    # sol panel: normal sagittal
    panel(sv, 20, 60, 370, 500)
    sv.add(text(205, 88, 'Normal (yandan, ön solda)', 15, MUTED, 'middle'))
    # vertebralar
    for i in range(6):
        y = 120 + i * 70
        sv.add('<rect x="285" y="%d" width="70" height="56" rx="8" fill="%s" fill-opacity=".85"/>' % (y, BONE))
        sv.add(text(320, y + 34, ['T11', 'T12', 'L1', 'L2', 'L3', 'L4'][i], 15, '#20262B', 'middle', 700, halo=False))
    vessel(sv, [(250, 100), (250, 300), (252, 540)], 24, ART)
    vessel(sv, [(240, 205), (200, 195), (160, 175)], 7, YEL)           # çölyak
    vessel(sv, [(240, 260), (200, 262), (175, 290), (165, 360), (160, 470)], 7, TEAL)  # SMA
    sv.add('<ellipse cx="205" cy="280" rx="13" ry="8" fill="%s" stroke="#0E1114" stroke-width="2"/>' % '#6E8FB5')
    sv.add(callout(80, 150, 165, 178, 'Çölyak', YEL, 16))
    sv.add(callout(80, 400, 163, 380, 'SMA', TEAL, 16))
    sv.add(callout(80, 245, 200, 282, None, '#9DB8DA', 15, rows=['Sol renal ven', '(aort ile SMA', 'arasında)']))
    sv.add(lines(40, 520, ['Aort-SMA açısı normalde 38-65°', '< 22° + mesafe < 8 mm: SMA sendromu'], 14, MUTED))
    # sağ panel: emboli vs tromboz
    panel(sv, 410, 60, 370, 500)
    sv.add(text(595, 88, 'Akut SMA tıkanıklığı', 15, MUTED, 'middle'))
    for j, (t, yoff, occ_y, col) in enumerate([('Emboli', 100, 3, RED), ('Tromboz', 335, 0, RED)]):
        bx = 520
        vessel(sv, [(bx + 120, yoff), (bx + 120, yoff + 160)], 20, ART)
        sma = [(bx + 110, yoff + 30), (bx + 60, yoff + 38), (bx + 30, yoff + 70), (bx + 20, yoff + 120), (bx + 15, yoff + 160)]
        vessel(sv, sma, 7, TEAL)
        if j == 0:
            sv.add('<rect x="%d" y="%d" width="16" height="26" rx="5" fill="%s"/>' % (bx + 13, yoff + 92, RED))
            vessel(sv, [(bx + 26, yoff + 76), (bx - 10, yoff + 70)], 3, TEAL)  # orta kolik korunmuş
            vessel(sv, [(bx + 20, yoff + 130), (bx - 30, yoff + 140)], 3, TEAL, '3 4')
            sv.add(lines(430, yoff + 25, ['Emboli'], 19, YEL, 'start', 1.2, 700))
            sv.add(lines(430, yoff + 182, ['Orijinden 3-10 cm uzakta, orta kolik', 'çıkışının distalinde; proksimal jejunum korunur'], 13, INK))
        else:
            sv.add('<rect x="%d" y="%d" width="28" height="16" rx="5" fill="%s"/>' % (bx + 80, yoff + 30, RED))
            for k in range(3):
                sv.add('<circle cx="%d" cy="%d" r="4" fill="%s"/>' % (bx + 128, yoff + 40 + k * 40, BONE))
            sv.add(lines(430, yoff + 25, ['Tromboz'], 19, YEL, 'start', 1.2, 700))
            sv.add(lines(430, yoff + 182, ['Orijinde, aterom ve kalsifikasyon zemininde;', 'tüm SMA alanı etkilenir, kollateral olabilir'], 13, INK))
    sv.add(text(400, 585, 'Sarı = çölyak · turkuaz = SMA · kırmızı = tıkayan trombüs', 14, MUTED, 'middle'))
    save(sv, 'bt-anjiyo-mezenterik')


# ---------------------------------------------------------------- aort diseksiyonu
def diseksiyon():
    sv = Svg(); T = 'Aort diseksiyonu: sınıflama ve BT bulguları'
    badge(sv, 'sema', T)

    def aorta(x, y, s, a_flap, b_flap):
        """Basit arkus + desendan aort. flaplar: hangi segmentte yalancı lümen."""
        out = [(x - 40 * s, y + 200 * s), (x - 40 * s, y + 60 * s), (x - 20 * s, y + 10 * s), (x + 30 * s, y), (x + 70 * s, y + 25 * s), (x + 75 * s, y + 80 * s), (x + 75 * s, y + 260 * s)]
        sv.add('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>' % (smooth(out), ART, 30 * s))
        for bx in (-5, 25, 50):
            sv.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>' % (x + bx * s, y + 5 * s, x + bx * s + 4 * s, y - 35 * s, ART, 8 * s))
        if a_flap:
            sv.add('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-dasharray="%.1f %.1f"/>' % (smooth(out[1:5]), '#10141A', 4 * s, 7 * s, 4 * s))
        if b_flap:
            sv.add('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-dasharray="%.1f %.1f"/>' % (smooth([(x + 68 * s, y + 40 * s), (x + 75 * s, y + 80 * s), (x + 75 * s, y + 250 * s)]), '#10141A', 4 * s, 7 * s, 4 * s))
    items = [('Stanford A', 'DeBakey I', True, True, 'Asendan tutulumu: acil cerrahi'),
             ('Stanford A', 'DeBakey II', True, False, 'Yalnız asendan'),
             ('Stanford B', 'DeBakey III', False, True, 'Sol subklaviyan distali: çoğu medikal')]
    for i, (a, b, fa, fb, n) in enumerate(items):
        x = 24 + i * 160
        panel(sv, x, 60, 150, 350)
        aorta(x + 60, 110, 0.78, fa, fb)
        sv.add(text(x + 75, 360, a, 16, RED if 'A' in a else YEL, 'middle', 700))
        sv.add(text(x + 75, 380, b, 14, INK, 'middle'))
        for j, r in enumerate([n[k:k + 22] for k in range(0, len(n), 22)][:2]):
            pass
    sv.add(lines(30, 438, ['A: asendan aort tutuluyorsa (giriş yerinden bağımsız).', 'B: asendan tutulmuyor.'], 15, INK))
    # sağ: aksiyel BT anjiyo
    panel(sv, 510, 60, 270, 350)
    cx, cy = 645, 200
    sv.add(text(645, 88, 'Aksiyel BT anjiyo', 15, MUTED, 'middle'))
    sv.add('<circle cx="%d" cy="%d" r="80" fill="%s" stroke="%s" stroke-width="4"/>' % (cx, cy, gray(0.62), gray(0.5)))
    # gerçek lümen (küçük, parlak), yalancı lümen (büyük, daha az parlak)
    sv.add('<path d="M%d %d A80 80 0 0 1 %d %d Q%d %d %d %d Z" fill="%s"/>' % (cx - 56, cy - 57, cx + 56, cy - 57, cx, cy - 5, cx - 56, cy - 57, gray(0.95)))
    sv.add('<path d="M%d %d Q%d %d %d %d" fill="none" stroke="%s" stroke-width="5"/>' % (cx - 56, cy - 57, cx, cy - 5, cx + 56, cy - 57, '#2A2F33'))
    for k in range(3):
        sv.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#2A2F33" stroke-width="1.5"/>' % (cx - 30 + k * 25, cy + 30, cx - 22 + k * 25, cy + 55))
    sv.add(callout(560, 330, cx - 54, cy - 55, None, INK, 14, rows=['Gaga işareti', '(yalancı lümen)']))
    sv.add(callout(760, 330, cx + 20, cy + 45, None, INK, 14, rows=['Örümcek ağı', '(yalancı lümen)']))
    sv.add(callout(760, 120, cx, cy - 25, None, INK, 14, rows=['Flap']))
    sv.add(callout(560, 120, cx - 20, cy - 42, None, YEL, 14, rows=['Gerçek lümen', '(küçük, parlak)']))
    sv.add(lines(530, 438, ['Yalancı lümen genellikle büyük,', 'geç dolar, trombüs içerebilir.'], 15, INK))
    sv.add(lines(30, 500, ['Kontrol listesi: asendan tutulum (A/B) · flap hangi dallara uzanıyor (koroner, arkus dalları, çölyak, SMA, renal)',
                           'organ malperfüzyonu (böbrek, barsak) · perikard/plevra sıvısı · intramural hematom (kontrastsız fazda hilal',
                           'şeklinde hiperdens duvar) · penetran ülser. EKG senkronize BTA asendan hareket artefaktını önler.'], 14, MUTED))
    save(sv, 'bt-anjiyo-aort-diseksiyon')


# ---------------------------------------------------------------- pulmoner emboli
def pe():
    sv = Svg(); T = 'BT pulmoner anjiyo: emboli bulguları'
    badge(sv, 'sema', T)
    cells = [('Dolum defekti', 'Kontrast içinde koyu alan', 'akut'), ('Polo şekeri işareti', 'Dik kesitte ortada defekt', 'polo'),
             ('Tren rayı işareti', 'Uzun kesitte iki yanda kontrast', 'ray'), ('Eyer (saddle) emboli', 'Bifurkasyona binen trombüs', 'eyer')]
    for i, (t, s, k) in enumerate(cells):
        x = 24 + (i % 2) * 190
        y = 60 + (i // 2) * 250
        panel(sv, x, y, 180, 240)
        cx, cy = x + 90, y + 105
        if k == 'akut':
            vessel(sv, [(cx - 70, cy + 30), (cx - 10, cy), (cx + 70, cy - 30)], 26, gray(0.95))
            sv.add('<ellipse cx="%d" cy="%d" rx="20" ry="8" fill="%s" transform="rotate(-22 %d %d)"/>' % (cx + 10, cy - 4, gray(0.35), cx + 10, cy - 4))
        if k == 'polo':
            sv.add('<circle cx="%d" cy="%d" r="38" fill="%s" stroke="%s" stroke-width="3"/>' % (cx, cy, gray(0.95), gray(0.55)))
            sv.add('<circle cx="%d" cy="%d" r="20" fill="%s"/>' % (cx, cy, gray(0.35)))
        if k == 'ray':
            sv.add('<rect x="%d" y="%d" width="140" height="44" rx="22" fill="%s"/>' % (cx - 70, cy - 22, gray(0.95)))
            sv.add('<rect x="%d" y="%d" width="110" height="20" rx="10" fill="%s"/>' % (cx - 55, cy - 10, gray(0.35)))
        if k == 'eyer':
            vessel(sv, [(cx, cy + 70), (cx, cy + 10)], 28, gray(0.95))
            vessel(sv, [(cx, cy + 10), (cx - 40, cy - 25), (cx - 75, cy - 30)], 20, gray(0.95))
            vessel(sv, [(cx, cy + 10), (cx + 40, cy - 25), (cx + 75, cy - 30)], 20, gray(0.95))
            sv.add('<path d="%s" fill="%s"/>' % (smooth([(cx - 45, cy - 22), (cx, cy + 4), (cx + 45, cy - 22), (cx + 40, cy - 12), (cx, cy + 16), (cx - 40, cy - 12)], close=True), gray(0.35)))
        sv.add(text(cx, y + 195, t, 16, YEL, 'middle', 700))
        sv.add(text(cx, y + 218, s, 13, INK, 'middle'))
    # sağ: RV/LV oranı
    panel(sv, 410, 60, 370, 490)
    sv.add(text(595, 88, 'Sağ ventrikül yüklenmesi', 15, MUTED, 'middle'))
    cx, cy = 595, 250
    sv.add('<ellipse cx="%d" cy="%d" rx="150" ry="120" fill="%s"/>' % (cx, cy, gray(0.42)))
    sv.add('<path d="%s" fill="%s"/>' % (smooth([(cx - 125, cy - 30), (cx - 40, cy - 85), (cx + 10, cy - 40), (cx - 10, cy + 60), (cx - 90, cy + 75), (cx - 135, cy + 20)], close=True), gray(0.9)))
    sv.add('<path d="%s" fill="%s"/>' % (smooth([(cx + 20, cy - 35), (cx + 80, cy - 50), (cx + 120, cy), (cx + 85, cy + 50), (cx + 30, cy + 40)], close=True), gray(0.8)))
    sv.add(caliper(cx - 130, cy + 5, cx + 2, cy + 5, 'RV', YEL, -1))
    sv.add(caliper(cx + 25, cy + 5, cx + 118, cy + 5, 'LV', YEL, -1))
    sv.add(callout(700, 410, cx + 6, cy - 20, None, INK, 14, rows=['Septum sola', 'bombeleşir']))
    sv.add(lines(430, 420, ['RV/LV çap oranı ≥ 1,0:', 'sağ ventrikül disfonksiyonu.', 'Ek ipuçları: VCİ ve hepatik', 'venlere kontrast reflüsü,', 'PA çapı > 29 mm.'], 15, INK))
    sv.add(lines(30, 570, ['Akut trombüs damarı genişletir, merkezde ya da ortada durur; kronik trombüs duvara yapışık, kalsifik, ağ şeklindedir.'], 14, MUTED))
    save(sv, 'bt-anjiyo-pe')


def build(out):
    global OUT
    OUT = out
    hu(); fazlar(); kanamalar(); aspects(); arkus_mca(); willis(); aort_dallar(); mezenterik(); diseksiyon(); pe()
