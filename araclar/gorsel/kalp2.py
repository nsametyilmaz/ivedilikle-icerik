# Kardiyak POCUS genişletmesi: kısa eksen düzeyleri, apikal 5 boşluk, LVOT VTI, TAPSE, MAPSE, 60/60, EF yöntemleri.
from svgkit import *

OUT = None
PANEL = '#1C2227'
EDGE = '#2C353D'


def save(sv, name):
    sv.save(os.path.join(OUT, name + '.svg'))


def ph(sv, seed=71, marker='right'):
    s = Screen(sv, 'phased', seed=seed, marker=marker)
    s.tissue(s.band(10, 70), 0.5)
    s.bright(smooth([s.P(64, a) for a in range(-44, 45, 6)]), 3, 0.75)
    s.tissue(s.band(70, 520), 0.26)
    return s


def mini(sv, cx, top, r1, seed=81, ang=40):
    """Küçük sektör ekran; kalp şekilleri tam boy (tepe 400,84; r 500) koordinatlarla çizilir ve s.xf ile küçültülür."""
    s = Screen(sv, 'convex', cx=cx, top=top, r0=8, r1=r1, ang=ang, seed=seed, marker='right')
    s.tissue(s.band(0, 40 * r1 / 500), 0.5)
    s.tissue(s.band(40 * r1 / 500, r1 + 10), 0.26)
    k = r1 / 500.0
    s.xf = 'translate(%.1f %.1f) scale(%.4f) translate(-400 -84)' % (cx, top, k)
    s.k = k
    return s


def mp(s, x, y):
    """Tam boy kalp koordinatını küçük ekrana çevirir."""
    return s.cx + (x - 400) * s.k, s.top + (y - 84) * s.k


