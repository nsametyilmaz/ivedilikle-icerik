# SVT şemaları (özgün çizim) -> content/images/kardiyo/svt-*.svg
import math
from svgkit import *
from aks import kutu, BLUE, MOR, GRID, GRID5
from ky import T

PAN = '#1E252B'


def g(t, c, a, w): return a * math.exp(-((t - c) / w) ** 2)


def qrs(d, k=1, a=8):
    """Dar QRS; d: R başlangıcından mm."""
    d /= k
    if -.6 <= d < -.2: return -.8 * (1 - abs(d + .4) / .2)
    if -.2 <= d <= .8: return a * (1 - abs(d - .3) / .5)
    if .8 < d <= 1.4: return -1.8 * (1 - abs(d - 1.1) / .3)
    return 0


def delta(d, a=7.5):
    """Delta dalgalı geniş QRS: yavaş çıkış + hızlı çıkış."""
    if 0 <= d < 1.1: return 1.9 * d / 1.1
    if 1.1 <= d < 2: return 1.9 + (a - 1.9) * (d - 1.1) / .9
    if 2 <= d < 2.9: return a * (1 - (d - 2) / .9)
    if 2.9 <= d < 3.5: return -1.4 * (1 - abs(d - 3.2) / .3)
    return 0


def kagit(sv, x, y, w, h, base, s, f, col=INK, sw=2.4):
    cid = sv.uid('c')
    sv.d('<clipPath id="%s"><rect x="%d" y="%d" width="%d" height="%d" rx="8"/></clipPath>' % (cid, x, y, w, h))
    a = b = ''
    for i in range(int(w / s) + 1):
        c = 'M%.1f %dv%d' % (x + i * s, y, h)
        if i % 5: a += c
        else: b += c
    for i in range(int(h / s) + 1):
        c = 'M%d %.1fh%d' % (x, y + i * s, w)
        if i % 5: a += c
        else: b += c
    o = '<rect x="%d" y="%d" width="%d" height="%d" fill="#1A2025"/><path d="%s" stroke="%s"/><path d="%s" stroke="%s" stroke-width="1.3"/>' % (x, y, w, h, a, GRID, b, GRID5)
    n = int(w / s * 10)
    pts = ['%.1f %.1f' % (x + k / 10 * s, base - f(k / 10) * s) for k in range(n + 1)]
    o += '<path d="M%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (' L'.join(pts), col, sw)
    sv.add('<g clip-path="url(#%s)">%s</g>' % (cid, o))


def isaret(sv, xs, y, col=YEL, yukari=True):
    """P dalgasını gösteren küçük üçgenler."""
    for x in xs:
        d = -1 if yukari else 1
        sv.add('<path d="M%.1f %d l-7 %d h14 Z" fill="%s"/>' % (x, y, -12 * d, col))


def panel(sv, x, y, w, h, col, sw=2.5):
    sv.add('<rect x="%d" y="%d" width="%d" height="%d" rx="14" fill="%s" stroke="%s" stroke-width="%s"/>' % (x, y, w, h, PAN, col, sw))


# ---------------------------------------------------------------- 1 akış
def akis(out):
    sv = Svg(); badge(sv, 'sema', 'Düzenli, dar QRS: acil basamaklar')
    kutu(sv, 20, 62, 440, 54, YEL, ['Şok, akut KY, iskemi, bilinç bozuk?'], 21)
    sv.add(arrow(462, 89, 506, 89, RED)); T(sv, 482, 80, 'evet', 15, RED, 'middle')
    kutu(sv, 510, 62, 270, 54, RED, ['Senkronize şok (Sınıf I)'], 20)
    sv.add(arrow(240, 118, 240, 138)); T(sv, 252, 134, 'hayır', 15, MUTED)
    rows = [(140, 64, GREEN, '1. Modifiye Valsalva (Sınıf I)', '15 sn ıkın, yatır, bacakları 45° kaldır'),
            (226, 64, TEAL, '2. Adenozin (Sınıf I)', '6 mg, olmazsa 12 mg, sonra 18 mg (ESC)'),
            (312, 90, BLUE, '3. Verapamil veya diltiazem (Sınıf IIa)', 'Verapamil 5-10 mg  |  Diltiazem 0,25 mg/kg'),
            (424, 64, RED, '4. Senkronize kardiyoversiyon (Sınıf I)', 'Sedasyonla; ilaçlar başarısızsa')]
    for y, h, c, a, b in rows:
        panel(sv, 20, y, 440, h, c); T(sv, 36, y + 27, a, 20, c, weight=700); T(sv, 36, y + 52, b, 18.5, INK)
    T(sv, 36, 390, 'ya da esmolol / metoprolol (IIa)', 18.5, INK)
    for y in (204, 290, 402): sv.add(arrow(240, y + 2, 240, y + 20))
    panel(sv, 480, 140, 300, 150, ORANGE)
    T(sv, 496, 168, 'Her basamakta', 20, ORANGE, weight=700)
    for j, s in enumerate(['12 derivasyon EKG kaydı açık', 'Defibrilatör pedleri hazır', 'KB ve ritim izlemi', 'P dalgasını ara']): T(sv, 496, 197 + j * 26, s, 18.5, INK)
    panel(sv, 480, 302, 300, 186, RED)
    T(sv, 496, 330, '3. basamak kime yok?', 20, RED, weight=700)
    for j, s in enumerate(['EF < %40 veya KB düşük:', 'verapamil, diltiazem yok', 'Dekompanse KY:', 'beta-bloker de yok', 'WPW + AF, VT şüphesi: hiçbiri']): T(sv, 496, 359 + j * 26, s, 18.5, INK)
    sv.add(arrow(240, 490, 240, 508, GREEN))
    kutu(sv, 20, 510, 760, 76, GREEN, ['Sinüse döndü: yeni 12 derivasyon EKG, delta dalgası ara', 'Vagal manevrayı öğret, kardiyoloji (ablasyon) kontrolü ver'], 20)
    sv.save(out + '/svt-acil-akis.svg')


