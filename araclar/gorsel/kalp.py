from svgkit import *
import efast

OUT = None


def save(sv, name):
    sv.save(os.path.join(OUT, name + '.svg'))


def ph(sv, seed=61, marker='right'):
    s = Screen(sv, 'phased', seed=seed, marker=marker)
    s.tissue(s.band(10, 70), 0.5)
    s.bright(smooth([s.P(64, a) for a in range(-44, 45, 6)]), 3, 0.75)
    return s


def hint2(sv, s, title):
    hint(sv, s, title)


# ---------------------------------------------------------------- PSLA
def psla(sv, eff=None, rvcollapse=False, plevral=False):
    """Parasternal uzun eksen (kardiyoloji ayarı: apeks solda, aort sağda)."""
    s = ph(sv)
    s.tissue(s.band(70, 520), 0.26)
    s.xf = 'translate(400 154) scale(0.75 0.8) translate(-400 -84)'
    # kalp kası bloğu
    heart = smooth([(170, 180), (420, 150), (650, 180), (700, 300), (660, 420), (520, 440), (330, 420), (200, 360), (150, 260)], close=True)
    s.tissue(heart, 0.45)
    # SV (önde)
    rv = smooth([(220, 190), (420, 168), (600, 190), (560, 224), (420, 214), (250, 232)], close=True) if not rvcollapse else \
        smooth([(220, 190), (330, 186), (420, 200), (480, 182), (600, 190), (560, 224), (420, 214), (250, 232)], close=True)
    s.fluid(rv)
    # SoV
    s.fluid(smooth([(200, 300), (300, 262), (420, 262), (500, 286), (470, 336), (380, 352), (260, 340)], close=True))
    # aort kökü
    s.fluid(smooth([(520, 236), (600, 228), (690, 230), (690, 282), (600, 286), (520, 284)], close=True))
    s.bright('M560 238 L590 258 M560 282 L590 262', 3, 0.85)  # aort kapağı
    # SoA
    s.fluid(ellipse(590, 352, 70, 46, 0))
    # mitral
    s.bright('M520 290 Q470 300 430 318', 3.5, 0.92)
    s.bright('M540 392 Q500 380 470 352', 3.5, 0.92)
    # inen aorta (AV oluk arkasında)
    s.fluid(ellipse(500, 452, 24, 18, 0))
    s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (ellipse(500, 452, 26, 20, 0), gray(0.8)))
    # perikard (arka)
    if eff:
        s.fluid('M180 380 Q330 440 470 444 L474 432 Q330 424 200 362 Z' if eff == 'small' else 'M160 372 Q330 470 476 468 L470 434 Q330 424 200 360 Z')
        s.bright('M150 384 Q330 486 480 474', 5, 0.95)
        if eff == 'large':
            s.fluid('M220 150 Q420 120 640 150 L600 178 Q420 162 230 182 Z')
    else:
        s.bright('M170 372 Q330 446 472 438', 5, 0.95)
    if plevral:
        s.fluid('M120 470 Q330 560 560 500 Q640 470 700 480 L720 560 Q400 640 110 560 Z')
    s.xf = None
    return s


def tp(x, y):
    return 400 + (x - 400) * 0.75, 154 + (y - 84) * 0.8


def psla_normal():
    sv = Svg(); T = 'Parasternal uzun eksen'
    badge(sv, 'normal', T)
    s = psla(sv); s.render()
    sv.add(callout(420, 130, *tp(420, 196), 'Sağ ventrikül', size=19))
    sv.add(callout(140, 300, *tp(300, 305), 'Sol ventrikül', size=19))
    sv.add(callout(730, 200, *tp(640, 258), 'Aort kökü', size=19))
    sv.add(callout(740, 380, *tp(630, 360), 'Sol atriyum', size=19))
    sv.add(callout(160, 420, *tp(420, 308), 'Mitral kapak', size=19))
    sv.add(callout(720, 520, *tp(520, 456), 'İnen aorta', size=19))
    sv.add(callout(150, 520, *tp(300, 418), None, GREEN, rows=['Perikard', '(sıvı yok)'], size=19))
    hint(sv, 'Kardiyoloji ayarı: ekran işareti sağda', T)
    save(sv, 'kardiyak-psla-normal')


