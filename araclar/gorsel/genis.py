# Geniş QRS'li taşikardi şemaları (özgün çizim) -> content/images/kardiyo/genis-*.svg
import math
from svgkit import *
from aks import kutu, BLUE, MOR
from ky import T
from svt import g, qrs, kagit, isaret, panel


def vt(d, a=5.5):
    """Monomorfik VT vurusu (geniş, yuvarlak)."""
    return g(d, 1.9, a, 1.05) - g(d, 4.7, a * .62, 1.25)


def dal(d, a=5):
    """Dal bloklu iletim: keskin başlar, sonu kalın."""
    return g(d, .3, a * .45, .22) - g(d, .95, a * .35, .22) + g(d, 2.1, a, .6) - g(d, 4.8, a * .28, 1.1)


def pre(d, a=5.5):
    """Ön uyarılmış vuru: başlangıcı yayvan."""
    return g(d, 1, a * .35, .7) + g(d, 2.2, a, .62) - g(d, 4.3, a * .35, .9)


def tors(t, t0, T_=19, a=7.5, c=2.9):
    u = t - t0
    return a * (.18 + abs(math.sin(math.pi * u / T_))) * math.sin(2 * math.pi * u / c) * (1 if u > 0 else 0)


def yaz(sv, x, y, rows, size=18, lh=26, col=INK):
    for j, r in enumerate(rows):
        t_, c = r if isinstance(r, tuple) else (r, col)
        T(sv, x, y + j * lh, t_, size, c)


# ---------------------------------------------------------------- 1 acil akış
def akis(out):
    sv = Svg(); badge(sv, 'sema', 'Geniş QRS (≥ 120 ms), nabız var')
    kutu(sv, 20, 62, 470, 50, YEL, ['Şok, senkop, iskemi, ağır KY?'], 21)
    sv.add(arrow(492, 87, 528, 87, RED)); T(sv, 510, 78, 'evet', 15, RED, 'middle')
    panel(sv, 532, 62, 250, 196, RED)
    T(sv, 546, 90, 'Senkronize şok (I)', 20, RED, weight=700)
    yaz(sv, 546, 118, ['120-150 J, artır', 'En çok 3 deneme', 'Sonra amiodaron 300 mg', '(10-20 dk) ve yeniden şok', 'Polimorfik: senkronsuz'], 17.5, 27)
    sv.add(arrow(255, 114, 255, 134)); T(sv, 268, 130, 'hayır', 15, MUTED)
    kutu(sv, 20, 136, 470, 50, YEL, ['12 derivasyon EKG. Düzenli mi?'], 21)
    sv.add(arrow(130, 188, 130, 212, GREEN)); T(sv, 142, 206, 'düzenli, tek biçim', 16, GREEN)
    sv.add(arrow(400, 188, 400, 212, ORANGE)); T(sv, 388, 206, 'düzensiz', 16, ORANGE, 'end')
    panel(sv, 20, 214, 316, 92, TEAL)
    T(sv, 34, 241, 'SVT olabilir mi?', 19.5, TEAL, weight=700)
    yaz(sv, 34, 267, ['Vagal manevra, adenozin 6-12 mg', 'Dönmedi: VT olarak tedavi et'], 17.5, 26)
    panel(sv, 352, 214, 164, 92, ORANGE)
    yaz(sv, 364, 241, [('WPW + AF', ORANGE), ('Torsades', ORANGE), 'AF + dal bloğu'], 17.5, 26)
    sv.add(arrow(178, 308, 178, 330))
    panel(sv, 20, 332, 496, 166, GREEN)
    T(sv, 34, 360, 'Stabil VT: üç yol', 20, GREEN, weight=700)
    yaz(sv, 34, 388, [('1. Sedasyon + senkronize şok (ESC I)', INK), ('2. Prokainamid 10 mg/kg, 20 dk (ESC IIa)', INK),
                      ('3. Amiodaron 150 mg/10 dk, yinelenir (IIb)', INK), ('    ya da 300 mg, 10-60 dk (ERC)', MUTED)], 18.5, 28)
    panel(sv, 532, 272, 250, 226, RED)
    T(sv, 546, 300, 'Verme', 20, RED, weight=700)
    yaz(sv, 546, 328, ['Verapamil, diltiazem:', 'Sınıf III, çökme riski', 'Düzensizse adenozin:', 'VF riski', 'İki antiaritmiği', 'art arda ekleme'], 17.5, 27)
    kutu(sv, 20, 514, 762, 72, TEAL, ['Hepsinde: pedler takılı, K ve Mg iste, eski EKG\'yi bul', 'Emin değilsen VT say. Tansiyonun iyi olması VT\'yi dışlatmaz'], 19)
    sv.save(out + '/genis-acil-akis.svg')


