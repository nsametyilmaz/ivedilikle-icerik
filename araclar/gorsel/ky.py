# Kalp yetmezliği şemaları (özgün çizim) -> content/images/kardiyo/ky-*.svg
import os, math
from svgkit import *
from aks import kutu, BLUE, MOR


def T(sv, *a, **k):
    k.setdefault('halo', False); sv.add(text(*a, **k))


def ilksaat(out):
    sv = Svg(); badge(sv, 'sema', 'Akut KY: ilk 6 saat', 'Tedavi tetkiki beklemez; ikisi aynı anda yürür')
    d = [('0-10 dk', RED, 'Stabil mi?', ['Oturt, monitör, SpO2, EKG, damar yolu. Şok veya', 'solunum yetmezliği varsa hemen NIV / şok yolu']),
         ('10-30 dk', ORANGE, 'Profil + ilk ilaç', ['POCUS: B çizgisi, EF, VCİ, sıvı. SKB > 110: nitrat', 'Sıvı yüklü: furosemid IV']),
         ('30-60 dk', YEL, 'Neden: CHAMPIT', ['AKS, hipertansiyon, aritmi, mekanik, PE, enfeksiyon,', 'tamponad. NIV yanıtını 1. saatte tart']),
         ('2. saat', TEAL, 'Diüretik kontrolü 1', ['Spot idrar Na < 70 mmol/L ise loop dozunu iki katına çıkar', 'veya asetazolamid / tiyazid ekle']),
         ('6. saat', BLUE, 'Diüretik kontrolü 2', ['İlk 6 saatte idrar < 100 mL/saat ise basamak çık;', 'böbrek ve potasyumu yeniden bak']),
         ('Karar', GREEN, 'Nereye?', ['Yoğun bakım, servis, gözlem veya taburcu. Taburcuysa', 'önce yürüt, 7 gün içinde kontrol ver'])]
    sv.add('<line x1="82" y1="110" x2="82" y2="560" stroke="%s" stroke-width="4"/>' % MUTED)
    for i, (a, c, b, r) in enumerate(d):
        y = 88 + i * 84
        sv.add('<rect x="20" y="%d" width="124" height="40" rx="20" fill="%s"/>' % (y + 16, c)); T(sv, 82, y + 43, a, 20, '#14181C', 'middle', 700)
        sv.add('<rect x="160" y="%d" width="622" height="76" rx="12" fill="#1E252B" stroke="%s" stroke-width="2"/>' % (y, c))
        T(sv, 174, y + 24, b, 19, c, weight=700)
        for j, s in enumerate(r): T(sv, 174, y + 46 + j * 21, s, 17.5, INK)
    sv.save(out + '/ky-ilk-6-saat.svg')


