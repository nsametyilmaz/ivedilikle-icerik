# Bradikardi, AV blok ve pil şemaları (özgün çizim) -> content/images/kardiyo/brady-*.svg
import math
from svgkit import *
from aks import kutu, BLUE, MOR
from ky import T
from svt import g, qrs, kagit, isaret, panel
from genis import dal, vt, yaz


def serit(P=(), R=(), a=6.5, pa=1.5, S=(), extra=None, tw=1.5):
    """P: P dalgası başlangıçları (mm). R: (mm, tür) n=dar, w=geniş. S: pil uyarısı (mm)."""
    R = [(r, 'n') if not isinstance(r, tuple) else r for r in R]
    def f(t):
        v = sum(g(t, p + 1.1, pa, .75) for p in P)
        for r, k in R:
            if k == 'n': v += qrs(t - r, a=a) + g(t, r + 7.5, tw, 1.7)
            elif k == 'w': v += dal(t - r, a) * 1.0 - g(t, r + 9, 1.6, 1.8)
            else: v += -vt(t - r, a * .8) + g(t, r + 8.5, 2, 1.7)   # p: pil vurusu
        if extra: v += extra(t)
        return v
    return f


def spike(sv, x, s, ts, base, h=46, col=MOR, w=3):
    for t in ts:
        sv.add('<path d="M%.1f %.1fV%.1f" stroke="%s" stroke-width="%s"/>' % (x + t * s, base + 8, base - h, col, w))


# ---------------------------------------------------------------- 1 acil akış
def akis(out):
    sv = Svg(); badge(sv, 'sema', 'Bradikardi: acil akış')
    kutu(sv, 20, 62, 480, 50, YEL, ['Şok, senkop, iskemi, ağır KY, yeni ROSC?'], 20)
    sv.add(arrow(502, 87, 536, 87, GREEN)); T(sv, 518, 78, 'yok', 15, GREEN, 'middle')
    panel(sv, 540, 62, 242, 178, GREEN); T(sv, 554, 90, 'Stabil', 20, GREEN, weight=700)
    yaz(sv, 554, 118, ['Ped takılı, monitörlü izle', 'Atropin verme (UpToDate)', 'Asistoli riski varsa', 'pil hazırlığı (ERC)', 'Neden ara'], 17.5, 26)
    sv.add(arrow(260, 114, 260, 136, RED)); T(sv, 272, 131, 'var', 15, RED)
    panel(sv, 20, 138, 496, 102, TEAL)
    T(sv, 34, 166, '1. QRS dar mı, geniş mi?', 20, TEAL, weight=700)
    yaz(sv, 34, 194, ['Dar: atropin 1 mg IV, 3-5 dk\'da bir, en çok 3 mg', ('Geniş + ileri AV blok, kalp nakli: atropini atla', ORANGE)], 18, 28)
    sv.add(arrow(260, 242, 260, 262))
    panel(sv, 20, 264, 762, 142, ORANGE)
    T(sv, 34, 292, '2. Yanıt yoksa bekleme: ilaç ve/veya transkutan pil', 20, ORANGE, weight=700)
    yaz(sv, 34, 320, ['Adrenalin 2-10 mcg/dk (AHA, ERC)', 'Dopamin 5-20 mcg/kg/dk (AHA)', 'İzoprenalin 5 mcg/dk ile başla (ERC)'], 18, 28)
    yaz(sv, 420, 320, ['Transkutan pil: 70-80/dk, akımı artır', 'Her uyarıda geniş QRS + T gör', 'Nabzı femoral ya da USG ile doğrula'], 18, 28)
    sv.add(arrow(260, 408, 260, 428))
    panel(sv, 20, 430, 374, 76, MOR); T(sv, 34, 459, '3. Transvenöz pil', 20, MOR, weight=700)
    T(sv, 34, 487, 'İlaca dirençliyse: ESC I, AHA 2a', 18, INK)
    panel(sv, 408, 430, 374, 76, RED); T(sv, 422, 459, '4. Kalıcı pil kararı', 20, RED, weight=700)
    T(sv, 422, 487, 'Geri dönen neden yoksa', 18, INK)
    kutu(sv, 20, 520, 762, 66, YEL, ['Aynı anda: EKG, kan gazında K, ilaç listesi, troponin', 'Hiperkalemide önce kalsiyum'], 18.5)
    sv.save(out + '/brady-acil-akis.svg')


# ---------------------------------------------------------------- 2 asistoli riski
def risk(out):
    sv = Svg(); badge(sv, 'sema', 'Stabil görünse de asistoli riski (ERC 2025)')
    s = 6
    def sat(y, ad, f, n, c):
        T(sv, 20, y - 8, ad, 19, c, weight=700); kagit(sv, 20, y, 760, 84, y + 56, s, f); T(sv, 780, y - 8, n, 16.5, MUTED, 'end')
    sat(86, '1. Yeni geçirilmiş asistoli', serit([2], [6, (104, 'n')], extra=lambda t: 0), 'Bir kez durdu, yine durabilir', RED)
    sat(210, '2. Mobitz II', serit([3 + 20 * i for i in range(6)], [(8, 'w'), (28, 'w'), (68, 'w'), (88, 'w')]), 'PR sabit, QRS aniden düşer', ORANGE)
    isaret(sv, [20 + (4 + 20 * i) * s for i in range(6)], 292)
    sat(334, '3. Tam blok + geniş QRS', serit([4 + 17 * i for i in range(8)], [(10, 'w'), (55, 'w'), (100, 'w')]), 'Kaçış odağı aşağıda, güvenilmez', ORANGE)
    isaret(sv, [20 + (5 + 17 * i) * s for i in range(8)], 416)
    sat(458, '4. Ventriküler duraklama > 3 saniye', serit([2, 22], [7, 27, 110]), '3 saniye = 75 mm (15 büyük kare)', RED)
    sv.add('<path d="M%d 552H%d" stroke="%s" stroke-width="3"/>' % (20 + 28 * s, 20 + 110 * s, YEL)); T(sv, 20 + 69 * s, 574, '3,3 saniye', 18, YEL, 'middle', 700)
    sv.save(out + '/brady-asistoli-riski.svg')