def panel(sv, x, y, w, h, title=None):
    sv.add('<rect x="%d" y="%d" width="%d" height="%d" rx="14" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, w, h, PANEL, EDGE))
    if title:
        sv.add(text(x + 16, y + 30, title, 18, INK, weight=600))


def rows_box(sv, x, y, rows, size=18, lh=26, col=INK):
    """rows: (metin, renk) ya da metin."""
    for i, r in enumerate(rows):
        t, c = (r if isinstance(r, tuple) else (r, col))
        sv.add(text(x, y + i * lh, t, size, c))


# ---------------------------------------------------------------- kalp şekilleri (tam boy koordinat)
def a4c_shapes(s, five=False, gate=None, lv=None):
    s.tissue(smooth([(400, 130), (560, 260), (620, 420), (560, 540), (240, 540), (180, 420), (240, 260)], close=True), 0.46)
    s.fluid(smooth([(390, 180), (370, 270), (366, 366), (260, 372), (270, 290), (320, 220)], close=True))  # SV
    s.fluid(smooth(lv or [(418, 156), (500, 230), (560, 370), (420, 372), (412, 260)], close=True))  # SoV
    s.fluid(ellipse(300, 452, 74, 58, 0))  # SAğA
    if five:
        s.fluid(ellipse(520, 470, 62, 50, 0))  # SoA (yana itilmiş)
        s.fluid('M404 360 L452 360 L462 430 Q470 470 452 500 L404 500 Q388 470 396 430 Z')  # LVOT + aort kökü
        s.bright('M404 432 L428 448 M458 432 L434 448', 3, 0.92)  # aort kapağı
        s.bright('M456 384 L480 400 M560 384 L530 400', 3, 0.9)  # mitral
    else:
        s.fluid(ellipse(495, 452, 74, 58, 0))  # SoA
        s.tissue('M392 390 L420 390 L420 520 L392 520 Z', 0.5)
        s.bright('M430 384 L456 400 M560 384 L530 400', 3, 0.9)
    s.bright('M300 384 L330 400 M366 384 L340 400', 3, 0.9)  # triküspit


def psla_shapes(s):
    s.tissue(smooth([(170, 180), (420, 150), (650, 180), (700, 300), (660, 420), (520, 440), (330, 420), (200, 360), (150, 260)], close=True), 0.45)
    s.fluid(smooth([(220, 190), (420, 168), (600, 190), (560, 224), (420, 214), (250, 232)], close=True))
    s.fluid(smooth([(200, 300), (300, 262), (420, 262), (500, 286), (470, 336), (380, 352), (260, 340)], close=True))
    s.fluid(smooth([(520, 236), (600, 228), (690, 230), (690, 282), (600, 286), (520, 284)], close=True))
    s.bright('M560 238 L590 258 M560 282 L590 262', 3, 0.85)
    s.fluid(ellipse(590, 352, 70, 46, 0))
    s.bright('M520 290 Q470 300 430 318', 3.5, 0.92)
    s.bright('M540 392 Q500 380 470 352', 3.5, 0.92)
    s.fluid(ellipse(500, 452, 24, 18, 0))
    s.bright('M170 372 Q330 446 472 438', 5, 0.95)


def mline(s, x0, y0, x1, y1, col=YEL, dash='8 6'):
    """Ekranda M mod / Doppler çizgisi (ekran koordinatı)."""
    s.put('top', '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.5" stroke-dasharray="%s"/>' % (x0, y0, x1, y1, col, dash))


def gate_mark(sv, x, y, ang_deg, col=YEL, w=12):
    """PW Doppler örnek kapısı: ışına dik iki kısa çizgi (=)."""
    a = math.radians(ang_deg)
    ux, uy = math.sin(a), math.cos(a)        # ışın yönü
    nx, ny = -uy, ux
    o = ''
    for d in (-6, 6):
        cx, cy = x + ux * d, y + uy * d
        o += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3"/>' % (cx - nx * w, cy - ny * w, cx + nx * w, cy + ny * w, col)
    sv.add(o)


# ---------------------------------------------------------------- spektral / M mod paneli
def trace_panel(sv, x, y, w, h, label=None):
    sv.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" stroke="#3A444D" stroke-width="2"/>' % (x, y, w, h, gray(0.06)))
    if label:
        sv.add(text(x + 10, y + 24, label, 16, MUTED))


def envelope(pts, base, fill=0.45, edge=0.9):
    """Taban çizgisinden aşağı spektral zarf."""
    d = smooth(pts)
    area = 'M%.1f %.1f ' % (pts[0][0], base) + d.replace('M', 'L', 1) + ' L%.1f %.1f Z' % (pts[-1][0], base)
    return ('<path d="%s" fill="%s" opacity=".85"/>' % (area, gray(fill)) +
            '<path d="%s" fill="none" stroke="%s" stroke-width="2.5"/>' % (d, gray(edge)))


def speckle(x, y, w, h, n=160, seed=3, g=0.7):
    import random
    r = random.Random(seed)
    return ''.join('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" opacity="%.2f"/>' % (x + r.random() * w, y + r.random() * h, 0.6 + r.random() * 1.2, gray(g), 0.15 + r.random() * 0.35) for _ in range(n))


# ================================================================ KISA EKSEN DÜZEYLERİ
def pssa_duzeyler():
    sv = Svg(); T = 'Kısa eksen: tabandan apekse 5 düzey'
    badge(sv, 'genel', T)
    # üstte uzun eksen şeması (PSLA yönü: apeks solda, aort sağda)
    g = ''
    g += '<path d="M120 236 Q150 160 300 150 Q470 140 560 176 L560 300 Q470 330 300 324 Q150 318 120 236 Z" fill="#3A2F33" stroke="#B07C86" stroke-width="3"/>'  # SoV
    g += '<path d="M150 236 Q170 180 300 176 Q450 170 540 196 L540 284 Q450 302 300 298 Q180 294 150 236 Z" fill="#1A1416"/>'
    g += '<path d="M190 150 Q330 104 520 128 L600 150 L560 176 Q470 140 300 150 Q220 154 190 150 Z" fill="#3A2F33" stroke="#B07C86" stroke-width="2"/>'  # SV önde
    g += '<path d="M560 186 L720 178 L720 232 L560 240 Z" fill="#2B1C20" stroke="#B07C86" stroke-width="2"/>'  # aort
    g += '<path d="M600 150 Q650 120 720 120 L720 150 Q660 150 620 166 Z" fill="#2B1C20" stroke="#B07C86" stroke-width="2"/>'  # RVOT-PA
    g += '<ellipse cx="640" cy="290" rx="70" ry="42" fill="#2B1C20" stroke="#B07C86" stroke-width="2"/>'  # SoA
    g += '<path d="M540 230 Q500 246 470 262 M546 280 Q510 272 488 262" stroke="#E9E6DF" stroke-width="3" fill="none"/>'  # mitral
    g += '<ellipse cx="330" cy="282" rx="22" ry="12" fill="#5A3D44"/><ellipse cx="370" cy="190" rx="20" ry="11" fill="#5A3D44"/>'  # papiller
    sv.add(g)
    sv.add(text(690, 206, 'Aort', 15, MUTED, 'middle') + text(690, 112, 'PA', 15, MUTED, 'middle') + text(640, 296, 'Sol atriyum', 15, MUTED, 'middle') + text(118, 300, 'Apeks', 15, MUTED, 'end'))
    cuts = [(668, '1', 'Pulmoner arter'), (590, '2', 'Aort kapağı'), (470, '3', 'Mitral'), (340, '4', 'Papiller kas'), (200, '5', 'Apeks')]
    for x, n, lab in cuts:
        sv.add('<line x1="%d" y1="86" x2="%d" y2="350" stroke="%s" stroke-width="2.5" stroke-dasharray="7 6"/>' % (x, x, YEL))
        sv.add(numbered(x, 76, n))
    sv.add(text(400, 378, 'Prob yerinde kalır; ışını sağ omuzdan (taban) sol kalçaya (apeks) doğru yelpazele', 17, TEAL, 'middle'))
    # altta küçük simgeler
    xs = [88, 244, 400, 556, 712]
    for i, (x, (cx_, n, lab)) in enumerate(zip(xs, cuts)):
        y = 474
        o = ''
        if i == 0:   # PA dallanması
            o += '<circle cx="%d" cy="%d" r="22" fill="#2B1C20" stroke="#B07C86" stroke-width="2"/>' % (x - 18, y + 12)
            o += '<path d="M%d %d L%d %d L%d %d M%d %d L%d %d" stroke="#B07C86" stroke-width="12" stroke-linecap="round" fill="none"/>' % (x + 10, y - 50, x + 22, y - 6, x - 10, y + 44, x + 22, y - 6, x + 46, y + 40)
            o += '<path d="M%d %d L%d %d L%d %d M%d %d L%d %d" stroke="#1A1416" stroke-width="6" stroke-linecap="round" fill="none"/>' % (x + 10, y - 50, x + 22, y - 6, x - 10, y + 44, x + 22, y - 6, x + 46, y + 40)
        elif i == 1:  # Mercedes
            o += '<path d="M%d %d A62 62 0 0 1 %d %d" stroke="#B07C86" stroke-width="14" fill="none"/>' % (x - 58, y + 8, x + 52, y - 26)
            o += '<circle cx="%d" cy="%d" r="28" fill="#2B1C20" stroke="#B07C86" stroke-width="2"/>' % (x, y + 10)
            o += '<path d="M%d %d L%d %d M%d %d L%d %d M%d %d L%d %d" stroke="#E9E6DF" stroke-width="2.5"/>' % (x, y + 10, x, y - 16, x, y + 10, x - 22, y + 24, x, y + 10, x + 22, y + 24)
        else:
            r = [54, 50, 34][i - 2]
            o += '<path d="M%d %d A%d %d 0 0 0 %d %d" stroke="#5A3D44" stroke-width="16" fill="none"/>' % (x - r - 4, y - 30, r + 30, r + 30, x - r - 4, y + 40) if i < 4 else ''
            o += '<circle cx="%d" cy="%d" r="%d" fill="#1A1416" stroke="#B07C86" stroke-width="%d"/>' % (x + 10, y + 4, r, 10 if i < 4 else 16)
            if i == 2:
                o += '<path d="M%d %d Q%d %d %d %d M%d %d Q%d %d %d %d" stroke="#E9E6DF" stroke-width="3" fill="none"/>' % (x - 24, y - 6, x + 10, y - 30, x + 44, y - 6, x - 22, y + 16, x + 10, y + 36, x + 42, y + 16)
            if i == 3:
                o += '<circle cx="%d" cy="%d" r="9" fill="#5A3D44"/><circle cx="%d" cy="%d" r="9" fill="#5A3D44"/>' % (x + 34, y + 30, x + 40, y - 18)
        sv.add(o)
        sv.add(numbered(x - 60, y - 52, n))
        sv.add(text(x, 560, lab, 16, INK, 'middle', 600))
    sv.add(text(400, 590, 'Her düzeyde sol ventrikül yuvarlak görünmeli; oval görüntü eğik kesittir', 16, MUTED, 'middle'))
    save(sv, 'kardiyak-pssa-duzeyler')


def pssa_aort():
    sv = Svg(); T = 'Kısa eksen: aort kapağı düzeyi'
    badge(sv, 'normal', T)
    s = ph(sv, 73)
    s.tissue(smooth([(170, 260), (300, 170), (520, 170), (640, 280), (600, 470), (400, 540), (200, 470)], close=True), 0.44)
    # RVOT aortun önünde soldan sağa kıvrılır
    s.fluid('M210 360 Q230 230 360 200 Q470 184 560 236 L520 284 Q450 246 380 250 Q290 262 270 370 Z')
    s.bright('M552 240 L538 258 M526 280 L540 262', 3.5, 0.95)  # pulmoner kapak
    s.fluid('M560 236 Q610 260 630 330 L590 344 Q574 300 520 284 Z')  # PA başlangıcı
    # aort ve Mercedes
    s.fluid(ellipse(400, 340, 56, 54, 0))
    s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (ellipse(400, 340, 58, 56, 0), gray(0.75)))
    s.bright('M400 340 L400 288 M400 340 L354 368 M400 340 L446 368', 3, 0.95)
    s.fluid(ellipse(430, 470, 110, 46, 0))   # SoA
    s.fluid(ellipse(250, 430, 62, 56, 0))    # SAğA
    s.bright('M262 372 L292 392 M232 378 L262 392', 3, 0.9)  # triküspit
    s.render()
    sv.add(callout(700, 150, 470, 340, None, rows=['Aort kapağı:', '3 yaprakçık,', '"Mercedes" işareti'], size=18))
    sv.add(callout(130, 170, 300, 222, None, rows=['Sağ ventrikül çıkış', 'yolu (RVOT): aortu', 'önden sarar'], size=18))
    sv.add(callout(720, 300, 540, 258, 'Pulmoner kapak', size=18))
    sv.add(callout(720, 500, 500, 470, 'Sol atriyum', size=18))
    sv.add(callout(110, 470, 240, 440, 'Sağ atriyum', size=18))
    sv.add(callout(110, 380, 262, 384, 'Triküspit', MUTED, size=17))
    hint(sv, 'Işın tabana, sağ omza doğru', T)
    save(sv, 'kardiyak-pssa-aort')