def psla_sivi():
    sv = Svg(); T = 'Perikard sıvısı mı, plevral sıvı mı?'
    badge(sv, 'patoloji', T)
    s = psla(sv, 'small', plevral=True); s.render()
    sv.add(callout(130, 340, *tp(300, 420), None, RED, rows=['Perikard sıvısı:', 'inen aortanın ÖNÜNDE'], size=19))
    sv.add(callout(130, 560, *tp(320, 530), None, YEL, rows=['Plevral sıvı:', 'inen aortanın ARKASINDA'], size=19))
    sv.add(callout(720, 430, *tp(522, 452), 'İnen aorta', size=19))
    sv.add(callout(740, 300, *tp(630, 352), 'Sol atriyum', size=19))
    save(sv, 'kardiyak-psla-perikard-plevra')


def psla_tamponad():
    sv = Svg(); T = 'Tamponad: sağ ventrikül çöküyor'
    badge(sv, 'patoloji', T)
    s = psla(sv, 'large', rvcollapse=True); s.render()
    sv.add(callout(170, 120, *tp(330, 160), None, RED, rows=['Önde ve arkada', 'çevresel sıvı'], size=19))
    sv.add(callout(700, 140, *tp(470, 190), None, RED, rows=['Sağ ventrikül serbest', 'duvarı diyastolde içe çöker'], size=19))
    sv.add(callout(150, 520, *tp(330, 450), 'Arkada sıvı', RED, size=19))
    sv.add(callout(740, 380, *tp(630, 360), 'Sol atriyum', size=19))
    hint(sv, 'Destek: dolgun VCİ', T)
    save(sv, 'kardiyak-tamponad')


# ---------------------------------------------------------------- PSSA
def pssa(sv, dsign=False):
    s = ph(sv, 63)
    s.tissue(s.band(70, 520), 0.26)
    cx, cy = 450, 340
    s.tissue(ellipse(cx, cy, 118, 112, 0), 0.47)  # SoV miyokard
    if dsign:
        # SV büyük, septum düz: D şekli
        s.tissue(smooth([(240, 220), (360, 180), (420, 230), (380, 330), (360, 430), (270, 420), (210, 330)], close=True), 0.47)
        s.fluid(smooth([(250, 230), (350, 200), (380, 240), (346, 330), (330, 410), (275, 400), (228, 330)], close=True))
        s.fluid('M372 266 Q420 244 470 248 Q540 260 556 330 Q550 400 470 420 Q410 420 372 400 Q388 330 372 266 Z')
    else:
        s.tissue(smooth([(300, 230), (380, 200), (400, 250), (360, 320), (330, 420), (290, 400), (270, 320)], close=True), 0.47)
        s.fluid(smooth([(310, 238), (370, 216), (370, 260), (338, 320), (320, 396), (296, 380), (284, 320)], close=True))
        s.fluid(ellipse(cx, cy, 74, 70, 0))
        # papiller kaslar
        s.tissue(ellipse(470, 392, 16, 12, 0), 0.5)
        s.tissue(ellipse(498, 300, 14, 12, 0), 0.5)
    s.bright(smooth([ell_pt(cx, cy, 124, 118, 0, t) for t in range(-60, 241, 10)]), 4, 0.9)
    return s