# ---------------------------------------------------------------- 3 ileti yolu
def yol(out):
    sv = Svg(); badge(sv, 'sema', 'İleti nerede, hangi kanalla yürür?')
    sv.add('<path d="M70 120Q40 330 180 560Q330 460 350 250Q350 120 230 92Q120 70 70 120Z" fill="#20282F" stroke="%s" stroke-width="2"/>' % MUTED)
    sv.add('<path d="M52 262Q200 236 352 262" stroke="%s" stroke-width="2" stroke-dasharray="7 6" fill="none"/><path d="M200 268Q196 420 184 530" stroke="#39434C" stroke-width="22" fill="none" stroke-linecap="round"/>' % MUTED)
    sv.add('<circle cx="104" cy="140" r="15" fill="%s"/>' % GREEN); T(sv, 126, 134, 'Sinüs düğümü', 17, GREEN, weight=700)
    sv.add('<path d="M112 154Q140 210 176 232" stroke="%s" stroke-width="4" fill="none" stroke-dasharray="3 7"/>' % GREEN)
    sv.add('<ellipse cx="186" cy="246" rx="22" ry="15" fill="%s"/>' % BLUE); T(sv, 216, 240, 'AV düğüm', 17, BLUE, weight=700)
    sv.add('<path d="M192 260V300" stroke="%s" stroke-width="9" stroke-linecap="round"/>' % ORANGE); T(sv, 212, 296, 'His demeti', 17, ORANGE, weight=700)
    sv.add('<path d="M190 304Q150 380 158 500M194 304Q240 360 236 470M232 380Q280 380 296 340" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>' % RED)
    T(sv, 96, 380, 'Sağ dal', 16.5, RED, 'start', 700); T(sv, 240, 420, 'Sol dal', 16.5, RED, 'start', 700)
    T(sv, 180, 586, 'Purkinje lifleri', 16.5, RED, 'middle')
    panel(sv, 380, 70, 400, 158, BLUE); T(sv, 394, 98, 'AV düğüm: kalsiyum kanalı', 20, BLUE, weight=700)
    yaz(sv, 394, 126, ['Yavaş; sık uyarıda daha da yavaşlar', ('(dekremental ileti): PR uzaya uzaya düşer', YEL), 'Vagus yavaşlatır, sempatik hızlandırır', 'Etkileyen: β-bloker, KKB, digoksin, adenozin'], 17, 26)
    panel(sv, 380, 242, 400, 158, RED); T(sv, 394, 270, 'His ve dallar: sodyum kanalı', 20, RED, weight=700)
    yaz(sv, 394, 298, ['Hızlı; ya hep ya hiç', ('PR sabitken QRS aniden düşer', YEL), 'Vagus ve atropin burada etkisiz', 'Etkileyen: fibroz, iskemi, sınıf I ilaçlar, K↑'], 17, 26)
    panel(sv, 380, 414, 400, 172, GREEN); T(sv, 394, 442, 'Blok olursa kim devralır?', 20, GREEN, weight=700)
    yaz(sv, 394, 470, [('Düğümde blok: kavşak kaçışı', BLUE), '40-60/dk, dar QRS, görece güvenli', ('Aşağıda blok: ventrikül kaçışı', RED), '< 40/dk, geniş QRS, her an durabilir'], 17.5, 28)
    sv.save(out + '/brady-ileti-yolu.svg')


# ---------------------------------------------------------------- 4 merdiven: Wenckebach / Mobitz II
def merdiven(out):
    sv = Svg(); badge(sv, 'sema', 'Mekanizma: Mobitz I ve Mobitz II')
    s = 7.2; x0 = 46
    def blok(y, ad, c, P, PR, tur, not_):
        T(sv, 20, y - 10, ad, 20, c, weight=700)
        R = [(p + d, tur) for p, d in zip(P, PR) if d]
        kagit(sv, x0, y, 738, 92, y + 64, s, serit(P, R))
        yA, yB, yC, yD = y + 104, y + 124, y + 166, y + 186
        for yy, l in ((yA, 'A'), (yB, 'AV'), (yC, 'V')): T(sv, 14, yy + (15 if l != 'AV' else 27), l, 16, MUTED)
        for yy in (yA, yB, yC, yD): sv.add('<path d="M%d %dH784" stroke="#4A555F" stroke-width="1.3"/>' % (x0, yy))
        for p, d in zip(P, PR):
            X = x0 + (p + .5) * s
            sv.add('<path d="M%.1f %dV%d" stroke="%s" stroke-width="3"/>' % (X, yA, yB, YEL))
            if d:
                X2 = x0 + (p + d) * s
                sv.add('<path d="M%.1f %dL%.1f %d" stroke="%s" stroke-width="3"/><path d="M%.1f %dV%d" stroke="%s" stroke-width="3"/>' % (X, yB, X2, yC, c, X2, yC, yD, INK))
            else:
                yy = yB + (26 if c == BLUE else 36); xx = X + (28 if c == BLUE else 20)
                sv.add('<path d="M%.1f %dL%.1f %d" stroke="%s" stroke-width="3"/><path d="M%.1f %dh24" stroke="%s" stroke-width="5"/>' % (X, yB, xx, yy, c, xx - 12, yy, RED))
        for j, r in enumerate(not_): T(sv, x0, y + 208 + j * 23, r, 17, INK)
        return R
    P = [3 + 20 * i for i in range(5)]
    pr = [5, 7.5, 8.75, 0, 5]
    blok(92, 'Mobitz I (Wenckebach): AV düğüm yorulur', BLUE, P, pr, 'n',
         ['PR 200, 300, 350 ms, düşer, yine 200. En büyük artış ikinci vuruda.', 'RR bu yüzden kısalır (900, 850 ms); duraklama 1450 ms, iki PP\'den (1600) kısa.'])
    for p, d in zip(P, pr):
        if d: T(sv, x0 + (p + d / 2 + .3) * s, 182, '%d' % (d * 40), 15, YEL, 'middle', 700)
    pr2 = [5, 5, 5, 0, 5]
    blok(364, 'Mobitz II: His-Purkinje ya iletir ya iletmez', RED, P, pr2, 'w',
         ['PR bloktan önce ve sonra aynı. Duraklama tam iki PP kadar.'])
    for p, d in zip(P, pr2):
        if d: T(sv, x0 + (p + d / 2 + .3) * s, 454, '200', 15, YEL, 'middle', 700)
    sv.save(out + '/brady-mekanizma.svg')


