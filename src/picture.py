import math, random
from content import *
from html import escape
from pathlib import Path
W,PW,GUT,ROW,VG=2520,540,70,30,22
ph=lambda g:66+ROW*len(g[1])+10
def cols(b):
    c=[[],[]];h=[0,0]
    for g in b["groups"]:
        i=0 if h[0]<=h[1] else 1; c[i].append(g); h[i]+=ph(g)+VG
    return c,max(h)-VG
B={b["key"]:b for b in TREE}; L={k:cols(B[k]) for k in B}
toph=max(L["p"][1],L["t"][1]); both=max(L["e"][1],L["l"][1])
TOP=190; BAND=330; MID=TOP+toph+BAND/2; H=int(TOP+toph+BAND+both+110)
def build(dark):
    ci=0 if dark else 1
    bg,card,fg,mut,hubbg=("#090d1a","#111729","#eef1fb","#9aa3c0","#0f1526") if dark else ("#ffffff","#ffffff","#14161f","#565d72","#f4f5fb")
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Avenir Next, Helvetica Neue, Arial, sans-serif">',f'<rect width="{W}" height="{H}" fill="{bg}"/>','<defs>']
    for k,c in COLORS.items():
        o.append(f'<radialGradient id="g{k}"><stop offset="0" stop-color="{c[ci]}" stop-opacity="{.17 if dark else .08}"/><stop offset="1" stop-color="{c[ci]}" stop-opacity="0"/></radialGradient>')
    o.append('</defs>')
    for k,x,y in (("p",.22,.24),("t",.78,.24),("e",.22,.72),("l",.78,.72)):
        o.append(f'<ellipse cx="{W*x}" cy="{H*y}" rx="760" ry="640" fill="url(#g{k})"/>')
    if dark:
        random.seed(7)
        for _ in range(420):
            o.append(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(0,H):.0f}" r="{random.choice([.8,1,1.4,2])}" fill="#fff" opacity="{random.uniform(.08,.4):.2f}"/>')
    o.append(f'<text x="{W/2}" y="86" text-anchor="middle" font-size="58" font-weight="700" fill="{fg}" letter-spacing="1">CYBERSECURITY MIND MAP</text>')
    o.append(f'<text x="{W/2}" y="128" text-anchor="middle" font-size="23" fill="{mut}">Principles · Threats · Indian Law · Ethics and Case Studies</text>')
    o.append(f'<text x="{W/2}" y="{H-36}" text-anchor="middle" font-size="18" fill="{mut}">Legal position as understood in {AS_OF}. A study aid, not legal advice: verify provisions against the Gazette of India.</text>')
    def path(d,c,w,op=1,dash=""):
        o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{op}" stroke-linecap="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def icon(name,x,y,c,s=1.0):
        o.append(f'<path transform="translate({x-12*s},{y-12*s}) scale({s})" d="{ICONS[name]}" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    cx=W/2
    for k,left,top in (("p",40,True),("t",W-40-2*PW-GUT,True),("e",40,False),("l",W-40-2*PW-GUT,False)):
        c=COLORS[k][ci]; sx=left+PW+GUT/2; py=MID-78 if top else MID+78
        ex=cx+(-118 if left<cx else 118); ey=MID+(-52 if top else 52)
        d=f"M{ex},{ey} C{(ex+sx)/2},{ey} {(ex+sx)/2},{py} {sx+(210 if left<cx else -210)},{py}"
        if dark: path(d,c,18,.14)
        path(d,c,6); path(d,"#fff" if dark else bg,1.5,.7,"2 14")
        heads=[]; panels=[]
        for i,col in enumerate(L[k][0]):
            x=left+i*(PW+GUT); y=None
            y=MID-BAND/2 if top else MID+BAND/2
            for g in (list(reversed(col)) if top else col):
                h=ph(g); gy=y-h if top else y
                panels.append((g,x,gy,h,i)); heads.append(gy+34)
                y=y-h-VG if top else y+h+VG
        far=min(heads) if top else max(heads)
        path(f"M{sx},{py} L{sx},{far}",c,3,.85)
        for g,x,gy,h,i in panels:
            name,leaves=g; ax=x+PW if i==0 else x
            path(f"M{sx},{gy+34} L{ax},{gy+34}",c,3,.85)
            o.append(f'<circle cx="{sx}" cy="{gy+34}" r="6" fill="{bg}" stroke="{c}" stroke-width="3"/>')
            o.append(f'<rect x="{x}" y="{gy}" width="{PW}" height="{h}" rx="20" fill="{card}" fill-opacity="{.92 if dark else 1}" stroke="{c}" stroke-opacity=".55" stroke-width="2"/>')
            o.append(f'<circle cx="{x+40}" cy="{gy+34}" r="23" fill="{c}" fill-opacity=".16"/>'); icon(name,x+40,gy+34,c,1.15)
            o.append(f'<text x="{x+76}" y="{gy+42}" font-size="23" font-weight="700" fill="{c}">{escape(name)}</text>')
            path(f"M{x+22},{gy+63} L{x+PW-22},{gy+63}",c,1,.3)
            for n,(label,_) in enumerate(leaves):
                ly=gy+66+ROW*n+ROW/2
                o.append(f'<path d="M{x+32},{ly-5}l5,5-5,5-5-5z" fill="{c}"/><text x="{x+50}" y="{ly+6}" font-size="18" fill="{fg}">{escape(label)}</text>')
        o.append(f'<rect x="{sx-210}" y="{py-36}" width="420" height="72" rx="36" fill="{c}"/>')
        o.append(f'<text x="{sx}" y="{py+10}" text-anchor="middle" font-size="29" font-weight="700" fill="{bg}">{escape(B[k]["name"])}</text>')
    # hub: orbit rings and shield
    for r,k,dash in ((150,"p","90 40"),(168,"e","6 16")):
        o.append(f'<circle cx="{cx}" cy="{MID}" r="{r}" fill="none" stroke="{COLORS[k][ci]}" stroke-width="3" stroke-dasharray="{dash}" opacity=".6"/>')
    o.append(f'<circle cx="{cx}" cy="{MID}" r="132" fill="{hubbg}" stroke="{COLORS["l"][ci]}" stroke-width="3"/>')
    o.append(f'<path transform="translate({cx},{MID-44})" d="M0,-58L48,-40V-2C48,32 24,54 0,66C-24,54-48,32-48,-2V-40Z" fill="{COLORS["p"][ci]}" fill-opacity=".14" stroke="{COLORS["p"][ci]}" stroke-width="4"/>')
    icon("Cryptography",cx,MID-46,COLORS["p"][ci],2.4)
    for i,t in enumerate(["CYBER","SECURITY"]):
        o.append(f'<text x="{cx}" y="{MID+55+i*34}" text-anchor="middle" font-size="31" font-weight="700" letter-spacing="3" fill="{fg}">{t}</text>')
    o.append('</svg>'); return "".join(o)
OUT=Path(__file__).resolve().parent.parent
(OUT/"cybersecurity-mindmap.svg").write_text(build(True),encoding="utf-8")
(OUT/"print.svg").write_text(build(False),encoding="utf-8")
print(W,H)