def pssa_pulmoner():
    sv = Svg(); T = 'Kısa eksen: pulmoner arter'
    badge(sv, 'normal', T)
    s = ph(sv, 75)
    s.tissue(smooth([(200, 240), (360, 170), (560, 190), (660, 330), (620, 520), (300, 540), (190, 420)], close=True), 0.44)
    s.fluid(ellipse(330, 350, 52, 50, 0))   # aort (kesit)
    s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (ellipse(330, 350, 54, 52, 0), gray(0.7)))
    s.fluid('M300 250 Q380 196 470 214 L456 262 Q392 252 340 290 Z')   # RVOT
    s.bright('M462 214 L450 244 M480 242 L452 250', 3, 0.9)  # pulmoner kapak
    s.fluid('M466 216 Q520 232 540 300 L560 370 L500 380 L480 300 Q470 270 452 262 Z')  # ana PA
    s.fluid('M500 372 Q440 410 380 440 L396 470 Q460 440 520 400 Z')  # sağ PA (aortun arkasına)
    s.fluid('M540 360 Q600 400 640 460 L612 476 Q580 420 520 392 Z')  # sol PA
    s.render()
    # PW kapısı RVOT'ta, pulmoner kapağın hemen proksimalinde
    gx, gy = 430, 236
    ang = math.degrees(math.atan2(gx - 400, gy - 84))
    sv.add('<line x1="400" y1="84" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2" stroke-dasharray="6 6"/>' % (gx + (gx - 400) * 0.25, gy + (gy - 84) * 0.25, YEL))
    gate_mark(sv, gx, gy, ang)
    sv.add(callout(130, 150, gx - 10, gy, None, YEL, rows=['PW kapısı: RVOT,', 'pulmoner kapağın', 'hemen proksimali'], size=18))
    sv.add(callout(720, 200, 520, 300, None, rows=['Ana pulmoner', 'arter'], size=18))
    sv.add(callout(130, 520, 400, 452, 'Sağ PA', size=18))
    sv.add(callout(720, 500, 620, 450, 'Sol PA', size=18))
    sv.add(callout(130, 340, 290, 350, 'Aort', MUTED, size=18))
    sv.add(text(400, 594, 'Ana PA ve dallanması "pantolon" gibi · 60/60 için AT buradan', 16, YEL, 'middle'))
    hint(sv, 'Aort düzeyinden ışını biraz daha yukarı', T)
    save(sv, 'kardiyak-pssa-pulmoner')


