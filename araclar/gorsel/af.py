# AF ve flutter şemaları (özgün çizim) -> content/images/kardiyo/af-*.svg
import os, math
from svgkit import *
from aks import kutu, BLUE, MOR, GRID, GRID5
from ky import T


def serit(sv, x, y, w, h, base, s, qrs, taban, col=INK, genis=None, sw=2.4):
    """Düzensiz ritim çizici. qrs: R zamanları (mm), taban(t): izoelektrik üstü mm, genis: {i: kat}."""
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
    g = '<rect x="%d" y="%d" width="%d" height="%d" fill="#1A2025"/><path d="%s" stroke="%s"/><path d="%s" stroke="%s" stroke-width="1.3"/>' % (x, y, w, h, a, GRID, b, GRID5)
    N = int(w / s * 10)
    pts = []
    for k in range(N + 1):
        t = k / 10
        v = taban(t)
        for i, r in enumerate(qrs):
            g_ = (genis or {}).get(i, 1)
            d = (t - r) / g_
            if -.6 <= d < -.2: v += -.8 * (1 - abs(d + .4) / .2)
            elif -.2 <= d <= .8: v += 8 * (1 - abs(d - .3) / .5)
            elif .8 < d <= 1.4: v += -1.8 * (1 - abs(d - 1.1) / .3)
            if g_ == 1: v += 1.3 * math.exp(-((t - r - 6) / 1.5) ** 2)
            else: v += -1.6 * math.exp(-((t - r - 2.6 * g_) / 1.3) ** 2)
        pts.append('%.1f %.1f' % (x + t * s, base - v * s))
    g += '<path d="M%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (' L'.join(pts), col, sw)
    sv.add('<g clip-path="url(#%s)">%s</g>' % (cid, g))


def fib(t): return .28 * math.sin(t * 2.9) + .22 * math.sin(t * 4.3 + 1) + .15 * math.sin(t * 1.7 + 2)


def testere(per=5.0, amp=2.4, faz=0):
    def f(t):
        u = ((t + faz) % per) / per
        return -amp * u / .62 + .5 if u < .62 else -amp + .5 + amp * (u - .62) / .38
    return f


def pdalga(ps):
    def f(t): return sum(a * math.exp(-((t - c) / w) ** 2) for c, a, w in ps)
    return f


def ekgayirim(out):
    sv = Svg(); badge(sv, 'sema', 'Düzensiz dar QRS: üç olasılık')
    T(sv, 20, 84, '1. Atriyal fibrilasyon', 21, RED, weight=700)
    serit(sv, 20, 96, 470, 120, 176, 7, [6, 15, 29, 38.5, 54, 62], fib)
    T(sv, 510, 128, 'P dalgası yok', 19, INK); T(sv, 510, 156, 'Taban çizgisi titrek', 19, INK); T(sv, 510, 184, 'RR hiç tekrar etmez', 19, YEL)
    T(sv, 20, 252, '2. Değişken bloklu flutter', 21, ORANGE, weight=700)
    serit(sv, 20, 264, 470, 120, 336, 7, [4, 14, 34, 44, 59], testere())
    T(sv, 510, 296, 'Testere dişi, 300/dk', 19, INK); T(sv, 510, 324, 'RR 2, 3 veya 4 F dalgası', 19, YEL); T(sv, 510, 352, 'kadar: kümelenir', 19, YEL)
    T(sv, 20, 420, '3. Multifokal atriyal taşikardi', 21, BLUE, weight=700)
    R = [8, 20, 35, 46, 61]
    serit(sv, 20, 432, 470, 120, 516, 7, R, pdalga([(4, 1.5, .8), (15.2, -1.1, .8), (30.2, 2.2, .55), (42.8, .9, 1.1), (56, 1.6, .7)]))
    T(sv, 510, 464, 'En az 3 farklı P', 19, YEL); T(sv, 510, 492, 'Aralarda düz çizgi', 19, INK); T(sv, 510, 520, 'KOAH, hipoksi, düşük K/Mg', 19, INK)
    T(sv, 20, 582, 'Temsilî çizim. Karar için 12 derivasyon ve uzun ritim şeridi kullan.', 17, MUTED)
    sv.save(out + '/af-ekg-ayirim.svg')