def pssa_normal():
    sv = Svg(); T = 'Parasternal kısa eksen'
    badge(sv, 'normal', T)
    s = pssa(sv); s.render()
    sv.add(callout(700, 250, 480, 320, None, rows=['Sol ventrikül:', 'yuvarlak (O)'], size=19))
    sv.add(callout(160, 230, 330, 260, 'Sağ ventrikül', size=19))
    sv.add(callout(700, 470, 490, 392, 'Papiller kas', MUTED, size=18))
    hint(sv, 'Papiller kas düzeyi', T)
    save(sv, 'kardiyak-pssa-normal')


def pssa_d():
    sv = Svg(); T = 'D işareti: sağ ventrikül yüklenmesi'
    badge(sv, 'patoloji', T)
    s = pssa(sv, True); s.render()
    sv.add(callout(700, 250, 480, 330, None, rows=['Sol ventrikül', 'D şeklinde'], size=19))
    sv.add(callout(130, 220, 300, 270, None, RED, rows=['Genişlemiş', 'sağ ventrikül'], size=19))
    sv.add(callout(700, 470, 380, 330, None, RED, rows=['Düzleşmiş septum'], size=19))
    hint(sv, 'PE, pulmoner hipertansiyon', T)
    save(sv, 'kardiyak-pssa-d-isareti')


# ---------------------------------------------------------------- A4C
def a4c(sv, rvbig=False):
    s = ph(sv, 65)
    s.tissue(s.band(70, 520), 0.26)
    s.tissue(smooth([(400, 130), (560, 260), (620, 420), (560, 540), (240, 540), (180, 420), (240, 260)], close=True), 0.46)
    # SoV (sağda), SV (solda); apeks üstte
    if rvbig:
        s.fluid(smooth([(392, 150), (380, 250), (370, 360), (210, 380), (205, 300), (270, 200)], close=True))
        s.fluid(smooth([(420, 190), (510, 270), (560, 370), (430, 372), (414, 280)], close=True))
    else:
        s.fluid(smooth([(390, 180), (370, 270), (366, 366), (260, 372), (270, 290), (320, 220)], close=True))
        s.fluid(smooth([(418, 156), (500, 230), (560, 370), (420, 372), (412, 260)], close=True))
    s.fluid(ellipse(300, 452, 74, 58, 0))  # SAğA
    s.fluid(ellipse(495, 452, 74, 58, 0))  # SoA
    s.tissue('M392 390 L420 390 L420 520 L392 520 Z', 0.5)  # interatriyal septum
    s.bright('M300 384 L330 400 M366 384 L340 400', 3, 0.9)  # triküspit
    s.bright('M430 384 L456 400 M560 384 L530 400', 3, 0.9)  # mitral
    return s


def a4c_normal():
    sv = Svg(); T = 'Apikal dört boşluk'
    badge(sv, 'normal', T)
    s = a4c(sv); s.render()
    sv.add(callout(700, 260, 500, 300, None, rows=['Sol ventrikül', '(apeksi oluşturur)'], size=19))
    sv.add(callout(130, 270, 320, 300, 'Sağ ventrikül', size=19))
    sv.add(callout(130, 470, 260, 452, 'Sağ atriyum', size=19))
    sv.add(callout(700, 500, 540, 460, 'Sol atriyum', size=19))
    sv.add(text(400, 594, 'Sağ ventrikül / sol ventrikül oranı normalde < 1 (≈ 0,6)', 17, GREEN, 'middle'))
    save(sv, 'kardiyak-a4c-normal')


def a4c_rv():
    sv = Svg(); T = 'Sağ ventrikül ≥ sol ventrikül'
    badge(sv, 'patoloji', T)
    s = a4c(sv, True); s.render()
    sv.add(callout(130, 230, 300, 290, None, RED, rows=['Dilate sağ', 'ventrikül, apeksi', 'paylaşır'], size=19))
    sv.add(callout(700, 260, 480, 300, None, rows=['Küçülmüş', 'sol ventrikül'], size=19))
    sv.add(callout(700, 500, 540, 460, 'Sol atriyum', size=19))
    sv.add(text(400, 594, 'McConnell: serbest duvar hareketsiz, apeks kasılır (akut PE)', 17, RED, 'middle'))
    save(sv, 'kardiyak-a4c-sag-ventrikul')