# ---------------------------------------------------------------- 2 P nerede
def pnerede(out):
    sv = Svg(); badge(sv, 'sema', 'P dalgası nerede?', 'Sarı üçgen P dalgasını gösterir. RP: R\'den P\'ye kadar geçen süre')
    s = 9; X = 20; W_ = 430
    R = [4 + 9 * i for i in range(6)]
    def serit(y, ad, col, f, ps, rows, up):
        T(sv, 20, y - 8, ad, 20, col, weight=700)
        kagit(sv, X, y, W_, 96, y + 68 if up else y + 66, s, f)
        isaret(sv, [X + p_ * s for p_ in ps if X + p_ * s < X + W_ - 8], y + 92, YEL, True)
        for j, (t_, c) in enumerate(rows): T(sv, 466, y + 24 + j * 27, t_, 18.5, c)
    def temel(t, T_=4.6, ta=1.0): return sum(qrs(t - r, a=5.5) + g(t, r + T_, ta, 1.1) for r in [-5] + R)
    serit(108, 'Tipik AVNRT: P, QRS\'nin içinde veya ucunda', RED, lambda t: temel(t) + sum(g(t, r + 1.5, 1.9, .38) for r in [-5] + R), [r + 1.5 for r in R],
          [('RP ≤ 90 ms', YEL), ('V1\'de yalancı r\', DII-III-aVF\'de', INK), ('yalancı S (V1 çizildi)', INK)], True)
    serit(238, 'Ortodromik AVRT: P, ST üzerinde', ORANGE, lambda t: temel(t, 5.4) + sum(g(t, r + 3, -1.5, .5) for r in [-5] + R), [r + 3 for r in R],
          [('RP > 90 ms, RP < PR', YEL), ('P ters (DII çizildi)', INK), ('1:1 olmak zorunda: blok varsa', INK), ('AVRT değildir', INK)], True)
    serit(368, 'Atriyal taşikardi: P, QRS\'den önce', BLUE, lambda t: temel(t, 3.6, .8) + sum(g(t, r - 2.9, 1.5, .55) for r in R + [58]), [r - 2.9 for r in R[1:]],
          [('RP ≥ PR (uzun RP)', YEL), ('P biçimi sinüsten farklı', INK), ('Blok olabilir, ritim sürer', INK)], True)
    def tes(t):
        u = (t % 5) / 5
        return (-2.2 * u / .62 + .5) if u < .62 else -1.7 + 2.2 * (u - .62) / .38
    RF = [3, 13, 23, 33, 43]
    T(sv, 20, 490, 'Flutter 2:1: iki F dalgasına bir QRS', 20, GREEN, weight=700)
    kagit(sv, X, 498, W_, 92, 560, s, lambda t: tes(t) + sum(qrs(t - r, a=5) for r in RF))
    for j, (t_, c) in enumerate([('Hız yaklaşık 150/dk, sabit', YEL), ('DII-III-aVF\'de testere dişi', INK), ('Adenozinle F dalgaları ortaya çıkar', INK)]): T(sv, 466, 522 + j * 27, t_, 18.5, c)
    sv.save(out + '/svt-p-nerede.svg')


