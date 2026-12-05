from svgkit import *

OUT = None  # ana betik ayarlar


def save(sv, name):
    sv.save(os.path.join(OUT, name + '.svg'))


# ---------------------------------------------------------------- genel bakış
def genel():
    sv = Svg()
    TITLE = 'eFAST: 6 pencere'
    badge(sv, 'genel', TITLE)
    T = torso(sv, 30, 70, 0.92)
    pos = [  # (x, y, rot, marker, no) torso koordinatı
        (100, 318, 0, 'up', 1), (338, 292, 0, 'up', 2), (220, 338, -70, 'up', 3), (220, 488, -90, 'up', 4),
        (166, 196, 0, 'up', 5), (274, 196, 0, 'up', 6)]
    for x, y, rot, m, n in pos:
        X, Y = T(x, y)
        sv.add(probe('convex' if n < 5 else 'linear', X, Y, rot, 0.62, m))
    lab = {1: (-40, 0), 2: (40, 0), 3: (0, -40), 4: (52, 0), 5: (-32, -30), 6: (32, -30)}
    for x, y, rot, m, n in pos:
        X, Y = T(x, y)
        dx, dy = lab[n]
        sv.add(numbered(X + dx, Y + dy, n))
    rows = [('1', 'Sağ üst kadran', 'Morison poşu, karaciğer ucu'),
            ('2', 'Sol üst kadran', 'dalak çevresi, splenorenal'),
            ('3', 'Subksifoid', 'perikard sıvısı'),
            ('4', 'Pelvis', 'mesane arkası (Douglas)'),
            ('5-6', 'Ön göğüs (iki taraf)', 'akciğer kayması: pnömotoraks'),
            ('+', 'Kostofrenik açılar', '1 ve 2 ile: hemotoraks')]
    x0, y0 = 470, 110
    sv.add('<rect x="%d" y="%d" width="312" height="470" rx="16" fill="#1C2227" stroke="#2C353D" stroke-width="2"/>' % (x0 - 16, y0 - 22))
    for i, (n, a, b) in enumerate(rows):
        y = y0 + i * 74 + 18
        if len(n) == 1:
            sv.add(numbered(x0 + 14, y - 7, n, YEL))
        else:
            sv.add('<rect x="%d" y="%d" width="40" height="30" rx="15" fill="%s"/>' % (x0 - 6, y - 22, YEL) + text(x0 + 14, y, n, 17, '#1A1A1A', 'middle', 700, halo=False))
        sv.add(text(x0 + 40, y, a, 21, INK, weight=600))
        sv.add(text(x0 + 40, y + 26, b, 18, MUTED))
    sv.add(text(454, 592, '1-4 konveks; 5-6 lineer veya konveks', 16, MUTED))
    save(sv, 'efast-genel')


# ---------------------------------------------------------------- prob yerleşim şablonu
def prob_sayfa(name, title, kind, pts, rows, extra=None, beam=None):
    sv = Svg()
    badge(sv, 'prob', title)
    T = torso(sv, 10, 66, 0.9)
    for (x, y, rot, m) in pts:
        X, Y = T(x, y)
        sv.add(probe(kind, X, Y, rot, 0.9, m))
    if beam:
        for (x, y, deg) in beam:
            X, Y = T(x, y)
            sv.add(beam_arrow(X, Y, deg, 54))
    if extra:
        extra(sv, T)
    marker_legend(sv, 28, 590)
    info_panel(sv, 445, 90, kind, rows, 340)
    save(sv, name)


# ---------------------------------------------------------------- RUQ ekranları
KID = (478, 452, 150, 62, -14)  # böbrek elipsi (cx, cy, rx, ry, açı)


def skin(s, g=0.5):
    s.tissue(s.band(120, 182), g)
    s.bright(smooth([s.P(150, a) for a in range(-42, 43, 6)]), 3, 0.66)
    s.bright(smooth([s.P(178, a) for a in range(-42, 43, 6)]), 4, 0.8)


