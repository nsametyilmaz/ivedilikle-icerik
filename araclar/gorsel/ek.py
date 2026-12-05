# Safra kesesi, böbrek, erken gebelik, yumuşak doku ve kırık USG görselleri.
import random
from svgkit import *
import efast, diger

OUT = None


def save(sv, name):
    sv.save(os.path.join(OUT, name + '.svg'))


def prob(name, title, kind, pts, rows, extra=None, beam=None):
    efast.OUT = OUT
    efast.prob_sayfa(name, title, kind, pts, rows, extra=extra, beam=beam)


def stone(s, x, y, r=16, shadow=True):
    s.blob(smooth([(x - r, y + 2), (x - r * .6, y - r * .7), (x + r * .5, y - r * .8), (x + r, y), (x + r * .3, y + r * .5), (x - r * .6, y + r * .5)], close=True), 0.97)
    if shadow:
        s.shadow(x - r + 3, x + r - 3, y + r * .4)


# ================================================================ SAFRA KESESİ
GB = [(260, 330), (330, 290), (430, 282), (540, 300), (610, 330), (600, 372), (520, 392), (420, 394), (320, 384), (262, 364)]


def gb_base(sv, wall=3, fluid=False, seed=131):
    s = Screen(sv, 'convex', seed=seed)
    efast.skin(s)
    s.tissue(s.band(182, 640), 0.44)  # karaciğer
    efast.portal(s, ((300, 230, 12, 7), (560, 230, 10, 6)))
    # portal ven (derinde) ve ana lob fissürü (ünlem işareti)
    s.fluid(ellipse(520, 500, 60, 26, -8), 0.06)
    s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="5"/>' % (ellipse(520, 500, 63, 29, -8), gray(0.9)))
    s.bright('M560 398 Q560 440 540 470', 3, 0.85)
    gb = smooth(GB, close=True)
    if fluid:
        s.fluid(smooth([(250, 316), (330, 272), (440, 262), (560, 284), (630, 330), (610, 392), (520, 412), (420, 414), (300, 404), (240, 370)], close=True), 0.04)
    if wall > 3:
        s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="%d"/>' % (gb, gray(0.72), wall * 4))
        s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="%d" opacity=".9"/>' % (gb, gray(0.22), wall))
    s.fluid(gb, 0.03)
    s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (gb, gray(0.9)))
    return s


def safra_normal():
    sv = Svg(); T = 'Safra kesesi: normal'
    badge(sv, 'normal', T)
    s = gb_base(sv); s.render()
    sv.add(callout(150, 250, 300, 330, None, GREEN, rows=['Anekoik, armut', 'biçimli kese'], size=19))
    sv.add(callout(700, 260, 590, 316, None, GREEN, rows=['Duvar ince', '(< 3 mm)'], size=19))
    sv.add(callout(700, 450, 552, 430, None, rows=['Ana lob fissürü', '(kese ile portal ven', 'arası: "ünlem")'], size=18))
    sv.add(callout(200, 520, 470, 505, 'Portal ven', size=19))
    hint(sv, 'Uzun eksen · ekranın solu = baş', T)
    save(sv, 'safra-normal')


def safra_tas():
    sv = Svg(); T = 'Safra taşı'
    badge(sv, 'patoloji', T)
    s = gb_base(sv, seed=133)
    stone(s, 520, 372, 18); stone(s, 470, 378, 13)
    s.render()
    sv.add(callout(700, 250, 520, 360, None, RED, rows=['Parlak ekojenik', 'odak (taş)'], size=19))
    sv.add(callout(700, 480, 510, 470, None, RED, rows=['Arkasında temiz', 'akustik gölge'], size=19))
    sv.add(callout(150, 250, 320, 330, 'Kese lümeni', size=19))
    hint(sv, 'Hastayı sol yana çevir: taş yer değiştirir', T)
    save(sv, 'safra-tas')


def safra_kolesistit():
    sv = Svg(); T = 'Akut kolesistit'
    badge(sv, 'patoloji', T)
    s = gb_base(sv, wall=5, fluid=True, seed=135)
    stone(s, 286, 352, 15)
    s.render()
    sv.add(caliper(430, 266, 430, 290, None))
    sv.add(callout(700, 200, 438, 276, None, RED, rows=['Duvar kalınlaşması', '> 3 mm (ön duvardan ölç)'], size=19))
    sv.add(callout(700, 440, 600, 396, None, RED, rows=['Perikolesistik', 'sıvı'], size=19))
    sv.add(callout(130, 470, 286, 360, None, RED, rows=['Boyuna oturmuş', 'taş'], size=19))
    sv.add(text(400, 594, '+ Ultrasonografik Murphy: prob basısıyla en hassas nokta kesenin üstü', 16, YEL, 'middle'))
    save(sv, 'safra-kolesistit')