def gruplar(out):
    sv = Svg(); badge(sv, 'sema', 'AF grupları (ESC 2024)', 'Süre soldan sağa uzar; kalıcı AF ise bir karardır')
    sv.add('<line x1="40" y1="128" x2="770" y2="128" stroke="%s" stroke-width="4"/>' % MUTED)
    for x, s in ((40, 'başlangıç'), (236, '7 gün'), (486, '12 ay')):
        sv.add('<circle cx="%d" cy="128" r="8" fill="%s"/>' % (x, YEL)); T(sv, x if x > 60 else 24, 108, s, 18, YEL, 'middle' if x > 60 else 'start', 600)
    for x, w, c, a, r in ((24, 204, GREEN, 'Paroksismal', ['≤ 7 günde biter', 'Çoğu < 48 saat', '(kendiliğinden', 'veya müdahaleyle)']),
                          (240, 238, ORANGE, 'Persistan', ['Kendiliğinden geçmez', 'Genelde > 7 gün', 'Kardiyoversiyon', 'gerekir']),
                          (490, 290, RED, 'Uzun süreli persistan', ['≥ 12 ay kesintisiz', 'Ritim kontrolü hâlâ', 'seçenek'])):
        sv.add('<rect x="%d" y="146" width="%d" height="178" rx="14" fill="#1E252B" stroke="%s" stroke-width="2.5"/>' % (x, w, c))
        T(sv, x + 16, 180, a, 23, c, weight=700)
        for j, s in enumerate(r): T(sv, x + 16, 212 + j * 27, s, 19.5, INK)
    sv.add('<rect x="24" y="342" width="370" height="130" rx="14" fill="#1E252B" stroke="%s" stroke-width="2.5"/>' % TEAL)
    T(sv, 40, 376, 'İlk tanı', 23, TEAL, weight=700)
    for j, s in enumerate(['AF daha önce hiç saptanmamış.', 'Süresi ve belirtisi ne olursa olsun', 'bu gruptan başlar.']): T(sv, 40, 406 + j * 26, s, 19, INK)
    sv.add('<rect x="410" y="342" width="370" height="130" rx="14" fill="#1E252B" stroke="%s" stroke-width="2.5"/>' % MOR)
    T(sv, 426, 376, 'Kalıcı (permanan)', 23, MOR, weight=700)
    for j, s in enumerate(['Hasta ve hekim ritim kontrolünü', 'bırakmaya karar verdi.', 'Yalnız hız kontrolü.']): T(sv, 426, 406 + j * 26, s, 19, INK)
    kutu(sv, 24, 490, 756, 92, YEL, ['Antikoagülan kararı gruba göre değişmez.', 'Paroksismal AF de kalıcı AF gibi CHA2DS2-VA ile değerlendirilir.'], 20.5)
    sv.save(out + '/af-gruplar.svg')