def kidney(s, K, fat=True):
    cx, cy, rx, ry, rot = K
    if fat:
        s.tissue(ellipse(cx, cy, rx + 14, ry + 12, rot), 0.58)  # perirenal yağ
    s.tissue(ellipse(cx, cy, rx, ry, rot), 0.30)               # korteks
    for t in (200, 250, 290, 340, 30, 80, 120, 160):           # piramitler
        px, py = ell_pt(cx, cy, rx - 30, ry - 22, rot, t)
        s.tissue(ellipse(px, py, 15, 10, rot + t + 90), 0.20)
    s.blob(ellipse(cx + 6, cy - 2, rx - 64, ry - 38, rot), 0.74)  # sinüs yağı


def spine_deep(s, x0, x1, y):
    x = x0
    while x < x1:
        s.blob(smooth([(x, y + 6), (x + 24, y), (x + 48, y + 6), (x + 48, y + 10), (x, y + 10)], close=True), 0.95)
        s.shadow(x + 2, x + 46, y + 10)
        x += 66


def portal(s, pts):
    for (x, y, a, b) in pts:
        s.fluid(ellipse(x, y, a, b, 20), 0.14)
        s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="2.5" stroke-opacity=".7"/>' % (ellipse(x, y, a + 2, b + 2, 20), gray(0.8)))


def ruq_base(sv):
    s = Screen(sv, 'convex', seed=11)
    cx, cy, rx, ry, rot = KID
    top = [ell_pt(cx, cy, rx + 14, ry + 12, rot, t) for t in range(350, 179, -10)]
    s.tissue(smooth([(318, 150), (252, 259), (222, 378), (227, 504), (268, 640), (0, 640), (0, 150)], close=True), 0.40)  # ayna görüntüsü
    liver = smooth([(318, 150), (520, 150), (700, 220), (690, 300), (660, 350)] + top[1:-1] + [(300, 520), (268, 640), (227, 504), (222, 378), (252, 259)], close=True)
    s.tissue(liver, 0.47)
    portal(s, ((400, 260, 14, 8), (500, 230, 10, 6), (575, 300, 12, 7), (350, 370, 9, 6)))
    kidney(s, KID)
    skin(s)
    # karaciğer ucundan sonra barsak gazı
    s.blob(smooth([(668, 352), (705, 340), (790, 350), (790, 384), (690, 380)], close=True), 0.84)
    s.shadow(676, 790, 380)
    spine_deep(s, 290, 480, 548)
    # diyafram (kubbe kraniale = sola bakar)
    s.bright('M318 150 Q150 360 268 640', 6, 0.96)
    return s


def ruq_normal():
    sv = Svg()
    TITLE = 'Sağ üst kadran (Morison)'
    badge(sv, 'normal', TITLE)
    s = ruq_base(sv)
    s.render()
    sv.add(callout(640, 200, 470, 250, 'Karaciğer'))
    sv.add(callout(700, 540, 560, 470, 'Böbrek'))
    sv.add(callout(250, 330, 410, 392, None, GREEN, rows=['Morison poşu:', 'sıvı yok'], size=20))
    sv.add(callout(130, 470, 214, 420, 'Diyafram'))
    sv.add(callout(160, 260, 215, 290, None, MUTED, rows=['Ayna', 'görüntüsü'], size=18))
    sv.add(callout(760, 230, 668, 345, None, rows=['Karaciğer', 'ucu'], size=19))
    sv.add(callout(220, 560, 300, 552, 'Vertebra', MUTED, size=18))
    hint(sv, 'Ekranın solu = baş', TITLE)
    save(sv, 'efast-ruq-normal')