# ---------------------------------------------------------------- 5 tipler
def tipler(out):
    sv = Svg(); badge(sv, 'sema', 'AV blok tipleri')
    s = 6
    def sat(y, ad, P, R, n, c):
        T(sv, 20, y - 8, ad, 19, c, weight=700); T(sv, 780, y - 8, n, 16.5, MUTED, 'end')
        kagit(sv, 20, y, 760, 70, y + 48, s, serit(P, R, 5.5)); isaret(sv, [20 + (p + 1.1) * s for p in P], y + 67)
    sat(82, '1. derece', [2 + 21 * i for i in range(6)], [10 + 21 * i for i in range(6)], 'PR > 200 ms, her P iletilir', GREEN)
    sat(186, 'Mobitz I', [2 + 20 * i for i in range(6)], [7, 29.5, 50.8, 87, 109.5], 'PR uzar, sonra düşer', BLUE)
    sat(290, '2:1 blok', [2 + 18 * i for i in range(7)], [7, 43, 79, 115], 'Tipi söylenemez', YEL)
    sat(394, 'Yüksek dereceli', [2 + 17 * i for i in range(7)], [(7, 'w'), (58, 'w'), (109, 'w')], 'Art arda ≥ 2 P iletilmez (3:1)', ORANGE)
    sat(498, 'Tam blok (3. derece)', [3, 20, 37, 54, 71, 88, 105, 122], [(12, 'w'), (52, 'w'), (92, 'w')], 'P ve QRS birbirinden bağımsız', RED)
    T(sv, 20, 592, 'Sarı üçgen: P dalgası', 16, YEL)
    sv.save(out + '/brady-av-tipleri.svg')


# ---------------------------------------------------------------- 6 blok nerede
def nerede(out):
    sv = Svg(); badge(sv, 'sema', '2:1 blok: düğümde mi, aşağıda mı?')
    for x, c, a, b, rows, f in ((20, BLUE, 'AV düğüm', 'Mobitz I gibi davranır', ['QRS dar', 'İletilen PR > 300 ms', 'Uzun şeritte Wenckebach var', 'Atropin ve efor düzeltir', 'Karotis masajı kötüleştirir', 'İnferior MI, ilaç, uyku, sporcu'], serit([1, 16, 31], [10, 40], 6)),
                                (410, RED, 'His ve aşağısı', 'Mobitz II gibi davranır', ['QRS geniş (dal bloğu)', 'İletilen PR < 160 ms', 'PR hep sabit', 'Atropin ve efor kötüleştirir', 'Karotis masajı düzeltebilir', 'Anterior MI, fibroz, TAVI'], serit([2, 17, 32], [(5.8, 'w'), (35.8, 'w')], 6))):
        panel(sv, x, 62, 370, 380, c); T(sv, x + 16, 94, a, 23, c, weight=700); T(sv, x + 16, 120, b, 17, MUTED)
        kagit(sv, x + 16, 134, 338, 84, 192, 7.5, f)
        yaz(sv, x + 16, 250, ['• ' + r for r in rows], 18.5, 32)
    kutu(sv, 20, 456, 760, 60, YEL, ['2:1 blok tek başına Mobitz II değildir. Uzun şerit çek, art arda iki PR yakala'], 19)
    kutu(sv, 20, 528, 760, 60, TEAL, ['Manevra yanıltabilir: kesin yer elektrofizyoloji çalışmasıyla bulunur'], 19)
    sv.save(out + '/brady-blok-yeri.svg')


# ---------------------------------------------------------------- 7 atropin neden kötüleştirir
def atropin(out):
    sv = Svg(); badge(sv, 'sema', 'Atropin düğüm altı blokta neden zarar verir?', 'Sayılar örnektir')
    s = 6
    T(sv, 20, 106, 'Önce: sinüs 90/dk, 2:1 blok', 20, YEL, weight=700); T(sv, 780, 106, 'Ventrikül 45/dk', 20, GREEN, 'end', 700)
    P = [2 + 16.67 * i for i in range(8)]
    kagit(sv, 20, 116, 760, 92, 178, s, serit(P, [(p + 4.5, 'w') for p in P[::2]])); isaret(sv, [20 + (p + 1.1) * s for p in P], 204)
    sv.add(arrow(400, 216, 400, 246, ORANGE)); T(sv, 416, 237, 'atropin 1 mg', 18, ORANGE, weight=700)
    T(sv, 20, 274, 'Sonra: sinüs 120/dk, 4:1 blok', 20, YEL, weight=700); T(sv, 780, 274, 'Ventrikül 30/dk', 20, RED, 'end', 700)
    P = [2 + 12.5 * i for i in range(10)]
    kagit(sv, 20, 284, 760, 92, 346, s, serit(P, [(p + 4.5, 'w') for p in P[::4]], pa=1.3)); isaret(sv, [20 + (p + 1.1) * s for p in P], 372)
    for x, c, n, r in ((20, GREEN, '1', ['Vagus kalkar:', 'sinüs hızlanır']), (212, BLUE, '2', ['AV düğüm daha çok', 'uyarı geçirir']), (404, RED, '3', ['Hasta His hâlâ', 'refrakter, geçirmez']), (596, ORANGE, '4', ['Daha çok P düşer,', 'nabız yavaşlar'])):
        panel(sv, x, 396, 184, 104, c); T(sv, x + 12, 424, n, 22, c, weight=700); yaz(sv, x + 12, 454, r, 15.5, 25)
    for x in (204, 396, 588): sv.add(arrow(x - 1, 448, x + 9, 448, YEL, 3, 9))
    kutu(sv, 20, 516, 760, 72, RED, ['Geniş QRS + ileri AV blok: ERC 2025 "atropin verme" der', 'Transkutan pil ya da adrenalin / dopamin / izoprenalin'], 19)
    sv.save(out + '/brady-atropin.svg')