def pssa_mitral():
    sv = Svg(); T = 'Kısa eksen: mitral düzeyi'
    badge(sv, 'normal', T)
    s = ph(sv, 77)
    cx, cy = 450, 340
    s.tissue(ellipse(cx, cy, 128, 120, 0), 0.47)
    s.tissue(smooth([(290, 230), (380, 196), (410, 250), (360, 330), (330, 430), (282, 404), (262, 320)], close=True), 0.47)
    s.fluid(smooth([(300, 240), (372, 214), (370, 262), (338, 324), (322, 404), (292, 386), (278, 320)], close=True))
    s.fluid(ellipse(cx, cy, 92, 86, 0))
    s.bright('M378 318 Q450 262 528 314', 5, 0.95)   # ön yaprakçık
    s.bright('M384 372 Q450 414 522 368', 5, 0.95)   # arka yaprakçık
    s.bright(smooth([ell_pt(cx, cy, 132, 124, 0, t) for t in range(-60, 241, 10)]), 4, 0.9)
    s.render()
    sv.add(callout(720, 220, 470, 290, None, rows=['Ön mitral', 'yaprakçık'], size=18))
    sv.add(callout(720, 470, 470, 404, None, rows=['Arka mitral', 'yaprakçık'], size=18))
    sv.add(callout(130, 220, 330, 260, 'Sağ ventrikül', size=18))
    sv.add(text(450, 344, '"Balık ağzı"', 18, YEL, 'middle', 600))
    sv.add(text(400, 594, 'Diyastolde açılıp sistolde kapanan balık ağzı', 16, MUTED, 'middle'))
    hint(sv, 'Papiller düzeyinin biraz tabanı', T)
    save(sv, 'kardiyak-pssa-mitral')


def pssa_apeks():
    sv = Svg(); T = 'Kısa eksen: apeks düzeyi'
    badge(sv, 'normal', T)
    s = ph(sv, 79)
    cx, cy = 430, 330
    s.tissue(ellipse(cx, cy, 98, 92, 0), 0.5)
    s.fluid(ellipse(cx, cy, 46, 42, 0))
    s.bright(smooth([ell_pt(cx, cy, 102, 96, 0, t) for t in range(-60, 241, 10)]), 4, 0.9)
    s.render()
    sv.add(callout(700, 230, cx + 30, cy - 20, None, rows=['Küçük sol ventrikül', 'kavitesi; papiller', 'kas yok'], size=18))
    sv.add(callout(130, 260, cx - 80, cy - 40, None, rows=['Kalın görünen', 'apikal duvar'], size=18))
    sv.add(text(400, 594, 'Apikal segmentler (LAD alanı) ve apikal trombüs', 16, MUTED, 'middle'))
    hint(sv, 'Prob bir aralık aşağı ve laterale', T)
    save(sv, 'kardiyak-pssa-apeks')


