# Sepsis (Sepsis-3 / SSC 2026) ve REBOA şemaları.
# Kullanım: python3 araclar/gorsel/sepsis_reboa.py  -> content/images/sepsis/*.svg, content/images/resus/*.svg
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from svgkit import *

ROOT = os.path.normpath(os.path.join(HERE, '..', '..', 'content', 'images'))
PANEL = '#1C2227'
EDGE = '#2C353D'
ACIL = '#FF3B4E'
ORG = '#F2A65A'
BLUE = '#6FB1E8'
PURP = '#B79CF2'


def box(sv, x, y, w, h, col=EDGE, fill=PANEL, r=16, sw=2.5):
    sv.add('<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" rx="%d" fill="%s" stroke="%s" stroke-width="%s"/>' % (x, y, w, h, r, fill, col, sw))


def tbox(sv, x, y, w, h, title, rows, col, tsize=24, size=18, fill=PANEL):
    box(sv, x, y, w, h, col, fill)
    sv.add(text(x + w / 2, y + 34, title, tsize, col, 'middle', 700, halo=False))
    for i, r in enumerate(rows):
        sv.add(text(x + w / 2, y + 34 + tsize * 0.6 + 8 + (i + 1) * size * 1.3, r, size, INK, 'middle', 400, halo=False))


def plus(sv, x, y, s='+', col=INK, size=40):
    sv.add(text(x, y, s, size, col, 'middle', 700, halo=False))


def save(sv, sub, name):
    sv.save(os.path.join(ROOT, sub, name + '.svg'))


# ---------------------------------------------------------------- 1. Sepsis-3 denklemi
def tanim():
    sv = Svg()
    badge(sv, 'sema', 'Sepsis-3: sepsis ve septik şok nedir?')
    tbox(sv, 28, 96, 220, 140, 'ENFEKSİYON', ['şüpheli ya da', 'kanıtlanmış'], BLUE)
    plus(sv, 272, 180)
    tbox(sv, 296, 96, 220, 140, 'DÜZENSİZ', ['konak yanıtı', '(aşırı + baskılı)'], PURP)
    plus(sv, 540, 180)
    tbox(sv, 564, 96, 208, 140, 'ORGAN', ['disfonksiyonu', 'SOFA ≥ 2 artış'], ORG)
    arrow(400, 250, 400, 288, INK, 3, 12)
    box(sv, 150, 296, 500, 92, ORG, '#2A2218', 18, 3)
    sv.add(text(400, 336, 'SEPSİS', 34, ORG, 'middle', 800, halo=False))
    sv.add(text(400, 370, 'hastane mortalitesi ≈ %10', 19, INK, 'middle', 400, halo=False))
    arrow(400, 396, 400, 428, INK, 3, 12)
    sv.add(text(160, 452, 'Sepsis', 20, MUTED, 'middle', 600, halo=False))
    plus(sv, 214, 458, '+', INK, 30)
    box(sv, 236, 424, 220, 54, ACIL, PANEL, 12, 2)
    sv.add(text(346, 446, 'yeterli sıvıya rağmen', 16, INK, 'middle', halo=False))
    sv.add(text(346, 468, 'OAB ≥ 65 için vazopresör', 17, INK, 'middle', 600, halo=False))
    plus(sv, 478, 458, '+', INK, 30)
    box(sv, 500, 424, 230, 54, ACIL, PANEL, 12, 2)
    sv.add(text(615, 456, 'laktat > 2 mmol/L', 19, INK, 'middle', 600, halo=False))
    arrow(400, 486, 400, 512, INK, 3, 12)
    box(sv, 150, 518, 500, 66, ACIL, '#2C1418', 18, 3)
    sv.add(text(400, 552, 'SEPTİK ŞOK', 30, ACIL, 'middle', 800, halo=False))
    sv.add(text(400, 576, 'hastane mortalitesi > %40', 17, INK, 'middle', 400, halo=False))
    save(sv, 'sepsis', 'sepsis-tanim')