# ---------------------------------------------------------------- 8 MI
def mi(out):
    sv = Svg(); badge(sv, 'sema', 'MI sırasında AV blok: iki ayrı hastalık')
    for x, c, a, k, rows, f in ((20, BLUE, 'İnferior MI', 'Sağ koroner, AV düğümü besler (%90)', ['Yer: AV düğüm (His üstü)', 'Mekanizma: düğüm iskemisi, vagus', 'Kaçış: dar QRS, 40-60/dk', 'Atropine yanıt verebilir', 'PKG sonrası çoğu 24 saatte düzelir', 'Kalıcı pil seyrek gerekir'], serit([1, 15, 29], [8, 38], 5)),
                                (410, RED, 'Anterior MI', 'LAD septal dalları: His altı ve dallar', ['Yer: His altı, iki dal birden', 'Mekanizma: geniş septal nekroz', 'Kaçış: geniş QRS, < 40/dk', 'Atropine güvenme', 'Düzelmesi beklenmez', 'Ölüm riski yüksek (pompa kaybı)'], serit([1, 13, 25, 37], [(9, 'w')], 5))):
        panel(sv, x, 62, 370, 356, c); T(sv, x + 16, 94, a, 23, c, weight=700); T(sv, x + 16, 119, k, 14.5, MUTED)
        kagit(sv, x + 16, 132, 338, 80, 188, 7.5, f)
        yaz(sv, x + 16, 240, ['• ' + r for r in rows], 17.5, 30)
    panel(sv, 20, 432, 760, 154, TEAL); T(sv, 34, 462, 'İkisinde de (ESC 2021)', 21, TEAL, weight=700)
    yaz(sv, 34, 492, ['1. Acil revaskülarizasyon: asıl tedavi budur', '2. İlaca dirençli instabilite: geçici transvenöz pil', '3. Kalıcı pil için en az 5 gün bekle; blok sürüyorsa tak (Sınıf I)', '4. Blok düzeldiyse kalıcı pil önerilmez (Sınıf III)'], 18, 27)
    sv.save(out + '/brady-mi.svg')


# ---------------------------------------------------------------- 9 paroksismal blok
def paroks(out):
    sv = Svg(); badge(sv, 'sema', 'Ani blok: vagal mı, His-Purkinje mi?')
    s = 6
    T(sv, 20, 84, 'Vagal (iyi huylu)', 20, GREEN, weight=700); T(sv, 780, 84, 'P\'ler de yavaşlar, PR uzar', 17, MUTED, 'end')
    P = [2, 20, 40, 63, 90]
    kagit(sv, 20, 94, 760, 92, 158, s, serit(P, [7, 26, 49.5, 99])); isaret(sv, [20 + (p + 1.1) * s for p in P], 182)
    yaz(sv, 20, 212, ['Vagus hem sinüsü hem AV düğümü aynı anda baskılar. Öğürme, ağrı, uyku, işeme.', 'Kalıcı pil gerekmez. Yanlışlıkla Mobitz II denen durumların başında gelir.'], 17.5, 26)
    T(sv, 20, 284, 'Duraklamaya bağlı paroksismal blok (tehlikeli)', 20, RED, weight=700)
    P = [2, 20, 29, 56, 74, 92, 110]
    kagit(sv, 20, 294, 760, 92, 358, s, serit(P, [(6.5, 'w'), (24.5, 'w')])); isaret(sv, [20 + (p + 1.1) * s for p in P], 382)
    T(sv, 20 + 30 * s, 410, 'iletilmeyen erken atım', 16, ORANGE, 'middle', 700); T(sv, 20 + 86 * s, 410, 'P\'ler düzenli, hiçbiri geçmiyor', 16, RED, 'middle', 700)
    panel(sv, 20, 426, 760, 160, RED); T(sv, 34, 455, 'Mekanizma', 20, RED, weight=700)
    yaz(sv, 34, 483, ['1. Erken vuru bir duraklama yaratır.', '2. Hasta Purkinje lifi beklerken kendiliğinden depolarize olur, sodyum kanalı kapanır.', '3. Sonraki uyarılar geçemez; kaçış ritmi yoksa asistoli.', '4. Uygun zamanlı bir vuru zarı sıfırlar, ileti birden döner. Zeminde çoğu kez dal bloğu var.'], 17, 26)
    sv.save(out + '/brady-paroksismal.svg')


# ---------------------------------------------------------------- 10 SA
def sa(out):
    sv = Svg(); badge(sv, 'sema', 'P dalgası yok: sinüs düğümü duraklamaları')
    s = 6
    def sat(y, ad, P, n, c, ek=()):
        T(sv, 20, y - 8, ad, 19, c, weight=700); kagit(sv, 20, y, 760, 74, y + 50, s, serit(P, [p + 4.5 for p in P] + list(ek), 6)); T(sv, 20, y + 96, n, 17, INK)
    sat(88, 'Sinüs duraklaması / arrest', [2, 20, 38, 99, 117], 'Düğüm uyarı üretmiyor. Duraklama PP\'nin katı değildir.', RED)
    sat(222, 'SA çıkış bloğu, tip II', [2, 20, 38, 74, 92, 110], 'Uyarı üretiliyor ama çıkamıyor. Duraklama tam 2 PP (ya da 3, 4 katı).', ORANGE)
    sat(356, 'SA çıkış bloğu, tip I', [2, 24, 43, 60, 90, 112], 'Wenckebach\'ın düğümdeki eşi: PP kısalır, sonra iki PP\'den kısa duraklama.', BLUE)
    kutu(sv, 20, 472, 372, 114, TEAL, ['Önce taklidi ele:', 'bloke erken atriyal vuru', 'T dalgasının üstünde P ara'], 18.5)
    kutu(sv, 408, 472, 372, 114, YEL, ['Anlamlı eşik:', 'uyanıkken > 3 saniye', 'Uykuda kısa duraklama olağandır'], 18.5)
    sv.save(out + '/brady-sa-blok.svg')


