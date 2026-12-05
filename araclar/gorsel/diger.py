from svgkit import *
import efast

OUT = None


def save(sv, name):
    sv.save(os.path.join(OUT, name + '.svg'))


def lin(sv, rect=(150, 92, 500, 480), seed=81, marker='left'):
    s = Screen(sv, 'linear', rect=rect, seed=seed, marker=marker)
    return s


def vessel(s, cx, cy, rx, ry, wall=0.85, w=3, fill=0.03, rot=0):
    s.fluid(ellipse(cx, cy, rx, ry, rot), fill)
    s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (ellipse(cx, cy, rx + w / 2, ry + w / 2, rot), gray(wall), w))


def body_panel(sv, draw, kind, rows, title):
    badge(sv, 'prob', title)
    draw(sv)
    info_panel(sv, 445, 90, kind, rows, 340)
    marker_legend(sv, 28, 590)


# ================================================================ AORT
def aort_trans(sv, aaa=False):
    s = Screen(sv, 'convex', seed=91)
    efast.skin(s)
    s.tissue(s.band(182, 640), 0.34)
    s.tissue(smooth([(150, 182), (380, 182), (360, 260), (250, 300), (150, 300)], close=True), 0.47)  # karaciğer sol lob
    # vertebra
    s.blob('M300 520 Q400 470 500 520 L500 532 Q400 486 300 532 Z', 0.95)
    s.shadow(304, 496, 530)
    if aaa:
        cx, cy, r = 440, 380, 100
        s.tissue(ellipse(cx, cy, r, r - 6, 0), 0.5)  # duvar trombüsü
        s.fluid(ellipse(cx - 22, cy - 16, 58, 54, 0))  # lümen
        s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="4"/>' % (ellipse(cx, cy, r + 2, r - 4, 0), gray(0.9)))
        vessel(s, 300, 420, 30, 16)  # basılmış VCİ
    else:
        vessel(s, 440, 420, 32, 31, 0.92, 4)  # aorta
        vessel(s, 330, 412, 40, 20, 0.7, 2)   # VCİ
        s.tissue(ellipse(440, 340, 26, 22, 0), 0.72)  # SMA çevresi yağ
        vessel(s, 440, 340, 10, 10, 0.9, 3)  # SMA
        s.fluid('M340 300 Q420 316 520 296 L520 308 Q420 330 340 312 Z')  # splenik ven
    return s


def aort_normal():
    sv = Svg(); T = 'Aort, transvers (normal)'
    badge(sv, 'normal', T)
    s = aort_trans(sv); s.render()
    sv.add(callout(640, 430, 474, 420, None, GREEN, rows=['Aort: yuvarlak,', 'kalın duvarlı, < 3 cm'], size=19))
    sv.add(callout(140, 420, 296, 412, None, rows=['VCİ: yassı,', 'basıyla çöker'], size=19))
    sv.add(callout(660, 330, 452, 340, 'SMA', size=19))
    sv.add(callout(150, 250, 360, 306, 'Splenik ven', MUTED, size=18))
    sv.add(callout(170, 540, 330, 512, 'Vertebra', MUTED, size=18))
    hint(sv, 'Ekranın solu = hastanın sağı', T)
    save(sv, 'aort-transvers-normal')


def aort_aaa():
    sv = Svg(); T = 'AAA, transvers'
    badge(sv, 'patoloji', T)
    s = aort_trans(sv, True); s.render()
    sv.add(caliper(338, 380, 542, 380, '6,8 cm'))
    sv.add(callout(660, 250, 520, 330, None, RED, rows=['Duvar trombüsü:', 'lümen sanma'], size=19))
    sv.add(callout(150, 300, 410, 360, 'Akım lümeni', INK, size=19))
    sv.add(text(400, 592, 'Dış duvardan dış duvara ölç · > 3 cm anevrizma', 18, YEL, 'middle'))
    hint(sv, 'Ölçüm aortaya dik kesitte', T)
    save(sv, 'aort-aaa-transvers')


