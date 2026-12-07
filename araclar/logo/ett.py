import math
RED="#E10600"
def bez(p0,p1,p2,t):
    return ((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1])
def centerline(n=160):
    pts=[]
    # straight part y 60..118, then quad curve to tip
    for i in range(n+1):
        pts.append(bez((32,62),(16,150),(52,194),i/n))
    return pts
def tangents(pts):
    T=[]
    for i in range(len(pts)):
        a=pts[max(i-1,0)];b=pts[min(i+1,len(pts)-1)]
        dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy) or 1
        T.append((dx/L,dy/L))
    return T
def arclen(pts):
    s=[0]
    for i in range(1,len(pts)):
        s.append(s[-1]+math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]))
    return s
P=centerline();TT=tangents(P);S=arclen(P);LEN=S[-1]
W=24
def at(s):
    for i in range(1,len(S)):
        if S[i]>=s:
            return P[i],TT[i]
    return P[-1],TT[-1]
def poly(pts):
    return "M"+" L".join(f"{x:.2f},{y:.2f}" for x,y in pts)+" Z"
def tube_path(w=None,bevel=True):
    w=w or W
    L=[];R=[]
    for (x,y),(tx,ty),s in zip(P,TT,S):
        nx,ny=-ty,tx
        L.append((x+nx*w/2,y+ny*w/2)); R.append((x-nx*w/2,y-ny*w/2))
    if bevel:
        # cut: R side (left visually) is long, L side shorter
        cut=w*0.85
        L=[p for p,s in zip(L,S) if s<=LEN-cut]
    return poly(L+R[::-1])
def side_line(off,s0,s1):
    pts=[]
    for (x,y),(tx,ty),s in zip(P,TT,S):
        if s0<=s<=s1:
            nx,ny=-ty,tx; pts.append((x+nx*off,y+ny*off))
    return "M"+" L".join(f"{x:.2f},{y:.2f}" for x,y in pts)
def cuff_path(bulge=13,s0=None,s1=None,w=None):
    w=w or W
    s0=s0 or LEN-80; s1=s1 or LEN-30
    L=[];R=[]
    for (x,y),(tx,ty),s in zip(P,TT,S):
        if s0<=s<=s1:
            u=(s-s0)/(s1-s0); ww=w/2+bulge*math.sin(math.pi*u)**0.8
            nx,ny=-ty,tx
            L.append((x+nx*ww,y+ny*ww)); R.append((x-nx*ww,y-ny*ww))
    return poly(L+R[::-1])
def ticks(color,n=5,s0=24,step=9,w=None,side=-1,length=0.45):
    w=w or W
    out=[]
    for k in range(n):
        (x,y),(tx,ty)=at(s0+k*step)
        nx,ny=-ty,tx
        x1,y1=x+side*nx*w/2,y+side*ny*w/2
        x2,y2=x+side*nx*(w/2-w*length*(1.6 if k==n-1 else 1)),y+side*ny*(w/2-w*length*(1.6 if k==n-1 else 1))
        out.append(f'<path d="M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f}" stroke="{color}" stroke-width="2.2"/>')
    return "".join(out)
def murphy(color):
    (x,y),(tx,ty)=at(LEN-10)
    nx,ny=-ty,tx; cx,cy=x+nx*2.5,y+ny*2.5
    ang=math.degrees(math.atan2(ty,tx))
    return f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="4.2" ry="2.6" transform="rotate({ang:.1f} {cx:.2f} {cy:.2f})" fill="{color}"/>'
def connector(fill,stroke=None,sw=0,flange=None):
    st=f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ''
    fl=flange or fill
    return (f'<path d="M17,30 H47 V50 H17 Z" fill="{fill}"{st}/>'   # 15 mm barrel
            f'<path d="M20,56 H44 L43.5,66 H20.5 Z" fill="{fill}"{st}/>'
            f'<rect x="11" y="49" width="42" height="8" rx="4" fill="{fl}"{st}/>')  # flange
PILOT_LINE="M40,90 C58,88 62,72 60,52 C59,34 53,22 44,19"
def pilot(fill,line,lw=2.2,stroke=None,sw=0):
    st=f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return (f'<path d="{PILOT_LINE}" fill="none" stroke="{line}" stroke-width="{lw}" stroke-linecap="round"/>'
            f'<g transform="rotate(-55 32 10)"><ellipse cx="32" cy="10" rx="10" ry="13" fill="{fill}"{st}/>'
            f'<rect x="29" y="22" width="6" height="6" rx="1" fill="{fill}"{st}/></g>')