# ---------------------------------------------------------------- EPSS
def epss():
    sv = Svg(); T = 'EPSS (M mod, uzun eksen)'
    badge(sv, 'olcum', T)
    import random
    x, y, w, h = 60, 100, 680, 430
    sv.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" stroke="#3A444D" stroke-width="2"/>' % (x, y, w, h, gray(0.1)))
    # sağ ventrikül duvarı, septum, ön mitral yaprakçık izleri
    def band(y0, amp, period, g, th, phase=0):
        pts = []
        for i in range(0, w + 1, 6):
            t = i / period * 2 * math.pi + phase
            pts.append((x + i, y0 + amp * math.sin(t)))
        return '<path d="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linejoin="round"/>' % (smooth(pts), gray(g), th)
    sv.add(band(140, 4, 170, 0.6, 10))
    sv.add(band(200, 10, 170, 0.75, 22, 1.2))  # septum
    sv.add(text(x + w - 8, 182, 'Septum', 18, INK, 'end'))
    # ön mitral yaprakçık: E ve A dalgaları (normal sol yarı, düşük EF sağ yarı)
    def leaflet(x0, ep, ap, base):
        p = []
        for k in range(2):
            o = x0 + k * 170
            p += [(o, base), (o + 30, base), (o + 48, ep), (o + 64, base - 10), (o + 96, base - 4), (o + 112, ap), (o + 128, base), (o + 170, base)]
        return p
    L1 = leaflet(x, 232, 270, 330)
    L2 = leaflet(x + 340, 300, 312, 340)
    sv.add('<path d="%s" fill="none" stroke="%s" stroke-width="5"/>' % (smooth(L1 + L2), gray(0.92)))
    sv.add(band(470, 6, 170, 0.55, 14, 2.5))  # arka duvar
    sv.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#3A444D" stroke-width="2" stroke-dasharray="6 6"/>' % (x + 340, y, x + 340, y + h))
    sv.add(caliper(x + 48 + 170, 214, x + 48 + 170, 232, None, GREEN))
    sv.add(text(x + 238, 252, 'E noktası', 17, INK))
    sv.add(caliper(x + 340 + 48 + 170, 214, x + 340 + 48 + 170, 300, None, RED))
    sv.add(text(x + 170, y + h - 18, 'Normal: E noktası septuma değer', 19, GREEN, 'middle'))
    sv.add(text(x + 510, y + h - 18, 'EPSS > 7 mm: EF düşük', 19, RED, 'middle'))
    sv.add(text(x + 10, y + h + 30, 'zaman →', 17, MUTED))
    hint(sv, 'Mitral ön yaprakçık ucundan M mod', T)
    save(sv, 'kardiyak-epss')


# ---------------------------------------------------------------- prob sayfası (kalp)
def chest_probes(name, title, pts, rows, kind='phased', beam=None):
    efast.OUT = OUT
    efast.prob_sayfa(name, title, kind, pts, rows, beam=beam)


