import sys; sys.path.insert(0,'araclar/logo')
from build import *
CX,CY=51,98.9   # tüp gövdesinin (konnektör+kaf) eksen merkezi
SC=0.30
def fg108():
    sp=SPEED.format(c="#fff",o=.85)
    g=v1(RED)
    # pilot balon siyah (hat beyaz kalır)
    BLACK=False
    if BLACK: g=g.replace('<ellipse cx="32" cy="10" rx="10" ry="13" fill="#fff"','<ellipse cx="32" cy="10" rx="10" ry="13" fill="#1C1C1E"').replace('<rect x="29" y="22" width="6" height="6" rx="1" fill="#fff"','<rect x="29" y="22" width="6" height="6" rx="1" fill="#1C1C1E"')
    return (f'<g transform="translate(54,54) scale({SC}) translate({-CX},{-CY})">'
            f'<g transform="translate(0,196) skewX(-10) translate(0,-196)">{sp}{g}</g></g>')
def icon2(size,shape="circle"):
    clip={'circle':'<circle cx="54" cy="54" r="36"/>','squircle':'<rect x="18" y="18" width="72" height="72" rx="17"/>'}[shape]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="18 18 72 72" width="{size}" height="{size}">'
            f'<defs><clipPath id="m{shape}{size}">{clip}</clipPath></defs><g clip-path="url(#m{shape}{size})">'
            f'<rect width="108" height="108" fill="{RED}"/>{fg108()}</g></svg>')
def adaptive_fg_svg():
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 108" width="432" height="432">{fg108()}</svg>'
