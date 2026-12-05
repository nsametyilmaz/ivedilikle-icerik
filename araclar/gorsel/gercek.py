# Açık lisanslı gerçek görüntülerin etiketli sürümleri.
import base64, os
from svgkit import *

HERE = os.path.dirname(os.path.abspath(__file__))
CREDIT_NB = 'Görüntü: Northumbria Specialist Emergency Care Hospital, COVID-19 LUS veri seti (Born ve ark.) · CC BY-NC 4.0 · etiketler eklendi'


def plevral_sivi(out):
    sv = Svg(); T = 'Plevral sıvı ve atelektatik akciğer'
    badge(sv, 'gercek', T)
    b64 = base64.b64encode(open(os.path.join(HERE, 'kaynak_gorsel', 'northumbria-plevral-sivi.jpg'), 'rb').read()).decode()
    k = 500 / 560
    x0, y0 = 20, 62
    sv.add('<image x="%d" y="%d" width="500" height="500" href="data:image/jpeg;base64,%s"/>' % (x0, y0, b64))
    P = lambda x, y: (x0 + x * k, y0 + y * k)
    sv.add(callout(600, 200, *P(390, 250), None, RED, rows=['Anekoik', 'plevral sıvı'], size=20))
    sv.add(callout(600, 330, *P(215, 245), None, INK, rows=['Sıvıda yüzen', 'atelektatik akciğer', '("denizanası")'], size=19))
    sv.add(lines(548, 470, ['Konveks prob, alt', 'lateral göğüs (PLAPS)'], 17, MUTED))
    sv.add(text(20, 580, 'Görüntü: Northumbria Specialist Emergency Care Hospital, COVID-19 LUS veri seti (Born ve ark.)', 13, MUTED))
    sv.add(text(20, 596, 'Lisans: CC BY-NC 4.0 · creativecommons.org/licenses/by-nc/4.0 · etiketler İvedilikle tarafından eklendi', 13, MUTED))
    sv.save(os.path.join(out, 'akciger-gercek-plevral-sivi.svg'))


def build(out):
    plevral_sivi(out)
