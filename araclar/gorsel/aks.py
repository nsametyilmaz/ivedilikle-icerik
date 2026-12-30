# Akut koroner sendrom şemaları (özgün çizim) -> content/images/kardiyo
import os
from svgkit import *

BLUE, MOR = '#7FB2F0', '#C9A2F2'
GRID, GRID5 = '#22292F', '#313A42'

# ---------------------------------------------------------------- EKG çizici
# Vuru: qrs = [(x, mm)] düz çizgi, st = [(x, mm)] J noktasından başlayan yumuşak eğri. x birimi: küçük kare (0,04 sn).
P = [(-4.2, 0), (-3.4, .55), (-2.6, .9), (-1.8, .5), (-1.1, 0)]


def smooth(pts):
    o = ''
    n = len(pts)
    for i in range(n - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)]
        k = 1 / 6
        c1 = (p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k)
        c2 = (p2[0] - (p3[0] - p1[0]) * k, p2[1] - (p3[1] - p1[1]) * k)
        o += ' C%.1f %.1f %.1f %.1f %.1f %.1f' % (*c1, *c2, *p2)
    return o


def ekg(sv, x, y, w, h, vuru, base=None, s=6, periyot=22, n=None, col=INK, x0=6, p=P, sw=2.6):
    """x,y,w,h: kâğıt alanı; base: izoelektrik çizginin y'si; s: 1 mm = kaç px."""
    base = base or y + h * .6
    cid = sv.uid('c')
    sv.d('<clipPath id="%s"><rect x="%d" y="%d" width="%d" height="%d" rx="8"/></clipPath>' % (cid, x, y, w, h))
    g = '<rect x="%d" y="%d" width="%d" height="%d" fill="#1A2025"/>' % (x, y, w, h)
    a = b = ''
    i = 0
    while i * s <= w:
        c = 'M%.1f %dv%d' % (x + i * s, y, h)
        if i % 5: a += c
        else: b += c
        i += 1
    k0 = -int((base - y) // s)
    k = k0
    while base + k * s <= y + h:
        c = 'M%d %.1fh%d' % (x, base + k * s, w)
        if k % 5: a += c
        else: b += c
        k += 1
    g += '<path d="%s" stroke="%s" stroke-width="1"/><path d="%s" stroke="%s" stroke-width="1.3"/>' % (a, GRID, b, GRID5)
    qrs, st = vuru
    X = lambda t: x + (x0 + t) * s
    Y = lambda mm: base - mm * s
    d = 'M%.1f %.1f' % (x, base)
    n = n or int((w / s - x0 + 6) // periyot) + 1
    for j in range(n):
        o = j * periyot
        if p:
            pp = [(X(t + o), Y(m)) for t, m in p]
            d += ' L%.1f %.1f' % pp[0] + smooth(pp)
        d += ''.join(' L%.1f %.1f' % (X(t + o), Y(m)) for t, m in qrs)
        d += smooth([(X(t + o), Y(m)) for t, m in st])
    d += ' L%.1f %.1f' % (x + w, base)
    g += '<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"/>' % (d, col, sw)
    sv.add('<g clip-path="url(#%s)">%s</g>' % (cid, g))
    return X, Y


def kutu(sv, x, y, w, h, col, rows, size=19, fill='#1E252B', baslik=None):
    sv.add('<rect x="%d" y="%d" width="%d" height="%d" rx="12" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, w, h, fill, col))
    n = len(rows) + (1 if baslik else 0)
    y0 = y + h / 2 - (n - 1) * size * .65 + size * .35
    if baslik:
        sv.add(text(x + w / 2, y0, baslik, size + 2, col, 'middle', 700, halo=False))
        y0 += size * 1.35
    for i, r in enumerate(rows):
        sv.add(text(x + w / 2, y0 + i * size * 1.3, r, size, INK, 'middle', halo=False))


def panel(sv, x, y, w, h, vuru, ad, alt, col=RED, base=None, s=5, **k):
    sv.add(text(x, y - 8, ad, 19, col, 'start', 700))
    r = ekg(sv, x, y, w, h, vuru, base, s, **k)
    sv.add(lines(x, y + h + 21, alt, 16, INK, lh=1.25))
    return r


NORMAL = ([(0, 0), (.4, -.6), (1, 8), (1.7, -1.8), (2.1, 0)], [(2.1, 0), (4, .1), (5.6, .7), (7.6, 2.6), (9.2, .8), (10.4, 0)])


# ---------------------------------------------------------------- 1 zaman çizelgesi
def zaman(out):
    sv = Svg(); badge(sv, 'sema', 'STEMİ: saat ne zaman işliyor?', 'İlk tıbbi temas (İTT) saati sıfırlar; hedefler buradan sayılır')
    # üst: ortak
    sv.add('<line x1="60" y1="190" x2="745" y2="190" stroke="%s" stroke-width="4"/>' % MUTED)
    for x, a, b, c in ((60, 'İTT', '0 dk', INK), (230, 'EKG', '≤ 10 dk', YEL), (390, 'STEMİ tanısı', 'karar, ekibi ara', TEAL)):
        sv.add('<circle cx="%d" cy="190" r="11" fill="%s"/>' % (x, c))
        sv.add(text(x if x > 80 else 50, 160, a, 22, c, 'middle' if x > 80 else 'start', 700)); sv.add(text(x if x > 80 else 50, 226, b, 18, INK, 'middle' if x > 80 else 'start'))
    sv.add(text(640, 160, 'Karar sorusu', 21, YEL, 'middle', 700)); sv.add(text(640, 226, 'tel ≤ 120 dk içinde geçer mi?', 18, INK, 'middle'))
    # iki yol
    def yol(y, col, ad, pts, son):
        sv.add('<rect x="22" y="%d" width="756" height="136" rx="14" fill="#1E252B" stroke="%s" stroke-width="2"/>' % (y, col))
        sv.add(text(40, y + 32, ad, 21, col, weight=700, halo=False))
        sv.add('<line x1="60" y1="%d" x2="735" y2="%d" stroke="%s" stroke-width="4"/>' % (y + 82, y + 82, col))
        for x, a, b in pts:
            sv.add('<circle cx="%d" cy="%d" r="9" fill="%s"/>' % (x, y + 82, col))
            an = 'start' if x < 100 else ('end' if x > 700 else 'middle')
            sv.add(text(x + (-10 if an == 'start' else 10 if an == 'end' else 0), y + 64, a, 18, INK, an, 600, halo=False)); sv.add(text(x + (-10 if an == 'start' else 10 if an == 'end' else 0), y + 114, b, 18, col, an, 600, halo=False))
    yol(258, GREEN, 'EVET: primer PKG', ((60, 'EKG ile tanı', '0'), (400, 'PKG merkezine başvuru', 'tel geçişi ≤ 60 dk'), (735, 'Sevkle gelen', 'tel geçişi ≤ 90 dk')), '')
    yol(410, ORANGE, 'HAYIR: fibrinoliz + PKG merkezine sevk', ((60, 'Tanı', '0'), (235, 'Litik bolusu', '≤ 10 dk'), (450, 'ST kontrolü', '60-90 dk'), (735, 'Anjiyografi', '2-24 saat')), '')
    sv.add(text(400, 578, 'ACC/AHA 2025: İTT-cihaz ≤ 90 dk, sevkte ≤ 120 dk; litik ≤ 30 dk', 18, MUTED, 'middle'))
    sv.save(out + '/aks-zaman-cizelgesi.svg')


# ---------------------------------------------------------------- 2 reperfüzyon kararı
def karar(out):
    sv = Svg(); badge(sv, 'sema', 'Reperfüzyon kararı', None)
    kutu(sv, 150, 62, 500, 62, TEAL, ['STEMİ veya eşdeğeri, semptom < 12 saat'], 20)
    sv.add(arrow(400, 126, 400, 152))
    kutu(sv, 110, 154, 510, 66, RED, ['Şok, arrest sonrası, dirençli aritmi, akut KY?'], 20)
    sv.add(arrow(622, 187, 668, 187)); sv.add(text(643, 176, 'evet', 16, RED, 'middle'))
    kutu(sv, 672, 150, 114, 74, RED, ['Süreye', 'bakma: PKG'], 17)
    sv.add(arrow(400, 222, 400, 250)); sv.add(text(412, 242, 'hayır', 16, MUTED))
    kutu(sv, 150, 252, 500, 66, YEL, ['Tanıdan tel geçişine ≤ 120 dk mümkün mü?'], 21)
    sv.add(arrow(240, 320, 170, 352, GREEN)); sv.add(text(160, 340, 'evet', 17, GREEN, 'end'))
    sv.add(arrow(560, 320, 625, 352, ORANGE)); sv.add(text(640, 340, 'hayır', 17, ORANGE))
    kutu(sv, 22, 356, 270, 104, GREEN, ['Kateter ekibini ara', 'Aspirin + UFH', 'Acili atla, salona git'], 18, baslik='Primer PKG')
    kutu(sv, 330, 356, 448, 60, ORANGE, ['Kesin kontrendikasyon var mı?'], 20)
    sv.add(arrow(328, 386, 296, 398, GREEN)); sv.add(text(312, 376, 'var', 16, GREEN, 'middle'))
    sv.add(arrow(555, 418, 555, 444, ORANGE)); sv.add(text(567, 438, 'yok', 16, ORANGE))
    kutu(sv, 330, 446, 448, 66, ORANGE, ['Tenekteplaz ≤ 10 dk, sonra beklemeden sevk'], 19)
    sv.add(arrow(440, 514, 440, 536, RED)); sv.add(arrow(670, 514, 670, 536, GREEN))
    kutu(sv, 290, 538, 250, 54, RED, ['ST < %50 geriledi: hemen PKG'], 16)
    kutu(sv, 552, 538, 226, 54, GREEN, ['≥ %50: 2-24 sa anjiyo'], 16)
    sv.add(lines(22, 496, ['ST gerilemesine', 'litikten 60-90 dk', 'sonra bakılır'], 17, MUTED))
    sv.save(out + '/aks-reperfuzyon-karari.svg')


# ---------------------------------------------------------------- 3 derivasyon haritası
def harita(out):
    sv = Svg(); badge(sv, 'sema', 'Hangi derivasyon, hangi bölge, hangi damar?', 'Renkler 12 derivasyonun kâğıttaki yerine göre')
    R = {'inf': (RED, 'İNFERİOR'), 'lat': (GREEN, 'LATERAL'), 'sep': (BLUE, 'SEPTAL'), 'ant': (ORANGE, 'ANTERİOR'), 'avr': (MUTED, '')}
    G = [[('DI', 'lat'), ('aVR', 'avr'), ('V1', 'sep'), ('V4', 'ant')], [('DII', 'inf'), ('aVL', 'lat'), ('V2', 'sep'), ('V5', 'lat')], [('DIII', 'inf'), ('aVF', 'inf'), ('V3', 'ant'), ('V6', 'lat')]]
    for r in range(3):
        for c in range(4):
            ad, b = G[r][c]; col, lab = R[b]
            x, y = 22 + c * 190, 92 + r * 72
            sv.add('<rect x="%d" y="%d" width="180" height="62" rx="10" fill="%s" fill-opacity=".20" stroke="%s" stroke-width="2"/>' % (x, y, col, col))
            sv.add(text(x + 14, y + 40, ad, 26, INK, weight=700, halo=False))
            sv.add(text(x + 168, y + 39, lab or 'SOL ANA', 15, col, 'end', 600, halo=False))
    y = 338
    sv.add(text(22, y, 'ST yükselmesi', 17, MUTED)); sv.add(text(250, y, 'Damar', 17, MUTED)); sv.add(text(470, y, 'Karşıt ST çökmesi, ek adım', 17, MUTED))
    for i, (a, b, c, col) in enumerate((
        ('V1-V4', 'LAD', 'DII, DIII, aVF (proksimal LAD)', ORANGE),
        ('DI, aVL, V5-V6', 'Cx veya diyagonal', 'DIII, aVF', GREEN),
        ('DII, DIII, aVF', 'RCA (%80), Cx', 'aVL. Hemen V4R çek', RED),
        ('V7-V9', 'Cx veya RCA', 'V1-V3 çöker. Arka derivasyon çek', MOR),
        ('V1, V3R-V4R', 'Proksimal RCA', 'Sağ ventrikül: nitrat verme', BLUE),
        ('aVR ± V1', 'Sol ana, çok damar', '≥ 6 derivasyonda yaygın çökme', MUTED))):
        yy = y + 12 + i * 40
        sv.add('<rect x="16" y="%d" width="768" height="35" rx="8" fill="%s" fill-opacity=".10"/>' % (yy, col))
        sv.add('<rect x="16" y="%d" width="5" height="35" fill="%s"/>' % (yy, col))
        sv.add(text(30, yy + 24, a, 19, INK, weight=600, halo=False)); sv.add(text(250, yy + 24, b, 19, INK, halo=False)); sv.add(text(470, yy + 24, c, 18, INK, halo=False))
    sv.save(out + '/aks-derivasyon-haritasi.svg')


# ---------------------------------------------------------------- 4 ek derivasyonlar
def ekder(out):
    sv = Svg(); badge(sv, 'teknik', 'Sağ ve arka derivasyonlar', 'Aynı kablolar, yeni yerler; EKG kâğıdına yeni adlarını elle yaz')
    def govde(cx, onden):
        sv.add('<path d="M%d 118 C%d 124 %d 142 %d 160 C%d 176 %d 190 %d 230 L%d 420 C%d 440 %d 450 %d 452 L%d 452 C%d 450 %d 440 %d 420 L%d 230 C%d 190 %d 176 %d 160 C%d 142 %d 124 %d 118 Z" fill="%s" stroke="%s" stroke-width="3"/>' % (
            cx - 34, cx - 38, cx - 60, cx - 100, cx - 140, cx - 152, cx - 154, cx - 140, cx - 138, cx - 132, cx - 122, cx + 122, cx + 132, cx + 138, cx + 140, cx + 154, cx + 152, cx + 140, cx + 100, cx + 60, cx + 38, cx + 34, BODY, BODYL))
        if onden:
            sv.add('<rect x="%d" y="165" width="18" height="150" rx="8" fill="#3A444D"/>' % (cx - 9))
            for i in range(6):
                y = 190 + i * 27
                for s in (-1, 1):
                    sv.add('<path d="M%d %d C%d %d %d %d %d %d" fill="none" stroke="#46525C" stroke-width="7" stroke-linecap="round"/>' % (cx + s * 12, y, cx + s * 50, y - 8, cx + s * 95, y, cx + s * 122, y + 26))
        else:
            sv.add('<line x1="%d" y1="140" x2="%d" y2="440" stroke="#46525C" stroke-width="10" stroke-dasharray="14 7"/>' % (cx, cx))
            for s in (-1, 1):
                sv.add('<path d="M%d 190 L%d 200 L%d 315 Z" fill="#37414A" stroke="#55626D" stroke-width="3" stroke-linejoin="round"/>' % (cx + s * 45, cx + s * 118, cx + s * 58))
    def el(x, y, ad, col, dx=0, dy=-20):
        sv.add('<circle cx="%d" cy="%d" r="13" fill="%s" stroke="%s" stroke-width="3"/>' % (x, y, col, BG)); sv.add(text(x + dx, y + dy, ad, 18, col, 'middle', 700))
    govde(200, True); govde(600, False)
    sv.add(text(200, 100, 'ÖN (hastanın sağı solda)', 18, MUTED, 'middle')); sv.add(text(600, 100, 'ARKA (hastanın solu solda)', 18, MUTED, 'middle'))
    # önden: hasta sağı = ekranın solu. 4. İKA
    el(180, 262, 'V1', MUTED, -4, 34); el(222, 262, 'V2', MUTED, 6, 34)
    el(148, 280, 'V3R', BLUE, -4); el(120, 298, 'V4R', RED, 2, 36); el(90, 300, 'V5R', BLUE, 2); el(60, 302, 'V6R', BLUE, 0, 36)
    for x, a in ((476, 'V7'), (527, 'V8'), (577, 'V9')):
        el(x, 332, a, MOR, 0, 38)
    kutu(sv, 22, 470, 370, 116, RED, ['V4R: sağda 5. kaburga aralığı,', 'midklaviküler hat (V4\'ün aynası)', 'ST ≥ 0,5 mm (erkek < 30 y: 1 mm)'], 17, baslik='İnferior MI: V4R yeter')
    kutu(sv, 408, 470, 370, 116, MOR, ['V6 hizasında: V7 arka aksilla, V8 skapula', 'ucu, V9 omurganın sol kenarı', 'ST ≥ 0,5 mm (erkek < 40 y: 1 mm)'], 17, baslik='V1-V3 çökmesi: V7-V9')
    sv.save(out + '/aks-ek-derivasyonlar.svg')


# ---------------------------------------------------------------- 5 ST ölçümü
def olcum(out):
    sv = Svg(); badge(sv, 'olcum', 'ST nereden ölçülür?', 'J noktası ile QRS başlangıcı (PQ) arasındaki dikey fark; 1 küçük kare = 1 mm')
    v = ([(0, 0), (.4, -.8), (1, 6), (1.8, 2.6)], [(1.8, 2.6), (3.5, 3), (5.5, 4.2), (7.5, 5.2), (9.3, 3), (11, .4), (12, 0)])
    X, Y = ekg(sv, 22, 90, 420, 330, v, 330, 24, x0=5.5, periyot=40, n=1, sw=4)
    sv.add('<line x1="22" y1="330" x2="442" y2="330" stroke="%s" stroke-width="2" stroke-dasharray="8 6"/>' % TEAL)
    sv.add('<circle cx="%.1f" cy="%.1f" r="8" fill="%s"/>' % (X(1.8), Y(2.6), RED))
    sv.add(caliper(X(3.0), Y(0), X(3.0), Y(2.6)))
    sv.add(callout(X(3.4), 398, X(.02), Y(0), 'QRS başlangıcı = 0', TEAL, 18))
    sv.add(callout(X(2.8), Y(5.6), X(1.8), Y(2.6), 'J noktası', RED, 20)); sv.add(text(X(3.4), Y(1.1), '2,6 mm', 20, YEL, weight=700))
    sv.add(text(466, 112, 'STEMİ eşiği', 21, YEL, weight=700)); sv.add(text(466, 136, 'ardışık ≥ 2 derivasyon', 17, MUTED))
    for i, (a, b, c) in enumerate((('V2-V3, erkek < 40 y', '2,5 mm', ORANGE), ('V2-V3, erkek ≥ 40 y', '2 mm', ORANGE), ('V2-V3, kadın', '1,5 mm', ORANGE), ('Diğer derivasyonlar', '1 mm', INK), ('V7-V9', '0,5 mm', MOR), ('V3R-V4R', '0,5 mm', BLUE))):
        y = 150 + i * 46
        sv.add('<rect x="460" y="%d" width="322" height="40" rx="8" fill="#1E252B"/>' % y)
        sv.add(text(472, y + 27, a, 18, INK, halo=False)); sv.add(text(772, y + 28, b, 21, c, 'end', 700, halo=False))
    kutu(sv, 22, 442, 756, 138, RED, ['Hiperakut T, karşıt çökme, V1-V3 çökmesi veya kayıtlar arasında', 'büyüyen değişiklik varsa 10 dakika sonra yeniden çek ve kardiyolojiye göster.', 'V7-V9 erkek < 40 y ve V3R-V4R erkek < 30 y için eşik 1 mm.'], 18, baslik='Eşiğin altında kalmak tıkanmayı dışlamaz')
    sv.save(out + '/aks-st-olcumu.svg')


# ---------------------------------------------------------------- 6 evrim
def evrim(out):
    sv = Svg(); badge(sv, 'sema', 'STEMİ\'nin EKG\'deki seyri', 'Aynı derivasyon, zaman içinde. Süreler hastadan hastaya değişir')
    d = [
        ('1. Hiperakut T', ['Dakikalar. Geniş tabanlı,', 'QRS\'e göre iri, simetrik'], YEL, ([(0, 0), (.4, -.4), (1, 5), (1.7, -.8), (2.1, .3)], [(2.1, .3), (3.4, 1.3), (5.2, 5), (7, 7.8), (8.8, 5), (10.6, 1), (11.8, 0)])),
        ('2. ST yükselir', ['Önce içbükey, sonra düzleşir;', 'J noktası yükselir'], ORANGE, ([(0, 0), (.4, -.6), (1, 6), (1.8, 2)], [(1.8, 2), (3.5, 2.8), (5.3, 4.6), (7, 6), (8.8, 4), (10.4, 1), (11.6, 0)])),
        ('3. Kubbe (tombstone)', ['ST ile T birleşir, dışbükey.', 'Geniş ve süren tıkanma'], RED, ([(0, 0), (.3, -.6), (1, 5.4), (1.6, 4.8)], [(1.6, 4.8), (3.2, 6.4), (5.2, 7), (7.2, 6), (9.2, 3), (10.8, .6), (12, 0)])),
        ('4. Q dalgası', ['Saatler. Q derinleşir,', 'R küçülür, ST hâlâ yüksek'], ORANGE, ([(0, 0), (.7, -4), (1.5, 2.2), (1.9, 1.8)], [(1.9, 1.8), (3.4, 2.4), (5, 2.2), (6.8, .8), (8.2, -1), (9.6, -.8), (11.2, 0)])),
        ('5. T negatifleşir', ['Saatler-günler. ST iner,', 'uç T negatif ve simetrik'], BLUE, ([(0, 0), (.7, -4.4), (1.5, 1.8), (1.9, .4)], [(1.9, .4), (3.4, .3), (5, -.8), (7, -3.6), (9, -.9), (10.4, 0)])),
        ('6. Kalıcı Q', ['Haftalar. ST normale döner.', '> 3 hafta yüksekse anevrizma'], MUTED, ([(0, 0), (.7, -4.4), (1.5, 1.8), (2, 0)], [(2, 0), (4, .1), (5.6, .6), (7.4, 1.6), (9, .5), (10.2, 0)]))]
    for i, (a, b, c, v) in enumerate(d):
        panel(sv, 22 + (i % 3) * 256, 116 + (i // 3) * 250, 244, 150, v, a, b, c, base=116 + (i // 3) * 250 + 104, s=8, x0=7, periyot=60, n=1)
    sv.save(out + '/aks-stemi-evrimi.svg')


# ---------------------------------------------------------------- 7 eşdeğerler
def esdeger(out):
    sv = Svg(); badge(sv, 'patoloji', 'ST yükselmesi olmadan tıkanma', 'Kateter ekibini aratan paternler (Wellens: reperfüze ama kritik LAD)')
    d = [
        ('de Winter (V2-V6)', ['J çökük, ST yukarı eğimli,', 'dik simetrik T: proksimal LAD'], RED, ([(0, 0), (1, 5), (1.8, -3.4), (2.3, -2)], [(2.3, -2), (3.6, -.8), (5, 2.6), (6.8, 7), (8.6, 2.6), (10, .3), (11, 0)]), 92),
        ('Posterior MI (V2)', ['Yatay ST çökmesi, iri R, dik T.', 'V7-V9 çek'], RED, ([(0, 0), (1.1, 8), (2, -2), (2.4, -2.2)], [(2.4, -2.2), (4, -2.3), (5.4, -1.6), (7.4, 3.6), (9, 1), (10.4, 0)]), 92),
        ('Hiperakut T (V3)', ['Küçük R, taban geniş,', 'T QRS\'i gölgede bırakır'], RED, ([(0, 0), (.9, 2), (1.8, -4), (2.4, .4)], [(2.4, .4), (3.6, 1.8), (5.4, 6.2), (7.4, 8.2), (9.4, 5.2), (11.4, 1), (12.6, 0)]), 100),
        ('Wellens A (V2-V3)', ['Ağrısızken bifazik T:', 'önce yukarı, sonra aşağı'], ORANGE, ([(0, 0), (.9, 3), (1.8, -6), (2.4, .2)], [(2.4, .2), (4, .7), (5.6, 2), (6.7, .2), (7.8, -2.4), (9.2, -.6), (10.4, 0)]), 78),
        ('Wellens B (V2-V3)', ['Ağrısızken derin simetrik', 'negatif T. Efor testi yapma'], ORANGE, ([(0, 0), (.9, 3), (1.8, -5), (2.4, 0)], [(2.4, 0), (4, -.4), (5.4, -2.6), (7, -6.4), (8.6, -2.6), (10, -.2), (11, 0)]), 62),
        ('aVR ↑ + yaygın çökme', ['V1\'den yüksek aVR: sol ana,', 'çok damar ya da global iskemi'], YEL, ([(0, 0), (.9, -5), (1.7, 1), (2, 2)], [(2, 2), (4, 2.2), (6, 1.6), (7.6, .2), (9, 0)]), 92)]
    for i, (a, b, c, v, bs) in enumerate(d):
        y = 116 + (i // 3) * 250
        panel(sv, 22 + (i % 3) * 256, y, 244, 150, v, a, b, c, base=y + bs, s=8, x0=7, periyot=60, n=1)
    sv.save(out + '/aks-stemi-esdegerleri.svg')


# ---------------------------------------------------------------- 8 Sgarbossa
def sgar(out):
    sv = Svg(); badge(sv, 'patoloji', 'Sol dal bloğu ve pil ritminde MI', 'Normalde ST, QRS\'in tersine kayar (diskordans). Kural bozulursa tıkanma ara')
    d = [
        ('Beklenen (sorunsuz)', ['QRS aşağı, ST hafif yukarı;', 'oran < %25'], GREEN, ([(0, 0), (.6, 1.5), (2.2, -11), (3.6, 1.4)], [(3.6, 1.4), (5, 1.8), (7, 3.8), (9, 1.8), (10.6, .2), (11.6, 0)]), 72, 7),
        ('1. Konkordan yükselme', ['QRS yukarı, ST de yukarı', '≥ 1 mm, tek derivasyon yeter'], RED, ([(0, 0), (1.2, 7), (2, 6.2), (2.8, 7.4), (3.8, 2.2)], [(3.8, 2.2), (5.2, 2.8), (7.4, 4.4), (9.4, 2), (11, .2), (12, 0)]), 130, 7),
        ('2. V1-V3 konkordan çökme', ['QRS aşağı, ST de aşağı', '≥ 1 mm'], RED, ([(0, 0), (.6, 1.2), (2.2, -9), (3.6, -2.2)], [(3.6, -2.2), (5.4, -2.4), (7, -1.6), (8.6, 1.8), (10, .5), (11, 0)]), 70, 7),
        ('3. Aşırı diskordans', ['QRS aşağı, ST yukarı ama', 'ST/S ≥ %25 (4 / 10 mm)'], RED, ([(0, 0), (.6, 1.4), (2.2, -10), (3.6, 4)], [(3.6, 4), (5.2, 4.8), (7.4, 6.4), (9.4, 3), (11, .4), (12, 0)]), 80, 7)]
    for i, (a, b, c, v, bs, s) in enumerate(d):
        x, y = 22 + (i % 2) * 385, 114 + (i // 2) * 246
        X, Y = panel(sv, x, y, 371, 160, v, a, b, c, base=y + bs, s=s, x0=12, periyot=26, n=2, p=[(-5.2, 0), (-4.4, .6), (-3.6, .9), (-2.8, .5), (-2.1, 0)])
        if i == 3:
            sv.add(caliper(X(5), Y(0), X(5), Y(4.6))); sv.add(caliper(X(-.6), Y(0), X(-.6), Y(-10)))
            sv.add(text(X(6), Y(-2.2), 'ST 4', 17, YEL, weight=700)); sv.add(text(X(-1.4), Y(-8), 'S 10', 17, YEL, 'end', 700))
    sv.save(out + '/aks-sgarbossa.svg')


# ---------------------------------------------------------------- 9 litik sonrası
def litik(out):
    sv = Svg(); badge(sv, 'sema', 'Litik tuttu mu? 60-90. dakikada bak', 'En yüksek ST\'nin olduğu derivasyonu öncesiyle karşılaştır')
    on = ([(0, 0), (.4, -.6), (1, 6), (1.7, 4)], [(1.7, 4), (3.4, 5), (5.4, 6), (7.4, 5.2), (9.2, 2.4), (10.8, .4), (12, 0)])
    iyi = ([(0, 0), (.6, -1.6), (1.2, 5), (1.9, 1)], [(1.9, 1), (3.6, 1), (5.4, .2), (7.2, -1.8), (9, -.4), (10.4, 0)])
    kotu = ([(0, 0), (.6, -1.6), (1.2, 5), (1.9, 3)], [(1.9, 3), (3.6, 3.8), (5.4, 4.6), (7.4, 4), (9.2, 1.8), (10.8, .3), (12, 0)])
    X, Y = panel(sv, 22, 118, 230, 170, on, 'Litikten önce', [], INK, base=248, s=9, x0=7, periyot=60, n=1)
    sv.add(caliper(X(3), Y(0), X(3), Y(4))); sv.add(text(X(3.4), Y(-1.8), '4 mm', 18, YEL, weight=700))
    X, Y = panel(sv, 284, 118, 230, 170, iyi, 'Tuttu: ≥ %50', [], GREEN, base=248, s=9, x0=7, periyot=60, n=1)
    sv.add(caliper(X(3), Y(0), X(3), Y(1))); sv.add(text(X(3.6), Y(1.9), '1 mm: %75 indi', 18, YEL, weight=700))
    X, Y = panel(sv, 546, 118, 232, 170, kotu, 'Tutmadı: < %50', [], RED, base=248, s=9, x0=7, periyot=60, n=1)
    sv.add(caliper(X(3), Y(0), X(3), Y(3))); sv.add(text(X(3), Y(-1.8), '3 mm: %25 indi', 18, YEL, weight=700))
    kutu(sv, 22, 312, 370, 134, GREEN, ['Ağrı geçer, ST en az yarıya iner', 'Geçici hızlanmış idioventriküler ritim', 'Rutin anjiyo: 2-24 saat'], 18, baslik='Reperfüzyon lehine')
    kutu(sv, 408, 312, 370, 134, RED, ['Ağrı sürer veya geri gelir', 'Şok, KY, elektriksel instabilite', 'Hemen kurtarıcı PKG'], 18, baslik='Başarısız')
    kutu(sv, 22, 464, 756, 116, ORANGE, ['Yeni baş ağrısı, kusma, bilinç değişikliği veya ani tansiyon yükselmesi:', 'litik ve heparini durdur, beyin BT çek, kanama protokolünü başlat.'], 19, baslik='Aynı dakikalarda beyin kanamasını da ara')
    sv.save(out + '/aks-litik-sonrasi-st.svg')


# ---------------------------------------------------------------- 10 RCA / Cx
def rcacx(out):
    sv = Svg(); badge(sv, 'sema', 'İnferior STEMİ: RCA mı, Cx mi?', 'DII, DIII, aVF yükselmişse sırayla bak')
    up = lambda k: ([(0, 0), (.6, -1), (1.2, 5), (1.9, k)], [(1.9, k), (3.4, k * 1.15), (5.4, k * 1.35), (7.2, k * 1.2), (9, k * .5), (10.6, .2), (11.6, 0)])
    dn = lambda k: ([(0, 0), (1, 4.6), (1.8, -.4), (2.2, -k)], [(2.2, -k), (4, -k * 1.1), (5.6, -k * 1.3), (7.2, -k * .7), (8.8, .2), (10, 0)])
    duz = ([(0, 0), (1, 5), (1.8, -.6), (2.2, .2)], [(2.2, .2), (4, .2), (5.6, .8), (7.4, 2), (9, .5), (10.2, 0)])
    for cx, ad, col, pan, alt in (
        (22, 'RCA (yaklaşık %80)', RED, (('DII', up(1.8)), ('DIII', up(3.6)), ('aVL', dn(2)), ('V4R', up(1.6))), ['DIII > DII, aVL ve DI çöker', 'V4R ≥ 0,5 mm: sağ ventrikül de', 'tutulmuş. Hipotansiyona hazırlan']),
        (408, 'Cx', BLUE, (('DII', up(3)), ('DIII', up(2.4)), ('aVL', duz), ('V2', dn(2))), ['DII ≥ DIII, aVL düz veya yüksek', 'V1-V3 çöker: V7-V9 çek,', 'posterior tutulumu ara'])):
        sv.add('<rect x="%d" y="88" width="370" height="496" rx="14" fill="none" stroke="%s" stroke-width="2"/>' % (cx, col))
        sv.add(text(cx + 185, 118, ad, 23, col, 'middle', 700))
        for i, (l, v) in enumerate(pan):
            x, y = cx + 14 + (i % 2) * 176, 134 + (i // 2) * 164
            ekg(sv, x, y, 166, 152, v, y + 100, 9, x0=5.4, periyot=60, n=1); sv.add(text(x + 8, y + 24, l, 19, INK, weight=700))
        sv.add(lines(cx + 16, 492, alt, 19, INK, lh=1.4))
    sv.save(out + '/aks-inferior-rca-cx.svg')


# ---------------------------------------------------------------- 11 taklitler
def taklit(out):
    sv = Svg(); badge(sv, 'sema', 'ST yükselmesinin taklitçileri', 'Karşıt çökme yok, değişim yok; yine de şüphede seri EKG çek')
    d = [
        ('Erken repolarizasyon', ['J\'de çentik, içbükey ST,', 'ST/T oranı küçük, sabit'], GREEN, ([(0, 0), (.4, -.5), (1.1, 9), (1.7, 1.6), (2, 2.2), (2.3, 1.4)], [(2.3, 1.4), (3.8, 1.7), (5.4, 3.6), (7.2, 6.2), (8.8, 2.6), (10.2, .3), (11.2, 0)]), P, 108),
        ('Perikardit', ['Yaygın içbükey ST, PR çökük;', 'aVR\'de tersi'], GREEN, ([(0, -.8), (1, 6), (1.7, .4), (2.1, 1.6)], [(2.1, 1.6), (3.8, 1.8), (5.4, 2.8), (7, 3.8), (8.6, 1.6), (10, .2), (11, 0)]), [(-5, 0), (-4.2, .7), (-3.4, 1), (-2.6, .2), (-1.8, -.8), (-.6, -.8)], 104),
        ('Sol ventrikül hipertrofisi', ['Derin S olan V1-V3\'te; S ne', 'kadar derinse ST o kadar'], GREEN, ([(0, 0), (.8, 1.6), (1.9, -10), (2.8, 1.6)], [(2.8, 1.6), (4.2, 2), (6, 3.4), (7.8, 4.4), (9.2, 1.6), (10.4, 0)]), P, 56),
        ('Hiperkalemi', ['Dar tabanlı, sivri T; geniş', 'QRS, silik P. Potasyuma bak'], ORANGE, ([(0, 0), (.6, .8), (1.4, 4.4), (2.8, -3), (4, .2)], [(4, .2), (5, .6), (5.8, 3.2), (6.7, 8), (7.6, 3.2), (8.4, .5), (9.4, 0)]), None, 106),
        ('Brugada tip 1 (V1-V2)', ['Kubbe biçimli iniş, negatif T;', 'karşıt çökme yok'], ORANGE, ([(0, 0), (.6, 1.6), (1.2, -1.6), (2, 4.2)], [(2, 4.2), (3, 3.4), (4.4, 2), (5.8, .2), (7.4, -2.4), (9, -.8), (10.2, 0)]), P, 96),
        ('Sol ventrikül anevrizması', ['Eski QS + hafif sabit ST,', 'T/QRS oranı küçük'], ORANGE, ([(0, 0), (1.3, -8), (2.4, 1.6)], [(2.4, 1.6), (4, 1.8), (5.6, 1.9), (7.2, 1.2), (8.8, .2), (10, 0)]), P, 66)]
    for i, (a, b, c, v, p, bs) in enumerate(d):
        y = 116 + (i // 3) * 250
        panel(sv, 22 + (i % 3) * 256, y, 244, 150, v, a, b, c, base=y + bs, s=8, x0=7, periyot=60, n=1, p=p)
    sv.save(out + '/aks-st-taklitleri.svg')


def build(out):
    for f in (zaman, karar, harita, ekder, olcum, evrim, esdeger, sgar, litik, rcacx, taklit):
        f(out)


if __name__ == '__main__':
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'images', 'kardiyo')
    os.makedirs(d, exist_ok=True); build(d)