def prob_pencereler():
    sv = Svg(); T = 'Kardiyak pencereler'
    badge(sv, 'genel', T)
    Tt = torso(sv, 30, 70, 0.92)
    pts = [(250, 232, 118, 'up', 1), (250, 232, -152, 'up', 2), (296, 300, -112, 'up', 3), (232, 330, -78, 'up', 4)]
    # 1 PSLA: işaret sağ omza; 2 PSSA: işaret sol omza (aynı yer, 90° saat yönü)
    X, Y = Tt(250, 232)
    sv.add(probe('phased', X, Y, -60, 0.7, 'up'))
    X3, Y3 = Tt(298, 300); sv.add(probe('phased', X3, Y3, -100, 0.7, 'up'))
    X4, Y4 = Tt(226, 332); sv.add(probe('phased', X4, Y4, -78, 0.7, 'up'))
    sv.add(numbered(X + 34, Y - 30, '1') + numbered(X3 + 34, Y3 + 20, '3') + numbered(X4 - 40, Y4 + 16, '4'))
    sv.add(text(X + 52, Y - 22, '+2', 18, YEL, weight=700))
    rows = [('1', 'Parasternal uzun eksen', ['Sternum solu 3-4. aralık,', 'işaret sağ omza']),
            ('2', 'Parasternal kısa eksen', ['Aynı yer, 90° saat yönüne:', 'işaret sol omza']),
            ('3', 'Apikal dört boşluk', ['Apeks vurusu (5. aralık),', 'işaret hastanın soluna']),
            ('4', 'Subksifoid', ['Ksifoid altı, ışın sol omza'])]
    x0, y0 = 450, 100
    sv.add('<rect x="%d" y="%d" width="340" height="480" rx="16" fill="#1C2227" stroke="#2C353D" stroke-width="2"/>' % (x0 - 14, y0 - 14))
    for i, (n, a, b) in enumerate(rows):
        y = y0 + 26 + i * 112
        sv.add(numbered(x0 + 14, y - 7, n))
        sv.add(text(x0 + 40, y, a, 20, INK, weight=600))
        for j, ln in enumerate(b):
            sv.add(text(x0 + 40, y + 27 + j * 25, ln, 18, MUTED))
    sv.add(text(x0, 594, 'Fazlı dizi prob · kardiyoloji ön ayarı', 16, MUTED))
    marker_legend(sv, 150, 592)
    save(sv, 'kardiyak-pencereler')


# ---------------------------------------------------------------- VCİ (RUSH)
def ivc(sv, kind):
    s = Screen(sv, 'convex', seed=71)
    efast.skin(s)
    s.tissue(s.band(182, 640), 0.30)
    s.tissue(smooth([(150, 182), (650, 182), (720, 300), (700, 330), (300, 340), (150, 330)], close=True), 0.47)  # karaciğer
    if kind == 'dolgun':
        y0, y1 = 300, 400
    elif kind == 'kucuk':
        y0, y1 = 340, 362
    else:
        y0, y1 = 316, 384
    s.fluid(smooth([(110, 300), (230, 290), (260, 330), (230, 420), (120, 440)], close=True))  # sağ atriyum
    s.fluid('M230 %d Q470 %d 760 %d L760 %d Q470 %d 230 %d Z' % (y0 - 8, y0, y0 + 4, y1 - 4, y1, y1 + 8))  # VCİ
    s.fluid('M330 %d Q340 260 380 200 L400 206 Q366 266 362 %d Z' % (y0, y0))  # hepatik ven
    s.bright('M230 %d Q470 %d 760 %d M230 %d Q470 %d 760 %d' % (y0 - 9, y0 - 1, y0 + 3, y1 + 9, y1 + 1, y1 - 3), 3, 0.8)
    return s, y0, y1


def ivc_img(kind):
    sv = Svg()
    T = {'normal': 'VCİ: normal', 'kucuk': 'VCİ: küçük ve kollabe', 'dolgun': 'VCİ: dolgun (pletorik)'}[kind]
    badge(sv, {'normal': 'normal', 'kucuk': 'patoloji', 'dolgun': 'patoloji'}[kind], T)
    s, y0, y1 = ivc(sv, kind); s.render()
    sv.add(callout(150, 230, 190, 330, None, rows=['Sağ', 'atriyum'], size=19))
    sv.add(callout(560, 210, 360, 250, 'Hepatik ven', MUTED, size=18))
    sv.add(callout(700, 470, 640, (y0 + y1) / 2, 'VCİ', size=20))
    sv.add(caliper(470, y0 - 2, 470, y1 + 2, None))
    lab = {'normal': (['≈ 1,5-2,1 cm,', 'inspiryumda > %50 küçülür', '→ normal sağ atriyum basıncı'], GREEN),
           'kucuk': (['< 1,5 cm, tamamen kollabe', '→ hipovolemi, distributif şok', '(sıvıya yanıt garanti değil)'], RED),
           'dolgun': (['> 2,1 cm, solunumla < %50 değişir', '→ yüksek sağ atriyum basıncı:', 'tamponad, PE, pnömotoraks, KY'], RED)}[kind]
    sv.add(lines(40, 500, lab[0], 19, lab[1]))
    hint(sv, 'RA birleşiminden 2 cm uzakta ölç', T)
    save(sv, 'rush-vci-' + kind)


