import sys; sys.path.insert(0,'araclar/logo')
import lt2
from lt2 import *
K=INK
def g_mix(tick="#fff",conn=RED,pil=RED,line=None,radio=None):
    line=line or pil
    s=(f'<path d="{cuff_path()}" fill="{RED}" fill-opacity=".30" stroke="{RED}" stroke-width="2.4"/>'
       f'<path d="{tube_path()}" fill="{RED}"/>')
    if radio: s+=f'<path d="{side_line(-(ett.W/2-4),4,ett.LEN-18)}" stroke="{radio}" stroke-width="3" fill="none"/>'
    return s+ticks(tick,side=1,s0=22,step=10,length=.4)+murphy("#fff")+connector(conn)+pilot(pil,line,2.6)
def ltx(gfun,speed=RED,h=96):
    orig=lt2.g_red; lt2.g_red=gfun
    try: return lt(x0=68,slant=True,w=30,speed=speed,h=h)
    finally: lt2.g_red=orig
V=[
 ("0 · Şimdiki (tamamen kırmızı tüp)", lambda: g_mix(), RED),
 ("1 · Siyah konnektör", lambda: g_mix(conn=K), RED),
 ("2 · Siyah pilot balon ve hattı (İ'nin noktası, i'lerin noktalarıyla aynı renk)", lambda: g_mix(pil=K), RED),
 ("3 · Siyah cm işaretleri", lambda: g_mix(tick=K), RED),
 ("4 · Siyah hız çizgileri", lambda: g_mix(), K),
 ("5 · Siyah konnektör + siyah pilot balon", lambda: g_mix(conn=K,pil=K), RED),
 ("6 · Siyah konnektör + siyah hız çizgileri", lambda: g_mix(conn=K), K),
 ("7 · Siyah konnektör + siyah radyoopak çizgi", lambda: g_mix(conn=K,radio=K), RED),
]
rows=''.join(f'<div class="c"><div class="l">{a}</div>{ltx(f,sp)}</div>' for a,f,sp in V)
html='<!DOCTYPE html><html><head><meta charset="utf-8"><style>@font-face{font-family:Urbanist;src:url(file:///tmp/logo/Urbanist.ttf);font-weight:100 900}body{margin:0;background:#f4f4f5;font-family:Urbanist;width:1000px;padding:8px 0;display:flex;flex-wrap:wrap}.c{background:#fff;margin:8px 0 8px 14px;border-radius:16px;padding:12px 18px;width:440px;box-sizing:border-box}.l{font-size:16px;font-weight:700;color:#333;margin-bottom:2px;min-height:40px}.c svg{width:100%;height:auto}</style></head><body>'+rows+'</body></html>'
open('/tmp/logo/page.html','w').write(html)