def ruq_pozitif():
    sv = Svg()
    TITLE = 'Sağ üst kadran: serbest sıvı'
    badge(sv, 'patoloji', TITLE)
    s = ruq_base(sv)
    cx, cy, rx, ry, rot = KID
    s.fluid(crescent(cx, cy, rx + 14, ry + 12, rot, 186, 356, 30))
    s.fluid(smooth([(624, 398), (650, 364), (672, 350), (706, 342), (690, 370), (652, 400)], close=True))
    s.render()
    sv.add(callout(640, 200, 470, 250, 'Karaciğer'))
    sv.add(callout(700, 550, 560, 480, 'Böbrek'))
    sv.add(callout(240, 330, 410, 392, None, RED, rows=['Morison poşunda', 'anekoik sıvı'], size=21))
    sv.add(callout(760, 250, 712, 345, None, RED, rows=['Kaudal uçta', 'sıvı'], size=19))
    hint(sv, 'Önce karaciğerin kaudal ucuna bak', TITLE)
    save(sv, 'efast-ruq-pozitif')


def ruq_prob():
    prob_sayfa('efast-ruq-prob', 'Sağ üst kadran', 'convex',
               [(98, 312, -10, 'up')],
               [('Yer', ['Sağ orta aksiller hat,', '8-11. interkostal aralık']),
                ('Yön', ['Koronal; işaret başa doğru']),
                ('Ekran', ['Solda diyafram ve karaciğer,', 'altta böbrek']),
                ('İpucu', ['Probu kaudale kaydırıp', 'karaciğer ucunu tara'])])


# ---------------------------------------------------------------- LUQ
LK = (500, 470, 132, 56, -20)


def luq_base(sv):
    s = Screen(sv, 'convex', seed=21)
    s.tissue(smooth([(330, 150), (262, 280), (232, 420), (250, 640), (0, 640), (0, 150)], close=True), 0.40)  # ayna
    cx, cy, rx, ry, rot = LK
    s.tissue(smooth([(330, 150), (420, 170), (520, 210), (600, 270), (640, 330), (600, 370), (520, 380), (420, 370), (330, 390), (262, 420), (262, 280)], close=True), 0.49)  # dalak
    kidney(s, LK)
    skin(s)
    rib(s, 610, 196, 80)
    s.blob(smooth([(650, 400), (700, 380), (790, 400), (790, 430), (680, 430)], close=True), 0.82)  # kolon gazı
    s.shadow(660, 790, 430)
    spine_deep(s, 300, 470, 556)
    s.bright('M330 150 Q190 340 250 640', 6, 0.96)
    return s


def luq_normal():
    sv = Svg()
    TITLE = 'Sol üst kadran (splenorenal)'
    badge(sv, 'normal', TITLE)
    s = luq_base(sv)
    s.render()
    sv.add(callout(640, 330, 500, 300, 'Dalak'))
    sv.add(callout(700, 560, 560, 480, 'Böbrek'))
    sv.add(callout(150, 470, 236, 440, 'Diyafram'))
    sv.add(callout(700, 160, 620, 200, 'Kaburga gölgesi', MUTED, size=18))
    sv.add(callout(170, 250, 300, 240, None, GREEN, rows=['Diyafram-dalak', 'arası: sıvı yok'], size=19))
    hint(sv, 'Ekranın solu = baş', TITLE)
    save(sv, 'efast-luq-normal')


def luq_pozitif():
    sv = Svg()
    TITLE = 'Sol üst kadran: subfrenik sıvı'
    badge(sv, 'patoloji', TITLE)
    s = luq_base(sv)
    s.fluid('M334 152 Q196 342 252 600 L282 560 Q236 360 352 168 Z')
    cx, cy, rx, ry, rot = LK
    s.fluid(crescent(cx, cy, rx + 14, ry + 12, rot, 196, 300, 18))
    s.render()
    sv.add(callout(560, 300, 470, 300, 'Dalak'))
    sv.add(callout(700, 560, 560, 480, 'Böbrek'))
    sv.add(callout(130, 230, 300, 250, None, RED, rows=['Diyafram altında', 'sıvı (ilk burada)'], size=20))
    sv.add(callout(150, 520, 400, 420, None, RED, rows=['Splenorenal', 'sıvı'], size=20))
    hint(sv, 'Probu daha arkaya ve yukarı koy', TITLE)
    save(sv, 'efast-luq-pozitif')