# ---------------------------------------------------------------- 2. Organ disfonksiyonu haritası (SOFA'nın 6 sistemi)
def organlar():
    sv = Svg()
    badge(sv, 'sema', 'Organ disfonksiyonu: SOFA\'nın 6 sistemi', 'Her sistem 0-4 puan; bazale göre ≥ 2 puan artış = sepsis')
    rows = [
        ('BEYİN', 'GKS < 15, deliryum', 'konfüzyon, ajitasyon', PURP),
        ('AKCİĞER', 'PaO2/FiO2 ≤ 400', 'takipne, SpO2 düşük', BLUE),
        ('KALP-DAMAR', 'OAB < 70, vazopresör', 'hipotansiyon, laktat ↑', ACIL),
        ('KARACİĞER', 'bilirubin ≥ 1,2 mg/dL', 'sarılık, koagülopati', ORG),
        ('BÖBREK', 'kreatinin ≥ 1,2', 'idrar < 0,5 mL/kg/sa', YEL),
        ('PIHTILAŞMA', 'trombosit < 150 bin', 'peteşi, DİK', GREEN),
    ]
    cx = [140, 400, 660]
    for i, (ad, sofa, yatak, col) in enumerate(rows):
        x = 28 + (i % 3) * 252; y = 102 + (i // 3) * 240
        box(sv, x, y, 236, 222, col)
        sv.add('<circle cx="%d" cy="%d" r="30" fill="%s" opacity=".18"/>' % (x + 118, y + 56, col))
        sv.add(text(x + 118, y + 66, str(i + 1), 30, col, 'middle', 800, halo=False))
        sv.add(text(x + 118, y + 122, ad, 23, col, 'middle', 700, halo=False))
        sv.add(text(x + 118, y + 156, sofa, 18, INK, 'middle', 600, halo=False))
        sv.add(text(x + 118, y + 186, yatak, 17, MUTED, 'middle', 400, halo=False))
    save(sv, 'sepsis', 'sepsis-organlar')


# ---------------------------------------------------------------- 3. Tanı yolu: tarama → olasılık → organ hasarı
def tani_yolu():
    sv = Svg()
    badge(sv, 'sema', 'Sepsis tanısı: 3 basamak', 'Tara, olasılığı sınıfla, organ disfonksiyonunu ölç')
    steps = [
        ('1  TARA', ['NEWS2 / MEWS / SIRS', 'qSOFA tek başına değil'], BLUE),
        ('2  SINIFLA', ['kesin · muhtemel', 'olası · düşük olasılık'], PURP),
        ('3  ÖLÇ', ['SOFA, laktat, KGS', 'enfeksiyon odağı ara'], ORG),
    ]
    for i, (t, r, col) in enumerate(steps):
        x = 28 + i * 256
        tbox(sv, x, 100, 232, 150, t, r, col)
        if i < 2:
            arrow(x + 236, 175, x + 252, 175, INK, 3, 10)
    # odaklar
    box(sv, 28, 276, 744, 300, EDGE)
    sv.add(text(400, 312, 'En sık enfeksiyon odakları (erişkin)', 22, INK, 'middle', 700, halo=False))
    od = [('Akciğer', '%40-50', BLUE), ('Batın içi', '%20-25', ORG), ('İdrar yolu', '%10-20', YEL),
          ('Deri-yumuşak doku', '%5-10', GREEN), ('Kateter / kan', '%5', PURP), ('Bilinmiyor', '%10-20', MUTED)]
    for i, (ad, oran, col) in enumerate(od):
        x = 56 + (i % 3) * 236; y = 340 + (i // 3) * 112
        box(sv, x, y, 216, 96, col, '#181D21', 12, 2)
        sv.add(text(x + 108, y + 40, ad, 20, col, 'middle', 700, halo=False))
        sv.add(text(x + 108, y + 74, oran, 22, INK, 'middle', 600, halo=False))
    sv.add(text(400, 566, 'Oranlar yaklaşık; kaynak kontrolü gereken odağı (apse, tıkalı üreter, nekroz) her zaman ara.', 15, MUTED, 'middle', halo=False))
    save(sv, 'sepsis', 'sepsis-tani-yolu')


# ---------------------------------------------------------------- 4. Zaman çizelgesi
def zaman():
    sv = Svg()
    badge(sv, 'sema', 'Sepsiste saatler (SSC 2026)', 'Tanıma anından itibaren')
    y0 = 150
    sv.add('<line x1="60" y1="%d" x2="760" y2="%d" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % (y0, y0, EDGE))
    marks = [(89, '0', ACIL), (245, '1 sa', ACIL), (401, '2 sa', BLUE), (557, '3 sa', ORG), (713, '6 sa', GREEN)]
    for x, t, col in marks:
        sv.add('<circle cx="%d" cy="%d" r="13" fill="%s"/>' % (x, y0, col))
        sv.add(text(x, y0 - 26, t, 22, col, 'middle', 700, halo=False))
    cards = [
        (18, 'HEMEN (0)', ['kültür (2 set)', 'laktat', 'sıvıya başla'], ACIL),
        (174, '≤ 1 SAAT', ['antibiyotik:', 'şok, kesin ve', 'muhtemel sepsis'], ACIL),
        (330, '2 SAAT', ['laktatı', 'tekrarla', '(≥ %10 düşüş)'], BLUE),
        (486, '≤ 3 SAAT', ['≥ 30 mL/kg sıvı;', 'olası sepsiste', 'antibiyotik'], ORG),
        (642, '≤ 6 SAAT', ['kaynak', 'kontrolü,', 'YBÜ kabulü'], GREEN),
    ]
    for x, t, r, col in cards:
        box(sv, x, 200, 142, 176, col)
        sv.add(text(x + 71, 232, t, 18, col, 'middle', 700, halo=False))
        for i, z in enumerate(r):
            sv.add(text(x + 71, 270 + i * 30, z, 15.5, INK, 'middle', halo=False))
    box(sv, 18, 404, 766, 170, ACIL, '#2C1418', 16, 3)
    sv.add(text(400, 444, 'HEDEFLER', 24, ACIL, 'middle', 800, halo=False))
    hed = ['OAB ≥ 65 mmHg (≥ 65 yaş: 60-65)', 'Laktat: 2 saatte ≥ %10 düşüş', 'Kapiller dolum ≤ 3 sn', 'İdrar ≥ 0,5 mL/kg/sa']
    for i, z in enumerate(hed):
        sv.add(text(48 + (i % 2) * 380, 490 + (i // 2) * 44, '● ' + z, 18, INK, 'start', 600, halo=False))
    save(sv, 'sepsis', 'sepsis-saatler')


# ---------------------------------------------------------------- 5. REBOA bölgeleri
def reboa():
    sv = Svg()
    badge(sv, 'sema', 'REBOA: aort bölgeleri (zone)', 'Balon femoral arterden yerleştirilir')
    # gövde silueti
    sv.add('<path d="M250 90 Q200 100 190 170 L180 420 Q178 470 210 500 L230 590 L330 590 L340 520 L360 520 L370 590 L470 590 L490 500 Q522 470 520 420 L510 170 Q500 100 450 90 Z" fill="%s" stroke="%s" stroke-width="2"/>' % (BODY, BODYL))
    ax = 350
    # aort: arkus + desendan + iliakler
    sv.add('<path d="M300 118 Q300 92 330 92 Q362 92 362 122 L362 452" fill="none" stroke="#C94C4C" stroke-width="26" stroke-linecap="round"/>')
    sv.add('<path d="M362 448 L322 560 M362 448 L402 560" fill="none" stroke="#C94C4C" stroke-width="18" stroke-linecap="round"/>')
    # dallar
    for y, l, side in [(120, 'sol subklavyen', -1)]:
        pass
    sv.add('<path d="M352 100 L352 72 M332 94 L330 70 M312 102 L300 78" stroke="#C94C4C" stroke-width="8" stroke-linecap="round"/>')
    sv.add('<path d="M362 250 L400 240" stroke="#C94C4C" stroke-width="8" stroke-linecap="round"/>')  # çölyak
    sv.add('<path d="M362 290 L402 300" stroke="#C94C4C" stroke-width="8" stroke-linecap="round"/>')  # renal
    sv.add('<path d="M362 290 L322 300" stroke="#C94C4C" stroke-width="8" stroke-linecap="round"/>')
    # zonlar
    zones = [(122, 246, 'ZONE I', 'sol subklavyen → çölyak', 'karın içi kanama, travmatik arrest', ACIL),
             (246, 294, 'ZONE II', 'çölyak → renal arterler', 'KULLANILMAZ (visseral iskemi)', MUTED),
             (294, 448, 'ZONE III', 'renal altı → bifurkasyon', 'pelvik kanama', ORG)]
    for y1, y2, t, a, b, col in zones:
        sv.add('<rect x="388" y="%d" width="8" height="%d" fill="%s"/>' % (y1, y2 - y1 - 3, col))
        my = (y1 + y2) / 2
        sv.add(text(414, my - 10, t, 22, col, 'start', 800))
        sv.add(text(414, my + 14, a, 16, INK, 'start'))
        sv.add(text(414, my + 34, b, 15, MUTED, 'start'))
    # balonlar
    sv.add('<ellipse cx="362" cy="190" rx="20" ry="30" fill="%s" opacity=".85"/>' % YEL)
    sv.add(text(300, 196, 'balon', 17, YEL, 'end', 700))
    sv.add('<ellipse cx="362" cy="400" rx="18" ry="24" fill="%s" opacity=".55"/>' % YEL)
    # kateter yolu
    sv.add('<path d="M362 160 L362 448 L402 560 L410 588" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="7 6"/>' % YEL)
    sv.add(text(420, 582, 'ana femoral arter (7 Fr kılıf)', 16, YEL, 'start', 600))
    box(sv, 24, 430, 160, 150, EDGE, PANEL, 12, 2)
    for i, s in enumerate(['Uzunluk tahmini', 'Zone I: kasıktan', 'ksifoide kadar', 'Zone III: kasıktan', 'göbeğe kadar']):
        sv.add(text(104, 458 + i * 25, s, 15 if i else 16, INK if i else YEL, 'middle', 600 if i == 0 else 400, halo=False))
    save(sv, 'resus', 'reboa-zonlar')


# ---------------------------------------------------------------- 6. REBOA kanıt özeti
def reboa_kanit():
    sv = Svg()
    badge(sv, 'sema', 'REBOA: çalışmalar ne gösterdi?', 'Mortalite, REBOA ve karşılaştırma grubu')
    rows = [('UK-REBOA RKÇ (2023)', 'REBOA + standart vs standart, n = 89', 54, 42, ACIL, '90. gün'),
            ('ACS-TQIP (Joseph 2019)', 'eşleştirilmiş kayıt, 140 vs 280', 36, 19, ACIL, 'hastane içi'),
            ('AORTA kaydı (Cralley 2023)', 'Zone I REBOA vs torakotomi, 56 çift', 79, 93, GREEN, 'eşleştirilmiş, hastane içi'),
            ('REBOARREST RKÇ (2026)', 'travma dışı hastane dışı arrest', 93, 93, MUTED, '30. gün')]
    y = 110
    sv.add(text(470, y - 6, 'REBOA', 16, YEL, 'middle', 700, halo=False))
    sv.add(text(650, y - 6, 'karşılaştırma', 16, TEAL, 'middle', 700, halo=False))
    for t, s, a, b, col, n in rows:
        y += 18
        box(sv, 24, y, 752, 96, col, PANEL, 12, 2)
        sv.add(text(40, y + 36, t, 19, col, 'start', 700, halo=False))
        sv.add(text(40, y + 62, s, 15, MUTED, 'start', halo=False))
        sv.add(text(40, y + 84, n, 14, MUTED, 'start', halo=False))
        for x0, v, c in [(390, a, YEL), (570, b, TEAL)]:
            sv.add('<rect x="%d" y="%d" width="160" height="22" rx="6" fill="#2A3138"/>' % (x0, y + 40))
            sv.add('<rect x="%d" y="%d" width="%.0f" height="22" rx="6" fill="%s"/>' % (x0, y + 40, 1.6 * v, c))
            sv.add(text(x0 + 80, y + 32, '%' + str(v), 19, INK, 'middle', 700, halo=False))
        y += 96
    sv.add(text(400, 584, 'Kayıt çalışmalarında seçim yanlılığı büyük; tek RKÇ zarar yönünde sinyal verdi.', 15, MUTED, 'middle', halo=False))
    save(sv, 'resus', 'reboa-kanit')


if __name__ == '__main__':
    for f in (tanim, organlar, tani_yolu, zaman, reboa, reboa_kanit):
        f()
    print('ok')