# ---------------------------------------------------------------- 2 VT ipuçları
def ipucu(out):
    sv = Svg(); badge(sv, 'sema', 'EKG\'de VT lehine dört bulgu')
    s = 8
    T(sv, 20, 76, '1. AV ayrışma, yakalama ve füzyon vurusu (VT tanısı koydurur)', 19.5, GREEN, weight=700)
    R = [3, 13, 23]; R2 = [43, 53, 63, 84]
    ps = [6.6, 21, 29.2, 50, 58, 66.4, 74.2, 89]
    def f(t):
        v = sum(vt(t - r) for r in R + R2) + sum(g(t, p_, 1.2, .55) for p_ in ps)
        v += qrs(t - 33, a=6) + g(t, 37, 1, 1)
        return v + .5 * qrs(t - 74.6, a=6) * 1.3 + .5 * vt(t - 74.2)
    kagit(sv, 20, 88, 760, 122, 158, s, f)
    isaret(sv, [20 + p_ * s for p_ in ps], 206)
    T(sv, 20 + 33.4 * s, 232, 'yakalama (dar)', 17, TEAL, 'middle', 700); T(sv, 20 + 75.6 * s, 232, 'füzyon (arada)', 17, ORANGE, 'middle', 700)
    T(sv, 30, 238, 'sarı: P dalgaları', 17, YEL)
    panel(sv, 20, 250, 372, 172, BLUE); T(sv, 34, 278, '2. Kuzeybatı aksı', 20, BLUE, weight=700)
    yaz(sv, 34, 308, ['DI negatif', 'aVF negatif', ('-90 ile 180° arası', YEL), 'İstisna: antidromik', 'AVRT, CRT pili'], 18, 26)
    cx, cy = 310, 342
    sv.add('<circle cx="%d" cy="%d" r="58" fill="none" stroke="%s" stroke-width="2"/><path d="M%d %dL%d %dA58 58 0 0 1 %d %dZ" fill="%s" fill-opacity=".55"/><path d="M%d %dh132M%d %dv132" stroke="%s" stroke-width="1.5"/>' % (cx, cy, MUTED, cx, cy, cx - 58, cy, cx, cy - 58, RED, cx - 66, cy, cx, cy - 66, MUTED))
    T(sv, cx + 40, cy - 8, '0°', 15, MUTED); T(sv, cx + 4, cy + 54, '+90°', 15, MUTED); T(sv, cx - 26, cy - 20, 'VT', 18, INK, 'middle', 700)
    panel(sv, 408, 250, 372, 172, ORANGE); T(sv, 422, 278, '3. Konkordans: V1-V6 aynı yönde', 20, ORANGE, weight=700)
    kagit(sv, 422, 290, 344, 76, 306, 7, lambda t: sum(-g(t, r + 2, 6.3, 1.1) + g(t, r + 5, 1, 1) for r in (1, 9, 17, 25, 33, 41)))
    for i in range(6): T(sv, 436 + i * 56, 384, 'V%d' % (i + 1), 16, MUTED, 'middle')
    T(sv, 422, 408, 'Özgüllük > %90, duyarlılık yaklaşık %20', 17.5, INK)
    panel(sv, 20, 436, 372, 150, TEAL); T(sv, 34, 464, '4. Çok geniş QRS', 20, TEAL, weight=700)
    yaz(sv, 34, 494, ['Sağ dal bloğu gibi: > 140 ms', 'Sol dal bloğu gibi: > 160 ms', 'Sinüsten > 40° aks kayması da VT lehine'], 18, 28)
    panel(sv, 408, 436, 372, 150, MUTED); T(sv, 422, 464, 'SVT lehine', 20, INK, weight=700)
    yaz(sv, 422, 494, ['Sinüste de aynı biçimde dal bloğu', 'Tipik sağ veya sol dal bloğu', 'Genç, sağlam kalp, eski SVT atağı'], 18, 28)
    sv.save(out + '/genis-vt-ipuclari.svg')