def luq_prob():
    prob_sayfa('efast-luq-prob', 'Sol üst kadran', 'convex',
               [(340, 282, 10, 'up')],
               [('Yer', ['Sol arka aksiller hat,', '6-9. interkostal aralık']),
                ('Yön', ['Koronal; işaret başa doğru']),
                ('Ekran', ['Solda diyafram, ortada dalak,', 'altta böbrek']),
                ('İpucu', ['Sağdan daha yukarı ve arka;', 'parmak eklemlerin yatağa değsin'])])


# ---------------------------------------------------------------- pelvis
def pelvis_sag(sv, fluid=False):
    """Sagital (kadın): mesane, arkasında uterus, en arkada Douglas."""
    s = Screen(sv, 'convex', seed=31)
    s.tissue(s.band(120, 640), 0.33)
    skin(s)
    # uterus: mesanenin arkası-üstü (ekranda solda = kranial, derin)
    s.tissue(smooth([(240, 360), (330, 318), (450, 330), (560, 380), (600, 430), (520, 470), (400, 470), (280, 440)], close=True), 0.46)
    s.bright('M300 396 Q420 384 556 420', 3, 0.72)  # endometrium
    # rektum
    s.tissue(smooth([(470, 520), (600, 490), (720, 520), (640, 570), (520, 570)], close=True), 0.5)
    s.blob(smooth([(520, 520), (620, 505), (700, 525), (620, 540)], close=True), 0.82)
    # mesane: önde (yüzeyel), kaudalde (sağda)
    bl = smooth([(400, 220), (520, 205), (640, 240), (680, 330), (630, 420), (560, 400), (470, 330), (410, 290)], close=True)
    s.fluid(bl, 0.03)
    s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="4"/>' % (bl, gray(0.85)))
    if fluid:
        s.fluid('M520 470 Q560 470 610 446 Q640 470 618 492 Q560 500 510 498 Z')  # Douglas
        s.fluid('M408 300 Q440 330 470 332 Q430 350 360 330 Z')  # vezikouterin
    return s


def pelvis_normal():
    sv = Svg()
    TITLE = 'Pelvis, sagital (kadın)'
    badge(sv, 'normal', TITLE)
    s = pelvis_sag(sv)
    s.render()
    sv.add(callout(700, 200, 560, 290, 'Mesane'))
    sv.add(callout(180, 330, 330, 380, 'Uterus'))
    sv.add(callout(730, 560, 640, 530, 'Rektum'))
    sv.add(callout(200, 520, 520, 486, None, GREEN, rows=['Douglas poşu:', 'sıvı yok'], size=20))
    hint(sv, 'Ekranın solu = baş', TITLE)
    save(sv, 'efast-pelvis-normal')


def pelvis_pozitif():
    sv = Svg()
    TITLE = 'Pelvis: Douglas poşunda sıvı'
    badge(sv, 'patoloji', TITLE)
    s = pelvis_sag(sv, True)
    s.render()
    sv.add(callout(700, 200, 560, 290, 'Mesane'))
    sv.add(callout(180, 330, 330, 380, 'Uterus'))
    sv.add(callout(200, 540, 560, 486, None, RED, rows=['Douglas poşunda', 'anekoik sıvı'], size=21))
    sv.add(callout(220, 250, 420, 322, 'Vezikouterin sıvı', RED, size=19))
    hint(sv, 'Erkekte sıvı mesanenin hemen arkasında', TITLE)
    save(sv, 'efast-pelvis-pozitif')