def akis(out):
    sv = Svg(); badge(sv, 'sema', 'Acilde AF: ilk 30 dakika')
    kutu(sv, 20, 64, 470, 62, YEL, ['1. AF yüzünden instabil mi?'], 22)
    sv.add(arrow(492, 95, 524, 95, RED)); T(sv, 506, 84, 'evet', 15, RED, 'middle')
    kutu(sv, 528, 64, 252, 62, RED, ['Senkronize şok', '≥ 200 J, hemen'], 19)
    kutu(sv, 20, 154, 470, 62, YEL, ['2. Düzensiz + geniş + > 200/dk?'], 22)
    sv.add(arrow(492, 185, 524, 185, RED)); T(sv, 506, 174, 'evet', 15, RED, 'middle')
    kutu(sv, 528, 154, 252, 62, RED, ['WPW + AF: şok veya', 'ibutilid / prokainamid'], 18)
    kutu(sv, 20, 244, 470, 62, YEL, ['3. Hız başka hastalığa yanıt mı?'], 22)
    sv.add(arrow(492, 275, 524, 275, ORANGE)); T(sv, 506, 264, 'evet', 15, ORANGE, 'middle')
    kutu(sv, 528, 244, 252, 62, ORANGE, ['Sepsis, kanama, PE, AKS:', 'önce onu tedavi et'], 18)
    for y in (126, 216, 306): sv.add(arrow(255, y + 2, 255, y + 26)); T(sv, 268, y + 20, 'hayır', 15, MUTED)
    kutu(sv, 20, 334, 760, 62, TEAL, ['4. Hız kontrolü: EF > %40 diltiazem veya beta-bloker', 'EF ≤ %40 beta-bloker, digoksin; dekompanse ise amiodaron'], 19)
    sv.add(arrow(200, 398, 200, 422)); sv.add(arrow(600, 398, 600, 422))
    T(sv, 214, 417, 'AF < 24 saat', 17, GREEN, weight=700); T(sv, 588, 417, '≥ 24 saat veya bilinmiyor', 17, ORANGE, 'end', 700)
    kutu(sv, 20, 426, 372, 76, GREEN, ['Bekle-gör (48 saate kadar)', 'veya erken kardiyoversiyon'], 20)
    kutu(sv, 408, 426, 372, 76, ORANGE, ['Antikoagülan 3 hafta veya TÖE,', 'sonra kardiyoversiyon'], 20)
    kutu(sv, 20, 518, 760, 66, MOR, ['5. Herkeste: CHA2DS2-VA ≥ 2 ise DOAK (1 ise düşün)', 'TSH, K, Mg, kreatinin; kardiyoloji kontrolü'], 19)
    sv.save(out + '/af-acil-akis.svg')


def wpw(out):
    sv = Svg(); badge(sv, 'patoloji', 'WPW + AF: düğümü kapatma', None)
    T(sv, 20, 84, 'Düzensiz, çok hızlı, genişliği değişen QRS', 20, YEL, weight=600)
    serit(sv, 20, 96, 760, 130, 176, 7, [5, 12, 22, 28.5, 36, 48, 54.5, 65, 72, 80, 91, 98], fib, genis={0: 2.6, 1: 2.2, 3: 2.8, 4: 2.5, 6: 2.7, 7: 1.8, 8: 2.6, 9: 2.4, 10: 2.8, 11: 2.4})
    def kalp(x, kapali, ad, col):
        T(sv, x + 180, 262, ad, 20, col, 'middle', 700)
        sv.add('<rect x="%d" y="276" width="360" height="74" rx="14" fill="#3A2A2A" stroke="%s" stroke-width="2"/>' % (x, MUTED)); T(sv, x + 180, 304, 'ATRİYUM: 350-600 uyarı/dk', 18, INK, 'middle', 600)
        sv.add('<rect x="%d" y="446" width="360" height="62" rx="14" fill="#2A3440" stroke="%s" stroke-width="2"/>' % (x, MUTED))
        sv.add('<rect x="%d" y="362" width="120" height="58" rx="10" fill="#1E252B" stroke="%s" stroke-width="2.5"/>' % (x + 40, TEAL if not kapali else RED)); T(sv, x + 100, 386, 'AV düğüm', 18, INK, 'middle', 600)
        T(sv, x + 100, 409, 'süzer' if not kapali else 'KAPALI', 17, TEAL if not kapali else RED, 'middle', 700)
        if not kapali: sv.add(arrow(x + 100, 422, x + 100, 444, TEAL, 3))
        sv.add('<line x1="%d" y1="352" x2="%d" y2="436" stroke="%s" stroke-width="%d"/>' % (x + 270, x + 270, ORANGE if not kapali else RED, 8 if not kapali else 18)); sv.add(arrow(x + 270, 424, x + 270, 445, ORANGE if not kapali else RED, 5))
        T(sv, x + 286, 392, 'aksesuar', 17, INK); T(sv, x + 286, 412, 'yol', 17, INK)
    kalp(20, False, 'İki yol da açık', ORANGE); T(sv, 200, 484, 'VENTRİKÜL: 200-250/dk', 19, ORANGE, 'middle', 700)
    kalp(420, True, 'Diltiazem, adenozin... sonrası', RED); T(sv, 600, 484, 'VENTRİKÜL: VF olabilir', 19, RED, 'middle', 700)
    kutu(sv, 20, 522, 372, 64, GREEN, ['Kardiyoversiyon; stabilse', 'ibutilid veya prokainamid'], 18)
    kutu(sv, 408, 522, 372, 64, RED, ['VERME: adenozin, beta-bloker, diltiazem,', 'verapamil, digoksin, amiodaron'], 17.5)
    sv.save(out + '/af-wpw.svg')