# ================================================================ APİKAL 5 BOŞLUK
def a5c():
    sv = Svg(); T = 'Apikal beş boşluk'
    badge(sv, 'normal', T)
    s = ph(sv, 83)
    a4c_shapes(s, five=True)
    s.render()
    gx, gy = 428, 412
    sv.add('<line x1="400" y1="84" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2" stroke-dasharray="6 6"/>' % (gx + 6, gy + 120, YEL))
    gate_mark(sv, gx, gy, math.degrees(math.atan2(gx - 400, gy - 84)))
    sv.add(callout(700, 450, 450, 440, None, rows=['Aort kapağı ve', 'kökü: "5. boşluk"'], size=18))
    sv.add(callout(130, 240, 412, gy, None, YEL, rows=['PW kapısı: LVOT,', 'kapağın 0,5 cm', 'proksimali'], size=18))
    sv.add(callout(700, 250, 500, 300, 'Sol ventrikül', size=18))
    sv.add(callout(130, 480, 260, 452, 'Sağ atriyum', size=18))
    sv.add(callout(700, 540, 560, 490, 'Sol atriyum', size=18))
    sv.add(text(400, 594, 'Dört boşluktan ışını hafif öne eğ: LVOT ve aort kapağı açılır', 16, TEAL, 'middle'))
    save(sv, 'kardiyak-a5c')


# ================================================================ LVOT ÇAPI
def lvot_cap():
    sv = Svg(); T = 'LVOT çapı (parasternal uzun eksen)'
    badge(sv, 'olcum', T)
    s = Screen(sv, 'convex', cx=400, top=84, r0=12, r1=500, ang=40, seed=85, marker='right')
    s.tissue(s.band(10, 70), 0.5)
    s.tissue(s.band(70, 520), 0.26)
    # büyütülmüş: aort kökü ve LVOT ortada
    s.xf = 'translate(400 330) scale(1.45) translate(-560 -262)'
    psla_shapes(s)
    s.xf = None
    s.render()
    def Z(x, y):
        return 400 + (x - 560) * 1.45, 330 + (y - 262) * 1.45
    x1, y1 = Z(528, 238); x2, y2 = Z(528, 286)
    sv.add(caliper(x1, y1, x2, y2, None, YEL))
    sv.add(callout(150, 150, x1, y1 + 4, None, YEL, rows=['Mezosistolde, aort', 'kapağı tutunma', 'yerinde, içten içe'], size=18))
    sv.add(callout(720, 150, *Z(640, 258), None, rows=['Aort kökü', '(kapak açık)'], size=18))
    sv.add(callout(150, 480, *Z(460, 300), 'Sol ventrikül', size=18))
    sv.add(callout(720, 470, *Z(600, 350), 'Sol atriyum', size=18))
    sv.add(text(400, 586, 'Normal ≈ 1,8-2,2 cm · 1-2 mm çap hatası = atım hacminde %10-20 hata', 16, YEL, 'middle'))
    hint(sv, 'Büyütülmüş görüntü (zoom)', T)
    save(sv, 'kardiyak-lvot-cap')


# ================================================================ LVOT VTI
def lvot_vti():
    sv = Svg(); T = 'Atım hacmi: LVOT VTI'
    badge(sv, 'olcum', T)
    s = mini(sv, 200, 64, 230, 87)
    a4c_shapes(s, five=True)
    s.render()
    gx, gy = mp(s, 428, 412)
    sv.add('<line x1="200" y1="64" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2" stroke-dasharray="5 5"/>' % (gx + 3, gy + 50, YEL))
    gate_mark(sv, gx, gy, math.degrees(math.atan2(gx - 200, gy - 64)), w=8)
    sv.add(text(200, 316, 'Apikal 5 boşluk, PW', 15, MUTED, 'middle'))
    panel(sv, 380, 66, 404, 238)
    rows_box(sv, 398, 100, [('Atım hacmi = LVOT alanı × VTI', YEL),
                             'LVOT alanı = 0,785 × çap²',
                             'Kalp debisi = atım hacmi × nabız',
                             ('Normal VTI ≈ 18-22 cm', GREEN),
                             ('< 15 cm: düşük debi, kötü prognoz', RED),
                             'Pasif bacak kaldırma ile VTI artışı',
                             ('> %10-15: sıvıya yanıt', TEAL)], 18, 30)
    # spektral
    x, y, w, h = 30, 334, 740, 220
    trace_panel(sv, x, y, w, h)
    base = y + 34
    sv.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (x, base, x + w, base, gray(0.6)))
    for k, v in enumerate((0, 50, 100)):
        yy = base + v * 1.6
        sv.add(text(x + w - 8, yy + 5, ('%d' % v) if v else '0', 14, MUTED, 'end'))
    sv.add(text(x + w - 8, y + h - 8, 'cm/sn', 14, MUTED, 'end'))
    for b in range(3):
        o = x + 30 + b * 230
        pts = [(o, base), (o + 20, base + 60), (o + 44, base + 128), (o + 70, base + 136), (o + 120, base + 104), (o + 170, base + 34), (o + 190, base)]
        sv.add(speckle(o, base, 190, 150, 70, b + 5))
        sv.add(envelope(pts, base))
        if b == 1:
            sv.add('<path d="%s" fill="none" stroke="%s" stroke-width="3.5"/>' % (smooth(pts), YEL))
            sv.add(text(o + 95, base + 172, 'VTI = zarfın altındaki alan (cm)', 17, YEL, 'middle', 600))
    sv.add(text(x + 10, y + 22, 'Akım probdan uzaklaşır: taban çizgisinin altında', 14, MUTED))
    save(sv, 'kardiyak-lvot-vti')