# ---------------------------------------------------------------- 11 taşi-bradi
def tasibradi(out):
    sv = Svg(); badge(sv, 'sema', 'Taşikardi-bradikardi sendromu')
    s = 6
    fib = lambda t: (.5 * math.sin(2.6 * t) + .35 * math.sin(4.1 * t + 1)) * (1 if t < 47 else 0)
    T(sv, 20, 88, 'AF biter, sinüs düğümü uyanamaz', 20, YEL, weight=700)
    kagit(sv, 20, 100, 760, 120, 176, s, serit([106], [3, 12, 24, 31, 43, 110.5], 7, tw=.6, extra=fib))
    sv.add('<path d="M%d 208H%d" stroke="%s" stroke-width="3"/>' % (20 + 47 * s, 20 + 105 * s, RED))
    T(sv, 20 + 20 * s, 246, 'AF', 19, ORANGE, 'middle', 700); T(sv, 20 + 76 * s, 246, 'dönüş duraklaması: senkop', 19, RED, 'middle', 700); T(sv, 20 + 113 * s, 246, 'sinüs', 19, GREEN, 'middle', 700)
    for x, c, a, r in ((20, BLUE, 'Neden olur?', ['Atriyum ve düğümde fibroz', 'Hızlı ritim düğümü baskılar', '(overdrive süpresyon)', 'Hastaların > %50\'sinde', 'atriyal taşiaritmi vardır']),
                       (277, RED, 'Tuzak', ['Çarpıntıya beta-bloker,', 'diltiazem ya da amiodaron', 'duraklamayı uzatır', 'Kardiyoversiyon sonrası', 'ped takılı kalsın']),
                       (534, GREEN, 'Çözüm', ['Semptomluysa kalıcı pil', '(ESC Sınıf I)', 'ya da AF ablasyonu (IIa)', 'Sonra hız kontrol ilacı', 'AF\'ye göre antikoagülan'])):
        panel(sv, x, 272, 246, 196, c); T(sv, x + 14, 302, a, 20, c, weight=700); yaz(sv, x + 14, 332, r, 16, 28)
    kutu(sv, 20, 484, 760, 100, TEAL, ['Acilde ipucu: yaşlı hasta + senkop + paroksismal AF', 'Şeritte AF\'nin bittiği ana bak. 3 saniyeyi aşan duraklama varsa yatır'], 19.5)
    sv.save(out + '/brady-tasi-bradi.svg')


# ---------------------------------------------------------------- 12 transkutan yakalama
def tcp(out):
    sv = Svg(); badge(sv, 'sema', 'Transkutan pil: yakaladı mı?')
    s = 6
    S = [4, 25, 46, 67, 88, 109]
    T(sv, 20, 86, 'Yakalama YOK', 20, RED, weight=700); T(sv, 780, 86, 'Uyarı çizgisi var, ardından QRS ve T yok', 17, MUTED, 'end')
    kagit(sv, 20, 96, 760, 92, 152, s, serit([], [(16, 'n'), (62, 'n'), (100, 'n')], 6, extra=lambda t: sum(-1.1 * math.exp(-(t - q - .6) / 1.3) for q in S if t > q + .6)))
    spike(sv, 20, s, S, 152)
    T(sv, 20, 222, 'Yakalama VAR', 20, GREEN, weight=700); T(sv, 780, 222, 'Her uyarıdan sonra geniş QRS + belirgin T', 17, MUTED, 'end')
    kagit(sv, 20, 232, 760, 104, 284, s, serit([], [(q + .8, 'p') for q in S], 7.5)); spike(sv, 20, s, S, 284)
    for x, c, a, r in ((20, TEAL, 'Kurulum', ['Ped ön-arka', 'Hız 70-80/dk, talep modu', 'Akımı 0\'dan yukarı aç', 'Yakalayınca üstüne 10 mA', 'Ağrı kesici + sedasyon']),
                       (277, RED, 'Güvenme', ['Karotis nabzı: kas kasılması', 'Otomatik tansiyon', 'SpO2 dalgası (duyarlılık %59)', 'Hasta kıpırdıyor diye', '"yakaladı" deme']),
                       (534, GREEN, 'Doğrula', ['1. EKG: geniş QRS + T', '2. USG: her uyarıda kasılma', '3. Femoral nabız', 'Tutmuyorsa ped yeri,', 'akım, asidoz, potasyum'])):
        panel(sv, x, 356, 246, 176, c); T(sv, x + 14, 384, a, 20, c, weight=700); yaz(sv, x + 14, 411, r, 16, 26)
    T(sv, 400, 566, '253 hastalık seride kalıcı yakalama yalnız %11,5 idi (2026). Bu bir köprüdür.', 18, YEL, 'middle', 700)
    sv.save(out + '/brady-tcp.svg')


# ---------------------------------------------------------------- 13 transvenöz
def tvp(out):
    sv = Svg(); badge(sv, 'sema', 'Geçici transvenöz pil: adımlar')
    sv.add('<path d="M110 70V210Q60 230 56 320Q60 400 120 420Q250 470 320 400Q350 330 290 270Q230 220 150 214V70Z" fill="#20282F" stroke="%s" stroke-width="2.5"/><path d="M110 420V500M150 428V500" stroke="%s" stroke-width="2.5"/>' % (MUTED, MUTED))
    sv.add('<path d="M168 226Q150 320 176 424" stroke="%s" stroke-width="5" stroke-dasharray="14 8" fill="none"/>' % MUTED)
    sv.add('<path d="M130 64V250Q132 330 200 356Q250 376 300 384" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="302" cy="384" r="8" fill="%s"/>' % (MOR, YEL))
    T(sv, 158, 100, 'Sağ juguler', 17, MOR, weight=700); T(sv, 70, 300, 'Sağ', 16, MUTED); T(sv, 70, 320, 'atriyum', 16, MUTED); T(sv, 214, 320, 'Sağ ventrikül', 16, MUTED); T(sv, 250, 430, 'apeks', 16, YEL)
    T(sv, 20, 528, 'Balon: 1,5 mL hava, yalnız ilerlerken şişik', 16.5, INK); T(sv, 20, 552, 'Geri çekerken mutlaka indir', 16.5, ORANGE)
    rows = [('1', TEAL, 'Steril, USG ile sağ juguler', 'Kalıcı pil tarafını (sol) koru; femoral da olur'),
            ('2', TEAL, 'Jeneratör: 80/dk, 20 mA, asenkron', 'Uç kutup eksi (-), halka artı (+)'),
            ('3', BLUE, '15-20 cm\'de balonu şişir, ilerlet', 'EKG ve subksifoid USG ile izle'),
            ('4', GREEN, 'Yakalama: uyarı + geniş QRS', 'Balonu indir. 30 cm\'de yoksa geri çek, yeniden gir'),
            ('5', ORANGE, 'Eşiği bul: yakalama kaybolana dek azalt', 'Son ayar eşiğin 2,5 katı; sonra talep modu'),
            ('6', RED, 'Sabitle, derinliği yaz, akciğer grafisi', 'Ani hipotansiyon: USG ile tamponad ara')]
    for i, (n, c, a, b) in enumerate(rows):
        y = 64 + i * 88
        panel(sv, 362, y, 420, 78, c, 2); T(sv, 378, y + 46, n, 26, c, weight=700); T(sv, 404, y + 32, a, 17, INK, weight=700); T(sv, 404, y + 58, b, 15, MUTED)
    sv.save(out + '/brady-transvenoz.svg')