def pelvis_trans_pozitif():
    sv = Svg()
    TITLE = 'Pelvis, transvers (erkek)'
    badge(sv, 'patoloji', TITLE)
    s = Screen(sv, 'convex', seed=37)
    s.tissue(s.band(120, 640), 0.33)
    skin(s)
    s.tissue(smooth([(330, 470), (400, 450), (470, 470), (450, 520), (350, 520)], close=True), 0.45)  # prostat / seminal
    s.tissue(smooth([(310, 540), (400, 520), (490, 540), (460, 600), (340, 600)], close=True), 0.5)   # rektum
    bl = smooth([(270, 230), (400, 205), (530, 230), (575, 320), (520, 400), (400, 418), (280, 400), (225, 320)], close=True)
    s.fluid(bl, 0.03)
    s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="4"/>' % (bl, gray(0.85)))
    # mesane arkasında köşeli sıvı (serbest sıvı keskin köşeli)
    s.fluid('M300 412 Q400 432 500 412 L560 440 Q470 448 430 468 L400 446 L370 468 Q330 448 240 440 Z')
    # posterior akustik güçlenme
    s.put('top', '<path d="M270 420 L530 420 L560 640 L240 640 Z" fill="#fff" opacity=".05"/>')
    s.render()
    sv.add(callout(660, 230, 520, 290, 'Mesane'))
    sv.add(callout(140, 520, 300, 430, None, RED, rows=['Mesane arkasında', 'köşeli anekoik sıvı'], size=20))
    sv.add(callout(660, 520, 450, 490, 'Prostat', MUTED, size=19))
    hint(sv, 'Ekranın solu = hastanın sağı', TITLE)
    save(sv, 'efast-pelvis-transvers-pozitif')


def pelvis_prob():
    prob_sayfa('efast-pelvis-prob', 'Pelvis', 'convex',
               [(220, 498, -90, 'up'), (300, 452, 0, 'up')],
               [('Yer', ['Simfiz pubisin hemen üstü']),
                ('Yön', ['Transvers: işaret hastanın sağına', 'Sagital: işaret başa']),
                ('Açı', ['Probu kaudale, pelvise yönelt']),
                ('İpucu', ['Mesane doluyken bak;', 'Foley varsa klemple'])],
               extra=lambda sv, T: sv.add(text(T(268, 540)[0], T(268, 540)[1], 'Transvers', 18, INK) + text(T(326, 420)[0], T(326, 420)[1], 'Sagital', 18, INK)))


# ---------------------------------------------------------------- subksifoid
HEART = (430, 380, 215, 112, 14)


def heart_sub(sv, eff=False):
    """Subksifoid 4 boşluk: üstte karaciğer, kalbin apeksi sağda."""
    s = Screen(sv, 'convex', seed=51)
    cx, cy, rx, ry, rot = HEART
    s.tissue(s.band(120, 640), 0.30)
    s.tissue(smooth([(220, 150), (520, 150), (650, 190), (560, 250), (430, 262), (300, 270), (180, 300), (150, 200)], close=True), 0.47)  # karaciğer
    skin(s)
    s.tissue(ellipse(cx, cy, rx, ry, rot), 0.46)  # miyokard
    s.fluid(smooth([(270, 300), (420, 286), (560, 320), (640, 372), (520, 352), (400, 340), (290, 348)], close=True), 0.04)  # SV
    s.fluid(ellipse(480, 410, 128, 44, 13), 0.04)  # SoV
    s.fluid(ellipse(282, 372, 58, 44, 0), 0.04)  # SAğA
    s.fluid(ellipse(340, 446, 54, 32, 10), 0.04)  # SoA
    s.bright('M300 400 L318 386 M300 400 L292 420', 3, 0.85)  # triküspit
    s.bright('M368 432 L388 420 M368 432 L380 450', 3, 0.85)  # mitral
    if eff:
        s.put('fluid', '<path d="%s" fill="%s" fill-rule="evenodd"/>' % (ring(cx, cy, rx + 4, ry + 4, rot, 30), gray(0.03)))
        s.bright(smooth([ell_pt(cx, cy, rx + 36, ry + 36, rot, t) for t in range(0, 361, 10)]), 5, 0.95)
    else:
        s.bright(smooth([ell_pt(cx, cy, rx + 6, ry + 6, rot, t) for t in range(0, 361, 10)]), 5, 0.95)
    return s