def safra_cbd():
    sv = Svg(); T = 'Koledok çapı (porta hepatis)'
    badge(sv, 'olcum', T)
    s = Screen(sv, 'convex', seed=137)
    efast.skin(s)
    s.tissue(s.band(182, 640), 0.44)
    vessel = diger.vessel
    vessel(s, 400, 420, 70, 34, 0.9, 4)  # portal ven
    vessel(s, 352, 352, 22, 14, 0.8, 2.5)  # koledok
    vessel(s, 452, 356, 12, 10, 0.9, 3)  # hepatik arter
    s.render()
    sv.add(caliper(330, 352, 374, 352, None))
    sv.add(callout(160, 300, 340, 346, None, YEL, rows=['Koledok: iç-iç', 'ölç, < 6 mm'], size=19))
    sv.add(callout(660, 300, 462, 352, 'Hepatik arter', size=19))
    sv.add(callout(660, 470, 460, 430, 'Portal ven', size=19))
    sv.add(text(400, 590, '"Mickey Mouse": portal ven baş, koledok ve hepatik arter kulaklar · 60 yaş üstü her 10 yıl +1 mm', 15, MUTED, 'middle'))
    save(sv, 'safra-koledok')


def safra_prob():
    prob('safra-prob', 'Safra kesesi', 'convex', [(150, 326, -40, 'up'), (108, 300, 0, 'up')],
         [('Yer', ['Sağ kosta kenarı altı, orta', 'klavikular hat (subkostal)']),
          ('Yön', ['Uzun eksen; işaret başa,', 'sonra 90° çevir (kısa eksen)']),
          ('Olmazsa', ['İnterkostal pencere veya', 'hasta sol yana, derin nefes']),
          ('Açlık', ['Tok kese büzülür, duvar', 'kalın görünür'])])


# ================================================================ BÖBREK
def kid_screen(sv, grade=0, seed=141):
    s = Screen(sv, 'convex', seed=seed)
    efast.skin(s)
    s.tissue(s.band(182, 640), 0.42)
    cx, cy, rx, ry, rot = 410, 380, 190, 92, -6
    s.tissue(ellipse(cx, cy, rx + 16, ry + 14, rot), 0.56)
    cort = 0.30
    s.tissue(ellipse(cx, cy, rx, ry, rot), cort)
    if grade < 3:
        for t in (200, 240, 290, 330, 20, 70, 110, 150):
            px, py = ell_pt(cx, cy, rx - 40, ry - 28, rot, t)
            s.tissue(ellipse(px, py, 18, 12, rot + t + 90), 0.2)
    s.tissue(ellipse(cx, cy, rx - 80, ry - 48, rot), 0.75)
    if grade == 1:
        s.fluid(ellipse(cx, cy, rx - 120, 12, rot))
    elif grade == 2:
        s.fluid(ellipse(cx, cy, 52, 26, rot))
        for t in (150, 200, 250, 290, 340, 30):
            px, py = ell_pt(cx, cy, 108, 52, rot, t)
            s.fluid(ellipse(px, py, 24, 17, rot + t))
            mx, my = ell_pt(cx, cy, 60, 28, rot, t)
            s.fluid('M%.1f %.1f L%.1f %.1f' % (mx, my, px, py), extra=' stroke="#080808" stroke-width="16"')
    elif grade == 3:
        s.fluid(smooth([(260, 380), (300, 320), (380, 304), (470, 306), (550, 330), (580, 380), (540, 440), (450, 456), (350, 450), (280, 430)], close=True))
    return s


def bobrek_normal():
    sv = Svg(); T = 'Böbrek: normal'
    badge(sv, 'normal', T)
    s = kid_screen(sv); s.render()
    sv.add(callout(160, 250, 300, 330, 'Korteks', size=19))
    sv.add(callout(680, 250, 480, 362, None, rows=['Renal sinüs', '(parlak, yağ)'], size=19))
    sv.add(callout(680, 500, 520, 420, None, MUTED, rows=['Piramitler', '(hipoekoik)'], size=18))
    sv.add(text(400, 592, 'Normal böbrek: 10-12 cm · sinüs ortası bütün, ayrışma yok', 17, GREEN, 'middle'))
    save(sv, 'bobrek-normal')