# ---------------------------------------------------------------- 3 algoritmalar
def algoritma(out):
    sv = Svg(); badge(sv, 'sema', 'Üç hızlı algoritma', 'Yalnız düzenli geniş QRS için. Hiçbiri kesin değildir')
    cols = [(16, TEAL, 'Basel', 'yaklaşık 36 sn', ['1. Klinik risk var mı?', '(MI, düşük EF, ICD)', '2. DII: ilk tepe > 40 ms', '3. aVR: ilk tepe > 40 ms', '', 'En az 2 "evet": VT'], 'Duyarlılık %93, özgüllük %90'),
            (276, ORANGE, 'aVR (Vereckei)', 'yaklaşık 50 sn', ['1. İlk dalga R', '2. İlk r/q > 40 ms', '3. İnen kolda çentik', '4. Vi/Vt ≤ 1', '', 'Biri varsa: VT'], 'Tek derivasyon yeter'),
            (536, BLUE, 'Brugada', 'yaklaşık 105 sn', ['1. V1-V6\'da RS yok', '2. RS > 100 ms', '3. AV ayrışma', '4. V1 ve V6 biçimi', '', 'Biri varsa: VT'], 'Sonraki serilerde')]
    for x, c, a, b, rows, n in cols:
        panel(sv, x, 88, 248, 268, c); T(sv, x + 14, 118, a, 22, c, weight=700); T(sv, x + 14, 143, b, 16.5, MUTED)
        for j, r in enumerate(rows): T(sv, x + 14, 174 + j * 27, r, 18, c if 'VT' in r and j == 5 else INK, weight=700 if j == 5 else 400)
        T(sv, x + 14, 342, n if 'Sonraki' not in n else 'Özgüllük %43-70\'e düşer', 16, MUTED)
    s = 22
    T(sv, 20, 390, 'İlk tepeye süre', 20, YEL, weight=700); T(sv, 286, 390, 'RS süresi', 20, YEL, weight=700); T(sv, 546, 390, 'Vi ve Vt', 20, YEL, weight=700)
    kagit(sv, 16, 400, 248, 118, 480, s, lambda t: g(t, 5.1, 3, .95) - g(t, 8, 1.3, .9), sw=3.2)
    sv.add('<path d="M%.0f 490v18M%.0f 490v18M%.0f 499H%.0f" stroke="%s" stroke-width="3"/>' % (16 + 2.9 * s, 16 + 5.1 * s, 16 + 2.9 * s, 16 + 5.1 * s, YEL))
    kagit(sv, 276, 400, 248, 118, 450, s, lambda t: g(t, 4, 1.6, .7) - g(t, 6.3, 2.2, .75), sw=3.2)
    sv.add('<path d="M%.0f 408v18M%.0f 408v92M%.0f 417H%.0f" stroke="%s" stroke-width="3"/>' % (276 + 2.5 * s, 276 + 6.3 * s, 276 + 2.5 * s, 276 + 6.3 * s, YEL))
    kagit(sv, 536, 400, 248, 118, 424, s, lambda t: -g(t, 5, 2.3, 1.25) - g(t, 6.6, 1.5, .6), sw=3.2)
    sv.add('<rect x="%.0f" y="404" width="%.0f" height="108" fill="%s" fill-opacity=".25"/><rect x="%.0f" y="404" width="%.0f" height="108" fill="%s" fill-opacity=".25"/>' % (536 + 2.5 * s, s, YEL, 536 + 7 * s, s, TEAL))
    T(sv, 536 + 3 * s, 510, 'Vi', 17, YEL, 'middle', 700); T(sv, 536 + 7.5 * s, 510, 'Vt', 17, TEAL, 'middle', 700)
    kutu(sv, 16, 532, 768, 56, RED, ['Algoritma SVT dese bile MI öyküsü varsa VT gibi tedavi et'], 20)
    sv.save(out + '/genis-algoritmalar.svg')