def aort_long():
    sv = Svg(); T = 'AAA, uzunlamasına'
    badge(sv, 'patoloji', T)
    s = Screen(sv, 'convex', seed=93)
    efast.skin(s)
    s.tissue(s.band(182, 640), 0.34)
    top = [(80, 360), (250, 356), (330, 300), (440, 270), (540, 300), (600, 356), (760, 362)]
    bot = [(760, 418), (600, 424), (540, 486), (440, 504), (330, 486), (250, 420), (80, 416)]
    s.tissue(smooth(top + bot, close=True), 0.5)
    s.fluid(smooth([(80, 368), (250, 366), (340, 330), (440, 312), (520, 330), (600, 366), (760, 370), (760, 410), (600, 414), (520, 440), (440, 450), (340, 440), (250, 410), (80, 408)], close=True))
    s.bright(smooth(top), 4, 0.9); s.bright(smooth(bot), 4, 0.9)
    s.blob('M80 520 L760 520 L760 532 L80 532 Z', 0.75)
    s.render()
    sv.add(caliper(440, 268, 440, 506, '7 cm'))
    sv.add(callout(150, 300, 200, 360, None, rows=['Normal çaplı', 'aort'], size=19))
    sv.add(callout(690, 250, 520, 316, None, RED, rows=['İğ biçimli', 'genişleme'], size=19))
    sv.add(callout(190, 560, 300, 524, 'Vertebra hattı', MUTED, size=18))
    hint(sv, 'Ekranın solu = baş', T)
    save(sv, 'aort-aaa-uzun')


def aort_prob():
    efast.OUT = OUT
    efast.prob_sayfa('aort-prob', 'Abdominal aort', 'convex',
                     [(220, 320, -90, 'up'), (220, 372, -90, 'up'), (220, 414, -90, 'up')],
                     [('Yer', ['Ksifoidden göbeğe (bifurkasyon)', '3 noktada: proksimal, orta, distal']),
                      ('Yön', ['Transvers: işaret hastanın sağına;', 'sonra sagitalde (işaret başa) tara']),
                      ('Ekran', ['Vertebranın hemen önünde,', 'ekranın sağında aort']),
                      ('İpucu', ['Gazı sürekli, sabit bası ile it;', 'iliak arterlere kadar in'])],
                     extra=lambda sv, T: sv.add(''.join(text(T(262, y)[0], T(262, y)[1] + 6, l, 17, MUTED) for y, l in ((320, 'Proksimal'), (372, 'Orta'), (414, 'Distal')))))