# ================================================================ TAPSE / MAPSE
def annulus(name, title, side, amp_n, amp_txt, rows, seed):
    sv = Svg()
    badge(sv, 'olcum', title)
    s = mini(sv, 200, 64, 230, seed)
    a4c_shapes(s)
    s.render()
    # M mod imleci anulustan geçer
    ax, ay = (262, 392) if side == 'tri' else (556, 392)
    X, Y = mp(s, ax, ay)
    ex, ey = 200 + (X - 200) * 1.25, 64 + (Y - 64) * 1.25
    sv.add('<line x1="200" y1="64" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.5" stroke-dasharray="5 5"/>' % (ex, ey, YEL))
    sv.add('<circle cx="%.1f" cy="%.1f" r="6" fill="%s"/>' % (X, Y, YEL))
    sv.add(text(200, 316, 'A4C, M mod: imleç lateral ' + ('triküspit' if side == 'tri' else 'mitral') + ' anulusta', 15, MUTED, 'middle'))
    panel(sv, 400, 66, 384, 238)
    rows_box(sv, 418, 102, rows, 18, 30)
    # M mod izi
    x, y, w, h = 30, 334, 740, 220
    trace_panel(sv, x, y, w, h)
    sv.add('<text x="%d" y="%d" font-size="14" fill="%s" %s>apeks ↑</text>' % (x + 8, y + 20, MUTED, FONT))
    for band_y, g, th in ((y + 40, 0.3, 14), (y + 180, 0.35, 18)):
        sv.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="%d"/>' % (x, band_y, x + w, band_y, gray(g), th))
    lo, hi = y + 150, y + 150 - amp_n
    pts = []
    per = 200
    for i in range(0, w - 10, 4):
        t = (i % per) / per
        if t < 0.38:
            v = 0.5 - 0.5 * math.cos(t / 0.38 * math.pi)       # sistol: anulus apekse
        elif t < 0.6:
            v = 0.5 + 0.5 * math.cos((t - 0.38) / 0.22 * math.pi)
        elif t < 0.8:
            v = 0.0
        else:
            v = 0.18 * math.sin((t - 0.8) / 0.2 * math.pi)    # atriyal
        pts.append((x + 10 + i, lo - v * amp_n))
    sv.add('<path d="%s" fill="none" stroke="%s" stroke-width="12" stroke-linecap="round" opacity=".55"/>' % (smooth(pts), gray(0.8)))
    sv.add('<path d="%s" fill="none" stroke="%s" stroke-width="4"/>' % (smooth(pts), gray(0.95)))
    cx_ = x + 10 + per + int(per * 0.38)
    sv.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.5" stroke-dasharray="4 4"/>' % (x + 10 + per - 20, lo, cx_ + 40, lo, YEL))
    sv.add(caliper(cx_, lo, cx_, hi, None, YEL))
    sv.add(text(cx_ + 14, (lo + hi) / 2 + 6, amp_txt, 20, YEL, weight=700))
    sv.add(text(x + 10 + per + 30, lo + 26, 'diyastol sonu', 14, MUTED))
    sv.add(text(cx_ + 34, hi + 4, 'sistol sonu', 14, MUTED))
    sv.add(text(x + w - 10, y + h - 8, 'zaman →', 14, MUTED, 'end'))
    save(sv, name)


def tapse():
    annulus('kardiyak-tapse', 'TAPSE: sağ ventrikül sistolik işlevi', 'tri', 92, 'TAPSE',
            [('Taban (diyastol sonu) → tepe (sistol)', INK),
             ('Normal ≥ 17 mm', GREEN),
             ('< 17 mm: sağ ventrikül işlevi bozuk', RED),
             ('PE\'de < 16 mm: sağ ventrikül', RED),
             ('disfonksiyonu (ESC 2019)', RED),
             ('İmleci anulusa hizala;', MUTED),
             ('açı ölçümü küçültür', MUTED)], 89)


def mapse():
    annulus('kardiyak-mapse', 'MAPSE: sol ventrikül uzun eksen işlevi', 'mit', 70, 'MAPSE',
            [('Lateral mitral anulus hareketi', INK),
             ('≥ 10 mm: EF büyük olasılıkla normal', GREEN),
             ('< 8 mm: EF < %50 düşündürür', RED),
             ('Septal anulus daha az hareket eder', MUTED),
             ('Bölgesel hareket bozukluğunda', MUTED),
             ('lateral ve septali birlikte ölç', MUTED)], 91)