# ---------------------------------------------------------------- 4 düzensiz geniş
def duzensiz(out):
    sv = Svg(); badge(sv, 'sema', 'Düzensiz geniş QRS: dört olasılık')
    s = 7.5; X, W_ = 20, 450
    def row(y, ad, col, f, rows, b=.55):
        T(sv, 20, y - 8, ad, 20, col, weight=700); kagit(sv, X, y, W_, 98, y + 98 * b, s, f)
        yaz(sv, 486, y + 22, rows, 18, 27)
    def td(t):
        v = qrs(t - 4, a=4) + g(t, 10.5, 1.5, 1.7)
        return v + (0 if t < 11.5 else tors(t, 11.5, 15, 4.6))
    row(84, 'Torsades / polimorfik VT', RED, td, [('Biçim ve yön sürekli değişir', YEL), 'Çökerse senkronsuz şok', 'QT uzunsa magnezyum 2 g'])
    r1 = [2, 7.2, 11.6, 19.4, 23.8, 30.6, 35, 39.6, 48, 52.4, 57]
    amp = [5, 4, 5.5, 4.8, 3.6, 5.6, 4.4, 5.2, 4, 5.4, 4.6]
    row(212, 'WPW + AF', ORANGE, lambda t: sum(pre(t - r, a) for r, a in zip(r1, amp)), [('Çok hızlı, yer yer > 250/dk', YEL), 'Genişlik vurudan vuruya değişir', 'AV düğüm blokeri verme, şokla'], .72)
    r2 = [3, 12, 24.5, 32, 45.5, 54]
    row(340, 'AF + dal bloğu', GREEN, lambda t: sum(dal(t - r, 5) for r in r2) + .18 * math.sin(t * 3.1) + .15 * math.sin(t * 4.7), [('Hep aynı, tipik dal bloğu', YEL), 'Eski EKG\'de de var', 'AF gibi hız kontrolü'], .72)
    r3 = [4 + 11 * i for i in range(6)]
    row(468, 'Artefakt (titreme, hareket)', BLUE, lambda t: sum(qrs(t - r, a=4) for r in r3) + 2.6 * math.sin(t * 2.25) * (1 if 11 < t < 49 else .1) * (1 + .3 * math.sin(t * .9)), [('Dar QRS\'ler aralıkla sürer', YEL), 'Hasta iyi, nabız düzenli', 'SpO2 dalgasına bak'])
    T(sv, 20, 590, 'Temsilî çizim.', 16, MUTED)
    sv.save(out + '/genis-duzensiz.svg')


# ---------------------------------------------------------------- 5 kime hangi ilaç
def ilac(out):
    sv = Svg(); badge(sv, 'sema', 'Stabil monomorfik VT: kime ne?', 'Sedasyonla senkronize şok hepsinde geçerli ve en etkili seçenek')
    d = [(TEAL, 'Yapısal kalp var, KY yok', 'Prokainamid 10 mg/kg, 20 dakikada', 'Yoksa amiodaron. Uzun QT\'de ikisi de yok'),
         (ORANGE, 'Ağır KY, EF çok düşük', 'Şok; ilaç gerekirse amiodaron', 'Prokainamid, sotalol, flekainid yok'),
         (RED, 'Akut MI', 'Şok + beta-bloker + acil PKG', 'Lidokain 1-1,5 mg/kg ya da amiodaron'),
         (GREEN, 'Sağlam kalp, RVOT VT', 'Beta-bloker (metoprolol 5 mg)', 'Sol dal bloğu görünümü + aşağı aks'),
         (BLUE, 'Sağlam kalp, fasiküler VT', 'Verapamil 2,5-5 mg, tanı kesinse', 'Sağ dal bloğu görünümü + sol aks'),
         (MOR, 'ICD\'li hasta', 'Cihazla hızlı uyarı (ATP), sonra şok', 'Ağızdan amiodaron alana IV pek eklemez')]
    for i, (c, a, b, e) in enumerate(d):
        y = 86 + i * 74
        sv.add('<rect x="16" y="%d" width="278" height="64" rx="12" fill="#1E252B" stroke="%s" stroke-width="2.5"/>' % (y, c))
        T(sv, 30, y + 39, a, 19.5, c, weight=700)
        sv.add(arrow(298, y + 32, 324, y + 32, c))
        T(sv, 336, y + 27, b, 20.5, INK, weight=600); T(sv, 336, y + 53, e, 17.5, MUTED)
    kutu(sv, 16, 536, 768, 52, RED, ['Bir ilaç tutmadıysa ikincisini ekleme: sedasyon ver, şokla'], 20)
    sv.save(out + '/genis-ilac-secimi.svg')


