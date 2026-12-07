import sys; sys.path.insert(0,'araclar/logo')
import ett, build
from ett import *
INK="#1C1C1E"
def set_w(w): ett.W=w; build.W=w
def g_red():
    return (f'<path d="{cuff_path()}" fill="{RED}" fill-opacity=".30" stroke="{RED}" stroke-width="2.4"/>'
            f'<path d="{tube_path()}" fill="{RED}"/>'
            + ticks("#fff",side=1,s0=22,step=10,length=.4) + murphy("#fff") + connector(RED) + pilot(RED,RED,2.6))
def g_blue():
    g="#5E7684"
    return (f'<path d="{tube_path()}" fill="#DCEBF3" stroke="{g}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="{cuff_path()}" fill="#BFDCEB" fill-opacity=".75" stroke="{g}" stroke-width="2.2"/>'
            f'<path d="{side_line(-6,4,ett.LEN-16)}" stroke="#2A6FB0" stroke-width="3" fill="none"/>'
            + ticks(INK,side=1,s0=22,step=10,length=.4) + murphy("#fff") + connector("#fff",g,2.2,flange=RED)
            + pilot(RED,g,2.6))
def g_white(): return build.v1(RED)
SP='<g stroke="{c}" stroke-linecap="round" fill="none"><path d="M-22,92 H0" stroke-width="7"/><path d="M-36,116 H-4" stroke-width="7"/><path d="M-22,140 H-2" stroke-width="7"/></g>'
def lt(gs="red",tc=INK,x0=72,slant=False,w=24,bg=None,speed="#E10600",h=110,weight=600,nsy=False,tw=None):
    set_w(w)
    g={"red":g_red,"blue":g_blue,"white":g_white}[gs]()
    fs=162/0.695
    gl=f'<g transform="translate(16,196) scale(1.05) translate(0,-196)"><g transform="translate(0,196) skewX(-10) translate(0,-196)">{SP.format(c=speed)}{g}</g></g>'
    tr=' transform="translate(0,196) skewX(-10) translate(0,-196)"' if slant else ''
    Wd=x0+fs*3.62+30
    t=f'<g{tr}><text x="{x0}" y="196" font-family="Urbanist" font-weight="{weight}" font-size="{fs:.1f}" letter-spacing="-1" fill="{tc}">vedilikle</text></g>'
    b=f'<rect x="-50" y="-50" width="{Wd+90}" height="290" rx="22" fill="{bg}"/>' if bg else ''
    n=f'<text x="{Wd+28}" y="-14" text-anchor="end" font-family="Urbanist" font-weight="500" font-size="28" letter-spacing="3" fill="#fff" fill-opacity=".8">NSY</text>' if nsy else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-50 -50 {Wd+90} 290" height="{h}">{b}{gl}{t}{n}</svg>'
