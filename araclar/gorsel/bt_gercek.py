# Tomografi bölümü: açık kaynaklı gerçek BT kesitlerinin etiketli sürümleri.
# Kaynak kesitler araclar/gorsel/kaynak_gorsel/bt/*.jpg (hazırlayan: araclar/gorsel/bt_hazirla.py).
import base64, os
from svgkit import *

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'kaynak_gorsel', 'bt')
SLICER = ('3D Slicer örnek verisi (%s), Slicer topluluğu', 'Slicer örnek verileri kısıtlamasız kullanıma açık · etiketler İvedilikle tarafından eklendi')
TOTSEG = ('TotalSegmentator örnek BT (Wasserthal ve ark., github.com/wasserth/TotalSegmentator)', 'Lisans: Apache-2.0 · etiketler İvedilikle tarafından eklendi')
CREDIT_SLICER = 'Görüntü: 3D Slicer örnek verisi (%s) · kısıtlamasız kullanım · etiketler eklendi'
CREDIT_TOTSEG = 'Görüntü: TotalSegmentator örnek BT (Wasserthal ve ark.) · Apache-2.0 · etiketler eklendi'


def img(sv, name, x, y, w, h):
    b64 = base64.b64encode(open(os.path.join(SRC, name + '.jpg'), 'rb').read()).decode()
    sv.add('<image x="%d" y="%d" width="%d" height="%d" preserveAspectRatio="none" href="data:image/jpeg;base64,%s"/>' % (x, y, w, h, b64))


def foot(sv, l1, l2):
    sv.add(text(20, 578, l1, 13, MUTED))
    sv.add(text(20, 594, l2, 13, MUTED))


def lab(sv, P, lx, ly, px, py, s, col=INK, size=19):
    """P: kaynak piksel -> SVG dönüştürücü; (lx,ly) etiket SVG konumu; (px,py) kaynak piksel hedefi."""
    tx, ty = P(px, py)
    rows = s.split('\n')
    sv.add(callout(lx, ly, tx, ty, None, col, size, rows=rows if len(rows) > 1 else None) if len(rows) > 1 else callout(lx, ly, tx, ty, s, col, size))


def side(sv, x, y, rows, size=16, col=MUTED):
    sv.add(lines(x, y, rows, size, col))


def beyin_bg(out):
    sv = Svg(); T = 'Kontrastsız beyin BT: bazal ganglion düzeyi'
    badge(sv, 'gercek', T)
    x0, y0, k = 150, 58, 500 / 500 * 0.98
    img(sv, 'beyin-bg', x0, y0, 490, 490)
    P = lambda x, y: (x0 + x * k, y0 + y * k)
    lab(sv, P, 690, 100, 262, 56, 'Frontal sinüs (hava)')
    lab(sv, P, 690, 160, 250, 150, 'İnterhemisferik fissür')
    lab(sv, P, 690, 225, 378, 198, 'Sylvian fissür')
    lab(sv, P, 690, 300, 300, 232, 'Bazal ganglionlar')
    lab(sv, P, 690, 360, 420, 330, 'Kalvaryum')
    lab(sv, P, 110, 250, 246, 258, '3. ventrikül')
    lab(sv, P, 110, 340, 250, 322, 'Kuadrigeminal\nsisterna', size=18)
    lab(sv, P, 110, 160, 120, 196, 'Insula')
    side(sv, 18, 450, ['Beyin penceresi', 'W 80 / L 40', 'Sağ hemisfer', 'ekranın solunda'])
    foot(sv, 'Görüntü: 3D Slicer örnek verisi (CTBrain), Slicer topluluğu' , 'Kısıtlamasız kullanım · pencereleme ve etiketler İvedilikle tarafından eklendi')
    sv.save(os.path.join(out, 'bt-beyin-gercek-bazal-ganglion.svg'))


def beyin_bazal(out):
    sv = Svg(); T = 'Kontrastsız beyin BT: bazal sisternler'
    badge(sv, 'gercek', T)
    x0, y0, k = 150, 58, 0.98
    img(sv, 'beyin-bazal', x0, y0, 490, 490)
    P = lambda x, y: (x0 + x * k, y0 + y * k)
    lab(sv, P, 690, 105, 272, 68, 'Frontal sinüs')
    lab(sv, P, 690, 180, 352, 202, 'Sylvian fissür')
    lab(sv, P, 690, 250, 250, 236, 'Suprasellar\nsisterna', size=18)
    lab(sv, P, 690, 330, 262, 290, 'Mezensefalon')
    lab(sv, P, 690, 420, 250, 420, 'Oksipital lob')
    lab(sv, P, 110, 300, 140, 290, 'Temporal\nlob', size=18)
    lab(sv, P, 110, 380, 228, 322, 'Perimezensefalik\n(ambiyens) sisterna', size=17)
    side(sv, 18, 470, ['SAK ilk', 'burada görülür:', 'sisternleri', 'tek tek tara'], 16, YEL)
    foot(sv, 'Görüntü: 3D Slicer örnek verisi (CTBrain), Slicer topluluğu' , 'Kısıtlamasız kullanım · pencereleme ve etiketler İvedilikle tarafından eklendi')
    sv.save(os.path.join(out, 'bt-beyin-gercek-sisternler.svg'))