def bobrek_hn(g):
    sv = Svg()
    T = {1: 'Hidronefroz: hafif', 2: 'Hidronefroz: orta', 3: 'Hidronefroz: ağır'}[g]
    badge(sv, 'patoloji', T)
    s = kid_screen(sv, g, 141 + g); s.render()
    lab = {1: (['Sinüs ortasında ince', 'anekoik ayrışma (pelvis)'], (410, 380)),
           2: (['Genişlemiş pelvis ve kaliksler', '("ayı pençesi"); korteks korunmuş'], (480, 340)),
           3: (['Balon gibi pelvikaliksiyel', 'sistem; korteks incelmiş'], (440, 380))}[g]
    sv.add(callout(150, 220, lab[1][0], lab[1][1], None, RED, rows=lab[0], size=19))
    if g == 3:
        sv.add(callout(690, 500, 580, 430, None, RED, rows=['İnce korteks'], size=19))
    sv.add(text(400, 592, 'Renal kolikte orta-ağır hidronefroz: daha büyük taş, girişim olasılığı daha yüksek', 15, MUTED, 'middle'))
    save(sv, 'bobrek-hidronefroz-' + {1: 'hafif', 2: 'orta', 3: 'agir'}[g])


def bobrek_mesane():
    sv = Svg(); T = 'Mesane hacmi'
    badge(sv, 'olcum', T)
    for i, (lab, kind) in enumerate((('Transvers: genişlik, derinlik', 't'), ('Sagital: uzunluk', 's'))):
        x0 = 30 + i * 390
        s = Screen(sv, 'convex', cx=x0 + 175, top=30, r0=80, r1=470, ang=30, seed=151 + i, marker='left')
        s.tissue(s.band(70, 120), 0.5)
        s.tissue(s.band(120, 470), 0.34)
        bl = smooth([(x0 + 70, 240), (x0 + 175, 200), (x0 + 285, 240), (x0 + 300, 330), (x0 + 240, 400), (x0 + 110, 400), (x0 + 50, 330)], close=True) if kind == 't' else \
            smooth([(x0 + 60, 260), (x0 + 175, 210), (x0 + 300, 250), (x0 + 290, 360), (x0 + 175, 400), (x0 + 70, 370)], close=True)
        s.fluid(bl); s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (bl, gray(0.85)))
        s.render()
        sv.add(text(x0 + 175, 86, lab, 18, INK, 'middle', 600))
        if kind == 't':
            sv.add(caliper(x0 + 52, 320, x0 + 298, 320, None) + caliper(x0 + 175, 202, x0 + 175, 400, None))
            sv.add(text(x0 + 120, 312, 'G', 20, YEL, weight=700) + text(x0 + 186, 260, 'D', 20, YEL, weight=700))
        else:
            sv.add(caliper(x0 + 62, 300, x0 + 296, 300, None) + text(x0 + 175, 290, 'U', 20, YEL, 'middle', 700))
    sv.add(text(400, 540, 'Hacim (mL) ≈ uzunluk × genişlik × derinlik (cm) × 0,52', 21, YEL, 'middle', 600))
    sv.add(text(400, 572, 'İşeme sonrası > 100-150 mL anlamlı rezidü · retansiyonda sıklıkla > 400 mL', 17, MUTED, 'middle'))
    save(sv, 'bobrek-mesane-hacmi')


def bobrek_prob():
    prob('bobrek-prob', 'Böbrek ve mesane', 'convex', [(100, 330, -10, 'up'), (340, 300, 10, 'up'), (220, 494, -90, 'up')],
         [('Sağ böbrek', ['Orta-arka aksiller hat; karaciğer', 'pencere olur (sağ üst kadran gibi)']),
          ('Sol böbrek', ['Daha arka ve yukarı']),
          ('Yön', ['Uzun eksen (işaret başa), sonra', 'kısa eksen; her iki böbreği kıyasla']),
          ('Mesane', ['Suprapubik; hacim, taş, jet'])])