def ivc_prob():
    efast.OUT = OUT
    efast.prob_sayfa('rush-vci-prob', 'VCİ', 'convex',
                     [(222, 334, 0, 'up')],
                     [('Yer', ['Subksifoid, orta hattın', '1-2 cm sağı']),
                      ('Yön', ['Sagital; işaret başa doğru']),
                      ('Ekran', ['Solda sağ atriyum, VCİ sağa', 'doğru uzanır; hepatik ven katılır']),
                      ('İpucu', ['Aortayla karıştırma: VCİ ince', 'duvarlı, solunumla değişir'])])


# ---------------------------------------------------------------- RUSH genel bakış
def rush_genel():
    sv = Svg(); T = 'RUSH: pompa, tank, borular'
    badge(sv, 'genel', T)
    Tt = torso(sv, 30, 70, 0.92)
    pos = [(250, 232, 'P', TEAL), (296, 300, 'P', TEAL), (226, 332, 'P', TEAL),
           (100, 318, 'T', YEL), (338, 292, 'T', YEL), (220, 492, 'T', YEL), (166, 196, 'T', YEL), (190, 372, 'T', YEL),
           (226, 410, 'B', RED), (150, 476, 'B', RED), (250, 232, '', RED)]
    for x, y, l, c in pos:
        if not l:
            continue
        X, Y = Tt(x, y)
        sv.add('<circle cx="%.1f" cy="%.1f" r="14" fill="%s"/>' % (X, Y, c) + text(X, Y + 6, l, 16, '#141414', 'middle', 700, halo=False))
    rows = [(TEAL, 'P', 'Pompa (kalp)', ['Perikard sıvısı, sol ventrikül', 'kasılması, sağ ventrikül boyutu']),
            (YEL, 'T', 'Tank (hacim)', ['VCİ, eFAST pencereleri,', 'plevra, akciğer (B çizgisi, kayma)']),
            (RED, 'B', 'Borular (damarlar)', ['Abdominal aort (AAA), aort kökü,', 'femoral ve popliteal ven (DVT)'])]
    x0, y0 = 450, 100
    sv.add('<rect x="%d" y="%d" width="340" height="480" rx="16" fill="#1C2227" stroke="#2C353D" stroke-width="2"/>' % (x0 - 14, y0 - 14))
    for i, (c, l, a, b) in enumerate(rows):
        y = y0 + 34 + i * 150
        sv.add('<circle cx="%d" cy="%d" r="15" fill="%s"/>' % (x0 + 14, y - 7, c) + text(x0 + 14, y, l, 17, '#141414', 'middle', 700, halo=False))
        sv.add(text(x0 + 40, y, a, 21, INK, weight=600))
        for j, ln in enumerate(b):
            sv.add(text(x0 + 40, y + 30 + j * 26, ln, 18, MUTED))
    save(sv, 'rush-genel')


def build(out):
    global OUT
    OUT = out
    efast.OUT = out
    psla_normal(); psla_sivi(); psla_tamponad(); pssa_normal(); pssa_d(); a4c_normal(); a4c_rv(); epss(); prob_pencereler()
    ivc_prob(); ivc_img('normal'); ivc_img('kucuk'); ivc_img('dolgun'); rush_genel()
