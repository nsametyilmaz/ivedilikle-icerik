import sys,re; sys.path.insert(0,'araclar/logo')
import lt2
from lt3 import g_mix, ltx, K
from ett import RED
f=lambda: g_mix(pil=K,line=RED)
big=ltx(f,speed=K,h=200)
open('/mnt/project-files/aciltip-app/logo-ett/logotype-son.svg','w').write(big)
orig=lt2.g_red; lt2.g_red=f
svg=lt2.lt(x0=68,slant=True,w=30,tc="currentColor",speed=K,h=44); lt2.g_red=orig
svg=re.sub(r'viewBox="[^"]*"','viewBox="-30 -4 975 206"',svg).replace('height="44"','class="ltype" aria-label="İvedilikle"')
p='/tmp/onizle/uygulama/www/app.js'; js=open(p).read()
js=re.sub(r'<h1 class="brand"><svg.*?</svg></h1>', lambda m:'<h1 class="brand">'+svg.replace("'","\\'")+'</h1>', js, flags=re.S)
open(p,'w').write(js)
open('/tmp/logo/big.html','w').write('<!DOCTYPE html><html><head><style>@font-face{font-family:Urbanist;src:url(file:///tmp/logo/Urbanist.ttf);font-weight:100 900}body{margin:0;background:#fff;width:900px;padding:20px 10px}</style></head><body>'+big+'</body></html>')