def hiz(out):
    sv = Svg(); badge(sv, 'sema', 'AF: hız kontrolünde ilk ilaç', 'Hedef dinlenirken < 110/dk. WPW + AF ise bu şemayı kullanma')
    kutu(sv, 220, 84, 360, 48, YEL, ['Yatak başı eko: EF?'], 22)
    for x in (140, 400, 660): sv.add(arrow(400, 134, x, 158))
    for x, c, a, r in ((16, GREEN, 'EF > %40', ['Diltiazem', '0,25 mg/kg IV', 'veya', 'Metoprolol', '2,5-5 mg IV']),
                       (276, ORANGE, 'EF ≤ %40, kompanse', ['Beta-bloker', '(düşük doz)', 've/veya', 'Digoksin', '0,5 mg IV']),
                       (536, RED, 'Dekompanse, KB düşük', ['Amiodaron', '300 mg, 30-60 dk', 'veya', 'Digoksin 0,5 mg', '(veya landiolol)'])):
        sv.add('<rect x="%d" y="162" width="248" height="222" rx="14" fill="#1E252B" stroke="%s" stroke-width="2.5"/>' % (x, c))
        T(sv, x + 124, 194, a, 20.5, c, 'middle', 700)
        for j, s in enumerate(r): T(sv, x + 124, 232 + j * 32, s, 20 if s in ('veya', 've/veya') else 21.5, MUTED if s in ('veya', 've/veya') else INK, 'middle', 600 if j in (0, 3) else 400)
    for x, c, s in ((16, GREEN, 'Sınıf I'), (276, ORANGE, 'Sınıf I'), (536, RED, 'Sınıf IIb')):
        sv.add('<rect x="%d" y="394" width="248" height="32" rx="16" fill="%s"/>' % (x, c)); T(sv, x + 124, 417, s, 18, '#14181C', 'middle', 700)
    kutu(sv, 16, 440, 508, 62, RED, ['EF ≤ %40 veya dekompanse KY:', 'diltiazem ve verapamil VERME (Sınıf III)'], 20)
    kutu(sv, 536, 440, 248, 62, BLUE, ['Astım: diltiazem', 'Tiroid: beta-bloker'], 19)
    kutu(sv, 16, 516, 768, 68, TEAL, ['Yetmezse: aynı ilacın dozunu tamamla, sonra magnezyum 2-4 g veya digoksin ekle.', 'IV beta-bloker ile IV diltiazemi peş peşe verme.'], 18.5)
    sv.save(out + '/af-hiz-secimi.svg')


def ritim(out):
    sv = Svg(); badge(sv, 'sema', 'Ritim kontrolü mü, hız kontrolü mü?')
    sv.add('<rect x="16" y="62" width="440" height="520" rx="16" fill="#1E252B" stroke="%s" stroke-width="2.5"/>' % GREEN)
    sv.add('<rect x="470" y="62" width="314" height="520" rx="16" fill="#1E252B" stroke="%s" stroke-width="2.5"/>' % BLUE)
    T(sv, 36, 98, 'RİTİM kontrolü', 24, GREEN, weight=700); T(sv, 490, 98, 'HIZ kontrolü yeter', 23, BLUE, weight=700)
    for y, c, a, r in ((112, RED, 'ŞİMDİ', ['AF yüzünden instabil', 'WPW + AF']),
                       (232, ORANGE, 'BU YATIŞTA', ['Düşük EF + sürekli AF', '(hızın bozduğu kalp olabilir)', 'Hız hiçbir ilaçla düşmüyor']),
                       (386, YEL, 'PLANLI', ['Hız iyi ama belirtisi sürüyor', 'Tanı < 1 yıl + inme riski var', 'Kalp yetmezliği', 'Genç, ilk atak, atriyum küçük'])):
        sv.add('<rect x="34" y="%d" width="150" height="30" rx="15" fill="%s"/>' % (y, c)); T(sv, 109, y + 22, a, 17, '#14181C', 'middle', 700)
        for j, s in enumerate(r): T(sv, 40, y + 60 + j * 29, ('• ' if not s.startswith('(') else '   ') + s, 20.5, INK)
    for j, s in enumerate(['Kalıcı AF', 'Yaşlı ve belirtisiz', 'Yıllardır süren AF', 'Sol atriyum > 6 cm', 'Ağır kapak hastalığı', 'Tetikleyici sürüyor:', '   sepsis, tirotoksikoz, PE', 'Antikoagülan alamıyor', 'Atriyumda trombüs']):
        T(sv, 490, 140 + j * 34, s if s.startswith(' ') else '• ' + s, 20, INK)
    kutu(sv, 484, 470, 286, 98, MOR, ['Hangisi seçilirse seçilsin', 'antikoagülan kararı', 'CHA2DS2-VA ile verilir'], 18.5)
    sv.save(out + '/af-ritim-kime.svg')