# ---------------------------------------------------------------- 6 idiyopatik VT
def idio(out):
    sv = Svg(); badge(sv, 'sema', 'Sağlam kalpte iki özel VT')
    for x, c, ad, alt_, f1, f2, rows in (
        (16, GREEN, 'RVOT VT', 'Sağ ventrikül çıkış yolu', lambda t: sum(-g(t, r + 2, 4, 1) + g(t, r + .5, .8, .4) for r in range(1, 50, 9)), lambda t: sum(g(t, r + 2, 5, 1) - g(t, r + 5, .8, 1) for r in range(1, 50, 9)),
         [('V1 negatif: sol dal bloğu gibi', INK), ('DII, DIII, aVF pozitif: aşağı aks', INK), ('Efor, stres, kahve tetikler', INK), ('', INK), ('Beta-bloker (ESC I)', GREEN), ('Kalıcı çözüm: ablasyon (I)', INK)]),
        (408, BLUE, 'Fasiküler VT', 'Sol arka demetçik, verapamile duyarlı', lambda t: sum(g(t, r + .6, 1.6, .35) - g(t, r + 1.2, 1, .3) + g(t, r + 2.1, 4, .55) for r in range(1, 50, 8)), lambda t: sum(g(t, r + .5, 1.2, .35) - g(t, r + 1.9, 4.4, .6) for r in range(1, 50, 8)),
         [('V1 pozitif: sağ dal bloğu gibi', INK), ('DII, DIII, aVF negatif: sol aks', INK), ('QRS yalnız 130 ms, SVT sanılır', INK), ('Adenozin çoğunlukla işe yaramaz', INK), ('Verapamil (ESC I)', BLUE), ('Kalıcı çözüm: ablasyon (I)', INK)])):
        panel(sv, x, 62, 376, 438, c); T(sv, x + 14, 92, ad, 23, c, weight=700); T(sv, x + 14, 116, alt_, 16.5, MUTED)
        for k, (lab, f, b) in enumerate((('V1', f1, .3 if x == 16 else .7), ('DII', f2, .74 if x == 16 else .3))):
            y = 128 + k * 92; kagit(sv, x + 60, y, 302, 84, y + 84 * b, 8, f); T(sv, x + 16, y + 48, lab, 20, YEL, weight=700)
        for j, (r, col) in enumerate(rows): T(sv, x + 14, 342 + j * 27, r, 18.5, col, weight=700 if col != INK else 400)
    kutu(sv, 16, 514, 768, 74, RED, ['Verapamil yalnız fasiküler VT kesinse ve EF normalse', 'Tanı belirsizse verapamil verme, şokla'], 20)
    sv.save(out + '/genis-idiyopatik.svg')


# ---------------------------------------------------------------- 7 torsades
def torsades(out):
    sv = Svg(); badge(sv, 'sema', 'Torsades: nasıl başlar, nasıl durur?')
    s = 7.6
    def f(t):
        v = sum(g(t, r - 3.6, .9, .6) + qrs(t - r, a=5) + g(t, r + q, 1.7, 1.9) for r, q in ((5, 9.5), (48, 10)))
        v += vt(t - 21, 4.5)
        return v + (0 if t < 57.6 else tors(t, 57.6, 17, 5.6) )
    kagit(sv, 16, 62, 768, 140, 138, s, f)
    def br(x1, x2, y, t_, c):
        sv.add('<path d="M%.0f %dv12M%.0f %dv12M%.0f %dH%.0f" stroke="%s" stroke-width="3"/>' % (16 + x1 * s, y - 6, 16 + x2 * s, y - 6, 16 + x1 * s, y, 16 + x2 * s, c)); T(sv, 16 + (x1 + x2) / 2 * s, y + 24, t_, 17, c, 'middle', 700)
    br(5, 18, 214, 'uzun QT', YEL); br(24, 47, 214, 'erken vuru sonrası uzun ara', ORANGE); br(57.6, 99, 214, 'QRS çizgi etrafında burkulur', RED)
    rows = [(RED, '1. Nabız yok veya çöktü', 'Hemen senkronsuz şok, en yüksek enerji'),
            (TEAL, '2. Magnezyum 2 g, 10 dk (I)', 'Düzey normal olsa da. Yinelenebilir'),
            (ORANGE, '3. Nedeni kes, K ≥ 4 (I)', 'QT uzatan ilaç, düşük K, Mg, Ca, bradikardi'),
            (GREEN, '4. Hızı 100\'e çıkar (I)', 'Geçici pil ya da izoproterenol 2 mcg/dk\'dan')]
    for i, (c, a, b) in enumerate(rows):
        y = 256 + i * 66
        panel(sv, 16, y, 470, 58, c); T(sv, 30, y + 25, a, 19.5, c, weight=700); T(sv, 30, y + 48, b, 17.5, INK)
    panel(sv, 502, 256, 282, 256, RED)
    T(sv, 516, 284, 'Verme', 20, RED, weight=700)
    yaz(sv, 516, 312, ['Amiodaron, prokainamid,', 'sotalol: QT\'yi uzatır'], 18, 26)
    T(sv, 516, 374, 'Sık suçlular', 20, YEL, weight=700)
    yaz(sv, 516, 402, ['Metadon, haloperidol,', 'makrolid, florokinolon,', 'ondansetron, sotalol,', 'bitkisel ürünler'], 18, 26)
    kutu(sv, 16, 528, 768, 58, YEL, ['Doğuştan uzun QT\'de izoproterenol verme: beta-bloker + pil'], 20)
    sv.save(out + '/genis-torsades.svg')