# ================================================================ DVT
def leg(sv):
    """Sağ bacak önden, kalça dış rotasyonda (kurbağa) ve diz arkası iç görünüm."""
    g = ('<path d="M90 110 Q200 90 300 120 L320 180 Q300 330 280 420 Q270 470 250 520 L170 520 Q150 470 150 420 Q130 300 110 220 Z" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (BODY, BODYL))
    g += '<path d="M120 150 Q200 190 300 150" fill="none" stroke="#56636E" stroke-width="3"/>'  # inguinal ligament
    g += text(310, 146, 'İnguinal bağ', 16, MUTED)
    g += '<ellipse cx="212" cy="470" rx="34" ry="26" fill="none" stroke="#56636E" stroke-width="3"/>'  # patella
    g += text(60, 560, 'Sağ bacak, önden', 17, MUTED)
    sv.add(g)
    # diz arkası iç görüntü
    sv.add('<rect x="330" y="300" width="100" height="220" rx="14" fill="#1C2227" stroke="#2C353D" stroke-width="2"/>')
    sv.add('<path d="M346 316 Q380 360 360 420 Q352 470 360 506 L414 506 Q420 470 412 420 Q400 360 414 316 Z" fill="%s" stroke="%s" stroke-width="3"/>' % (BODY, BODYL))
    sv.add('<path d="M360 412 Q384 424 410 412" fill="none" stroke="#56636E" stroke-width="3"/>')
    sv.add(text(380, 540, 'Diz arkası', 16, MUTED, 'middle'))


def dvt_prob():
    sv = Svg()
    def draw(sv):
        leg(sv)
        sv.add(probe('linear', 196, 196, -90, 0.9, 'up'))
        sv.add(probe('linear', 196, 250, -90, 0.9, 'up'))
        sv.add(probe('linear', 384, 412, -90, 0.7, 'up'))
        sv.add(numbered(250, 196, 1) + numbered(250, 250, 1) + numbered(424, 380, 2))
        sv.add(arrow(160, 270, 160, 300, YEL, 2.5, 10))
    body_panel(sv, draw, 'linear', [
        ('Bölge 1 (kasık)', ['Ortak femoral ven, safen birleşim', 'yeri, femoral ven ayrımına kadar']),
        ('Bölge 2 (diz arkası)', ['Popliteal ven, üçe ayrılmaya kadar']),
        ('Yön', ['Transvers; 1-2 cm aralıklarla bas']),
        ('Pozisyon', ['Baş 30° yukarı, bacak dış rotasyon,', 'diz hafif bükük'])], 'Alt ekstremite DVT')
    save(sv, 'dvt-prob')


def femoral(s, dvt=False, comp=False, cx=0):
    """Sağ kasık transvers: ekranın solu = hastanın sağı = lateral; arter lateral, ven medial."""
    s.tissue(s.band(0, 90), 0.5)
    s.tissue(s.band(90, 480), 0.36)
    s.bright('M140 %d L700 %d' % (130, 130), 2, 0.6)
    ax, vx = 330 + cx, 450 + cx
    vessel(s, ax, 290, 34, 33, 0.92, 4)  # ortak femoral arter
    if comp and not dvt:
        s.bright('M%d 300 Q%d 296 %d 300' % (vx - 50, vx, vx + 50), 4, 0.85)  # tamamen kapanmış ven
    else:
        ry = 28 if comp else 34
        vessel(s, vx, 300 + (34 - ry), 50, ry, 0.8, 2.5)
        if dvt:
            s.put('bright', '<path d="%s" fill="%s" opacity=".9"/>' % (ellipse(vx + 6, 306 + (34 - ry), 40, ry - 8, 0), gray(0.38)))
    return ax, vx


def dvt_femoral_normal():
    sv = Svg(); T = 'Kasık: Mickey Mouse görünümü'
    badge(sv, 'normal', T)
    s = lin(sv)
    femoral(s)
    vessel(s, 486, 220, 18, 15, 0.8, 2)  # büyük safen ven
    s.fluid('M470 230 L490 262 L506 256 L494 226 Z')
    s.render()
    sv.add(callout(180, 230, 310, 270, None, rows=['Ortak femoral', 'arter (lateral)'], size=19))
    sv.add(callout(690, 360, 470, 320, None, rows=['Ortak femoral', 'ven (medial)'], size=19))
    sv.add(callout(690, 190, 500, 214, None, rows=['Büyük safen', 'ven'], size=19))
    hint(sv, 'Sağ bacak · ekranın solu = lateral', T)
    save(sv, 'dvt-femoral-normal')


def comp_pair(name, title, kind, dvt):
    sv = Svg()
    badge(sv, kind, title)
    for i, (lab, comp) in enumerate((('Bası yok', False), ('Probla bası', True))):
        x0 = 30 + i * 390
        s = lin(sv, (x0, 110, 350, 400), seed=83 + i, marker='left' if i == 0 else None)
        femoral(s, dvt, comp, cx=x0 - 215)
        s.render()
        sv.add(text(x0 + 175, 100, lab, 20, INK, 'middle', 600))
        if comp:
            sv.add(arrow(x0 + 175, 56 + 0, x0 + 175, 80, YEL, 3, 10))
    if dvt:
        sv.add(callout(760, 560, 660, 330, None, RED, rows=['Ven kapanmıyor, içi', 'ekojenik trombüs: DVT'], size=19))
    else:
        sv.add(callout(760, 560, 655, 302, None, GREEN, rows=['Ven tamamen kapanıyor,', 'arter yuvarlak kalıyor'], size=19))
    sv.add(text(40, 580, 'A = arter, V = ven', 16, MUTED))
    for i in range(2):
        x0 = 30 + i * 390
        sv.add(text(x0 + 115, 236, 'A', 20, INK, 'middle', 700) + text(x0 + 235, 236, 'V', 20, INK, 'middle', 700))
    save(sv, name)


def dvt_popliteal():
    sv = Svg(); T = 'Diz arkası: popliteal ven üstte'
    badge(sv, 'normal', T)
    s = lin(sv)
    s.tissue(s.band(0, 90), 0.5)
    s.tissue(s.band(90, 480), 0.4)
    vessel(s, 400, 250, 42, 30, 0.8, 2.5)  # popliteal ven (yüzeyel)
    vessel(s, 404, 340, 26, 25, 0.92, 4)  # popliteal arter (derin)
    s.render()
    sv.add(callout(640, 230, 444, 250, None, rows=['Popliteal ven', '(yüzeyel, probe yakın)'], size=19))
    sv.add(callout(640, 380, 430, 340, None, rows=['Popliteal arter', '(derinde)'], size=19))
    sv.add(text(400, 594, 'Yeni başlayanın hatası: derindeki arteri ven sanmak', 17, MUTED, 'middle'))
    save(sv, 'dvt-popliteal-normal')


# ================================================================ GÖZ
def face(sv):
    g = '<ellipse cx="220" cy="300" rx="150" ry="195" fill="%s" stroke="%s" stroke-width="3"/>' % (BODY, BODYL)
    for x in (160, 280):
        g += '<path d="M%d 270 Q%d 286 %d 270" fill="none" stroke="#8D99A4" stroke-width="3" stroke-linecap="round"/>' % (x - 34, x, x + 34)
        g += '<path d="M%d 254 Q%d 240 %d 252" fill="none" stroke="#56636E" stroke-width="3"/>' % (x - 38, x, x + 38)
    g += '<path d="M220 280 L206 360 Q220 372 236 360" fill="none" stroke="#56636E" stroke-width="3"/>'
    g += '<path d="M180 410 Q220 428 260 410" fill="none" stroke="#56636E" stroke-width="3"/>'
    sv.add(g)


def goz_prob():
    sv = Svg()
    def draw(sv):
        face(sv)
        sv.add('<ellipse cx="160" cy="272" rx="58" ry="34" fill="#9FD6D0" opacity=".25"/>')  # jel
        sv.add(probe('linear', 160, 270, -90, 1.0, 'up'))
        sv.add(text(160, 330, 'bol jel', 16, '#9FD6D0', 'middle'))
    body_panel(sv, draw, 'linear', [
        ('Yer', ['Kapalı göz kapağı üzerine,', 'bol jelle; göze bası yok']),
        ('Yön', ['Transvers (işaret hastanın sağına),', 'sonra sagital']),
        ('Ayar', ['Göz ön ayarı (düşük mekanik', 'indeks); derinlik 4-5 cm']),
        ('Dinamik', ['Elini burun köküne dayayarak tut;', 'hastaya sağa-sola baktır'])], 'Göz')
    save(sv, 'goz-prob')


def globe(s, cx=400, cy=300, r=150):
    s.tissue(s.band(0, 60), 0.5)
    s.tissue(s.band(60, 480), 0.32)
    s.fluid(ellipse(cx, cy, r, r - 4, 0), 0.03)  # vitre
    s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="5"/>' % (ellipse(cx, cy, r + 2, r - 2, 0), gray(0.88)))
    # kornea ve ön kamara
    s.bright('M%d %d Q%d %d %d %d' % (cx - 70, cy - r + 18, cx, cy - r - 22, cx + 70, cy - r + 18), 4, 0.85)
    # lens
    s.put('bright', '<path d="%s" fill="%s" stroke="%s" stroke-width="4"/>' % (ellipse(cx, cy - r + 50, 64, 20, 0), gray(0.06), gray(0.9)))
    s.bright('M%d %d Q%d %d %d %d' % (cx - 90, cy - r + 50, cx - 80, cy - r + 30, cx - 66, cy - r + 50), 3, 0.7)
    # optik sinir (arkada hipoekoik bant)
    s.put('fluid', '<path d="M%d %d L%d %d L%d 600 L%d 600 Z" fill="%s"/>' % (cx - 22, cy + r - 6, cx + 22, cy + r - 6, cx + 28, cx - 28, gray(0.12)))
    return s


def goz_normal():
    sv = Svg(); T = 'Göz: normal'
    badge(sv, 'normal', T)
    s = lin(sv, seed=101, marker='left')
    globe(s); s.render()
    sv.add(callout(670, 180, 464, 202, 'Lens', size=19))
    sv.add(callout(680, 320, 500, 330, None, GREEN, rows=['Vitre: tamamen', 'anekoik'], size=19))
    sv.add(callout(670, 520, 425, 520, 'Optik sinir kılıfı', size=19))
    sv.add(callout(140, 420, 260, 380, 'Retina-koroid-sklera', MUTED, size=17))
    save(sv, 'goz-normal')


def goz_rd():
    sv = Svg(); T = 'Retina dekolmanı'
    badge(sv, 'patoloji', T)
    s = lin(sv, seed=103)
    globe(s)
    s.bright('M268 360 Q330 300 380 410 Q392 436 400 446', 6, 0.95)
    s.bright('M532 352 Q470 310 420 410 Q408 436 400 446', 6, 0.95)
    s.render()
    sv.add(callout(150, 300, 300, 330, None, RED, rows=['Kalın, parlak', 'membran'], size=19))
    sv.add(callout(660, 520, 402, 446, None, RED, rows=['Optik diske', 'tutunur (V şekli)'], size=19))
    sv.add(text(400, 594, 'Göz hareketiyle az salınır · makula durumu aciliyeti belirler', 16, MUTED, 'middle'))
    save(sv, 'goz-retina-dekolmani')


def goz_vitre():
    sv = Svg(); T = 'Arka vitre dekolmanı / vitre kanaması'
    badge(sv, 'patoloji', T)
    s = lin(sv, seed=105)
    globe(s)
    s.bright('M270 330 Q340 380 410 350 Q470 320 530 360', 2.5, 0.72)
    import random
    rnd = random.Random(3)
    for i in range(90):
        x = 300 + rnd.random() * 200; y = 360 + rnd.random() * 80
        if (x - 400) ** 2 / 150 ** 2 + (y - 300) ** 2 / 146 ** 2 < 0.85:
            s.put('bright', '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" opacity=".7"/>' % (x, y, 1.5 + rnd.random() * 2.5, gray(0.5 + rnd.random() * 0.3)))
    s.render()
    sv.add(callout(150, 290, 300, 344, None, YEL, rows=['İnce, serbest dalgalanan', 'membran (diske tutunmaz)'], size=18))
    sv.add(callout(660, 520, 470, 410, None, RED, rows=['Hareketli ekojenik', 'bulanıklık: kanama'], size=19))
    sv.add(text(400, 594, 'Kazancı (gain) artırınca kanama daha iyi görülür', 16, MUTED, 'middle'))
    save(sv, 'goz-vitre')


def goz_onsd():
    sv = Svg(); T = 'Optik sinir kılıf çapı (OSKÇ)'
    badge(sv, 'olcum', T)
    s = lin(sv, seed=107)
    globe(s, 400, 240, 130)
    s.put('fluid', '<path d="M366 366 L434 366 L444 600 L356 600 Z" fill="%s"/>' % gray(0.12))
    s.render()
    sv.add(caliper(400, 366, 400, 396, None))
    sv.add(text(414, 390, '3 mm', 18, YEL, weight=600))
    sv.add(caliper(354, 396, 446, 396, None))
    sv.add(callout(660, 460, 446, 400, None, YEL, rows=['Kılıf çapı (enine)', 'glob arkasından 3 mm'], size=19))
    sv.add(lines(30, 520, ['Erişkinde > 5-6 mm:', 'KİBAS düşündürür [T]'], 19, RED))
    sv.add(text(790, 590, 'İki göz, iki düzlem, ortalama al', 16, MUTED, 'end'))
    save(sv, 'goz-oskc')


# ================================================================ DAMAR YOLU
def arm(sv, turnike=True):
    g = '<path d="M30 230 Q200 200 330 220 Q380 230 410 260 L420 310 Q380 330 330 320 Q200 318 30 330 Z" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (BODY, BODYL)
    if turnike:
        g += '<rect x="70" y="214" width="26" height="124" rx="6" fill="#6B4E8C" opacity=".85"/>'  # turnike
        g += text(83, 362, 'Turnike', 16, MUTED, 'middle')
    g += '<path d="M120 296 Q240 300 380 290" fill="none" stroke="#4E7FA6" stroke-width="5" opacity=".7"/>'  # bazilik ven
    g += text(30, 420, 'Sol kol, iç yüz (avuç yukarı)' if turnike else 'Sol üst kol, iç yüz', 17, MUTED)
    g += text(400, 360, 'Dirsek', 16, MUTED, 'middle')
    sv.add(g)


def damar_prob():
    sv = Svg()
    def draw(sv):
        arm(sv)
        sv.add(probe('linear', 230, 296, 0, 0.9, 'up'))
        sv.add('<line x1="210" y1="350" x2="228" y2="306" stroke="%s" stroke-width="3"/>' % YEL)
        sv.add(text(160, 380, 'iğne', 16, YEL))
    body_panel(sv, draw, 'linear', [
        ('Ven', ['Bazilik / sefalik / brakiyal;', '0,3-1,5 cm derin, ≥ 4 mm çaplı']),
        ('Kısa eksen', ['Prob damara dik: kolay hedef,', 'iğne ucunu adım adım izle']),
        ('Uzun eksen', ['Prob damar boyunca: iğnenin', 'tamamı ekranda görünür']),
        ('Giriş', ['Probdan derinlik kadar geride,', '30-45° açıyla'])], 'USG eşliğinde damar yolu')
    save(sv, 'damar-prob')


def damar_kisa():
    sv = Svg(); T = 'Kısa eksen: hedef işareti'
    badge(sv, 'teknik', T)
    s = lin(sv, seed=111)
    s.tissue(s.band(0, 70), 0.5)
    s.tissue(s.band(70, 480), 0.38)
    vessel(s, 330, 270, 46, 40, 0.75, 2.5)  # ven
    vessel(s, 520, 330, 22, 21, 0.92, 4)  # arter
    s.tissue(smooth([(560, 300), (600, 290), (620, 320), (590, 340)], close=True), 0.62)  # sinir (bal peteği)
    s.put('top', '<circle cx="330" cy="262" r="7" fill="#fff"/><circle cx="330" cy="262" r="14" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>')
    s.put('top', '<path d="M330 276 L330 470" stroke="#fff" stroke-opacity=".18" stroke-width="10"/>')
    s.render()
    sv.add(callout(160, 200, 318, 258, None, GREEN, rows=['İğne ucu ven içinde:', 'parlak nokta (hedef)'], size=19))
    sv.add(callout(680, 220, 536, 320, None, rows=['Brakiyal arter:', 'pulsatil, basıyla', 'kapanmaz'], size=18))
    sv.add(callout(160, 420, 300, 300, None, rows=['Ven: basıyla', 'kapanır'], size=19))
    sv.add(callout(680, 450, 600, 324, 'Median sinir', MUTED, size=18))
    sv.add(text(400, 594, 'Ucu kaybedersen iğneyi değil probu ilerlet, ucu yeniden bul', 16, MUTED, 'middle'))
    save(sv, 'damar-kisa-eksen')


def damar_uzun():
    sv = Svg(); T = 'Uzun eksen: iğnenin tamamı'
    badge(sv, 'teknik', T)
    s = lin(sv, seed=113)
    s.tissue(s.band(0, 70), 0.5)
    s.tissue(s.band(70, 480), 0.38)
    s.fluid('M140 250 Q400 244 660 252 L660 318 Q400 326 140 316 Z')
    s.bright('M140 249 Q400 243 660 251', 3, 0.8); s.bright('M140 317 Q400 325 660 319', 3, 0.8)
    s.bright('M150 100 L420 280', 5, 0.98)
    s.put('top', '<path d="M150 100 L420 280" stroke="#fff" stroke-width="2"/>')
    for k in range(1, 4):
        s.put('bright', '<path d="M%d %d L%d %d" stroke="%s" stroke-width="3" opacity="%.2f"/>' % (150, 100 + k * 26, 420, 280 + k * 26, gray(0.8), 0.5 / k))
    s.render()
    sv.add(callout(600, 160, 330, 220, None, GREEN, rows=['İğne gövdesi ve ucu', 'tek kesitte'], size=19))
    sv.add(callout(650, 410, 560, 300, 'Ven (uzunlamasına)', size=19))
    sv.add(callout(180, 470, 300, 340, 'Yansıma (reverberasyon)', MUTED, size=17))
    sv.add(text(400, 594, 'Kateterin en az 2/3\'ü damar içinde kalmalı', 17, MUTED, 'middle'))
    save(sv, 'damar-uzun-eksen')


# ================================================================ BLUE
def blue_noktalar():
    sv = Svg(); T = 'BLUE noktaları'
    badge(sv, 'genel', T)
    Tt = torso(sv, 30, 70, 0.92, arms=True)
    pts = [(160, 196, 'Ü'), (150, 262, 'A'), (108, 300, 'P'), (280, 196, 'Ü'), (290, 262, 'A'), (332, 300, 'P')]
    for x, y, l in pts:
        X, Y = Tt(x, y)
        c = {'Ü': TEAL, 'A': YEL, 'P': RED}[l]
        sv.add('<circle cx="%.1f" cy="%.1f" r="15" fill="%s"/>' % (X, Y, c) + text(X, Y + 6, l, 16, '#141414', 'middle', 700, halo=False))
    rows = [(TEAL, 'Ü', 'Üst BLUE noktası', ['İki el yan yana göğüste (üstteki', 'el klavikula altında): üst elin ortası']),
            (YEL, 'A', 'Alt BLUE noktası', ['Alttaki elin avuç ortası']),
            (RED, 'P', 'PLAPS noktası', ['Alt noktanın hizasında, arka', 'aksiller hatta (sırtüstü hastada)'])]
    x0, y0 = 450, 100
    sv.add('<rect x="%d" y="%d" width="340" height="480" rx="16" fill="#1C2227" stroke="#2C353D" stroke-width="2"/>' % (x0 - 14, y0 - 14))
    for i, (c, l, a, b) in enumerate(rows):
        y = y0 + 34 + i * 140
        sv.add('<circle cx="%d" cy="%d" r="15" fill="%s"/>' % (x0 + 14, y - 7, c) + text(x0 + 14, y, l, 16, '#141414', 'middle', 700, halo=False))
        sv.add(text(x0 + 40, y, a, 21, INK, weight=600))
        for j, ln in enumerate(b):
            sv.add(text(x0 + 40, y + 30 + j * 26, ln, 18, MUTED))
    sv.add(text(x0, 560, 'Her noktada: kayma, A/B çizgisi,', 17, MUTED) + text(x0, 584, 'konsolidasyon, sıvı', 17, MUTED))
    save(sv, 'blue-noktalar')


def akciger_b():
    sv = Svg(); T = 'B çizgileri'
    badge(sv, 'patoloji', T)
    s = efast.lung_screen(sv, blines=True); s.render()
    sv.add(callout(720, 200, 470, 246, 'Plevra çizgisi', size=19))
    sv.add(callout(720, 420, 474, 420, None, RED, rows=['Plevradan ekranın', 'dibine uzanan,', 'A çizgilerini silen', 'dikey çizgiler'], size=19))
    sv.add(text(400, 594, 'Bir aralıkta ≥ 3 B çizgisi: interstisyel sendrom (ödem, pnömoni, ARDS)', 16, MUTED, 'middle'))
    save(sv, 'akciger-b-cizgileri')


def akciger_kons():
    sv = Svg(); T = 'Konsolidasyon (pnömoni)'
    badge(sv, 'patoloji', T)
    s = Screen(sv, 'convex', seed=121)
    efast.skin(s)
    s.tissue(s.band(182, 640), 0.22)
    cons = smooth([(250, 190), (560, 190), (600, 300), (520, 360), (470, 330), (430, 390), (380, 350), (330, 400), (280, 340), (230, 300)], close=True)
    s.tissue(cons, 0.5)
    for (a, b) in (((300, 240), (380, 290)), ((420, 230), (470, 300)), ((500, 250), (540, 290))):
        s.bright('M%d %d L%d %d' % (a + b), 4, 0.95)
    s.bright(smooth([(230, 300), (280, 340), (330, 400), (380, 350), (430, 390), (470, 330), (520, 360), (600, 300)]), 4, 0.85)
    s.render()
    sv.add(callout(160, 220, 280, 240, None, rows=['Karaciğer gibi', 'doku (hepatizasyon)'], size=19))
    sv.add(callout(680, 210, 450, 266, None, rows=['Dinamik hava', 'bronkogramı'], size=19))
    sv.add(callout(680, 470, 470, 336, None, RED, rows=['Düzensiz alt sınır:', 'parçalı (shred) işareti'], size=19))
    save(sv, 'akciger-konsolidasyon')


def akciger_sivi():
    sv = Svg(); T = 'Plevral sıvı (PLAPS)'
    badge(sv, 'patoloji', T)
    s = efast.ruq_base(sv)
    s.fluid(smooth([(318, 150), (252, 259), (222, 378), (227, 504), (268, 640), (0, 640), (0, 150)], close=True), 0.04)
    s.blob(smooth([(120, 300), (170, 260), (210, 300), (200, 360), (150, 400), (110, 380)], close=True), 0.5)
    s.bright('M318 150 Q150 360 268 640', 6, 0.96)
    s.render()
    sv.add(callout(160, 220, 220, 250, None, RED, rows=['Anekoik sıvı'], size=19))
    sv.add(callout(130, 470, 150, 380, None, INK, rows=['Sıvıda yüzen', 'atelektatik akciğer'], size=18))
    sv.add(callout(640, 200, 470, 250, 'Karaciğer'))
    sv.add(callout(90, 560, 242, 560, 'Diyafram', size=18))
    sv.add(text(790, 590, 'M modda sinüzoid işareti', 16, MUTED, 'end'))
    save(sv, 'akciger-plevral-sivi')


def build(out):
    global OUT
    OUT = out
    efast.OUT = out
    aort_prob(); aort_normal(); aort_aaa(); aort_long()
    dvt_prob(); dvt_femoral_normal(); comp_pair('dvt-kompresyon-normal', 'Kompresyon: normal', 'normal', False)
    comp_pair('dvt-kompresyon-dvt', 'Kompresyon: DVT', 'patoloji', True); dvt_popliteal()
    goz_prob(); goz_normal(); goz_rd(); goz_vitre(); goz_onsd()
    damar_prob(); damar_kisa(); damar_uzun()
    blue_noktalar(); akciger_b(); akciger_kons(); akciger_sivi()


def forearm(sv):
    """Sağ ön kol ve el (dorsal), dirsek solda."""
    g = '<path d="M20 230 Q160 214 300 236 L330 240 Q360 226 400 226 L420 236 Q434 250 420 262 L400 300 Q360 312 330 300 L300 304 Q160 330 20 322 Z" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (BODY, BODYL)
    for k, y in enumerate((232, 248, 264, 280)):
        g += '<path d="M410 %d Q440 %d 456 %d" stroke="%s" stroke-width="12" stroke-linecap="round" fill="none"/>' % (y, y - 2, y + 2, BODYL)
    g += '<path d="M380 300 Q400 324 420 330" stroke="%s" stroke-width="12" stroke-linecap="round" fill="none"/>' % BODYL
    g += text(40, 380, 'Sağ ön kol (dorsal)', 17, MUTED) + text(30, 214, 'Dirsek', 16, MUTED) + text(380, 210, 'El', 16, MUTED)
    sv.add(g)
