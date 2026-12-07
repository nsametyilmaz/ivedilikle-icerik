import sys; sys.path.insert(0,'araclar/logo')
from ett import *
WHITE="#FFFFFF"; INK="#1C1C1E"
def hollow(c, bg, lumen_op=.28):
    # clear tube: tinted lumen + solid walls
    return (f'<path d="{tube_path()}" fill="{c}" fill-opacity="{lumen_op}"/>'
            f'<path d="{side_line(W/2-1.7,0,LEN-W*0.85)}" stroke="{c}" stroke-width="3.4" fill="none"/>'
            f'<path d="{side_line(-(W/2-1.7),0,LEN)}" stroke="{c}" stroke-width="3.4" fill="none"/>'
            + bevel(c))
def cuff(c, op, stroke=None):
    st=f' stroke="{stroke}" stroke-width="2.4"' if stroke else ''
    return f'<path d="{cuff_path()}" fill="{c}" fill-opacity="{op}"{st}/>'
def bevel(c,sw=3.4):
    (x,y),(tx,ty)=at(LEN-W*0.85); nx,ny=-ty,tx
    x1,y1=x+nx*(W/2-1.7),y+ny*(W/2-1.7)
    (x,y),(tx,ty)=P[-1],TT[-1]; nx,ny=-ty,tx
    x2,y2=x-nx*(W/2-1.7),y-ny*(W/2-1.7)
    return f'<path d="M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'
def v1(bg=RED):
    return (cuff("#fff",.30,"#fff") + hollow("#fff",bg,.38)
            + ticks("#fff",side=1,s0=22,step=10,length=.4) + connector("#fff") + pilot("#fff","#fff",2.6))
def v2():
    g="#5E7684"
    return (f'<path d="{tube_path()}" fill="#E6F0F4" stroke="{g}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="{cuff_path()}" fill="#CFE3EC" fill-opacity=".7" stroke="{g}" stroke-width="2"/>'
            f'<path d="{side_line(-5.5,4,LEN-16)}" stroke="#2A6FB0" stroke-width="2.6" fill="none"/>'
            + ticks(INK,side=1,s0=22,step=10,length=.4) + murphy("#fff") + connector("#fff",g,2,flange=RED)
            + pilot(RED,g,2.4))
def v3(): return v1()
def v4():
    return (f'<path d="{cuff_path()}" fill="{RED}" fill-opacity=".30" stroke="{RED}" stroke-width="2.4"/>'
            f'<path d="{tube_path()}" fill="{RED}"/>'
            + ticks("#fff",side=1,s0=22,step=10,length=.4) + murphy("#fff") + connector(RED) + pilot(RED,RED,2.6))
SPEED='<g stroke="{c}" stroke-linecap="round" fill="none" opacity="{o}"><path d="M-26,92 H-2" stroke-width="6"/><path d="M-40,116 H-6" stroke-width="6"/><path d="M-26,140 H-4" stroke-width="6"/></g>'
VAR={
 1:dict(name="Şeffaf tüp, kırmızı zemin",glyph=v1,bg=RED,skew=0,speed=False,txt=INK,lt=RED),
 2:dict(name="Gerçekçi renkli tüp",glyph=v2,bg="#FFFFFF",skew=0,speed=False,txt=INK,lt=v2),
 3:dict(name="Hız çizgili, eğik",glyph=v3,bg=RED,skew=-10,speed=True,txt=INK,lt=RED),
 4:dict(name="Dolu kırmızı silüet",glyph=v4,bg="#FFFFFF",skew=0,speed=False,txt=INK,lt=v4),
}
def glyph(k,onred=False,ontext=False):
    v=VAR[k]
    if onred: g=v1(RED)
    elif ontext and v['bg']==RED: g=v4()
    else: g=v["glyph"]()
    sp=SPEED.format(c="#fff" if (onred or (v['bg']==RED and not ontext)) else RED,o=.85) if v['speed'] else ''
    # skew around tip baseline
    return f'<g transform="translate(0,196) skewX({v["skew"]}) translate(0,-196)">{sp}{g}</g>'
def icon(k,size):
    v=VAR[k]; bg=v['bg']
    sc=0.47; gw,gh=64*sc,196*sc
    tx=54-37*sc+(5 if v['speed'] else 0)+(6 if v['skew'] else 0); ty=54-gh/2
    border='' if bg==RED else '<rect x="1" y="1" width="106" height="106" rx="24" fill="none" stroke="#d9d9d9" stroke-width="1"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 108" width="{size}" height="{size}">'
            f'<rect width="108" height="108" rx="24" fill="{bg}"/>{border}'
            f'<g transform="translate({tx:.2f},{ty:.2f}) scale({sc})">{glyph(k)}</g></svg>')
def logotype(k,onred=False,h=90):
    v=VAR[k]
    # glyph units: cap height = 196-34=162 ; font cap ~0.70em
    fs=162/0.70; tc="#fff" if onred else v['txt']
    x0=(88 if v['skew'] else 72)
    W=x0+fs*4.05
    nsy=f'<text x="{W-6}" y="10" text-anchor="end" font-family="Urbanist" font-weight="500" font-size="30" letter-spacing="3" fill="#fff" fill-opacity=".8">NSY</text>' if onred else ''
    bg=f'<rect x="-40" y="-60" width="{W+80}" height="306" fill="{RED}"/>' if onred else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-40 -60 {W+80} 306" height="{h}">{bg}'
            f'<g transform="translate({16 if v["skew"] else 0},196) scale(1.16) translate(0,-196)">{glyph(k,onred,ontext=not onred)}</g>'
            f'<text x="{x0}" y="196" font-family="Urbanist" font-weight="600" font-size="{fs:.1f}" letter-spacing="-2" fill="{tc}">vedilikle</text>{nsy}</svg>')