def sub_normal():
    sv = Svg()
    TITLE = 'Subksifoid (kalp)'
    badge(sv, 'normal', TITLE)
    s = heart_sub(sv)
    s.render()
    sv.add(callout(160, 200, 300, 220, 'Karaciğer'))
    sv.add(callout(560, 250, 470, 318, 'Sağ ventrikül'))
    sv.add(callout(720, 470, 560, 410, 'Sol ventrikül'))
    sv.add(callout(130, 330, 250, 370, 'Sağ atriyum', size=19))
    sv.add(callout(150, 540, 320, 470, 'Sol atriyum', size=19))
    sv.add(callout(700, 300, 645, 360, None, GREEN, rows=['Perikard: tek', 'parlak çizgi'], size=19))
    save(sv, 'efast-subksifoid-normal')


def sub_sivi():
    sv = Svg()
    TITLE = 'Subksifoid: perikard sıvısı'
    badge(sv, 'patoloji', TITLE)
    s = heart_sub(sv, True)
    s.render()
    sv.add(callout(160, 200, 300, 220, 'Karaciğer'))
    sv.add(callout(640, 230, 420, 290, None, RED, rows=['Karaciğer ile sağ ventrikül', 'arasında anekoik şerit'], size=19))
    sv.add(callout(170, 560, 330, 505, 'Kalbin arkasında sıvı', RED, size=19))
    sv.add(callout(720, 470, 560, 410, 'Sol ventrikül', size=19))
    hint(sv, 'Tamponadda sağ ventrikül diyastolde çöker', TITLE)
    save(sv, 'efast-subksifoid-sivi')


def sub_prob():
    prob_sayfa('efast-subksifoid-prob', 'Subksifoid', 'convex',
               [(232, 328, -78, 'up')],
               [('Yer', ['Ksifoidin hemen altı, orta hat']),
                ('Yön', ['Prob yatık, ışın sol omza;', 'işaret hastanın sağına']),
                ('Ekran', ['Üstte karaciğer, sonra sağ', 'ventrikül; apeks sağda']),
                ('İpucu', ['Görülmüyorsa dizleri bük', 'veya parasternale geç'])],
               beam=[(232, 328, -38)])


# ---------------------------------------------------------------- akciğer
def lung_screen(sv, blines=False, seed=41):
    s = Screen(sv, 'linear', rect=(150, 92, 500, 480), seed=seed)
    x0, y0 = 150, 92
    s.tissue('M140 92 H660 V130 H140 Z', 0.55)  # cilt
    s.tissue('M140 130 H660 V210 H140 Z', 0.40)  # kas
    for yy in (150, 172, 194):
        s.bright('M150 %d Q400 %d 650 %d' % (yy, yy - 3, yy), 2, 0.6)
    s.tissue('M140 245 H660 V580 H140 Z', 0.22)  # akciğer (artefakt alanı)
    rib(s, 230, 222, 120)
    rib(s, 570, 222, 120)
    s.bright('M290 246 L510 246', 6, 0.98)  # plevra
    if not blines:
        for k in (2, 3):  # A çizgileri: cilt-plevra mesafesinin katları
            yy = y0 + (246 - y0) * k
            if yy < 570:
                s.bright('M300 %d L500 %d' % (yy, yy), 4, 0.62)
    else:
        for x in (330, 410, 470):
            s.put('bright', '<path d="M%d 248 L%d 572" stroke="%s" stroke-width="10" opacity=".75"/>' % (x, x + 4, gray(0.85)))
            s.put('bright', '<path d="M%d 248 L%d 572" stroke="#fff" stroke-width="3" opacity=".8"/>' % (x, x + 4))
    return s