def zaman(out):
    sv = Svg(); badge(sv, 'sema', 'Kardiyoversiyon saati (stabil hasta)', 'ESC 2024 sınırı 24 saat. ACC/AHA 2023 sınırı 48 saat')
    kutu(sv, 200, 88, 400, 48, YEL, ['AF ne zaman başladı?'], 22)
    sv.add(arrow(300, 138, 190, 162, GREEN)); sv.add(arrow(500, 138, 600, 162, ORANGE))
    kutu(sv, 20, 166, 340, 128, GREEN, ['Antikoagülanı başlat', 'Bekle-gör (48 saate kadar)', 'veya kardiyoversiyon'], 20, baslik='Kesin < 24 saat')
    kutu(sv, 380, 166, 400, 52, ORANGE, ['≥ 24 saat veya bilinmiyor'], 21)
    sv.add(arrow(470, 220, 470, 244)); sv.add(arrow(690, 220, 690, 244))
    kutu(sv, 380, 248, 192, 118, TEAL, ['DOAK (veya INR ≥ 2)', 'hiç aksatmadan'], 18, baslik='3 hafta')
    kutu(sv, 588, 248, 192, 118, BLUE, ['trombüs yoksa', 'aynı gün şok'], 18.5, baslik='TÖE')
    sv.add(arrow(690, 368, 690, 388, RED))
    kutu(sv, 588, 392, 192, 78, RED, ['Trombüs: ≥ 4 hafta', 'ilaç, TÖE yinele'], 17.5)
    sv.add(arrow(190, 296, 190, 388)); sv.add(arrow(470, 368, 470, 388))
    sv.add('<rect x="20" y="392" width="552" height="78" rx="12" fill="#2B2440" stroke="%s" stroke-width="2.5"/>' % MOR)
    T(sv, 296, 426, 'KARDİYOVERSİYON', 23, MOR, 'middle', 700); T(sv, 296, 454, 'sonra herkese en az 4 hafta antikoagülan', 20, INK, 'middle')
    kutu(sv, 20, 488, 760, 94, RED, ['Süreye bakmadan hemen şok. Antikoagülanı aynı anda başlat.', 'Uzun dönem antikoagülanı ritim değil CHA2DS2-VA belirler.'], 19.5, baslik='İnstabil hasta bu şemanın dışındadır')
    sv.save(out + '/af-kv-zaman.svg')