# ---------------------------------------------------------------- 14 pil arızaları
def ariza(out):
    sv = Svg(); badge(sv, 'sema', 'Kalıcı pil: dört bozuk şerit')
    s = 6
    def sat(y, ad, f, S, n, c):
        T(sv, 20, y - 8, ad, 19, c, weight=700); kagit(sv, 20, y, 760, 76, y + 46, s, f); spike(sv, 20, s, S, y + 46, 36); T(sv, 20, y + 98, n, 16.5, INK)
    sat(84, 'Yakalama kaybı', serit([], [(5.6, 'p'), (76, 'n'), (105.6, 'p')], 6), [5, 30, 55, 105], 'Uyarı var, QRS yok. Elektrot oynaması, K↑, asidoz, flekainid, MI, biten batarya.', RED)
    sat(214, 'Algılama eksikliği', serit([12, 34, 56, 78, 100], [17, 39, 61, 83, 105], 6), [22, 47, 72, 97], 'Kendi QRS\'ini görmüyor, rastgele uyarıyor. T üstüne düşerse VT/VF riski.', ORANGE)
    sat(344, 'Aşırı algılama: uyarı yok', serit([], [(4.6, 'p'), (23.6, 'p'), (108.6, 'p')], 6, extra=lambda t: (.5 * math.sin(9 * t) * (1 if 32 < t < 98 else 0))), [4, 23, 108], 'Kas ya da elektrik paraziti QRS sanılıyor, pil susuyor. Mıknatıs geçici çözüm.', MOR)
    S = [3 + 12.5 * i for i in range(10)]
    sat(474, 'Pil aracılı taşikardi', serit([q + 7.8 for q in S], [(q + .6, 'p') for q in S], 5.5, pa=-.9, tw=.3), S, 'Geri giden P\'yi algılayıp yeniden uyarıyor; hız üst sınırda sabit. Mıknatıs döngüyü kırar.', BLUE)
    sv.save(out + '/brady-pil-ariza.svg')


# ---------------------------------------------------------------- 15 mıknatıs
def miknatis(out):
    sv = Svg(); badge(sv, 'sema', 'Mıknatıs ne yapar?')
    for x, c, a, rows in ((20, TEAL, 'Kalıcı pil', ['Algılamayı kapatır', 'Sabit hızda (asenkron) uyarır', 'Hız markaya göre 85-100/dk', 'Hız düşükse batarya bitiyor', '', 'Ne zaman?', 'Aşırı algılama + duraklama', 'Pil aracılı taşikardi', 'Koter kullanılacak işlem']),
                          (410, RED, 'ICD', ['Şok ve ATP\'yi durdurur', 'Pil işlevini DEĞİŞTİRMEZ', 'Bazı modellerde yanıt kapalıdır', 'Kaldırınca çoğu hemen geri açılır', '', 'Ne zaman?', 'AF ya da kırık telden uygunsuz şok', 'Son dönem hastada rahatlatma', 'Koter kullanılacak işlem'])):
        panel(sv, x, 62, 370, 336, c); T(sv, x + 16, 96, a, 24, c, weight=700)
        for j, r in enumerate(rows): T(sv, x + 16, 128 + j * 29, r, 18, YEL if r == 'Ne zaman?' else INK, weight=700 if r == 'Ne zaman?' else 400)
    panel(sv, 20, 412, 760, 92, ORANGE); T(sv, 34, 440, 'Dikkat', 20, ORANGE, weight=700)
    yaz(sv, 34, 466, ['ICD üzerinde mıknatıs varken VT/VF\'yi sen tedavi edersin: harici pedler takılı olmalı.', 'Pile bağımlı ICD hastasında parazit sürüyorsa mıknatıs duraklamayı çözmez.'], 17.5, 26)
    kutu(sv, 20, 518, 760, 68, GREEN, ['Cihazın tam üstüne koy, bantla, monitörden ayırma', 'Kalıcı çözüm: cihaz sorgulaması'], 19)
    sv.save(out + '/brady-miknatis.svg')


# ---------------------------------------------------------------- 16 BRASH
def brash(out):
    sv = Svg(); badge(sv, 'sema', 'BRASH: kendini besleyen döngü')
    cx, cy, r = 250, 300, 168
    it = [('B', 'Bradikardi', RED), ('R', 'Böbrek yetm.', BLUE), ('A', 'AV blok ilacı', ORANGE), ('S', 'Şok', MOR), ('H', 'Hiperkalemi', YEL)]
    pos = []
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        pos.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    for i in range(5):
        a1 = -math.pi / 2 + i * 2 * math.pi / 5 + .42; a2 = a1 + 2 * math.pi / 5 - .84
        sv.add(arrow(cx + r * math.cos(a1), cy + r * math.sin(a1), cx + r * math.cos(a2), cy + r * math.sin(a2), MUTED, 4, 14))
    for (x, y), (h, n, c) in zip(pos, it):
        sv.add('<circle cx="%.0f" cy="%.0f" r="50" fill="#1E252B" stroke="%s" stroke-width="3"/>' % (x, y, c))
        T(sv, x, y + 2, h, 30, c, 'middle', 700); T(sv, x, y + 24, n, 13.5, INK, 'middle')
    yaz(sv, cx, cy - 8, [], 18); T(sv, cx, cy - 4, 'İlaç + K', 20, INK, 'middle', 700); T(sv, cx, cy + 22, 'birlikte vurur', 17, MUTED, 'middle')
    panel(sv, 480, 62, 302, 208, YEL); T(sv, 494, 92, 'Tanı ipucu', 20, YEL, weight=700)
    yaz(sv, 494, 122, ['Bradikardi, K\'ye göre fazla ağır', 'Olguların yarısından çoğunda', 'K < 6,5 mmol/L', 'İlaç dozu normal olabilir', 'EKG\'de sivri T olmayabilir'], 17, 28)
    panel(sv, 480, 284, 302, 220, GREEN); T(sv, 494, 314, 'Hepsini birlikte tedavi et', 20, GREEN, weight=700)
    yaz(sv, 494, 344, ['Kalsiyum IV', 'İnsülin + glukoz, salbutamol', 'Adrenalin veya izoprenalin', 'Hipovolemikse sıvı', 'Anürikse erken diyaliz', 'İlacı kes'], 17, 27)
    kutu(sv, 20, 522, 762, 64, TEAL, ['131 olguluk derleme: %77 beta-bloker, %51 vazopressör, %32 hemodiyaliz'], 18.5)
    sv.save(out + '/brady-brash.svg')