# ================================================================ 60/60
def sixty():
    sv = Svg(); T = '60/60 işareti'
    badge(sv, 'olcum', T)
    hint(sv, 'Akut PE lehine', T)
    # sol panel: RVOT PW
    x, y, w, h = 24, 66, 368, 300
    trace_panel(sv, x, y, w, h, 'RVOT, PW (kısa eksen)')
    base = y + 54
    sv.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (x, base, x + w, base, gray(0.6)))
    for b in range(2):
        o = x + 24 + b * 176
        pts = [(o, base), (o + 14, base + 130), (o + 26, base + 150), (o + 44, base + 96), (o + 62, base + 120), (o + 88, base + 110), (o + 118, base + 40), (o + 132, base)]
        sv.add(speckle(o, base, 132, 150, 50, b + 11))
        sv.add(envelope(pts, base))
    o = x + 24 + 176
    sv.add(caliper(o, base + 172, o + 26, base + 172, None, YEL))
    sv.add(text(o + 13, base + 200, 'AT', 18, YEL, 'middle', 700))
    sv.add(callout(x + 262, base + 172, o + 44, base + 98, None, RED, rows=['Orta sistolik', 'çentik'], size=15))
    sv.add(text(x + 14, y + h - 14, 'Akselerasyon zamanı (AT) < 60 ms', 17, YEL, weight=600))
    # sağ panel: TR CW
    x2 = 408
    trace_panel(sv, x2, y, w, h, 'Triküspit yetersizliği, CW (4 boşluk)')
    base2 = y + 50
    sv.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (x2, base2, x2 + w, base2, gray(0.6)))
    for b in range(2):
        o = x2 + 30 + b * 170
        pts = [(o, base2), (o + 10, base2 + 70), (o + 40, base2 + 160), (o + 70, base2 + 178), (o + 100, base2 + 160), (o + 128, base2 + 70), (o + 138, base2)]
        sv.add(speckle(o, base2, 138, 178, 60, b + 21))
        sv.add(envelope(pts, base2))
    o = x2 + 30 + 170
    sv.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2" stroke-dasharray="5 4"/>' % (o + 20, base2 + 178, o + 160, base2 + 178, YEL))
    sv.add(text(o + 160, base2 + 172, 'v = 3,5 m/sn', 16, YEL, 'end'))
    sv.add(text(x2 + 14, y + h - 14, 'Gradyan = 4v² ≈ 49 mmHg (< 60)', 17, YEL, weight=600))
    # alt açıklama
    panel(sv, 24, 384, 752, 200)
    rows_box(sv, 44, 418, [('İkisi birlikte: AT < 60 ms ve TR gradyanı < 60 mmHg', YEL),
                            ('Akut PE: sağ ventrikül ani yükü karşılayamaz, yüksek basınç üretemez.', INK),
                            ('Kronik pulmoner hipertansiyonda gradyan genellikle > 60 mmHg.', INK),
                            ('Özgüllük yüksek, duyarlılık düşük: yokluğu PE\'yi dışlamaz.', MUTED),
                            ('Sistolik PA basıncı ≈ 4v² + sağ atriyum basıncı (VCİ\'den tahmin)', MUTED)], 18, 32)
    save(sv, 'kardiyak-6060')


# ================================================================ EF
def ef_goz():
    sv = Svg(); T = 'EF göz kararı (kısa eksen)'
    badge(sv, 'olcum', T)
    hint(sv, 'Dış halka diyastol, dolu daire sistol', T)
    cats = [('Hiperdinamik', '> %70', 0.55, YEL, 'Kavite neredeyse kapanır'),
            ('Normal', '%50-70', 0.38, GREEN, 'Belirgin kalınlaşma'),
            ('Orta düşük', '%30-50', 0.2, '#F2A65A', 'Azalmış kasılma'),
            ('Ağır düşük', '< %30', 0.08, RED, 'Neredeyse hareketsiz')]
    for i, (n, ef, fs, col, note) in enumerate(cats):
        cx = 104 + i * 197
        cy = 250
        rd = 66
        rs = rd * (1 - fs)
        wall_d = 16
        wall_s = wall_d * (1 + fs * 1.6)
        sv.add('<circle cx="%d" cy="%d" r="%.1f" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6 5"/>' % (cx, cy, rd + wall_d / 2, MUTED))
        sv.add('<circle cx="%d" cy="%d" r="%.1f" fill="%s" stroke="%s" stroke-width="%.1f"/>' % (cx, cy, rs, gray(0.04), gray(0.5), wall_s))
        sv.add('<circle cx="%d" cy="%d" r="%.1f" fill="none" stroke="%s" stroke-width="2"/>' % (cx, cy, rs + wall_s / 2, gray(0.8)))
        sv.add(text(cx, 380, n, 21, col, 'middle', 700))
        sv.add(text(cx, 410, 'EF ' + ef, 19, INK, 'middle'))
        sv.add(text(cx, 438, note, 15, MUTED, 'middle'))
    panel(sv, 24, 466, 752, 120)
    rows_box(sv, 44, 500, [('Bak: endokardın içe hareketi, duvar kalınlaşması, mitralin septuma yaklaşması.', INK),
                            ('En az iki pencereden bak; tek kesitten karar verme.', INK),
                            ('Deneyimli göz kararı, ölçüme yakın sonuç verir; sınır değerlerde ölçümle destekle.', MUTED)], 16, 30)
    save(sv, 'ef-goz-karari')