def profil(out):
    sv = Svg(); badge(sv, 'sema', 'Dört profil: ıslak mı, soğuk mu?', None)
    T(sv, 268, 82, 'KURU: konjesyon yok', 19, MUTED, 'middle', 600); T(sv, 612, 82, 'ISLAK: konjesyon var', 19, BLUE, 'middle', 600)
    for y, s, c in ((205, 'SICAK', ORANGE), (425, 'SOĞUK', BLUE)):
        sv.add('<text x="40" y="%d" font-size="22" font-weight="700" fill="%s" text-anchor="middle" transform="rotate(-90 40 %d)">%s</text>' % (y, c, y, s))
        sv.add('<text x="66" y="%d" font-size="16" fill="%s" text-anchor="middle" transform="rotate(-90 66 %d)">%s</text>' % (y, MUTED, y, 'perfüzyon iyi' if s == 'SICAK' else 'perfüzyon kötü'))
    B = [(92, 96, MUTED, 'Sıcak-kuru', 'Kompanse', ['Başka neden ara', 'Ağızdan ilaçları düzenle']),
         (436, 96, GREEN, 'Sıcak-ıslak', 'En sık', ['KB yüksek: nitrat + NIV,', 'sonra diüretik', 'Sıvı yükü önde: IV diüretik']),
         (92, 316, ORANGE, 'Soğuk-kuru', 'Hipovolemi veya düşük debi', ['Küçük sıvı denemesi', 'Yanıt yoksa inotrop']),
         (436, 316, RED, 'Soğuk-ıslak', 'Kardiyojenik şok say', ['SKB < 90: noradrenalin,', 'inotrop; sonra diüretik', 'Şok ekibini erken ara'])]
    for x, y, c, a, b, r in B:
        sv.add('<rect x="%d" y="%d" width="336" height="210" rx="14" fill="#1E252B" stroke="%s" stroke-width="2.5"/>' % (x, y, c))
        T(sv, x + 18, y + 38, a, 26, c, weight=700); T(sv, x + 18, y + 66, b, 18, MUTED)
        for j, s in enumerate(r): T(sv, x + 18, y + 106 + j * 30, s, 20.5, INK)
    T(sv, 22, 556, 'Islak: ortopne, ral, dolgun boyun veni, ödem, B çizgisi', 18, INK)
    T(sv, 22, 582, 'Soğuk: soğuk el-ayak, dar nabız basıncı, az idrar, konfüzyon, laktat ↑', 18, INK)
    sv.save(out + '/ky-dort-profil.svg')


def diuretik(out):
    sv = Svg(); badge(sv, 'sema', 'IV diüretik basamakları (furosemid)', None)
    sv.add(text(20, 74, 'ESC 2026. Böbrek yetmezliğinde ilk doz daha yüksek seçilir', 18, MUTED))
    kutu(sv, 20, 90, 372, 82, TEAL, ['Furosemid 40 mg IV'], 22, baslik='Evde diüretik yok')
    kutu(sv, 408, 90, 372, 82, TEAL, ['Günlük ağızdan dozun 2 katı, IV'], 21, baslik='Evde diüretik var')
    sv.add(arrow(206, 174, 330, 196)); sv.add(arrow(594, 174, 470, 196))
    kutu(sv, 130, 200, 540, 78, YEL, ['2. saat: spot idrar Na ≥ 70 mmol/L', 'veya 6. saat: idrar ≥ 100 mL/saat mi?'], 21)
    sv.add(arrow(250, 280, 170, 310, GREEN)); T(sv, 176, 296, 'evet', 17, GREEN, 'end')
    sv.add(arrow(540, 280, 560, 310, ORANGE)); T(sv, 574, 300, 'hayır', 17, ORANGE)
    kutu(sv, 20, 314, 292, 96, GREEN, ['Aynı dozu 12 saatte bir', 'yinele, sıvı bitene kadar'], 20, baslik='Yanıt var')
    kutu(sv, 330, 314, 450, 96, ORANGE, ['Loop dozunu iki katına çıkar', 'veya asetazolamid / HCTZ ekle'], 20, baslik='Yanıt yok')
    sv.add(arrow(556, 412, 556, 438, ORANGE)); T(sv, 570, 431, 'hâlâ yetersiz', 17, ORANGE)
    kutu(sv, 330, 442, 450, 84, RED, ['Günde en çok 600 mg (ağır böbrek', 'yetmezliğinde 1000), ikinci diüretik'], 19, baslik='En yüksek doza çık')
    kutu(sv, 20, 442, 292, 84, MUTED, ['PE, pnömoni, düşük debi,', 'böbrek yetmezliği?'], 19, baslik='Tanıyı sorgula')
    sv.add(arrow(328, 484, 316, 484, MUTED))
    sv.add(arrow(556, 528, 556, 548, RED)); T(sv, 400, 576, 'Yanıt yok: ultrafiltrasyon düşün; nefroloji + kardiyoloji', 20, RED, 'middle', 600)
    sv.save(out + '/ky-diuretik-basamak.svg')