# ---------------------------------------------------------------- 17 pil tipleri
def piltip(out):
    sv = Svg(); badge(sv, 'sema', 'Pil tipleri: tel nerede, çizgi nerede?')
    def kalp(x, y, c, ad, rows, tel, sub):
        panel(sv, x, y, 250, 256, c)
        T(sv, x + 14, y + 27, ad, 18, c, weight=700)
        X, Y = x + 58, y + 44
        sv.add('<g transform="translate(%d %d)"><path d="M22 8Q-4 36 8 62Q10 104 74 122Q128 98 124 54Q126 8 92 6Q56 0 22 8Z" fill="#20282F" stroke="%s" stroke-width="2"/><path d="M10 50H124M66 8V50M74 50Q66 84 76 118" stroke="%s" stroke-width="1.6" stroke-dasharray="5 5" fill="none"/>%s</g>' % (X, Y, MUTED, MUTED, tel))
        T(sv, x + 14, y + 190, sub, 15.5, YEL, weight=700)
        yaz(sv, x + 14, y + 213, rows, 14.5, 20)
    L = lambda d, c=MOR: '<path d="%s" stroke="%s" stroke-width="4.5" fill="none" stroke-linecap="round"/>' % (d, c)
    N = lambda x, y, c=YEL: '<circle cx="%d" cy="%d" r="6" fill="%s"/>' % (x, y, c)
    ra, rv = L('M34 -8V22Q34 38 48 36') + N(48, 36), L('M26 -8V56Q30 92 62 104') + N(62, 104)
    kalp(18, 62, TEAL, 'Tek odacık (VVI)', ['Kalıcı AF + yavaş nabız', 'Atriyumu görmez'], rv, 'Çizgi: QRS önünde')
    kalp(275, 62, GREEN, 'Çift odacık (DDD)', ['AV blok, sinüs hastalığı', 'P ile QRS\'i eşler'], ra + rv, 'P, QRS, ikisi ya da hiçbiri')
    kalp(532, 62, BLUE, 'CRT (üç tel)', ['KY + sol dal bloğu', 'İki ventrikülü eşler'], ra + rv + L('M42 -8V46Q84 62 116 72', ORANGE) + N(116, 72, ORANGE), 'QRS önünde 1 ya da 2')
    kalp(18, 328, ORANGE, 'Sol dal / His', ['İletim yolunu uyarır', 'QRS dar, daha doğal'], L('M30 -8V52Q40 66 72 72') + N(72, 72), 'QRS\'ten biraz önce')
    kalp(275, 328, MOR, 'Telsiz pil', ['Sağ ventrikülde kapsül', 'Cep ve tel yok'], '<rect x="52" y="88" width="11" height="26" rx="5" fill="%s" transform="rotate(-38 58 100)"/>' % YEL, 'Tek odacıkta VVI gibi')
    kalp(532, 328, RED, 'ICD', ['Uyarır + taşikardiyi keser', 'Cilt altı ICD sürekli uyarmaz'], rv + '<path d="M29 66Q36 88 54 99" stroke="%s" stroke-width="11" fill="none" stroke-linecap="round"/>' % RED, 'Çoğunda yok: 40/dk bekler')
    sv.save(out + '/brady-pil-tipleri.svg')


# ---------------------------------------------------------------- 18 uyarılı ritimler
def pilekg(out):
    sv = Svg(); badge(sv, 'sema', 'Pil normal çalışırken beş farklı EKG')
    s = 6; P = [4 + 23 * i for i in range(6)]
    def sat(y, ad, n, f, SA, SV, c):
        T(sv, 20, y - 8, ad, 18, c, weight=700); T(sv, 780, y - 8, n, 15, MUTED, 'end')
        kagit(sv, 20, y, 760, 70, y + 46, s, f); spike(sv, 20, s, SA, y + 46, 26, YEL); spike(sv, 20, s, SV, y + 46, 38)
    sat(84, '1. Pil susuyor', 'Kendi ritmi yeterli: çizgi yok', serit(P, [p + 4.5 for p in P], 6), [], [], GREEN)
    sat(186, '2. Atriyum uyarılı', 'Çizgi, P, kendi dar QRS\'i', serit([p + .6 for p in P], [p + 5.5 for p in P], 6), P, [], YEL)
    sat(288, '3. Atriyumu izleyen ventrikül uyarısı', 'Kendi P\'si, çizgi, geniş QRS', serit(P, [(p + 5.2, 'p') for p in P], 4.6), [], [p + 4.6 for p in P], MOR)
    sat(390, '4. Ardışık uyarı', 'Çizgi, P, çizgi, geniş QRS', serit([p + .6 for p in P], [(p + 5.8, 'p') for p in P], 4.6), P, [p + 5.2 for p in P], BLUE)
    Q = [5 + 21.4 * i for i in range(6)]
    sat(492, '5. Kalıcı AF + VVI', 'P yok; 4. vuru füzyon (karışık QRS)', serit([], [(q + .6, 'p') for i, q in enumerate(Q) if i != 3], 4.6, extra=lambda t: .18 * math.sin(3.3 * t) + .12 * math.sin(5.1 * t + 1) + .5 * qrs(t - Q[3] - .6, a=6) - .45 * vt(t - Q[3] - .6, 4.8) + g(t, Q[3] + 8.5, 1.9, 1.7)), [], Q, ORANGE)
    T(sv, 400, 588, 'Sarı çizgi: atriyum uyarısı. Mor çizgi: ventrikül uyarısı.', 16, INK, 'middle')
    sv.save(out + '/brady-pil-ekg.svg')