def lung_normal():
    sv = Svg()
    TITLE = 'Akciğer: yarasa işareti, A çizgileri'
    badge(sv, 'normal', TITLE)
    s = lung_screen(sv)
    s.render()
    sv.add(callout(110, 215, 200, 222, 'Kaburga', size=19))
    sv.add(callout(110, 330, 200, 330, None, MUTED, rows=['Akustik', 'gölge'], size=18))
    sv.add(callout(720, 200, 470, 246, None, GREEN, rows=['Plevra çizgisi:', 'kayar (ışıldar)'], size=20))
    sv.add(callout(720, 400, 480, 400, None, rows=['A çizgisi', '(tekrarlayan', 'yansıma)'], size=19))
    sv.add(callout(720, 556, 480, 554, 'A çizgisi', size=19))
    sv.add(text(400, 594, 'Plevra, kaburga yüzeyinden ≈ 0,5 cm derinde', 16, MUTED, 'middle'))
    save(sv, 'akciger-normal')


def mmode(sv, x, y, w, h, pattern, pleura_y):
    """M mod şeridi: pattern 'seashore' | 'barcode' | 'point'."""
    o = '<g>'
    o += '<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (x, y, w, h, gray(0.12))
    # yüzeyel dokular: yatay çizgiler (her ikisinde de)
    import random
    rnd = random.Random(5)
    yy = y + 6
    while yy < pleura_y - 4:
        g = 0.35 + rnd.random() * 0.4
        o += '<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="%s"/>' % (x, yy, w, 1.5 + rnd.random() * 2.5, gray(g))
        yy += 4 + rnd.random() * 6
    o += '<rect x="%d" y="%d" width="%d" height="5" fill="%s"/>' % (x, pleura_y, w, gray(0.95))

    def lines_below(x0, x1):
        r = ''
        yy = pleura_y + 9
        while yy < y + h:
            r += '<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="%s"/>' % (x0, yy, x1 - x0, 1.5 + rnd.random() * 2, gray(0.3 + rnd.random() * 0.35))
            yy += 5 + rnd.random() * 7
        return r

    def sand(x0, x1):
        r = ''
        for i in range(int((x1 - x0) * (y + h - pleura_y) / 22)):
            px = x0 + rnd.random() * (x1 - x0); py = pleura_y + 8 + rnd.random() * (y + h - pleura_y - 8)
            r += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>' % (px, py, 2 + rnd.random() * 3, 1.5 + rnd.random() * 2, gray(0.3 + rnd.random() * 0.45))
        return r
    if pattern == 'seashore':
        o += sand(x, x + w)
    elif pattern == 'barcode':
        o += lines_below(x, x + w)
    else:  # akciğer noktası: dönüşümlü
        seg = w / 4
        for i in range(4):
            a, b = x + i * seg, x + (i + 1) * seg
            o += sand(a, b) if i % 2 == 0 else lines_below(a, b)
    o += '</g>'
    sv.add(o)


def mmode_panel(name, kind, title, pattern, notes, label_col):
    sv = Svg()
    badge(sv, kind, title)
    x, y, w, h, py = 70, 110, 500, 420, 250
    mmode(sv, x, y, w, h, pattern, py)
    sv.add('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="#3A444D" stroke-width="2"/>' % (x, y, w, h))
    sv.add(text(x + w + 14, py + 8, 'Plevra', 19, INK))
    sv.add(text(x + w + 14, 170, 'Duvar', 17, MUTED))
    sv.add(text(x + w + 14, 194, '(hareketsiz)', 17, MUTED))
    yy = 330
    for i, ln in enumerate(notes):
        sv.add(text(x + w + 14, yy + i * 27, ln, 19, label_col if i == 0 else INK, weight=600 if i == 0 else 400))
    sv.add(text(x, y + h + 30, 'zaman →', 17, MUTED))
    save(sv, name)