def nefron(out):
    sv = Svg(); badge(sv, 'sema', 'Diüretikler nefronun neresinde?', 'Direnç: loop\'un kaçırdığı sodyum başka yerde geri emilir')
    # tübül: tek kalın yol
    d = 'M120 150 C190 130 230 150 236 200 C240 236 262 240 270 262 L270 440 C270 500 340 500 340 440 L340 210 C340 160 400 150 440 166 C500 190 540 150 580 166 L580 500'
    sv.add('<path d="%s" fill="none" stroke="#55626D" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>' % d)
    sv.add('<path d="%s" fill="none" stroke="#2C343B" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>' % d)
    for seg, c in (('M120 150 C190 130 230 150 236 200', MOR), ('M340 440 L340 210', RED), ('M440 166 C500 190 540 150 580 166', ORANGE), ('M580 260 L580 440', GREEN)):
        sv.add('<path d="%s" fill="none" stroke="%s" stroke-width="22" stroke-linecap="round" stroke-opacity=".85"/>' % (seg, c))
    sv.add('<circle cx="92" cy="152" r="34" fill="#2C343B" stroke="#6F7C87" stroke-width="4"/>'); T(sv, 92, 158, 'glomerül', 14, INK, 'middle')
    sv.add(lines(20, 226, ['PROKSİMAL', 'Asetazolamid', '500 mg IV/gün', 'SGLT2 inhibitörü'], 18, MOR, lh=1.3, weight=600))
    sv.add(lines(366, 290, ['HENLE ÇIKAN KOL', 'Furosemid', 'ana ilaç; en güçlü', 'natriürez burada'], 18, RED, lh=1.3, weight=600))
    sv.add(lines(420, 108, ['DİSTAL TÜBÜL: tiyazid (HCTZ, metolazon)'], 18, ORANGE, weight=600))
    sv.add(lines(612, 300, ['TOPLAYICI KANAL', 'Spironolakton', 'potasyum tutar'], 18, GREEN, lh=1.3, weight=600))
    kutu(sv, 20, 520, 760, 66, YEL, ['Bikarbonat yüksekse asetazolamid, evde yüksek doz loop alıyorsa tiyazid', 'daha mantıklı. Tiyazidde potasyum ve sodyumu 12 saatte bir kontrol et.'], 18)
    sv.save(out + '/ky-nefron-diuretik.svg')


def dongu(out):
    sv = Svg(); badge(sv, 'patoloji', 'SCAPE: kısır döngü ve kırma noktaları', 'Sorun fazla sıvı değil, sıvının akciğere kayması')
    cx, cy, R = 400, 322, 168
    N = [(-90, ['Sempatik', 'fırtına'], RED), (-18, ['Damar daralır,', 'KB fırlar'], RED), (54, ['Sol ventrikül', 'boşalamaz'], RED), (126, ['Alveole sıvı', 'dolar'], RED), (198, ['Hipoksi,', 'panik'], RED)]
    pts = []
    for a, r, c in N:
        x, y = cx + R * 1.18 * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a)); pts.append((x, y))
    for i in range(5):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % 5]
        t0, t1 = .3, .7
        if i == 2: t0, t1 = .37, .63
        sv.add(arrow(x1 + (x2 - x1) * t0, y1 + (y2 - y1) * t0, x1 + (x2 - x1) * t1, y1 + (y2 - y1) * t1, RED, 5, 16))
    for (x, y), (a, r, c) in zip(pts, N):
        sv.add('<rect x="%.0f" y="%.0f" width="152" height="62" rx="14" fill="#33201F" stroke="%s" stroke-width="2.5"/>' % (x - 76, y - 31, RED))
        for j, s in enumerate(r): T(sv, x, y - 5 + j * 23, s, 19, INK, 'middle', 600)
    T(sv, 400, 326, 'dakikalar içinde', 18, MUTED, 'middle')
    kutu(sv, 590, 104, 196, 92, GREEN, ['yüksek doz:', 'art yükü düşürür'], 18, baslik='1. Nitrat')
    kutu(sv, 14, 104, 196, 92, GREEN, ['PEEP + O2:', 'solunum işi azalır'], 18, baslik='2. NIV')
    sv.add(arrow(660, 198, 630, 236, GREEN, 4)); sv.add(arrow(120, 198, 176, 236, GREEN, 4))
    kutu(sv, 14, 528, 380, 60, YEL, ['Diüretik: yalnız sıvı yükü varsa'], 19)
    kutu(sv, 406, 528, 380, 60, RED, ['Morfin ve beta-bloker: rutin yok'], 19)
    sv.save(out + '/ky-scape-dongu.svg')