def beyin_pencere(out):
    sv = Svg(); T = 'Aynı kesit, üç pencere'
    badge(sv, 'gercek', T)
    hint(sv, 'Kan, kemik ve ince sıvı için ayrı bak', T)
    for i, (nm, t1, t2, nt) in enumerate([('beyin-p-beyin', 'Beyin', 'W 80 / L 40', ['Parankim, iskemi,', 'kanama']),
                                          ('beyin-p-subdural', 'Subdural', 'W 200 / L 75', ['Kemiğe yapışık', 'ince SDH, EDH']),
                                          ('beyin-p-kemik', 'Kemik', 'W 2800 / L 600', ['Kırık, sinüste', 'sıvı, pnömosefali'])]):
        x = 24 + i * 256
        img(sv, nm, x + 4, 92, 240, 240)
        sv.add(text(x + 124, 362, t1, 24, YEL, 'middle', 700))
        sv.add(text(x + 124, 388, t2, 18, INK, 'middle'))
        sv.add(lines(x + 124, 418, nt, 17, MUTED, 'middle'))
    sv.add(lines(30, 490, ['Pencere genişliği (W) daraldıkça kontrast artar: beyin penceresinde gri-beyaz cevher ayrılır.',
                           'Kemiğe komşu ince kan beyin penceresinde kalvaryumla karışır; subdural pencerede ayrılır.'], 16, INK))
    foot(sv, 'Görüntü: 3D Slicer örnek verisi (CTBrain), Slicer topluluğu' , 'Kısıtlamasız kullanım · pencereleme ve etiketler İvedilikle tarafından eklendi')
    sv.save(os.path.join(out, 'bt-beyin-gercek-pencereler.svg'))


def toraks_pencere(out):
    sv = Svg(); T = 'Kontrastsız toraks BT: iki pencere'
    badge(sv, 'gercek', T)
    w, h = 372, 310
    for i, (nm, t1, t2) in enumerate([('toraks-akciger', 'Akciğer penceresi', 'W 1500 / L −600'),
                                      ('toraks-mediasten', 'Mediasten penceresi', 'W 400 / L 40')]):
        x = 20 + i * 388
        sv.add(text(x, 82, t1, 20, YEL, 'start', 700))
        sv.add(text(x + w, 82, t2, 16, INK, 'end'))
        img(sv, nm, x, 92, w, h)
    P = lambda x, y: (408 + x, 92 + y)
    sv.add(callout(700, 470, *P(215, 180), None, INK, 17, rows=['Desendan aort']))
    sv.add(callout(560, 470, *P(195, 100), None, INK, 17, rows=['Asendan aort +', 'pulmoner trunk']))
    Q = lambda x, y: (20 + x, 92 + y)
    sv.add(callout(120, 470, *Q(200, 140), None, INK, 17, rows=['Ana bronşlar']))
    sv.add(callout(300, 470, *Q(305, 120), None, INK, 17, rows=['Damarlar', 'periferde incelir']))
    sv.add(lines(30, 540, ['Kontrastsız BT: damar içi ve duvar aynı yoğunluk; PE ya da diseksiyon için kontrast şart.'], 16, MUTED))
    foot(sv, 'Görüntü: 3D Slicer örnek verisi (CTChest), Slicer topluluğu' , 'Kısıtlamasız kullanım · pencereleme ve etiketler İvedilikle tarafından eklendi')
    sv.save(os.path.join(out, 'bt-toraks-gercek-pencereler.svg'))


def toraks_kontrast(out):
    sv = Svg(); T = 'Kontrastlı toraks BT: pulmoner arter düzeyi'
    badge(sv, 'gercek', T)
    x0, y0 = 20, 80
    img(sv, 'toraks-k-pa2', x0, y0, 510, 356)
    P = lambda x, y: (x0 + x, y0 + y)
    lab(sv, P, 600, 130, 232, 126, 'Sternum')
    lab(sv, P, 600, 200, 270, 175, 'Kalp ve büyük\ndamarlar (kontrastlı)', size=17)
    lab(sv, P, 600, 290, 262, 254, 'Desendan aort')
    lab(sv, P, 600, 360, 226, 280, 'Vertebra')
    lab(sv, P, 130, 480, 172, 250, 'Sağ pulmoner arter', YEL)
    sv.add(lines(330, 470, ['PE: bu dallarda', 'kontrast içinde koyu', 'dolum defekti ara'], 16, YEL))
    foot(sv, 'Görüntü: 3D Slicer örnek verisi (CTACardio), Slicer topluluğu' , 'Kısıtlamasız kullanım · pencereleme ve etiketler İvedilikle tarafından eklendi')
    sv.save(os.path.join(out, 'bt-toraks-gercek-kontrastli.svg'))


