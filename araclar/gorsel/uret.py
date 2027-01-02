# Bütün POCUS görsellerini üretir: python3 araclar/gorsel/uret.py  -> content/images/pocus/*.svg
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import efast, kalp, diger, gercek, ek, kalp2
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', 'content', 'images', 'pocus')
os.makedirs(out, exist_ok=True)
for m in (efast, kalp, diger, gercek, ek, kalp2):
    m.build(out)
print(len([f for f in os.listdir(out) if f.endswith('.svg')]), 'görsel ->', os.path.normpath(out))
# Nöroloji şemaları -> content/images/noro
import sak
noro = os.path.join(HERE, '..', '..', 'content', 'images', 'noro')
os.makedirs(noro, exist_ok=True)
sak.build(noro)
# Tomografi şemaları ve etiketli gerçek BT kesitleri -> content/images/bt
import bt_sema, bt_gercek
bt = os.path.join(HERE, '..', '..', 'content', 'images', 'bt')
os.makedirs(bt, exist_ok=True)
bt_sema.build(bt); bt_gercek.build(bt)
# İntraserebral kanama: kontrastsız BT büyüme işaretleri -> content/images/noro
import ich
ich.build(noro)
# Akut koroner sendrom şemaları -> content/images/kardiyo
import aks
kard = os.path.join(HERE, '..', '..', 'content', 'images', 'kardiyo')
os.makedirs(kard, exist_ok=True)
aks.build(kard)
# Kalp yetmezliği şemaları -> content/images/kardiyo
import ky
ky.build(kard)
# AF ve flutter şemaları -> content/images/kardiyo
import af
af.build(kard)
import svt
svt.build(kard)
import genis
genis.build(kard)
import brady
brady.build(kard)