# ---------------------------------------------------------------- 19 çizgi yok
def cizgiyok(out):
    sv = Svg(); badge(sv, 'sema', 'Pil var ama çizgi görmüyorum')
    kutu(sv, 130, 62, 540, 50, YEL, ['Nabız pilin alt hızının altında mı, duraklama var mı?'], 19)
    sv.add(arrow(250, 114, 190, 142, GREEN)); T(sv, 176, 134, 'hayır', 16, GREEN, 'middle')
    sv.add(arrow(550, 114, 606, 142, RED)); T(sv, 630, 134, 'evet', 16, RED, 'middle')
    panel(sv, 20, 146, 372, 122, GREEN); T(sv, 34, 174, 'Kendi QRS\'i, hız yeterli', 19, GREEN, weight=700)
    yaz(sv, 34, 201, ['Pil bekliyor, bu normaldir.', 'Çalıştığını görmek istersen', 'mıknatıs koy: sabit hızda uyarır.'], 16.5, 25)
    panel(sv, 20, 282, 372, 168, BLUE); T(sv, 34, 310, 'QRS geniş, hız sabit: çizgi gizli', 19, BLUE, weight=700)
    yaz(sv, 34, 337, ['Uyarı 0,4-0,6 ms sürer, kaydedici kaçırır.', '12 derivasyona ve eski EKG\'ye bak.', 'Monitörde pil algılamayı aç.', ('CRT çalışması: atriyum çizgisi %70\'in', YEL), ('altında, ventrikül çizgisi %90 görünür', YEL)], 16, 25)
    panel(sv, 408, 146, 372, 72, RED); T(sv, 422, 174, 'Hastayı koru, mıknatıs koy', 19, RED, weight=700); T(sv, 422, 202, 'Pedler takılı, adrenalin hazır', 16.5, INK)
    sv.add(arrow(500, 220, 500, 240)); sv.add(arrow(690, 220, 690, 240))
    panel(sv, 408, 244, 180, 206, MOR); T(sv, 420, 270, 'Çizgi çıktı', 18, MOR, weight=700)
    yaz(sv, 420, 296, ['Aşırı algılama:', 'kas, koter, yalıtım', 'hasarı. Mıknatısı', 'bantla.', ('Ya da histerezis', YEL), ('(ayar, arıza değil)', YEL)], 15.5, 25)
    panel(sv, 600, 244, 180, 206, ORANGE); T(sv, 612, 270, 'Çizgi çıkmadı', 18, ORANGE, weight=700)
    yaz(sv, 612, 296, ['Kırık tel', 'Gevşek bağlantı', 'Biten batarya', 'Cihaz arızası', ('Transkutan pil,', YEL), ('kardiyoloji', YEL)], 15.5, 25)
    kutu(sv, 20, 466, 760, 52, TEAL, ['Çizgi var ama arkasında QRS yok: bu ayrı sorundur, yakalama kaybı'], 18.5)
    kutu(sv, 20, 532, 760, 52, MUTED, ['ICD\'de mıknatıs pil uyarısı başlatmaz; bu test yalnız kalıcı pilde geçerli'], 18)
    sv.save(out + '/brady-cizgi-yok.svg')


# ---------------------------------------------------------------- 20 pil + bradikardi
def pilbradi(out):
    sv = Svg(); badge(sv, 'sema', 'Pil var, nabız yavaş: dört şerit')
    s = 6
    def sat(y, ad, n, f, SA, SV, alt_, c):
        T(sv, 20, y - 8, ad, 18.5, c, weight=700); T(sv, 780, y - 8, n, 16, MUTED, 'end')
        kagit(sv, 20, y, 760, 74, y + 46, s, f); spike(sv, 20, s, SA, y + 46, 26, YEL); spike(sv, 20, s, SV, y + 46, 38); T(sv, 20, y + 96, alt_, 16, INK)
    S = [4 + 21.4 * i for i in range(6)]
    sat(86, '1. Yakalama kaybı', 'ARIZA', serit([], [(14, 'w'), (59, 'w'), (103, 'w')], 6), [], [q for q in S if q not in ()], 'Çizgiler 70/dk, QRS 34/dk. Kalbi kendi kaçış ritmi yürütüyor.', RED)
    sat(216, '2. Uyarı hiç çıkmıyor', 'ARIZA', serit([3 + 19 * i for i in range(7)], [(14, 'w'), (62, 'w'), (110, 'w')], 6), [], [], 'P\'ler QRS\'ten bağımsız, çizgi yok: aşırı algılama, kırık tel ya da biten batarya.', RED)
    P = [5 + 23 * i for i in range(6)]
    sat(346, '3. Atriyumu uyaran pil + AV blok', 'AYAR ya da YENİ BLOK', serit([p + .6 for p in P], [p + 6.5 for i, p in enumerate(P) if i not in (2, 5)], 6), P, [], 'AAI modu QRS düşünce yardım etmez; yeni cihazlar 1-2 P sonra DDD\'ye geçer.', ORANGE)
    b = [5, 42.5, 63.9, 85.3, 106.7]
    sat(476, '4. Histerezis 70/40', 'NORMAL', serit([1], [(5, 'n')] + [(q + .6, 'p') for q in b[1:]], 4.8), [], b[1:], 'Kendi vurusundan sonra 1,5 sn bekler, sonra 70/dk uyarır. Gece hızı da düşük olabilir.', GREEN)
    sv.save(out + '/brady-pil-bradi.svg')


def build(out):
    for f in (akis, risk, yol, merdiven, tipler, nerede, atropin, mi, paroks, sa, tasibradi, tcp, tvp, ariza, miknatis, brash, piltip, pilekg, cizgiyok, pilbradi): f(out)


if __name__ == '__main__':
    import os
    build(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'images', 'kardiyo'))