# ---------------------------------------------------------------- 8 polimorfik ayırım
def poli(out):
    sv = Svg(); badge(sv, 'sema', 'Polimorfik VT: sinüsteki QT\'ye bak')
    kutu(sv, 16, 62, 768, 62, RED, ['Sürüyorsa: hemen senkronsuz şok (AHA 2025 Sınıf 1)'], 21)
    T(sv, 400, 152, 'Döndükten sonra 12 derivasyon EKG: QTc uzun mu?', 20, YEL, 'middle', 700)
    sv.add(arrow(210, 162, 210, 186, TEAL)); sv.add(arrow(590, 162, 590, 186, ORANGE)); T(sv, 196, 180, 'evet', 17, TEAL, 'end'); T(sv, 606, 180, 'hayır', 17, ORANGE)
    panel(sv, 16, 190, 376, 214, TEAL); T(sv, 30, 220, 'Torsades', 23, TEAL, weight=700)
    yaz(sv, 30, 252, ['Magnezyum 2 g IV', 'Potasyumu ≥ 4 mmol/L tut', 'İlacı kes', 'Bradikardi: pil, izoproterenol', ('Amiodaron verme', RED)], 19, 30)
    panel(sv, 408, 190, 376, 214, ORANGE); T(sv, 422, 220, 'İskemi, aksi kanıtlanana dek', 23, ORANGE, weight=700)
    yaz(sv, 422, 252, ['Acil koroner anjiyografi (I)', 'IV beta-bloker (ESC I)', 'Amiodaron 150 mg (IIa)', 'Lidokain 1-1,5 mg/kg (IIb)', ('Magnezyum yarar sağlamaz', RED)], 19, 30)
    T(sv, 20, 434, 'İskemi de yoksa: genç, sağlam kalp', 20, MOR, weight=700)
    for x, a, r in ((16, 'Brugada', ['V1-V2\'de ST yüksek', 'Ateşi düşür', 'İzoproterenol, kinidin', 'Flekainid, prokainamid yok']),
                    (276, 'CPVT', ['Efor veya korkuyla', 'çift yönlü VT', 'Beta-bloker', ('Adrenalin verme', RED)]),
                    (536, 'Erken bağlı ekstrasistol', ['T üstüne düşen vuru', 'başlatır', 'Verapamil, izoproterenol', 'Ablasyon'])):
        panel(sv, x, 446, 248, 142, MOR); T(sv, x + 12, 472, a, 19, MOR, weight=700); yaz(sv, x + 12, 498, r, 17, 25)
    sv.save(out + '/genis-polimorfik.svg')


# ---------------------------------------------------------------- 9 fırtına
def firtina(out):
    sv = Svg(); badge(sv, 'sema', 'Elektriksel fırtına: basamaklar', '24 saatte ≥ 3 ayrı VT/VF atağı (aralarında en az 5 dakika) veya ICD tedavisi')
    d = [(YEL, '1. Nedeni düzelt', ['K ≥ 4, Mg normal, iskemi, KY', 'Ateş, ilaç, tirotoksikoz', 'ICD\'yi sorgulat, ATP\'yi artır']),
         (TEAL, '2. Sempatik sistemi sustur', ['Sedasyon: midazolam 1-3 mg (I)', 'Propranolol IV 0,15 mg/kg, 10 dk', 'ya da 40 mg ağızdan, 6 saatte bir']),
         (GREEN, '3. Amiodaron ekle (I)', ['150 mg/10 dk, sonra 1 mg/dk', 'Olmazsa lidokain 1-1,5 mg/kg', 'Torsades ise magnezyum']),
         (ORANGE, '4. Derin sedasyon, entübasyon (IIa)', ['Yaklaşık yarısında fırtına diner', 'Propofolde tansiyona dikkat', 'Stellat gangliyon bloğu (IIb)']),
         (RED, '5. Ablasyon (I), destek (IIb)', ['Dirençli veya durmayan VT: acil', 'Merkezi erken ara', 'ECMO, Impella köprü olur'])]
    for i, (c, a, r) in enumerate(d):
        x, y = 16 + i * 26, 84 + i * 84
        panel(sv, x, y, 768 - i * 26, 78, c)
        T(sv, x + 14, y + 46, a, 19, c, weight=700)
        for j, t_ in enumerate(r): T(sv, 470, y + 23 + j * 23, t_, 16.5, INK)
    kutu(sv, 16, 512, 768, 74, RED, ['Her şok adrenalini artırır, adrenalin yeni VT getirir', 'Döngüyü beta-bloker ve sedasyon kırar'], 20)
    sv.save(out + '/genis-firtina.svg')