def ef_fs():
    sv = Svg(); T = 'Fraksiyonel kısalma (M mod)'
    badge(sv, 'olcum', T)
    s = mini(sv, 200, 64, 230, 93)
    psla_shapes(s)
    s.render()
    X1, Y1 = mp(s, 360, 150); X2, Y2 = mp(s, 360, 470)
    sv.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.5" stroke-dasharray="5 5"/>' % (X1, Y1, X2, Y2, YEL))
    sv.add(text(200, 316, 'Uzun eksen, mitral uçları düzeyi', 15, MUTED, 'middle'))
    panel(sv, 400, 66, 384, 238)
    rows_box(sv, 418, 102, [('FS = (DSÇ − SSÇ) / DSÇ', YEL),
                             ('DSÇ: diyastol sonu iç çap', MUTED),
                             ('SSÇ: sistol sonu iç çap', MUTED),
                             ('Normal FS ≈ %25-45', GREEN),
                             ('Teichholz formülü EF\'ye çevirir', INK),
                             ('Bölgesel hareket bozukluğunda', RED),
                             ('ve eğik kesitte yanıltır', RED)], 18, 30)
    x, y, w, h = 30, 334, 740, 220
    trace_panel(sv, x, y, w, h)
    sv.add(text(x + 8, y + 20, 'septum', 14, MUTED))
    sv.add(text(x + 8, y + h - 10, 'arka duvar', 14, MUTED))
    per = 240
    top, bot = [], []
    for i in range(0, w - 10, 4):
        t = (i % per) / per
        v = math.sin(t / 0.42 * math.pi) if t < 0.42 else 0.0
        top.append((x + 10 + i, y + 60 + v * 26))
        bot.append((x + 10 + i, y + 182 - v * 30))
    sv.add('<path d="%s" fill="none" stroke="%s" stroke-width="16" opacity=".7"/>' % (smooth(top), gray(0.7)))
    sv.add('<path d="%s" fill="none" stroke="%s" stroke-width="18" opacity=".7"/>' % (smooth(bot), gray(0.75)))
    xd = x + 10 + per - 6
    xs = x + 10 + per + int(per * 0.21)
    sv.add(caliper(xd, y + 69, xd, y + 172, None, GREEN))
    sv.add(text(xd - 10, y + 128, 'DSÇ', 18, GREEN, 'end', 700))
    sv.add(caliper(xs, y + 95, xs, y + 143, None, YEL))
    sv.add(text(xs + 12, y + 126, 'SSÇ', 18, YEL, weight=700))
    sv.add(text(x + w - 10, y + h - 10, 'zaman →', 14, MUTED, 'end'))
    save(sv, 'ef-fs-mmod')


def ef_simpson():
    sv = Svg(); T = 'Simpson (disk toplama) yöntemi'
    badge(sv, 'olcum', T)
    for i, (lab, shrink) in enumerate((('Diyastol sonu (DSH)', 0.0), ('Sistol sonu (SSH)', 0.3))):
        cx = 200 + i * 400
        s = mini(sv, cx, 70, 300, 95 + i)
        LV = [(418, 156 + 40 * shrink), (470 - 20 * shrink, 200 + 20 * shrink), (520 - 34 * shrink, 280), (552 - 40 * shrink, 370), (420 + 18 * shrink, 372), (414 + 14 * shrink, 290), (414 + 10 * shrink, 220)]
        a4c_shapes(s, lv=LV)
        s.render()
        # sol ventrikül endokard sınırı (tam boy koordinat → mini)
        apex = (418, 160)
        base_l, base_r = (420, 372), (560, 370)
        def lv(t):
            return [(418, 156 + 40 * t), (470 - 20 * t, 200 + 20 * t), (520 - 34 * t, 280), (552 - 40 * t, 370), (420 + 18 * t, 372), (414 + 14 * t, 290), (414 + 10 * t, 220)]
        pts = [mp(s, *p) for p in lv(shrink)]
        sv.add('<path d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (smooth(pts, close=True), YEL))
        ys = [p[1] for p in pts]
        y0, y1 = min(ys) + 8, max(ys) - 2
        xsL = [p[0] for p in pts]
        for k in range(1, 9):
            yy = y0 + (y1 - y0) * k / 9
            # yaklaşık genişlik
            frac = k / 9
            half = (max(xsL) - min(xsL)) / 2 * (0.45 + 0.55 * math.sqrt(frac))
            mx = (max(xsL) + min(xsL)) / 2 + 4
            sv.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.5" opacity=".8"/>' % (mx - half * 0.8, yy, mx + half * 0.8, yy, YEL))
        sv.add(text(cx, 410, lab, 19, INK, 'middle', 600))
    panel(sv, 24, 430, 752, 156)
    rows_box(sv, 44, 464, [('EF = (DSH − SSH) / DSH', YEL),
                            ('Normal EF ≥ %52 (erkek), ≥ %54 (kadın) · ASE/EACVI 2015', GREEN),
                            ('İki düzlem (4 + 2 boşluk) en doğrusu; acilde tek düzlem kabaca yeterli.', INK),
                            ('Apeksi kısaltma (foreshortening) hacmi küçültür, EF\'yi yanıltır.', RED)], 17, 30)
    save(sv, 'ef-simpson')


def build(out):
    global OUT
    OUT = out
    pssa_duzeyler(); pssa_aort(); pssa_pulmoner(); pssa_mitral(); pssa_apeks()
    a5c(); lvot_cap(); lvot_vti(); tapse(); mapse(); sixty()
    ef_goz(); ef_fs(); ef_simpson()