def lung_mmode_normal():
    mmode_panel('akciger-mmod-deniz-kiyisi', 'normal', 'M mod: deniz kıyısı işareti', 'seashore',
                ['Kum (granüler)', 'Plevra altında', 'kayma var', '= pnömotoraks', 'bu noktada yok'], GREEN)


def lung_mmode_ptx():
    mmode_panel('akciger-mmod-barkod', 'patoloji', 'M mod: barkod (stratosfer)', 'barcode',
                ['Hep yatay çizgi', 'Plevra altında', 'hareket yok:', 'pnömotoraks', 'düşündürür'], RED)


def lung_point():
    mmode_panel('akciger-mmod-akciger-noktasi', 'patoloji', 'Akciğer noktası', 'point',
                ['Kum ↔ barkod', 'Solunumla kayan', 'akciğerin sınırı:', 'pnömotoraks için', '≈ %100 özgül'], RED)


def lung_prob():
    def ex(sv, T):
        for (x, y) in ((166, 196), (274, 196)):
            X, Y = T(x, y)
    prob_sayfa('efast-akciger-prob', 'Ön göğüs (pnömotoraks)', 'linear',
               [(166, 200, 0, 'up'), (274, 200, 0, 'up')],
               [('Yer', ['Orta klavikular hat,', '2-3. interkostal aralık']),
                ('Yön', ['Sagital; işaret başa doğru', '(kaburgalara dik)']),
                ('Ekran', ['İki kaburga gölgesi arasında', 'plevra çizgisi: yarasa işareti']),
                ('İpucu', ['Sırtüstü hastada hava öne', 've yukarı toplanır'])])


def hemotoraks():
    sv = Svg()
    TITLE = 'Hemotoraks: omurga işareti'
    badge(sv, 'patoloji', TITLE)
    s = ruq_base(sv)
    s.fluid(smooth([(318, 150), (252, 259), (222, 378), (227, 504), (268, 640), (0, 640), (0, 150)], close=True), 0.04)
    s.put('bright', '<path d="M0 548 Q120 548 268 552" stroke="%s" stroke-width="9" fill="none" stroke-dasharray="40 18"/>' % gray(0.92))
    s.blob(smooth([(150, 380), (200, 330), (214, 390), (190, 460), (150, 450)], close=True), 0.55)  # atelektatik akciğer ucu
    s.bright('M318 150 Q150 360 268 640', 6, 0.96)
    s.render()
    sv.add(callout(640, 200, 470, 250, 'Karaciğer'))
    sv.add(callout(160, 220, 200, 260, None, RED, rows=['Diyafram üstünde', 'anekoik sıvı'], size=20))
    sv.add(callout(40, 470, 110, 546, None, RED, rows=['Omurga diyaframın', 'üstünde de görülür'], size=19))
    sv.add(callout(110, 340, 190, 400, None, INK, rows=['Atelektatik', 'akciğer'], size=18))
    sv.add(callout(720, 500, 290, 548, None, MUTED, rows=['Normalde omurga', 'diyaframda biter'], size=18))
    save(sv, 'efast-hemotoraks')


def build(out):
    global OUT
    OUT = out
    genel(); ruq_prob(); ruq_normal(); ruq_pozitif()
    luq_prob(); luq_normal(); luq_pozitif()
    pelvis_prob(); pelvis_normal(); pelvis_pozitif(); pelvis_trans_pozitif()
    sub_prob(); sub_normal(); sub_sivi()
    lung_prob(); lung_normal(); lung_mmode_normal(); lung_mmode_ptx(); lung_point(); hemotoraks()