# ---------------------------------------------------------------- 10 ICD
def icd(out):
    sv = Svg(); badge(sv, 'sema', 'ICD şokladı: uygun mu, uygunsuz mu?')
    kutu(sv, 16, 62, 768, 50, YEL, ['Monitöre bağla, harici pedleri tak, 12 derivasyon EKG çek'], 20)
    sv.add(arrow(205, 114, 205, 136, RED)); sv.add(arrow(595, 114, 595, 136, GREEN))
    panel(sv, 16, 138, 376, 222, RED); T(sv, 30, 168, 'Ritim VT veya VF: uygun şok', 21, RED, weight=700)
    yaz(sv, 30, 200, ['Tek şok, hasta iyi: cihaz kontrolü', '(aynı gün), K, Mg, troponin', '≥ 3 atak / 24 saat: fırtına', ('VT sürüyor ama cihaz susuyor:', YEL), 'hız algılama eşiğinin altında,', 'dışarıdan tedavi et'], 18, 27)
    panel(sv, 408, 138, 376, 222, GREEN); T(sv, 422, 168, 'AF, SVT, sinüs, parazit: uygunsuz', 21, GREEN, weight=700)
    yaz(sv, 422, 200, ['Mıknatısı cihazın üstüne koy, bantla', 'Şoklar durur, pil işlevi sürer', 'Hızı kontrol et, ağrıyı kes', ('Hasta monitörden ayrılmaz:', YEL), 'VT gelirse mıknatısı kaldır', 'veya harici şok'], 18, 27)
    # göğüs ve ped
    panel(sv, 16, 374, 376, 212, TEAL); T(sv, 30, 402, 'Harici ped yeri', 20, TEAL, weight=700)
    sv.add('<path d="M70 574 V470 Q72 436 120 430 L150 420 Q160 434 178 434 Q196 434 206 420 L236 430 Q284 436 286 470 V574" fill="%s" stroke="%s" stroke-width="3"/>' % (BODY, BODYL))
    sv.add('<rect x="228" y="452" width="40" height="32" rx="9" fill="%s"/>' % YEL); T(sv, 248, 474, 'ICD', 14, '#10241F', 'middle', 700)
    sv.add('<rect x="150" y="478" width="48" height="62" rx="9" fill="%s" fill-opacity=".85"/>' % TEAL); T(sv, 174, 515, 'ön', 17, '#10241F', 'middle', 700)
    sv.add('<path d="M200 496L226 480" stroke="%s" stroke-width="3" stroke-dasharray="5 4"/>' % INK)
    yaz(sv, 296, 462, ['≥ 8 cm', 'uzak', 'öteki ped', 'sırtta'], 17, 25)
    panel(sv, 408, 374, 376, 212, BLUE); T(sv, 422, 402, 'Mıknatıs ne yapar?', 20, BLUE, weight=700)
    yaz(sv, 422, 434, [('ICD:', YEL), 'şok ve ATP kapanır, pil değişmez', ('Kalp pili:', YEL), 'sabit hızda uyarı (asenkron),', 'pil aracılı taşikardi durur'], 18, 28)
    sv.save(out + '/genis-icd.svg')