def ped(out):
    sv = Svg(); badge(sv, 'teknik', 'Ped yeri ve enerji')
    def govde(cx, arka=False):
        sv.add('<path d="M%d 108 h40 v24 q38 10 58 26 q12 12 12 40 v44 h-20 v110 h-140 v-110 h-20 v-44 q0 -28 12 -40 q20 -16 58 -26 z" fill="%s" stroke="%s" stroke-width="3"/>' % (cx - 20, BODY, BODYL))
    def pad(x, y, s, rot=0):
        sv.add('<g transform="rotate(%d %d %d)"><rect x="%d" y="%d" width="52" height="70" rx="12" fill="%s" fill-opacity=".9"/></g>' % (rot, x, y, x - 26, y - 35, ORANGE)); T(sv, x, y + 8, s, 24, '#14181C', 'middle', 700)
    T(sv, 138, 84, 'Ön-yan', 21, TEAL, 'middle', 700); govde(138); pad(102, 196, '1'); pad(200, 282, '2', -14)
    T(sv, 138, 384, '1: sağ köprücük altı', 17, INK, 'middle'); T(sv, 138, 406, '2: sol yan, koltuk altı hattı', 17, INK, 'middle')
    T(sv, 442, 84, 'Ön-arka', 21, TEAL, 'middle', 700); govde(342); govde(534); pad(358, 226, '1'); pad(514, 222, '2')
    T(sv, 342, 384, '1: sternumun solu', 17, INK, 'middle'); T(sv, 534, 384, '2: sol kürek altı', 17, INK, 'middle'); T(sv, 534, 406, '(sırt)', 17, MUTED, 'middle')
    sv.add('<rect x="636" y="96" width="148" height="300" rx="14" fill="#1E252B" stroke="%s" stroke-width="2"/>' % YEL)
    T(sv, 710, 126, 'Her şokta', 19, YEL, 'middle', 700)
    for j, s in enumerate(['SENKRON', 'açık mı?', '', 'Ped sıkı mı?', '', 'Gerekirse', 'üstüne bastır', '(yalıtımlı', 'eldivenle)']): T(sv, 710, 158 + j * 25, s, 18, INK, 'middle', 700 if j == 0 else 400)
    for x, w, c, a, b, d in ((16, 250, RED, 'AF', '≥ 200 J', 'olmadı: en yüksek enerji'), (276, 250, ORANGE, 'Flutter', '≤ 100 J', 'ESC 2019. AHA 2025: 200 J'), (536, 248, BLUE, 'Senkron tutmuyor', 'Senkronsuz', 'hasta çöküyorsa bekleme')):
        sv.add('<rect x="%d" y="424" width="%d" height="106" rx="14" fill="#1E252B" stroke="%s" stroke-width="2.5"/>' % (x, w, c))
        T(sv, x + w / 2, 450, a, 18.5, c, 'middle', 700); T(sv, x + w / 2, 486, b, 30, INK, 'middle', 700); T(sv, x + w / 2, 515, d, 16.5, MUTED, 'middle')
    T(sv, 20, 566, 'Bifazik, senkronize. Flutter tek halkadır, AF çok dalgalıdır: bu yüzden AF daha çok enerji ister.', 16.5, MUTED)
    sv.save(out + '/af-ped-joule.svg')


def oac(out):
    sv = Svg(); badge(sv, 'sema', "AF'de antikoagülan: üç adım", 'Flutter için de aynı kural')
    kutu(sv, 16, 88, 372, 130, RED, ['Mekanik kapak', 'Orta-ağır mitral darlığı', 'DOAK verme'], 20, baslik='1a. VARFARİN')
    kutu(sv, 408, 88, 376, 130, ORANGE, ['Hipertrofik kardiyomiyopati', 'Kardiyak amiloidoz', 'Kardiyoversiyon (en az 4 hafta)'], 20, baslik='1b. SKORA BAKMADAN VER')
    sv.add('<rect x="16" y="234" width="768" height="176" rx="14" fill="#1E252B" stroke="%s" stroke-width="2.5"/>' % TEAL)
    T(sv, 34, 266, '2. CHA2DS2-VA', 22, TEAL, weight=700)
    for i, (h, s, pn) in enumerate([('C', 'Kalp yetm.', 1), ('H', 'Hipertans.', 1), ('A', 'Yaş ≥ 75', 2), ('D', 'Diyabet', 1), ('S', 'İnme, TİA', 2), ('V', 'Damar hst.', 1), ('A', '65-74 yaş', 1)]):
        x = 30 + i * 107
        c = YEL if pn == 2 else MUTED
        sv.add('<rect x="%d" y="280" width="98" height="116" rx="10" fill="#14181C" stroke="%s" stroke-width="2"/>' % (x, c))
        T(sv, x + 49, 316, h, 30, INK, 'middle', 700); T(sv, x + 49, 346, s, 16.5, INK, 'middle'); T(sv, x + 49, 382, '%d' % pn, 26, c, 'middle', 700)
    for x, c, a, b in ((16, GREEN, '0', 'Verme'), (276, YEL, '1', 'Düşün (IIa)'), (536, RED, '≥ 2', 'Ver (Sınıf I)')):
        sv.add('<rect x="%d" y="426" width="248" height="70" rx="14" fill="#1E252B" stroke="%s" stroke-width="2.5"/>' % (x, c)); T(sv, x + 60, 472, a, 32, c, 'middle', 700); T(sv, x + 104, 469, b, 21, INK, weight=600)
    kutu(sv, 16, 512, 768, 72, MOR, ['Aspirin yerine geçmez. Kanama skoru engel değildir. Ölçüt yoksa dozu düşürme.'], 18.5, baslik='3. DOAK seç, dozu böbrek ve kiloya göre ver')
    sv.save(out + '/af-antikoagulan-kime.svg')