# ================================================================ ERKEN GEBELİK
def uterus(sv, kind, seed=161):
    s = Screen(sv, 'convex', seed=seed)
    efast.skin(s)
    s.tissue(s.band(182, 640), 0.33)
    bl = smooth([(470, 200), (600, 196), (700, 230), (720, 300), (640, 300), (520, 270), (450, 240)], close=True)
    s.fluid(bl); s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (bl, gray(0.85)))
    ut = smooth([(160, 300), (260, 250), (420, 262), (560, 320), (640, 370), (560, 430), (420, 450), (260, 440), (170, 390)], close=True)
    s.tissue(ut, 0.48)
    if kind in ('iup', 'embriyo'):
        s.tissue(ellipse(330, 350, 90, 64, -8), 0.72)  # desidua
        s.fluid(ellipse(330, 350, 66, 44, -8), 0.03)  # gebelik kesesi
        s.put('bright', '<circle cx="%d" cy="%d" r="15" fill="none" stroke="%s" stroke-width="4"/>' % (300, 348, gray(0.95)))  # yolk kesesi
        if kind == 'embriyo':
            s.blob(smooth([(330, 362), (352, 344), (380, 346), (388, 362), (360, 376)], close=True), 0.6)
    else:
        s.bright('M190 352 Q360 340 600 372', 3, 0.8)  # endometrium çizgisi, boş
    if kind == 'bos':
        s.fluid(smooth([(560, 450), (640, 410), (700, 430), (690, 500), (600, 520), (540, 500)], close=True))
    if kind == 'interstisyel':
        s.tissue(ellipse(170, 330, 66, 52, 0), 0.72)
        s.fluid(ellipse(160, 330, 46, 34, 0))
    return s


def gebelik_iup():
    sv = Svg(); T = 'Rahim içi gebelik (RİG)'
    badge(sv, 'normal', T)
    s = uterus(sv, 'iup'); s.render()
    sv.add(callout(150, 250, 300, 340, None, GREEN, rows=['Kese içinde yolk', 'kesesi = kesin RİG'], size=19))
    sv.add(callout(690, 420, 400, 380, None, rows=['Gebelik kesesi,', 'ekojenik desidua halkası'], size=18))
    sv.add(callout(700, 180, 620, 240, 'Mesane', size=19))
    sv.add(callout(160, 500, 260, 430, 'Uterus', size=19))
    hint(sv, 'Sagital · ekranın solu = baş', T)
    save(sv, 'gebelik-rig')