# ---------------------------------------------------------------- 11 taklitler
def taklit(out):
    sv = Svg(); badge(sv, 'sema', 'VT sanılan dört tablo')
    s = 7.5; X, W_ = 20, 440
    def row(y, ad, col, f, rows, b=.6):
        T(sv, 20, y - 8, ad, 20, col, weight=700); kagit(sv, X, y, W_, 98, y + 98 * b, s, f); yaz(sv, 476, y + 20, rows, 18, 26)
    row(84, 'Hiperkalemi: sinüzoidal dalga', RED, lambda t: 4.2 * math.sin(2 * math.pi * t / 11) + 1.1 * math.sin(4 * math.pi * t / 11 + .6), [('Çok geniş, hız sıklıkla < 120/dk', YEL), 'Diyaliz, böbrek hastası, ACEİ', 'Kalsiyum glukonat %10, 30 mL', ], .5)
    row(212, 'Sodyum kanal blokeri (TCA, flekainid)', ORANGE, lambda t: sum(g(t, r + .5, 2, .5) - g(t, r + 1.8, 2.6, .7) + g(t, r + 3.9, 3.6, .7) + g(t, r - 2.6, .7, .5) for r in range(4, 66, 11)), [('aVR\'de geç, yüksek R', YEL), 'Nöbet, koma, hipotansiyon', 'Sodyum bikarbonat 1-2 mEq/kg'])
    R = range(4, 66, 11)
    row(340, 'Pil aracılı taşikardi', BLUE, lambda t: sum((6 if 0 <= t - r < .25 else 0) + vt(t - r - .3, 4.2) for r in R), [('Her QRS önünde pil çizgisi', YEL), 'Hız tam üst sınırda (110-130/dk)', 'Mıknatıs koy: durur'], .66)
    row(468, 'Hızlanmış idioventriküler ritim', GREEN, lambda t: sum(vt(t - r, 4.6) for r in range(3, 66, 18)) + sum(g(t, p_, 1, .5) for p_ in (1, 17, 33, 49)), [('50-100/dk, düzenli, geniş', YEL), 'Reperfüzyon sonrası sık', 'Dokunma, izle'], .62)
    T(sv, 20, 590, 'Temsilî çizim.', 16, MUTED)
    sv.save(out + '/genis-taklitler.svg')


# ---------------------------------------------------------------- 12 enerji
def enerji(out):
    sv = Svg(); badge(sv, 'sema', 'Hangi şok? Senkron mu, senkronsuz mu?')
    s = 8
    for x, c, a, f, rows, on in ((16, TEAL, 'SENKRONİZE', lambda t: sum(vt(t - r, 4.6) for r in range(1, 48, 9)), ['Nabız var, QRS tek biçim', '120-150 J ile başla (ERC 2025)', 'Dönmezse artır, en yüksek enerji', 'Her şoktan önce SYNC\'i yeniden aç', 'Düğmeyi basılı tut, gecikir'], True),
                                 (408, RED, 'SENKRONSUZ', lambda t: tors(t, .01, 15, 4.4), ['Nabız yok ya da polimorfik', 'Üreticinin önerdiği en yüksek', '(AHA 2025); çoğunda 200 J', 'Senkron kuramıyorsan bekleme,', 'bu düğmeye geç'], False)):
        panel(sv, x, 62, 376, 340, c); T(sv, x + 188, 94, a, 24, c, 'middle', 700)
        kagit(sv, x + 14, 108, 348, 110, 166, s, f)
        if on: isaret(sv, [x + 14 + (r + 1.9) * s for r in range(1, 40, 9)], 122, YEL, False)
        for j, r in enumerate(rows): T(sv, x + 14, 250 + j * 31, r, 18.5, INK)
    panel(sv, 16, 416, 376, 92, ORANGE); T(sv, 30, 444, 'Sedasyon (bilinci açıksa)', 19.5, ORANGE, weight=700)
    yaz(sv, 30, 472, ['Etomidat 0,1 mg/kg ya da', 'propofol 0,5 mg/kg, yavaş'], 18, 26)
    panel(sv, 408, 416, 376, 92, BLUE); T(sv, 422, 444, 'Öteki kaynaklar', 19.5, BLUE, weight=700)
    yaz(sv, 422, 472, ['UpToDate: 100 J ya da 200 J', 'Çocuk: 1 J/kg, ikiye katla, en çok 4'], 18, 26)
    kutu(sv, 16, 524, 768, 62, YEL, ['Cihaz R\'yi işaretliyor mu? T\'yi işaretliyorsa derivasyon değiştir'], 19.5)
    sv.save(out + '/genis-enerji.svg')


def build(out):
    for f in (akis, ipucu, algoritma, duzensiz, ilac, idio, torsades, poli, firtina, icd, taklit, enerji): f(out)