def flekg(out):
    sv = Svg(); badge(sv, 'sema', 'Tipik flutter: II. derivasyon')
    T(sv, 20, 84, '2:1 blok: düzenli, yaklaşık 150/dk', 21, RED, weight=700)
    f = testere()
    serit(sv, 20, 96, 760, 130, 168, 7, [4 + 10 * i for i in range(11)], f)
    T(sv, 20, 252, "F dalgasının biri QRS'in içinde, öteki iki QRS'in tam ortasında. Kolay kaçar.", 18, INK)
    T(sv, 20, 296, '4:1 blok (vagal manevra veya adenozin sonrası)', 21, GREEN, weight=700)
    serit(sv, 20, 308, 760, 130, 380, 7, [4 + 20 * i for i in range(6)], f)
    for i in range(4):
        x = 20 + (11.1 + 5 * i) * 7 - 28
        sv.add(arrow(x, 428, x, 406, YEL, 2.5))
    T(sv, 200, 430, 'F dalgaları: testere dişi, 300/dk', 17, YEL)
    kutu(sv, 20, 454, 244, 128, YEL, ['250-330 arası F', '2:1 iletim: ~150', '4:1 iletim: ~75'], 20, baslik='Sayılar')
    kutu(sv, 278, 454, 244, 128, BLUE, ['II, III, aVF: negatif', 'V1: pozitif', 'Hız hep sabit'], 20, baslik='Nereye bak?')
    kutu(sv, 536, 454, 244, 128, RED, ['Hız > 200, geniş QRS', 'Flekainid alan hasta', 'Şok'], 20, baslik='1:1 iletim')
    sv.save(out + '/af-flutter-ekg.svg')


def halka(out):
    sv = Svg(); badge(sv, 'sema', 'Flutter tek halka, AF çok dalga')
    for cx, ad, c in ((205, 'Tipik flutter', ORANGE), (600, 'Atriyal fibrilasyon', RED)):
        T(sv, cx, 92, ad, 23, c, 'middle', 700)
        sv.add('<path d="M%d 130 q-120 10 -130 130 q-4 120 90 150 q60 16 110 -6 q80 -40 72 -150 q-10 -112 -142 -124 z" fill="#3A2A2A" stroke="%s" stroke-width="3"/>' % (cx, BODYL))
    # sağ atriyum flutter
    sv.add('<rect x="190" y="112" width="42" height="26" rx="8" fill="#2E4A66" stroke="%s" stroke-width="2"/>' % BLUE); T(sv, 242, 130, 'VCS', 16, BLUE)
    sv.add('<rect x="130" y="396" width="42" height="28" rx="8" fill="#2E4A66" stroke="%s" stroke-width="2"/>' % BLUE); T(sv, 122, 420, 'VCİ', 16, BLUE, 'end')
    sv.add('<ellipse cx="232" cy="300" rx="50" ry="62" fill="#14181C" stroke="%s" stroke-width="3"/>' % TEAL); T(sv, 232, 296, 'triküspit', 16, TEAL, 'middle'); T(sv, 232, 316, 'kapak', 16, TEAL, 'middle')
    sv.add('<path d="M268 222 C220 170 130 190 122 280 C118 350 150 385 205 388 C255 390 300 370 306 310 C308 276 298 246 284 234" fill="none" stroke="%s" stroke-width="7"/>' % ORANGE)
    for a in ((122, 270, 121, 292), (212, 388, 234, 387), (306, 306, 303, 284)): sv.add(arrow(*a, ORANGE, 7, 16))
    sv.add('<line x1="172" y1="396" x2="208" y2="358" stroke="%s" stroke-width="7" stroke-dasharray="7 6"/>' % YEL)
    sv.add('<line x1="196" y1="400" x2="226" y2="446" stroke="%s" stroke-width="2"/>' % YEL); T(sv, 205, 466, 'kavotriküspit istmus: ablasyon hattı', 18, YEL, 'middle', 600)
    for x, y, r in ((530, 210, 26), (610, 190, 22), (670, 240, 24), (560, 300, 22), (640, 320, 28), (600, 255, 18), (580, 370, 20), (520, 260, 16), (668, 370, 15)):
        sv.add('<path d="M%d %d a%d %d 0 1 1 -%d -%d" fill="none" stroke="%s" stroke-width="4"/>' % (x + r, y, r, r, r, r, RED)); sv.add(arrow(x - 1, y - r, x + 7, y - r, RED, 4, 11))
    T(sv, 600, 466, 'çoğu kez pulmoner venlerden tetiklenir', 18, INK, 'middle')
    kutu(sv, 20, 484, 372, 100, ORANGE, ['Ritim düzenli, 250-330/dk', 'Düşük enerjiyle kırılır', 'Tek hat yakılınca kalıcı biter'], 19)
    kutu(sv, 408, 484, 372, 100, RED, ['Ritim düzensiz, 350-600/dk', '≥ 200 J ister', 'Ablasyon: pulmoner ven izolasyonu'], 19)
    sv.save(out + '/af-flutter-halka.svg')