def abd_kontrastsiz(out):
    sv = Svg(); T = 'Kontrastsız abdomen BT: böbrek düzeyi'
    badge(sv, 'gercek', T)
    x0, y0, k = 20, 60, 1.05
    img(sv, 'abd-kontrastsiz-92', x0, y0, int(488 * k), int(404 * k))
    P = lambda x, y: (x0 + x * k, y0 + y * k)
    lab(sv, P, 620, 110, 160, 125, 'Safra kesesi')
    lab(sv, P, 620, 170, 265, 186, 'Aort (kontrastsız)')
    lab(sv, P, 620, 230, 255, 238, 'Vertebra')
    lab(sv, P, 620, 290, 345, 252, 'Sol böbrek')
    lab(sv, P, 620, 350, 165, 262, 'Sağ böbrek')
    lab(sv, P, 620, 410, 90, 200, 'Karaciğer')
    sv.add(lines(560, 470, ['Taş, serbest hava, akut kan', '(50-70 HU) bu fazda', 'en iyi görülür'], 16, YEL))
    foot(sv, CREDIT_TOTSEG, 'Kesit kalınlığı 3 mm (düşük çözünürlük) · pencere W 400 / L 40')
    sv.save(os.path.join(out, 'bt-abdomen-gercek-kontrastsiz.svg'))


def abd_kontrast(out):
    sv = Svg(); T = 'Kontrastlı abdomen BT: erken faz'
    badge(sv, 'gercek', T)
    x0, y0 = 20, 70
    img(sv, 'abd-k-karaciger', x0, y0, 510, 356)
    P = lambda x, y: (x0 + x, y0 + y)
    lab(sv, P, 610, 120, 95, 230, 'Karaciğer')
    lab(sv, P, 610, 180, 165, 190, 'Safra kesesi')
    lab(sv, P, 610, 240, 265, 210, 'Aort (parlak)')
    lab(sv, P, 610, 300, 175, 262, 'Böbrek: korteks parlak,\nmedulla koyu', size=17)
    lab(sv, P, 610, 380, 300, 140, 'Barsak gazı')
    sv.add(lines(30, 470, ['Kortikomedüller ayrım = arteriyel ya da erken portal faz.',
                           'Portal venöz fazda (60-70 sn) böbrek homojen, karaciğer en parlak hâlindedir.'], 16, INK))
    foot(sv, 'Görüntü: 3D Slicer örnek verisi (CTACardio), Slicer topluluğu' , 'Kısıtlamasız kullanım · pencereleme ve etiketler İvedilikle tarafından eklendi')
    sv.save(os.path.join(out, 'bt-abdomen-gercek-kontrastli.svg'))


def aort_sag(out):
    sv = Svg(); T = 'BT anjiyo: sagittal MIP, aorttan çıkan ilk ön dallar'
    badge(sv, 'gercek', T)
    x0, y0, k = 150, 58, 1.15
    img(sv, 'aort-sagittal-mip', x0, y0, int(410 * k), int(438 * k))
    P = lambda x, y: (x0 + x * k, y0 + y * k)
    lab(sv, P, 700, 150, 262, 170, 'Aort')
    lab(sv, P, 700, 250, 232, 238, 'Çölyak trunkus', RED)
    lab(sv, P, 700, 330, 225, 300, 'SMA', RED)
    lab(sv, P, 700, 420, 320, 250, 'Vertebra')
    sv.add(text(160, 90, 'ÖN', 16, MUTED, 'start', 700))
    side(sv, 18, 300, ['Ön tarafı solda.', 'Çölyak trunkus', 'T12, SMA L1', 'düzeyinden çıkar.', 'SMA aortaya', 'paralel aşağı iner.'])
    foot(sv, 'Görüntü: 3D Slicer örnek verisi (CTACardio), Slicer topluluğu' , 'Kısıtlamasız kullanım · pencereleme ve etiketler İvedilikle tarafından eklendi')
    sv.save(os.path.join(out, 'bt-aort-gercek-sagittal.svg'))


def build(out):
    beyin_bg(out); beyin_bazal(out); beyin_pencere(out)
    toraks_pencere(out); toraks_kontrast(out)
    abd_kontrastsiz(out); abd_kontrast(out); aort_sag(out)