# ---------------------------------------------------------------- 3 Valsalva
def insan(sv, x, y, mod, col='#3B4650'):
    """Sedyede yatan figür. mod: otur (45°) | bacak (düz, bacak 45° yukarı)."""
    st = 'stroke="%s" stroke-linecap="round" stroke-linejoin="round" fill="none"' % BODYL
    sv.add('<path d="M%d %dh210" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % (x, y + 20, MUTED))
    sv.add('<path d="M%d %dv16M%d %dv16" stroke="%s" stroke-width="5"/>' % (x + 24, y + 22, x + 186, y + 22, MUTED))
    hx, hy = x + 96, y
    if mod.startswith('otur'):
        sv.add('<path d="M%d %dL%d %d" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % (x + 78, y + 18, x + 12, y - 70, MUTED))
        sv.add('<path d="M%d %dL%d %d" %s stroke-width="30"/>' % (hx, hy, x + 46, y - 62, st))
        sv.add('<circle cx="%d" cy="%d" r="19" fill="%s"/>' % (x + 30, y - 96, BODYL))
        sv.add('<path d="M%d %dL%d %d" %s stroke-width="22"/>' % (hx, hy + 2, x + 200, y + 4, st))
        if mod == 'otur3':
            sv.add('<path d="M%d %dL%d %dL%d %d" %s stroke-width="11"/>' % (x + 56, y - 54, x + 84, y - 26, x + 120, y - 14, st.replace(BODYL, '#8A97A2'))); return
        sv.add('<path d="M%d %dL%d %dL%d %d" %s stroke-width="11"/>' % (x + 56, y - 54, x + 92, y - 46, x + 76, y - 88, st.replace(BODYL, '#8A97A2')))
        sv.add('<rect x="%d" y="%d" width="46" height="13" rx="4" transform="rotate(-8 %d %d)" fill="%s"/>' % (x + 52, y - 100, x + 52, y - 94, TEAL))
    else:
        sv.add('<path d="M%d %dL%d %d" %s stroke-width="28"/>' % (hx + 10, hy + 1, x + 46, y + 1, st))
        sv.add('<circle cx="%d" cy="%d" r="19" fill="%s"/>' % (x + 14, y - 4, BODYL))
        sv.add('<path d="M%d %dL%d %d" %s stroke-width="22"/>' % (hx + 10, hy, x + 186, y - 80, st))
        sv.add('<path d="M%d %da54 54 0 0 0 -16 -38" fill="none" stroke="%s" stroke-width="3"/>' % (x + 160, y + 8, YEL))
        T(sv, x + 166, y - 14, '45°', 19, YEL, weight=700)


def valsalva(out):
    sv = Svg(); badge(sv, 'sema', 'Modifiye Valsalva, adım adım', 'İşe yaramazsa bir kez daha dene, sonra adenozine geç')
    for x, n, c, bas, mod in ((16, 1, TEAL, '15 saniye üfle', 'otur'), (276, 2, ORANGE, 'Hemen yatır, kaldır', 'bacak'), (536, 3, GREEN, 'Yeniden oturt', 'otur3')):
        panel(sv, x, 88, 248, 296, c)
        sv.add(numbered(x + 26, 114, n, c)); T(sv, x + 48, 121, bas, 19, c, weight=700)
        insan(sv, x + 20, 258, mod)
    for x, rows in ((16, ['Yarı oturur. 10 mL enjektörün', 'pistonunu oynatacak kadar', 'üfler (yaklaşık 40 mmHg)']), (276, ['Düz yatır, bir yardımcı', 'bacakları 15 saniye tutsun.', 'Ara verme']), (536, ['Yarı oturur konumda bekle.', '1. dakikada ritme bak.', 'EKG kaydı hep açık'])):
        for j, r in enumerate(rows): T(sv, x + 12, 325 + j * 23, r, 16.5, INK)
    T(sv, 20, 420, 'Sinüse dönüş (REVERT, 433 hasta)', 20, INK, weight=700)
    for y, a, v, c in ((436, 'Standart', 17, MUTED), (474, 'Modifiye', 43, GREEN)):
        T(sv, 20, y + 23, a, 19, INK); sv.add('<rect x="120" y="%d" width="%d" height="30" rx="5" fill="%s"/>' % (y, v * 7, c)); T(sv, 130 + v * 7, y + 23, '%%%d' % v, 21, c, weight=700)
    panel(sv, 500, 402, 284, 112, RED, 2)
    T(sv, 514, 430, 'Karotis masajı yapma', 19, RED, weight=700)
    T(sv, 514, 458, 'İnme veya TİA öyküsü,', 18, INK); T(sv, 514, 482, 'karotis üfürümü', 18, INK); T(sv, 514, 505, 'Yaparsan tek taraf, ≤ 5 sn', 16.5, MUTED)
    kutu(sv, 16, 528, 768, 58, YEL, ['Söyle: "Ben dur diyene kadar pistonu itmeye çalışır gibi üfle."'], 20)
    sv.save(out + '/svt-valsalva.svg')


# ---------------------------------------------------------------- 4 adenozin tekniği
def adenozin(out):
    sv = Svg(); badge(sv, 'sema', 'Adenozin nasıl verilir?', 'Etkisi 20-30 saniyede biter; kalbe hızlı ulaşmazsa işe yaramaz')
    # kol
    sv.add('<path d="M20 262 L250 236 Q300 230 352 214 L520 168 L520 250 L372 292 Q310 312 250 308 L20 312 Z" fill="%s" stroke="%s" stroke-width="3"/>' % (BODY, BODYL))
    T(sv, 34, 346, 'El', 18, MUTED); T(sv, 470, 158, 'Omuz', 18, MUTED)
    sv.add('<path d="M316 262 L516 206" stroke="%s" stroke-width="9" stroke-linecap="round"/>' % BLUE)
    sv.add(arrow(430, 262, 500, 242, BLUE, 4, 14)); T(sv, 398, 322, 'kalbe doğru', 18, BLUE)
    # kateter + musluk
    sv.add('<path d="M322 260 L250 204" stroke="%s" stroke-width="7" stroke-linecap="round"/>' % INK)
    sv.add('<circle cx="242" cy="198" r="15" fill="%s"/>' % YEL); T(sv, 264, 186, '3 yollu musluk', 18, YEL)
    sv.add('<path d="M228 196 L190 186 M240 182 L236 158" stroke="%s" stroke-width="6"/>' % INK)
    sv.add('<g transform="rotate(14 190 186)"><rect x="80" y="172" width="110" height="28" rx="5" fill="%s"/><path d="M80 186h-34M46 172v28" stroke="%s" stroke-width="6"/></g>' % (TEAL, INK)); T(sv, 30, 226, 'SF 20 mL', 19, TEAL, weight=700)
    sv.add('<rect x="225" y="100" width="22" height="58" rx="4" fill="%s"/><path d="M236 100v-14M224 86h24" stroke="%s" stroke-width="6"/>' % (RED, INK)); T(sv, 258, 126, 'Adenozin', 19, RED, weight=700)
    panel(sv, 540, 88, 244, 264, TEAL)
    T(sv, 556, 118, 'Teknik', 21, TEAL, weight=700)
    for j, r in enumerate(['Antekübital, kalın yol', '(el sırtı değil)', '1-2 saniyede it', 'Ardından hemen SF', 'Kolu kaldır', 'EKG kaydı açık', 'Defibrilatör hazır']): T(sv, 556, 150 + j * 28, r, 19, INK)
    T(sv, 20, 388, 'Doz basamakları (erişkin)', 20, INK, weight=700)
    for x, c, a, b in ((20, GREEN, '6 mg', 'ilk doz'), (212, ORANGE, '12 mg', '1-2 dk sonra'), (404, RED, '18 mg', 'ESC; AHA: 12 mg')):
        sv.add('<rect x="%d" y="402" width="168" height="74" rx="14" fill="%s" stroke="%s" stroke-width="3"/>' % (x, PAN, c)); T(sv, x + 84, 436, a, 27, c, 'middle', 700); T(sv, x + 84, 464, b, 18, INK, 'middle')
    for x in (190, 382): sv.add(arrow(x, 439, x + 20, 439))
    panel(sv, 590, 366, 194, 110, YEL, 2); T(sv, 602, 393, 'Hastaya söyle', 18, YEL, weight=700)
    for j, r in enumerate(['"Birkaç saniye göğüs', 'sıkışması ve kötü bir', 'his olacak, geçecek."']): T(sv, 602, 418 + j * 22, r, 16.5, INK)
    kutu(sv, 20, 492, 372, 94, RED, ['VERME: düzensiz geniş QRS', '(WPW + AF), 2-3. derece blok', 've hasta sinüs (pil yoksa)'], 18.5)
    kutu(sv, 408, 492, 376, 94, ORANGE, ['DİKKAT: astım, KOAH,', 'dipiridamol (etki artar),', 'teofilin (etki azalır)'], 18.5)
    sv.save(out + '/svt-adenozin-teknik.svg')


# ---------------------------------------------------------------- 5 adenozin yanıtı
def yanit(out):
    sv = Svg(); badge(sv, 'sema', 'Adenozin sonrası şerit ne diyor?', 'Turuncu çizgi adenozinin etki anı')
    s = 7; X, W_ = 20, 470
    def satir(y, ad, col, f, rows, ok=None):
        T(sv, 20, y - 8, ad, 20, col, weight=700)
        kagit(sv, X, y, W_, 92, y + 64, s, f)
        sv.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3" stroke-dasharray="6 5"/>' % (X + 25 * s, y, X + 25 * s, y + 92, ORANGE))
        for j, (t_, c) in enumerate(rows): T(sv, 506, y + 26 + j * 27, t_, 18.5, c)
    R = [2, 9, 16, 23]
    # 1 P ile biter -> sinüs
    def a1(t):
        v = sum(qrs(t - r, a=5.5) + g(t, r + 4.8, .8, 1) + g(t, r + 2.6, -1.3, .45) for r in [-5] + R)
        return v + sum(g(t, r - 4, 1.2, .8) + qrs(t - r, a=5.5) + g(t, r + 6, 1.2, 1.5) for r in (43, 58))
    satir(108, '1. Aniden durur, son dalga P', GREEN, a1, [('AVNRT veya AVRT', GREEN), ('AV düğüm devrenin parçası', INK), ('Tedavi tamam, EKG çek', INK)])
    sv.add('<path d="M%d %d l-7 12 h14 Z" fill="%s"/>' % (X + 25.6 * s + 0, 184, YEL))
    # 2 flutter
    def tes(t):
        u = (t % 5) / 5
        return (-2.2 * u / .62 + .9) if u < .62 else -1.3 + 2.2 * (u - .62) / .38
    satir(236, '2. Blok gelir, atriyum dönmeye devam eder', ORANGE, lambda t: tes(t) + sum(qrs(t - r, a=5) for r in (3, 13, 23, 53, 63)), [('Flutter veya atriyal taşikardi', ORANGE), ('Tanı kondu, ritim sürüyor', INK), ('Hız kontrolü / kardiyoversiyon', INK)])
    # 3 yavaşlar hızlanır
    def a3(t): return sum(g(t, r - 3.2, 1.3, .6) + qrs(t - r, a=5.5) + g(t, r + 3.4, .9, .9) for r in (4, 11.5, 19, 27.5, 39, 50, 59, 67))
    satir(364, '3. Yavaşlar, sonra yeniden hızlanır', BLUE, a3, [('Sinüs taşikardisi, otomatik AT', BLUE), ('Nedeni ara:', INK), ('ateş, kanama, sepsis, PE', INK)])
    # 4 hiç
    satir(492, '4. Hiç değişmez', RED, lambda t: sum(qrs(t - r, a=5.5) + g(t, r + 4.4, 1, 1) for r in range(2, 75, 7)), [('Yavaş verildi / doz az: tekrarla', RED), ('veya VT (dar görünen de olur)', INK), ('EKG\'yi yeniden oku', INK)])
    sv.save(out + '/svt-adenozin-yanit.svg')


# ---------------------------------------------------------------- 6 kime hangi ilaç
def ilac(out):
    sv = Svg(); badge(sv, 'sema', 'Adenozin olmadı: sıradaki ilaç', 'Düzenli dar QRS, hasta stabil')
    d = [(GREEN, 'EF normal, KB iyi', 'Diltiazem 0,25 mg/kg / 2 dk', 'veya verapamil 5-10 mg / 2 dk'),
         (TEAL, 'Astım, aktif hışıltı', 'Verapamil veya diltiazem', 'Beta-bloker yok, adenozinden kaçın'),
         (ORANGE, 'EF < %40, kompanse', 'Dikkatle esmolol / metoprolol', 'Olmazsa kardiyoversiyon'),
         (RED, 'Dekompanse KY veya KB düşük', 'Senkronize kardiyoversiyon', 'Verapamil, diltiazem, beta-bloker yok'),
         (BLUE, 'Gebe', 'Metoprolol IV', 'Verapamil sonraki seçenek'),
         (MOR, 'Bilinen WPW, ritim düzenli ve dar', 'Basamaklar aynı', 'Pedler takılı. ACC/AHA 2015: 3. basamak IIb')]
    for i, (c, a, b, e) in enumerate(d):
        y = 86 + i * 74
        sv.add('<rect x="16" y="%d" width="300" height="64" rx="12" fill="%s" stroke="%s" stroke-width="2.5"/>' % (y, PAN, c))
        rows = [a] if len(a) < 26 else ([a[:a.rfind(' ', 0, 24)], a[a.rfind(' ', 0, 24) + 1:]])
        for j, r in enumerate(rows): T(sv, 32, y + (39 if len(rows) == 1 else 28 + j * 24), r, 20, c, weight=700)
        sv.add(arrow(320, y + 32, 346, y + 32, c))
        T(sv, 358, y + 27, b, 21, INK, weight=600); T(sv, 358, y + 53, e, 18, MUTED)
    kutu(sv, 16, 536, 768, 52, RED, ['Verapamil/diltiazem ile IV beta-blokeri art arda verme: blok, hipotansiyon'], 19)
    sv.save(out + '/svt-ilac-secimi.svg')


# ---------------------------------------------------------------- 7 AVNRT devresi
def avnrt(out):
    sv = Svg(); badge(sv, 'sema', 'AVNRT: devre AV düğümün içinde')
    panel(sv, 16, 62, 370, 356, TEAL, 2)
    T(sv, 201, 90, 'Atriyum', 20, INK, 'middle', 600); T(sv, 201, 408, 'Ventriküller', 20, INK, 'middle', 600)
    sv.add('<path d="M201 104 V134 M201 300 V366 M201 366 L160 388 M201 366 L242 388" stroke="%s" stroke-width="7" stroke-linecap="round" fill="none"/>' % BODYL)
    sv.add('<path d="M196 138 C90 150 90 290 194 298" stroke="%s" stroke-width="10" fill="none"/>' % ORANGE)
    sv.add('<path d="M206 138 C300 150 300 290 208 298" stroke="%s" stroke-width="10" fill="none"/>' % BLUE)
    sv.add(arrow(117, 206, 117, 236, '#FFFFFF', 4, 14)); sv.add(arrow(279, 234, 279, 204, '#FFFFFF', 4, 14))
    T(sv, 28, 180, 'YAVAŞ', 18, ORANGE, weight=700); T(sv, 28, 202, 'aşağı', 17, INK)
    T(sv, 300, 180, 'HIZLI', 18, BLUE, weight=700); T(sv, 300, 202, 'yukarı', 17, INK)
    T(sv, 201, 212, 'tipik', 18, YEL, 'middle', 700); T(sv, 201, 234, '(%80-90)', 17, YEL, 'middle')
    T(sv, 214, 340, 'His', 17, MUTED)
    panel(sv, 402, 62, 382, 356, ORANGE, 2)
    T(sv, 418, 90, 'V1: aynı hastada iki EKG', 20, INK, weight=700)
    s = 9
    T(sv, 418, 118, 'Sinüs ritmi', 18, GREEN, weight=600)
    rs = lambda d: g(d, .2, 1.8, .3) + g(d, .9, -5, .42)
    kagit(sv, 418, 126, 350, 110, 176, s, lambda t: sum(rs(t - r) + g(t, r - 4, .8, .7) + g(t, r + 6, -.8, 1.3) for r in (7, 25)))
    T(sv, 418, 266, 'AVNRT', 18, RED, weight=600)
    kagit(sv, 418, 274, 350, 110, 324, s, lambda t: sum(rs(t - r) + g(t, r + 1.95, 2.2, .36) + g(t, r + 5.4, -.7, 1) for r in range(-5, 45, 9)))
    isaret(sv, [418 + (r + 1.95) * s for r in (4, 13, 22, 31)], 380)
    T(sv, 586, 408, 'sarı: yalancı r\' = P dalgası', 17, YEL, 'middle')
    for x, c, a, r in ((16, YEL, 'Neden başlar?', ['Erken bir atriyal vuru', 'hızlı yolu kapalı bulur:', 'yavaştan iner, öbüründen', 'geri döner']),
                       (276, GREEN, 'Neden adenozin?', ['Yavaş yol AV düğümde.', 'Birkaç saniyelik blok', 'devreyi koparır']),
                       (536, RED, 'Hasta ne der?', ['"Boynum atıyor"', 'Aniden başlar, aniden biter', 'Sonra bol idrar'])):
        panel(sv, x, 434, 248, 150, c); T(sv, x + 14, 466, a, 20, c, weight=700)
        for j, t_ in enumerate(r): T(sv, x + 14, 495 + j * 25, t_, 17.5, INK)
    sv.save(out + '/svt-avnrt-devre.svg')


# ---------------------------------------------------------------- 8 AVRT devreleri
def avrt(out):
    sv = Svg(); badge(sv, 'sema', 'AVRT: aynı devre, iki yön')
    def kalp(x, ad, alt_, col, orto):
        panel(sv, x, 62, 376, 372, col)
        T(sv, x + 188, 92, ad, 23, col, 'middle', 700); T(sv, x + 188, 117, alt_, 18, MUTED, 'middle')
        cx = x + 150
        sv.add('<rect x="%d" y="132" width="250" height="62" rx="16" fill="#3A2F2F" stroke="%s" stroke-width="2"/>' % (x + 30, BODYL)); T(sv, x + 112, 170, 'Atriyum', 18, INK, 'middle')
        sv.add('<rect x="%d" y="246" width="250" height="76" rx="16" fill="#2A3440" stroke="%s" stroke-width="2"/>' % (x + 30, BODYL)); T(sv, x + 155, 304, 'Ventrikül', 18, INK, 'middle')
        av, ap = x + 90, x + 246
        sv.add('<path d="M%d 190V250" stroke="%s" stroke-width="20" stroke-linecap="round"/><path d="M%d 190V250" stroke="%s" stroke-width="12" stroke-linecap="round"/>' % (av, TEAL, ap, ORANGE))
        T(sv, av + 16, 226, 'AV düğüm', 17, TEAL); T(sv, ap + 12, 226, 'aksesuar yol', 17, ORANGE)
        d = 1 if orto else -1
        sv.add(arrow(av, 220 - 26 * d, av, 220 + 26 * d, '#FFFFFF', 4, 14)); sv.add(arrow(ap, 220 + 26 * d, ap, 220 - 26 * d, '#FFFFFF', 4, 14))
        y1, y2 = (152, 282)
        a, b = (ap, av) if orto else (av, ap)
        sv.add(arrow(a - (12 if orto else -12), 184, b + (12 if orto else -12), 184, YEL, 3)); sv.add(arrow(b + (12 if orto else -12), 268, a - (12 if orto else -12), 268, YEL, 3))
        R = [3 + 9 * i for i in range(6)] if orto else [3 + 9 * i for i in range(6)]
        f = (lambda t: sum(qrs(t - r, a=5) + g(t, r + 3, -1.3, .45) + g(t, r + 5.5, .8, .9) for r in [-6] + R)) if orto else (lambda t: sum(delta(t - r, 5) + g(t, r + 5.6, -1.3, 1.1) for r in [-6] + R))
        kagit(sv, x + 14, 334, 348, 90, 398 if orto else 394, 8, f)
    kalp(16, 'Ortodromik', 'AVRT\'lerin %90\'ından fazlası', GREEN, True)
    kalp(408, 'Antidromik', 'WPW\'li hastaların %3-8\'i', RED, False)
    for x, c, rows in ((16, GREEN, ['AV düğümden iner: QRS dar', 'Valsalva, adenozin, verapamil,', 'diltiazem, beta-bloker olur', 'İstirahat EKG\'si normal olabilir', '(gizli yol)']),
                       (408, RED, ['Aksesuar yoldan iner: QRS geniş', 'VT gibi görünür, emin değilsen VT say', 'Kardiyoversiyon veya prokainamid,', 'ibutilid (IIa). Verapamil, diltiazem,', 'beta-bloker verme'])):
        panel(sv, x, 448, 376, 140, c, 2)
        for j, r in enumerate(rows): T(sv, x + 14, 474 + j * 26, r, 18.5, INK, weight=700 if j == 0 else 400)
    sv.save(out + '/svt-avrt-devre.svg')


# ---------------------------------------------------------------- 9 WPW EKG
def wpw(out):
    sv = Svg(); badge(sv, 'sema', 'WPW: istirahat EKG\'sinde üç bulgu')
    s = 15
    T(sv, 20, 84, 'Normal', 21, GREEN, weight=700); T(sv, 410, 84, 'Ön uyarılma (WPW)', 21, RED, weight=700)
    kagit(sv, 20, 94, 370, 230, 244, s, lambda t: g(t, 5, 1.3, .8) + qrs(t - 9, a=8) + g(t, 16, 2, 1.7), sw=3.2)
    kagit(sv, 410, 94, 370, 230, 244, s, lambda t: g(t, 6, 1.3, .8) + delta(t - 7.9, 8) + g(t, 16.4, -1.5, 1.6), sw=3.2)
    def olcu(x1, x2, y, t_, c):
        sv.add('<path d="M%.1f %dv16M%.1f %dv16M%.1f %dH%.1f" stroke="%s" stroke-width="3" fill="none"/>' % (x1, y - 8, x2, y - 8, x1, y, x2, c)); T(sv, (x1 + x2) / 2, y + 27, t_, 18, c, 'middle', 700)
    olcu(20 + 3.4 * s, 20 + 8.4 * s, 274, 'PR 120-200 ms', GREEN)
    olcu(410 + 4.4 * s, 410 + 7.9 * s, 268, '', YEL); T(sv, 424, 274, 'PR', 18, YEL, weight=700); T(sv, 416, 300, '≤ 120 ms', 18, YEL, weight=700)
    olcu(410 + 7.9 * s + 4, 410 + 11.4 * s + 4, 288, '', BLUE); T(sv, 410 + 11.9 * s, 294, 'QRS > 120 ms', 18, BLUE, weight=700)
    sv.add('<path d="M%.1f 242 L%.1f 216" stroke="%s" stroke-width="8" stroke-linecap="round"/>' % (410 + 8 * s, 410 + 9 * s, ORANGE))
    sv.add(arrow(480, 196, 410 + 8.2 * s, 224, ORANGE, 3)); T(sv, 424, 190, 'delta', 20, ORANGE, weight=700)
    for x, c, a, r in ((20, YEL, '1. Kısa PR', ['Uyarı aksesuar', 'yolda beklemez']), (276, ORANGE, '2. Delta dalgası', ['Ventrikülün bir', 'kısmı erken uyarılır']), (532, BLUE, '3. Geniş QRS', ['İki dalganın', 'birleşmesi'])):
        panel(sv, x, 342, 248, 104, c); T(sv, x + 16, 372, a, 21, c, weight=700)
        for j, t_ in enumerate(r): T(sv, x + 16, 401 + j * 26, t_, 18.5, INK)
    kutu(sv, 20, 460, 376, 126, RED, ['Ablasyona yönlendir', 'Senkop, WPW + AF, arrest', 'Yol hızlı iletiyor: ön uyarılmış', 'RR ≤ 250 ms'], 19)
    kutu(sv, 408, 460, 372, 126, GREEN, ['Belirtisiz, tesadüfen bulundu', 'Yine EFÇ için kardiyolojiye', 'Sporcu, pilot, şoför: Sınıf I', 'Delta MI, LVH, blok taklidi yapar'], 19)
    sv.save(out + '/svt-wpw-ekg.svg')


# ---------------------------------------------------------------- 10 atriyal taşikardiler
def at(out):
    sv = Svg(); badge(sv, 'sema', 'Atriyal taşikardiler yan yana')
    s = 8; X, W_ = 20, 450
    R = [5 + 9.4 * i for i in range(7)]
    def row(y, ad, col, f, rows, ps=()):
        T(sv, 20, y - 8, ad, 20, col, weight=700); kagit(sv, X, y, W_, 94, y + 64, s, f)
        isaret(sv, [X + p_ * s for p_ in ps if p_ * s < W_ - 6], y + 90)
        for j, (t_, c) in enumerate(rows): T(sv, 486, y + 24 + j * 27, t_, 18, c)
    row(86, 'Fokal atriyal taşikardi', BLUE, lambda t: sum(g(t, r - 3, -1.4, .55) + qrs(t - r, a=5.5) + g(t, r + 3.6, .9, .9) for r in R), [('Tek tip, sinüsten farklı P', YEL), ('Isınarak başlar, soğuyarak biter', INK), ('Hız 110-250/dk', INK)], [r - 3 for r in R])
    R2 = [5, 16, 30, 39.5, 52]
    row(214, 'Multifokal atriyal taşikardi', ORANGE, lambda t: sum(qrs(t - r, a=5.5) + g(t, r + 4.4, .9, 1) for r in R2) + g(t, 2, 1.4, .6) + g(t, 12, -1.2, .6) + g(t, 25, 2, .4) + g(t, 36.2, .8, .9) + g(t, 46.5, 1.5, .6), [('En az 3 farklı P, düzensiz', YEL), ('KOAH, hipoksi, düşük K ve Mg', INK), ('Şok işe yaramaz', INK)], [2, 12, 25, 36.2, 46.5])
    blk = [3 + 7.2 * i for i in range(9)]
    row(342, 'AT + AV blok', RED, lambda t: sum(g(t, p_, 1.3, .5) for p_ in blk) + sum(qrs(t - p_ - 3.8, a=5.5) + g(t, p_ + 9, .7, .9) for p_ in blk[::2]), [('P\'ler düzenli, bazıları iletilmez', YEL), ('Digoksin alan hastada', INK), ('digoksin zehirlenmesi düşün', RED)], blk)
    row(470, 'Sinüs taşikardisi', GREEN, lambda t: sum(g(t, r - 3.4, 1.3, .65) + qrs(t - r, a=5.5) + g(t, r + 4, 1, 1) for r in [6 + 12 * i for i in range(6)]), [('P: DII artı, aVR eksi', YEL), ('Yavaş yavaş değişir', INK), ('Nedeni tedavi et, şoklama', INK)], [r - 3.4 for r in [6 + 12 * i for i in range(6)]])
    T(sv, 20, 590, 'Temsilî çizim. Sarı üçgen: P dalgası.', 16, MUTED)
    sv.save(out + '/svt-atriyal.svg')


# ---------------------------------------------------------------- 11 bebek
def cocuk(out):
    sv = Svg(); badge(sv, 'sema', 'Çocuk: SVT mi, sinüs taşikardisi mi?')
    sv.add('<rect x="250" y="62" width="262" height="36" rx="8" fill="%s"/><rect x="522" y="62" width="262" height="36" rx="8" fill="%s"/>' % ('#23402F', '#4A2622'))
    T(sv, 381, 87, 'Sinüs taşikardisi', 20, GREEN, 'middle', 700); T(sv, 653, 87, 'SVT', 20, RED, 'middle', 700)
    for i, (a, b, c) in enumerate((('Bebekte hız', '< 220/dk', '≥ 220/dk'), ('Çocukta hız', '< 180/dk', '≥ 180/dk'), ('Başlangıç', 'yavaş yavaş', 'aniden'), ('Hız değişir mi?', 'ağlayınca, sıvıyla değişir', 'sabit'), ('P dalgası', 'normal', 'yok ya da ters'), ('Öykü', 'ateş, kayıp, ağrı', 'emmeme, huzursuzluk'))):
        y = 104 + i * 38
        sv.add('<rect x="16" y="%d" width="768" height="34" rx="6" fill="%s"/>' % (y, PAN if i % 2 else '#191F24'))
        T(sv, 28, y + 24, a, 19, MUTED); T(sv, 381, y + 24, b, 19, INK, 'middle'); T(sv, 653, y + 24, c, 19, INK, 'middle')
    for x, w, c, a, r in ((16, 180, GREEN, '1. Vagal', ['Bebek: yüze buz', 'torbası. Büyük', 'çocuk: Valsalva', 'Göze basma!']),
                          (212, 276, TEAL, '2. Adenozin', ['0,1 mg/kg (en çok 6 mg)', 'sonra 0,2 mg/kg (en çok 12)', 'ERC 2025: ilk 0,1-0,2,', 'ikinci 0,3 mg/kg']),
                          (504, 280, RED, '3. Şok (instabilde ilk)', ['Senkronize 1 J/kg', 'her denemede iki katı', 'en çok 4 J/kg (ERC)', 'Sedasyon, geciktirme'])):
        panel(sv, x, 346, w, 156, c); T(sv, x + 14, 376, a, 21, c, weight=700)
        for j, t_ in enumerate(r): T(sv, x + 14, 406 + j * 26, t_, 18.5, RED if 'Göze' in t_ else INK)
    kutu(sv, 16, 516, 768, 70, ORANGE, ['Bebekte IV verapamil verme: ağır hipotansiyon riski', 'Emmeme + solukluk + hızlı nabız: EKG çek, KY ara'], 19.5)
    sv.save(out + '/svt-cocuk.svg')


# ---------------------------------------------------------------- 12 taburcu
def sonra(out):
    sv = Svg(); badge(sv, 'sema', 'Sinüse döndü: şimdi ne olacak?')
    kutu(sv, 20, 64, 760, 52, TEAL, ['Yeni 12 derivasyon EKG: delta dalgası var mı?'], 22)
    sv.add(arrow(210, 118, 210, 142, GREEN)); sv.add(arrow(590, 118, 590, 142, RED)); T(sv, 224, 138, 'yok', 17, GREEN); T(sv, 604, 138, 'var', 17, RED)
    for x, c, a, r in ((20, GREEN, 'Delta yok', ['KB ve hız normal, belirti geçti:', 'taburcu edilebilir', 'Vagal manevrayı öğret', 'Kardiyoloji: ablasyon konuşulsun', 'Ataklar sıksa oral diltiazem,', 'verapamil veya beta-bloker']),
                       (408, RED, 'Delta var (WPW)', ['AF gördüysen, senkop veya', 'arrest olduysa: yatır', 'Diğerleri: erken EFÇ ve ablasyon', 'Verapamil, diltiazem, beta-bloker,', 'digoksin reçete etme', 'Çarpıntı + bayılmada hemen gelsin'])):
        panel(sv, x, 146, 372, 226, c); T(sv, x + 16, 178, a, 22, c, weight=700)
        for j, t_ in enumerate(r): T(sv, x + 16, 210 + j * 28, t_, 19, INK)
    T(sv, 20, 408, 'Ablasyon (ESC 2019 verileri)', 21, INK, weight=700)
    for i, (a, b, n, k, c) in enumerate((('AVNRT', 97, 2, 'nüks %2', TEAL), ('AVRT', 92, 8, 'nüks %8', ORANGE), ('Fokal AT', 85, 20, 'nüks %20', BLUE))):
        y = 424 + i * 38
        T(sv, 20, y + 22, a, 19, INK); sv.add('<rect x="120" y="%d" width="%d" height="28" rx="5" fill="%s"/>' % (y, b * 4.4, c)); T(sv, 130, y + 21, 'başarı %%%d' % b, 18, '#10241F', weight=700); T(sv, 560, y + 21, k, 19, c, weight=600)
    kutu(sv, 20, 544, 760, 44, YEL, ['Bayıldıysa: kontrol altına alınana kadar araç kullanmasın'], 20)
    sv.save(out + '/svt-sonra.svg')


def build(out):
    for f in (akis, pnerede, valsalva, adenozin, yanit, ilac, avnrt, avrt, wpw, at, cocuk, sonra): f(out)