def flakis(out):
    sv = Svg(); badge(sv, 'sema', 'Flutterde acil akış')
    kutu(sv, 20, 64, 440, 62, YEL, ['İnstabil mi? (şok, iskemi, ödem, senkop)'], 20)
    sv.add(arrow(462, 95, 502, 95, RED)); T(sv, 482, 84, 'evet', 15, RED, 'middle')
    kutu(sv, 506, 64, 274, 62, RED, ['Senkronize şok, hemen', 'Antikoagülanı başlat'], 19)
    sv.add(arrow(240, 128, 240, 152)); T(sv, 254, 147, 'hayır', 15, MUTED)
    kutu(sv, 20, 156, 760, 66, TEAL, ['EF > %40: diltiazem 0,25 mg/kg veya metoprolol 2,5-5 mg IV', 'EF ≤ %40: amiodaron veya digoksin. Hız çoğu zaman inatçıdır'], 19)
    sv.add(arrow(200, 224, 200, 250)); sv.add(arrow(600, 224, 600, 250)); T(sv, 214, 244, '< 24 saat', 17, GREEN, weight=700); T(sv, 588, 244, '≥ 24 saat veya bilinmiyor', 17, ORANGE, 'end', 700)
    kutu(sv, 20, 254, 372, 142, GREEN, ['Senkronize ≤ 100 J (ESC)', 'veya 200 J (AHA 2025)', 'İlaçla: ibutilid 1 mg, 10 dk', 'Pil varsa hızlı atriyal uyarı'], 20, baslik='Erken kardiyoversiyon')
    kutu(sv, 408, 254, 372, 142, ORANGE, ['TÖE temizse aynı gün şok', 'veya 3 hafta DOAK, sonra şok', 'Bu sürede hız kontrolü'], 20, baslik='Önce pıhtıyı düşün')
    kutu(sv, 20, 412, 372, 88, RED, ['Flekainid, propafenon:', '1:1 iletim, > 200/dk'], 20, baslik='VERME')
    kutu(sv, 408, 412, 372, 88, BLUE, ['F dalgalarını gösterir,', 'flutteri bitirmez'], 20, baslik='Adenozin')
    kutu(sv, 20, 516, 760, 68, MOR, ['Kardiyoversiyondan sonra en az 4 hafta antikoagülan; CHA2DS2-VA ≥ 2 ise süresiz.', 'Her flutteri ablasyon için elektrofizyolojiye yönlendir.'], 19)
    sv.save(out + '/af-flutter-akis.svg')


def build(out):
    for f in (ekgayirim, gruplar, akis, wpw, hiz, ritim, zaman, ped, oac, flekg, halka, flakis):
        f(out)


if __name__ == '__main__':
    build(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'images', 'kardiyo'))