def nitratdoz(out):
    sv = Svg(); badge(sv, 'olcum', 'Nitrogliserin: doz etkiyi değiştirir', 'IV infüzyon, mcg/dk')
    X = lambda v: 60 + (math.log10(v) - 1) * 420
    sv.d('<linearGradient id="g1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (BLUE, RED))
    sv.add('<rect x="60" y="180" width="674" height="38" rx="19" fill="url(#g1)"/>')
    for v in (10, 20, 50, 100, 200, 400):
        x = X(v); sv.add('<line x1="%.0f" y1="180" x2="%.0f" y2="226" stroke="%s" stroke-width="3"/>' % (x, x, BG)); T(sv, x, 250, str(v), 21, INK, 'middle', 700)
    T(sv, 200, 140, 'VENLER GEVŞER', 20, BLUE, 'middle', 700); T(sv, 200, 164, 'ön yük azalır', 18, INK, 'middle')
    T(sv, 620, 140, 'ARTERLER DE GEVŞER', 20, RED, 'middle', 700); T(sv, 620, 164, 'art yük azalır', 18, INK, 'middle')
    kutu(sv, 20, 284, 372, 142, BLUE, ['SKB > 110 mmHg', '5-20 mcg/dk ile başla', '3-5 dk\'da bir 5-10 artır', 'en çok 200 mcg/dk'], 20, baslik='Konjesyon, KB orta')
    kutu(sv, 408, 284, 372, 142, RED, ['SKB ≥ 160, ağır solunum sıkıntısı', 'bolus 600-1000 mcg (2 dk\'da) [T]', 'sonra ≥ 100 mcg/dk', 'düzeldikçe 10 dk\'da bir azalt'], 20, baslik='SCAPE')
    kutu(sv, 20, 444, 372, 140, YEL, ['1. saatte düşüş en çok %25', '6 saatte SKB 130-140', 'KB\'yi 5-15 dk\'da bir ölç'], 20, baslik='Hedef')
    kutu(sv, 408, 444, 372, 140, ORANGE, ['SKB < 100 veya belirti: kes', 'Sağ ventrikül MI, ciddi AD: verme', 'PDE-5: 24 sa (tadalafil 48 sa)'], 20, baslik='Dur')
    sv.save(out + '/ky-nitrat-doz.svg')


def grafi(out):
    sv = Svg(); badge(sv, 'sema', 'Akciğer grafisinde konjesyon', 'Erkenden geçe: damar, sonra interstisyum, sonra alveol')
    sv.add('<rect x="20" y="92" width="480" height="430" rx="14" fill="#0D1013"/>')
    # akciğerler
    L = 'M228 128 C176 118 112 170 84 280 C66 360 62 420 72 456 C120 430 180 430 224 462 C236 380 238 220 228 128 Z'
    R = 'M292 128 C344 118 408 170 436 280 C454 360 458 420 448 456 C420 436 390 428 372 432 C388 372 344 312 300 296 C288 240 284 180 292 128 Z'
    sv.d('<clipPath id="lu"><path d="%s"/><path d="%s"/></clipPath>' % (L, R))
    sv.add('<path d="%s" fill="#2A3138" stroke="#8A949D" stroke-width="2"/><path d="%s" fill="#2A3138" stroke="#8A949D" stroke-width="2"/>' % (L, R))
    # kalp
    sv.add('<path d="M236 262 C210 320 206 400 226 462 L372 462 C396 400 366 330 300 292 C290 262 280 240 262 236 C248 236 240 248 236 262 Z" fill="#9AA3AB" fill-opacity=".85"/>')
    sv.add('<rect x="246" y="104" width="30" height="130" fill="#7B858E" fill-opacity=".6"/>')
    g = ''
    sv.d('<radialGradient id="kb"><stop offset="0" stop-color="#E9E6DF" stop-opacity=".75"/><stop offset="1" stop-color="#E9E6DF" stop-opacity="0"/></radialGradient>')
    g += '<ellipse cx="206" cy="262" rx="66" ry="86" fill="url(#kb)"/><ellipse cx="330" cy="256" rx="66" ry="80" fill="url(#kb)"/>'
    for s, x0 in ((-1, 222), (1, 300)):
        for dx, dy, w in ((30, -92, 7), (56, -76, 6), (78, -46, 5)):
            g += '<path d="M%d 232 Q%d %d %d %d" fill="none" stroke="#D8D4CB" stroke-width="%d" stroke-linecap="round"/>' % (x0, x0 + s * dx * .35, 232 + dy * .8, x0 + s * dx, 232 + dy, w)
    for i in range(6):
        g += '<path d="M%d %d h24" stroke="#F0EDE6" stroke-width="3"/><path d="M%d %d h-24" stroke="#F0EDE6" stroke-width="3"/>' % (64 + (0 if i > 2 else 3), 352 + i * 13, 460 - (0 if i > 2 else 4), 352 + i * 13)
    g += '<path d="M58 418 Q86 446 132 436 L140 470 L58 470 Z" fill="#D8D4CB" fill-opacity=".9"/>'
    sv.add('<g clip-path="url(#lu)">%s</g>' % g)
    sv.add('<line x1="208" y1="486" x2="384" y2="486" stroke="%s" stroke-width="3"/><line x1="66" y1="506" x2="454" y2="506" stroke="%s" stroke-width="3"/>' % (YEL, MUTED))
    M = [(1, 164, 168, BLUE), (2, 446, 384, GREEN), (3, 344, 244, ORANGE), (4, 92, 418, MOR), (5, 300, 400, YEL)]
    for n, x, y, c in M:
        sv.add('<circle cx="%d" cy="%d" r="16" fill="%s"/>' % (x, y, c)); T(sv, x, y + 7, str(n), 20, '#14181C', 'middle', 700)
    A = [(BLUE, '1. Üst lob damarları', 'dolgunlaşır, ilk bulgu'), (GREEN, '2. Kerley B', 'dış kenarda kısa yatay çizgi'), (ORANGE, '3. Kelebek gölge', 'hilus çevresi alveoler ödem'), (MOR, '4. Plevral sıvı', 'sinüs küntleşir'), (YEL, '5. Büyük kalp', 'kalp / toraks > %50 (PA)')]
    for i, (c, a, b) in enumerate(A):
        y = 116 + i * 80; T(sv, 516, y, a, 20, c, weight=700); T(sv, 516, y + 26, b, 18, INK)
    kutu(sv, 20, 534, 760, 54, RED, ['Yatan akut KY hastalarının yaklaşık 5\'te 1\'inde grafi konjesyonu göstermez.'], 19)
    sv.save(out + '/ky-akciger-grafisi.svg')


def bnp(out):
    sv = Svg(); badge(sv, 'olcum', 'Natriüretik peptid: acilde eşikler', 'Nefes darlığıyla gelen hasta, pg/mL')
    X = lambda v: 210 + v / 2400 * 560
    T(sv, 22, 116, 'NT-proBNP', 21, TEAL, weight=700)
    for i, (a, u) in enumerate((('< 50 yaş', 450), ('50-74 yaş', 900), ('> 74 yaş', 1800))):
        y = 134 + i * 56
        T(sv, 22, y + 28, a, 20, INK)
        for x0, x1, c in ((0, 300, GREEN), (300, u, YEL), (u, 2400, RED)):
            sv.add('<rect x="%.0f" y="%d" width="%.0f" height="40" fill="%s" fill-opacity=".8"/>' % (X(x0), y, X(x1) - X(x0), c))
        T(sv, X(300), y - 3 if False else y + 27, '300', 17, '#14181C', 'middle', 700); T(sv, X(u) + 6, y + 27, '> ' + str(u), 18, '#14181C', weight=700)
    X2 = lambda v: 210 + v / 700 * 560
    T(sv, 22, 340, 'BNP', 21, TEAL, weight=700)
    for x0, x1, c in ((0, 100, GREEN), (100, 400, YEL), (400, 700, RED)):
        sv.add('<rect x="%.0f" y="314" width="%.0f" height="40" fill="%s" fill-opacity=".8"/>' % (X2(x0), X2(x1) - X2(x0), c))
    T(sv, X2(50), 341, '< 100', 18, '#14181C', 'middle', 700); T(sv, X2(250), 341, '100-400 gri bölge', 18, '#14181C', 'middle', 700); T(sv, X2(550), 341, '> 400', 18, '#14181C', 'middle', 700)
    for i, (c, s) in enumerate(((GREEN, 'KY olası değil'), (YEL, 'gri bölge'), (RED, 'KY olası'))):
        sv.add('<rect x="%d" y="372" width="18" height="18" fill="%s"/>' % (210 + i * 190, c)); T(sv, 236 + i * 190, 388, s, 18, INK)
    kutu(sv, 20, 410, 372, 176, BLUE, ['Obezite', 'HFpEF (normal olabilir)', 'ACEİ/ARB, SGLT2i, beta-bloker', 'Konstriktif perikardit'], 20, baslik='Yanıltıcı DÜŞÜK')
    kutu(sv, 408, 410, 372, 176, ORANGE, ['İleri yaş, böbrek yetmezliği', 'AF, PE, pulmoner hipertansiyon', 'AKS, sepsis, ağır anemi, KOAH', 'Sakubitril-valsartan (yalnız BNP)'], 20, baslik='KY dışında YÜKSEK')
    sv.save(out + '/ky-natriuretik-peptid.svg')


def lus(out):
    sv = Svg(); badge(sv, 'teknik', 'Akciğer USG: 8 bölge taraması', 'Her yanda 4 bölge; hasta yarı oturur')
    cx = 200
    sv.add('<path d="M166 112 C162 124 130 140 92 154 C62 168 50 190 46 230 L62 430 C68 452 84 460 90 460 L310 460 C316 460 332 452 338 430 L354 230 C350 190 338 168 308 154 C270 140 238 124 234 112 Z" fill="%s" stroke="%s" stroke-width="3"/>' % (BODY, BODYL))
    sv.add('<rect x="192" y="160" width="16" height="170" rx="8" fill="#46525C"/>')
    for n, x, y, w, h in ((1, 208, 170, 72, 90), (2, 208, 268, 72, 90), (3, 284, 180, 58, 86), (4, 284, 274, 54, 92)):
        for m, xx in ((1, x), (-1, 400 - x - w)):
            c = TEAL if n < 3 else ORANGE
            sv.add('<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="%s" fill-opacity=".22" stroke="%s" stroke-width="2"/>' % (xx, y, w, h, c, c))
            T(sv, xx + w / 2, y + h / 2 + 9, str(n), 26, c, 'middle', 700)
    T(sv, 200, 492, '1-2 ön, 3-4 yan (aksilla hizası)', 18, INK, 'middle'); T(sv, 200, 518, 'konveks veya fazlı dizi prob', 18, MUTED, 'middle')
    def ekran(x, n, ad, col):
        sv.d('<clipPath id="e%d"><rect x="%d" y="126" width="170" height="190" rx="10"/></clipPath>' % (x, x))
        g = '<rect x="%d" y="126" width="170" height="190" fill="#0A0D10"/>' % x
        g += '<path d="M%d 166 q75 -12 150 0" stroke="#F3F0E9" stroke-width="6" fill="none"/>' % (x + 10)
        if n == 0:
            for i in (1, 2, 3): g += '<path d="M%d %d q60 -10 120 0" stroke="#9AA3AB" stroke-width="4" fill="none" stroke-opacity="%.2f"/>' % (x + 25, 166 + i * 42, .9 - i * .2)
        for i in range(n):
            xx = x + 40 + i * 32; g += '<path d="M%d 162 L%d 162 L%d 316 L%d 316 Z" fill="#F3F0E9" fill-opacity=".62"/>' % (xx - 3, xx + 3, xx + 9, xx - 9)
        sv.add('<g clip-path="url(#e%d)">%s</g>' % (x, g)); T(sv, x + 85, 116, ad, 18, col, 'middle', 700)
    ekran(414, 0, 'A çizgisi: kuru', GREEN); ekran(604, 4, 'B çizgisi: ıslak', RED)
    kutu(sv, 414, 334, 366, 92, RED, ['≥ 3 B çizgisi, her iki yanda', 'en az 2 bölgede'], 20, baslik='Akut KY lehine')
    kutu(sv, 414, 440, 366, 146, YEL, ['Tek taraflı: pnömoni, kontüzyon', 'Plevra düzensiz, atlamalı: ARDS', 'Yaygın ama KY yok: fibrozis', 'Plevral sıvıyı da ara'], 19, baslik='B çizgisi yalnız KY değildir')
    sv.save(out + '/ky-akciger-usg-8-bolge.svg')


def sag(out):
    sv = Svg(); badge(sv, 'patoloji', 'Sağ ventrikül neden hızla çöker?', 'Kısa eksen: septum sola kayar, sol ventrikül de dolamaz')
    def kesit(x, kotu, ad, col):
        if not kotu:
            sv.add('<path d="M%d 176 C%d 176 %d 214 %d 250 C%d 290 %d 324 %d 324 Z" fill="#2E4A66" stroke="%s" stroke-width="5"/>' % (x + 10, x - 80, x - 118, x - 118, x - 118, x - 80, x + 10, BLUE))
            sv.add('<circle cx="%d" cy="250" r="72" fill="#5A2B2B" stroke="%s" stroke-width="16"/>' % (x + 30, RED))
        else:
            sv.add('<path d="M%d 158 C%d 140 %d 210 %d 250 C%d 300 %d 356 %d 342 Z" fill="#2E4A66" stroke="%s" stroke-width="6"/>' % (x + 14, x - 110, x - 140, x - 138, x - 138, x - 104, x + 14, BLUE))
            sv.add('<path d="M%d 178 C%d 176 %d 214 %d 250 C%d 290 %d 324 %d 322 Z" fill="#5A2B2B" stroke="%s" stroke-width="14" stroke-linejoin="round"/>' % (x + 24, x + 84, x + 100, x + 100, x + 100, x + 84, x + 24, RED))
        T(sv, x - (80 if kotu else 84), 256, 'RV', 21, INK, 'middle', 700); T(sv, x + (56 if kotu else 30), 256, 'LV', 21, INK, 'middle', 700)
        T(sv, x, 116, ad, 21, col, 'middle', 700)
    kesit(170, False, 'Normal', GREEN); kesit(470, True, 'Sağ basınç yükü: "D" işareti', RED)
    kutu(sv, 590, 150, 196, 200, YEL, ['RV ≥ LV', 'TAPSE < 17 mm', 'VCİ geniş, sabit', 'Boyun veni dolu', 'Akciğer kuru'], 18, baslik='POCUS')
    ad = [('Basınç ↑ / RV MI', RED), ('RV genişler', ORANGE), ('Septum sola', ORANGE), ('LV dolamaz', ORANGE), ('KB ↓, RV iskemisi', RED)]
    for i, (s, c) in enumerate(ad):
        x = 14 + i * 156
        sv.add('<rect x="%d" y="376" width="140" height="48" rx="10" fill="#1E252B" stroke="%s" stroke-width="2"/>' % (x, c)); T(sv, x + 70, 406, s, 15, INK, 'middle', 600)
        if i < 4: sv.add(arrow(x + 141, 400, x + 155, 400, YEL, 3, 9))
    kutu(sv, 14, 440, 380, 146, GREEN, ['Noradrenalin: sağ koroner akımı korur', 'Dobutamin: kasılmayı artırır', 'Sıvı yalnız boş hastada, 200-300 mL', 'Nedeni aç: litik, PKG, drenaj'], 18, baslik='Döngüyü kır')
    kutu(sv, 406, 440, 380, 146, RED, ['Litrelerce sıvı', 'Hipoksi, hiperkapni, asidoz', 'Yüksek PEEP, büyük tidal hacim', 'Hazırlıksız entübasyon, propofol'], 18, baslik='Kötüleştirir')
    sv.save(out + '/ky-sag-ventrikul.svg')


def af(out):
    sv = Svg(); badge(sv, 'sema', 'Hızlı AF + akut KY: hangi ilaç?', 'Hız çoğu zaman sonuçtur: önce KY\'yi tedavi et')
    kutu(sv, 40, 88, 540, 60, RED, ['Hızlı AF + hemodinamik instabilite?'], 21)
    sv.add(arrow(582, 118, 628, 118)); T(sv, 604, 108, 'evet', 16, RED, 'middle')
    kutu(sv, 632, 84, 148, 70, RED, ['Acil', 'kardiyoversiyon'], 17)
    sv.add(arrow(400, 150, 400, 172)); T(sv, 412, 168, 'hayır', 16, MUTED)
    kutu(sv, 100, 176, 600, 74, TEAL, ['O2 / NIV, diüretik, uygunsa nitrat, neden, K ve Mg', 'Hız hâlâ yüksekse ilaç. İstirahatte hedef < 110/dk'], 20)
    sv.add(arrow(400, 252, 400, 274))
    kutu(sv, 220, 278, 360, 50, YEL, ['Yatak başı eko: EF < %50?'], 21)
    sv.add(arrow(290, 330, 210, 356, ORANGE)); T(sv, 222, 344, 'evet veya bilinmiyor', 16, ORANGE, 'end')
    sv.add(arrow(510, 330, 590, 356, GREEN)); T(sv, 580, 344, 'hayır (HFpEF)', 16, GREEN)
    kutu(sv, 20, 360, 372, 136, ORANGE, ['Amiodaron 300 mg IV, 30-60 dk', 'veya digoksin 0,25-0,5 mg IV', 'Diltiazem ve verapamil: verme', 'IV beta-bloker: şimdi kaçın'], 20, baslik='Düşük EF')
    kutu(sv, 408, 360, 372, 136, GREEN, ['Diltiazem 0,25 mg/kg IV, 2 dk', 'veya metoprolol 2,5-5 mg IV, 2 dk', 'İkisini peş peşe verme', 'Hipotansiyona dikkat'], 20, baslik='Korunmuş EF')
    kutu(sv, 20, 510, 760, 76, MOR, ['Amiodaron ritmi de çevirebilir: antikoagülan almayanda emboli riski.', 'AF yeni ve KY yeniyse TSH iste. WPW + AF ise AV düğüm blokeri verme.'], 18.5)
    sv.save(out + '/ky-af-hiz-kontrolu.svg')


def build(out):
    for f in (ilksaat, profil, diuretik, nefron, dongu, nitratdoz, grafi, bnp, lus, sag, af):
        f(out)


if __name__ == '__main__':
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'images', 'kardiyo')
    build(d)