def gebelik_embriyo():
    sv = Svg(); T = 'Embriyo ve kalp hızı (M mod)'
    badge(sv, 'normal', T)
    s = uterus(sv, 'embriyo', 163); s.render()
    sv.add(callout(150, 230, 362, 358, None, GREEN, rows=['Fetal kutup', '(embriyo)'], size=19))
    sv.add('<rect x="470" y="440" width="300" height="120" rx="8" fill="%s" stroke="#3A444D" stroke-width="2"/>' % gray(0.1))
    pts = [(480 + i * 4, 500 + 26 * math.sin(i * 0.55)) for i in range(72)]
    sv.add('<path d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (smooth(pts), gray(0.9)))
    sv.add(text(620, 434, 'M mod: kalp hızını ölç', 17, YEL, 'middle'))
    sv.add(text(40, 590, 'Erken gebelikte Doppler değil M mod kullan (ALARA)', 16, MUTED))
    save(sv, 'gebelik-embriyo-mmod')


def gebelik_bos():
    sv = Svg(); T = 'Boş uterus + serbest sıvı'
    badge(sv, 'patoloji', T)
    s = uterus(sv, 'bos', 165); s.render()
    sv.add(callout(150, 240, 330, 346, None, rows=['Boş uterus', '(ince endometrium)'], size=19))
    sv.add(callout(700, 560, 620, 480, None, RED, rows=['Douglas\'ta sıvı'], size=19))
    sv.add(text(400, 594, 'β-hCG + boş uterus + serbest sıvı = aksi kanıtlanana dek ektopik · Morison\'a da bak', 15, RED, 'middle'))
    save(sv, 'gebelik-bos-uterus')


def gebelik_interstisyel():
    sv = Svg(); T = 'Uterus kenarında kese: interstisyel?'
    badge(sv, 'patoloji', T)
    s = uterus(sv, 'interstisyel', 167); s.render()
    sv.add(caliper(110, 330, 124, 330, None))
    sv.add(callout(160, 470, 170, 384, None, RED, rows=['Kesenin çevresinde', 'miyometriyum < 5 mm'], size=19))
    sv.add(callout(690, 420, 400, 360, None, rows=['Endometrium boşluğu', 'kese ile bağlantısız'], size=18))
    sv.add(text(400, 594, 'Kese her yönde ≥ 5-8 mm miyometriyumla çevrili olmalı', 16, MUTED, 'middle'))
    save(sv, 'gebelik-interstisyel')


def gebelik_prob():
    prob('gebelik-prob', 'Erken gebelik (transabdominal)', 'convex', [(220, 470, 0, 'up'), (220, 500, -90, 'up')],
         [('Yer', ['Suprapubik, mesane dolu']),
          ('Yön', ['Sagital (işaret başa) ve', 'transvers (işaret hastanın sağına)']),
          ('Aranan', ['Kese + yolk kesesi veya embriyo,', 'uterus içinde']),
          ('Unutma', ['Morison poşuna da bak;', 'transvajinal daha duyarlı'])])


# ================================================================ YUMUŞAK DOKU
def soft(sv, kind, seed=171):
    s = diger.lin(sv, seed=seed)
    s.tissue(s.band(0, 50), 0.62)  # dermis
    s.bright('M150 142 L650 142', 3, 0.85)
    s.tissue(s.band(50, 220), 0.36)  # subkutan yağ
    for yy in (190, 230, 270):
        s.put('tissue', '<path d="M150 %d Q300 %d 450 %d T650 %d" fill="none" stroke="%s" stroke-width="2"/>' % (yy, yy - 8, yy + 4, yy - 4, gray(0.6)))
    s.bright('M150 312 L650 312', 5, 0.92)  # fasya
    s.tissue(s.band(222, 480), 0.4)
    for yy in range(340, 560, 26):
        s.bright('M150 %d L650 %d' % (yy, yy + 8), 1.5, 0.55)
    if kind == 'selulit':
        rnd = random.Random(2)
        for i in range(34):
            x = 160 + (i % 9) * 56 + rnd.random() * 10; y = 160 + (i // 9) * 38 + rnd.random() * 10
            s.fluid(smooth([(x, y), (x + 30, y + 3), (x + 34, y + 14), (x + 4, y + 18)], close=True), 0.16)
    if kind == 'apse':
        ab = smooth([(300, 190), (400, 170), (510, 200), (530, 260), (470, 300), (360, 300), (290, 260)], close=True)
        s.fluid(ab, 0.12)
        rnd = random.Random(4)
        for i in range(50):
            x = 330 + rnd.random() * 170; y = 200 + rnd.random() * 80
            s.put('bright', '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" opacity=".6"/>' % (x, y, 1.5 + rnd.random() * 2, gray(0.5)))
        s.put('bright', '<path d="%s" fill="none" stroke="%s" stroke-width="4"/>' % (ab, gray(0.7)))
        s.put('top', '<path d="M310 300 L520 300 L520 572 L310 572 Z" fill="#fff" opacity=".08"/>')
    if kind == 'nekrotizan':
        s.fluid('M150 306 Q400 296 650 308 L650 322 Q400 330 150 320 Z')
        for x in (300, 420, 520):
            s.blob(smooth([(x - 14, 220), (x, 212), (x + 14, 220), (x, 226)], close=True), 0.98)
            s.put('shadow', '<path d="M%d 226 L%d 226 L%d 572 L%d 572 Z" fill="%s" opacity=".7"/>' % (x - 12, x + 12, x + 16, x - 16, gray(0.55)))
    if kind == 'yabanci':
        s.blob('M330 200 L470 214 L468 222 L328 208 Z', 0.98)
        s.put('fluid', '<path d="%s" fill="%s" fill-rule="evenodd"/>' % (ellipse(400, 211, 88, 22, 6) + ' ' + ellipse(400, 211, 74, 10, 6), gray(0.12)))
        s.shadow(334, 466, 222)
    return s


def soft_img(kind):
    sv = Svg()
    T = {'normal': 'Yumuşak doku: normal katmanlar', 'selulit': 'Selülit: kaldırım taşı', 'apse': 'Apse',
         'nekrotizan': 'Nekrotizan enfeksiyon şüphesi', 'yabanci': 'Yabancı cisim'}[kind]
    badge(sv, 'normal' if kind == 'normal' else 'patoloji', T)
    s = soft(sv, kind, 171 + len(kind)); s.render()
    if kind == 'normal':
        sv.add(callout(110, 120, 160, 120, None, rows=['Deri'], size=18))
        sv.add(callout(110, 230, 160, 230, None, rows=['Cilt altı', 'yağ'], size=18))
        sv.add(callout(110, 318, 160, 312, None, rows=['Fasya'], size=18))
        sv.add(callout(110, 430, 160, 430, None, rows=['Kas'], size=18))
        sv.add(text(400, 594, 'Karşı taraf aynı bölgeyle kıyasla', 17, GREEN, 'middle'))
    elif kind == 'selulit':
        sv.add(callout(700, 230, 600, 230, None, RED, rows=['Yağ lobülleri arasında', 'ödem: kaldırım taşı'], size=18))
        sv.add(text(400, 594, 'Sıvı koleksiyonu yok: drenaj gerekmez', 17, MUTED, 'middle'))
    elif kind == 'apse':
        sv.add(callout(700, 200, 500, 240, None, RED, rows=['Hipo-anekoik koleksiyon,', 'içinde döküntü'], size=18))
        sv.add(callout(700, 450, 480, 420, None, MUTED, rows=['Arkada akustik', 'güçlenme'], size=18))
        sv.add(text(400, 594, 'Bası ile içerik dalgalanır (squish) · merkezde Doppler akımı yok', 16, YEL, 'middle'))
    elif kind == 'nekrotizan':
        sv.add(callout(700, 200, 534, 220, None, RED, rows=['Cilt altı hava:', 'kirli gölge'], size=18))
        sv.add(callout(700, 380, 600, 314, None, RED, rows=['Fasya boyunca', 'sıvı (> 2-4 mm)'], size=18))
        sv.add(text(400, 594, 'STAFF: kalınlaşma, hava, fasyal sıvı · normal USG dışlamaz, cerrahiyi geciktirme', 15, MUTED, 'middle'))
    else:
        sv.add(callout(700, 180, 470, 214, None, RED, rows=['Hiperekoik cisim'], size=19))
        sv.add(callout(700, 300, 480, 222, None, RED, rows=['Hipoekoik halka', '(ödem / granülasyon)'], size=18))
        sv.add(callout(700, 450, 440, 400, None, MUTED, rows=['Gölge (taş, tahta)', 'veya kuyruklu yıldız', '(metal, cam)'], size=18))
    save(sv, 'yumusak-' + kind)


def yumusak_prob():
    sv = Svg()
    def draw(sv):
        diger.arm(sv, False)
        sv.add('<ellipse cx="250" cy="270" rx="60" ry="34" fill="#C2362B" opacity=".35"/>')
        sv.add(probe('linear', 250, 270, 90, 0.9, 'up'))
        sv.add(probe('linear', 250, 270, 0, 0.9, 'up'))
        sv.add(text(250, 200, 'kızarık alan', 16, '#F08A80', 'middle'))
    diger.body_panel(sv, draw, 'linear', [
        ('Yer', ['Lezyonun üstü ve çevresi;', 'bol jel, bası hafif']),
        ('Yön', ['İki düzlemde (enine + boyuna)', 'tara, sınırları çiz']),
        ('Karşılaştır', ['Karşı tarafın aynı bölgesi']),
        ('Doppler', ['Koleksiyonu damardan ayırır;', 'apse merkezinde akım yok'])], 'Yumuşak doku')
    save(sv, 'yumusak-prob')


# ================================================================ KIRIK
def bone(sv, kind, seed=191):
    s = diger.lin(sv, seed=seed)
    s.tissue(s.band(0, 40), 0.6)
    s.tissue(s.band(40, 480), 0.38)
    for yy in range(160, 300, 22):
        s.bright('M150 %d L650 %d' % (yy, yy + 4), 1.5, 0.55)
    if kind == 'normal':
        s.bright('M150 312 Q400 304 650 312', 7, 0.98); s.shadow(150, 650, 316)
    elif kind == 'kirik':
        s.tissue(smooth([(330, 290), (400, 250), (470, 292), (430, 330), (370, 330)], close=True), 0.16)  # hematom
        s.bright('M150 312 Q290 306 392 312', 7, 0.98); s.shadow(150, 392, 316)
        s.bright('M408 336 Q520 332 650 338', 7, 0.98); s.shadow(408, 650, 340)
    elif kind == 'torus':
        s.bright('M150 312 Q330 306 380 312 Q404 286 428 312 Q520 306 650 312', 7, 0.98); s.shadow(150, 650, 318)
    elif kind == 'kaburga':
        s.bright('M150 260 Q300 254 380 262', 7, 0.98); s.shadow(150, 380, 266)
        s.bright('M394 270 Q520 266 650 272', 7, 0.98); s.shadow(394, 650, 276)
    return s


def kirik_img(kind):
    sv = Svg()
    T = {'normal': 'Kemik korteksi: normal', 'kirik': 'Kırık: korteks kesintisi', 'torus': 'Torus (buckle) kırığı', 'kaburga': 'Kaburga kırığı'}[kind]
    badge(sv, 'normal' if kind == 'normal' else 'patoloji', T)
    s = bone(sv, kind); s.render()
    if kind == 'normal':
        sv.add(callout(700, 250, 520, 308, None, GREEN, rows=['Düz, kesintisiz,', 'parlak korteks'], size=19))
        sv.add(callout(700, 450, 520, 440, None, MUTED, rows=['Arkasında gölge'], size=18))
        sv.add(text(400, 594, 'Uzun eksen; kemiği 4 yüzden tara (dorsal, volar, radial, ulnar)', 16, MUTED, 'middle'))
    elif kind == 'kirik':
        sv.add(callout(700, 200, 400, 322, None, RED, rows=['Korteks kesintisi', 've basamak'], size=19))
        sv.add(callout(130, 230, 360, 300, None, RED, rows=['Hematom', '(hipoekoik)'], size=19))
        sv.add(text(400, 594, 'Redüksiyondan sonra basamağın düzeldiğini USG ile kontrol et', 16, MUTED, 'middle'))
    elif kind == 'torus':
        sv.add(callout(700, 220, 404, 292, None, RED, rows=['Kortekste kabarıklık,', 'kesinti yok'], size=19))
        sv.add(text(400, 594, 'Çocukta distal radius; metafizde ara', 16, MUTED, 'middle'))
    else:
        sv.add(callout(700, 200, 388, 266, None, RED, rows=['Kaburga korteksinde', 'kesinti / basamak'], size=19))
        sv.add(callout(130, 440, 300, 380, None, MUTED, rows=['Ağrılı noktanın', 'tam üstünde tara'], size=18))
        sv.add(text(400, 594, 'Aynı pencerede plevrayı da kontrol et: pnömotoraks, hemotoraks', 16, YEL, 'middle'))
    save(sv, 'kirik-' + kind)


def kirik_prob():
    sv = Svg()
    def draw(sv):
        diger.forearm(sv)
        sv.add(probe('linear', 300, 248, 90, 0.9, 'up'))
        sv.add(text(300, 196, 'distal radius', 16, YEL, 'middle'))
        sv.add(arrow(300, 200, 300, 222, YEL, 2.5, 9))
    diger.body_panel(sv, draw, 'linear', [
        ('Yer', ['Hassas noktanın üstü,', 'kemiğin uzun ekseni boyunca']),
        ('Yön', ['Uzun eksen, sonra kısa eksen;', '4 yüzden (dorsal-volar-yanlar)']),
        ('Karşılaştır', ['Karşı taraf ve fizis (büyüme', 'plağı kırık sanılmasın)']),
        ('Kullanım', ['Çocuk ön kol, kaburga, sternum;', 'redüksiyon kontrolü, blok'])], 'Kırık (kas-iskelet)')
    save(sv, 'kirik-prob')


def build(out):
    global OUT
    OUT = out
    diger.OUT = out
    safra_prob(); safra_normal(); safra_tas(); safra_kolesistit(); safra_cbd()
    bobrek_prob(); bobrek_normal(); bobrek_hn(1); bobrek_hn(2); bobrek_hn(3); bobrek_mesane()
    gebelik_prob(); gebelik_iup(); gebelik_embriyo(); gebelik_bos(); gebelik_interstisyel()
    yumusak_prob()
    for k in ('normal', 'selulit', 'apse', 'nekrotizan', 'yabanci'):
        soft_img(k)
    kirik_prob()
    for k in ('normal', 'kirik', 'torus', 'kaburga'):
        kirik_img(k)
