import json, math
S=json.load(open('shapes.json'))
W,H=1000,1060; CX,CY=500,580; RG=320           # raio do escudo do Grêmio
BLUE='#0B7FC4'; RED='#E10A17'; BLK='#141414'; GOLD='#F2B632'
def P(pts): return 'M'+' L'.join(f'{CX+x*RG:.1f},{CY+y*RG:.1f}' for x,y in pts)+' Z'
lens=''
for p in S['lens']:
    cy=sum(y for _,y in p)/len(p)
    lens+=f'<path d="{P(p)}" fill="{BLUE if cy<0 else RED}"/>'
band=f'<path d="{P(S["band"][0])}" fill="{BLK}"/>'
def star(cx,cy,r,fill,rot=-90):
    pts=[]
    for k in range(10):
        a=math.radians(rot+k*36); rr=r if k%2==0 else r*0.40
        pts.append(f'{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'
R1=RG+84   # anel externo
TR=RG+22   # raio do texto (base, em cima)
TB=RG+60   # raio do texto (base, embaixo)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
 <path id="top" d="M {CX+TR*math.cos(math.radians(155)):.1f},{CY+TR*math.sin(math.radians(155)):.1f} A {TR},{TR} 0 1 1 {CX+TR*math.cos(math.radians(25)):.1f},{CY+TR*math.sin(math.radians(25)):.1f}"/>
 <path id="bot" d="M {CX-TB},{CY} A {TB},{TB} 0 0 0 {CX+TB},{CY}"/>
</defs>
<rect width="100%" height="100%" fill="white"/>
<!-- anel com letreiro -->
<circle cx="{CX}" cy="{CY}" r="{R1}" fill="{BLK}"/>
<circle cx="{CX}" cy="{CY}" r="{R1-14}" fill="white"/>
<circle cx="{CX}" cy="{CY}" r="{R1-20}" fill="none" stroke="{BLK}" stroke-width="0"/>
<g font-family="Inter" font-weight="900" font-size="54" letter-spacing="5">
 <text text-anchor="middle"><textPath href="#top" startOffset="50%"><tspan fill="{BLUE}">GRÊMIO</tspan><tspan fill="{BLK}" font-size="40" dy="-4"> ★ </tspan><tspan fill="{RED}" dy="4">INTERNACIONAL</tspan></textPath></text>
</g>
<g font-family="Inter" font-weight="900" font-size="46" letter-spacing="12">
 <text text-anchor="middle" fill="{BLK}"><textPath href="#bot" startOffset="50%">PORTO ALEGRE</textPath></text>
</g>
{star(CX-(RG+36)*math.cos(math.radians(35)), CY+(RG+36)*math.sin(math.radians(35)), 17, BLUE)}
{star(CX+(RG+36)*math.cos(math.radians(35)), CY+(RG+36)*math.sin(math.radians(35)), 17, RED)}
<!-- escudo interno -->
<circle cx="{CX}" cy="{CY}" r="{RG}" fill="{BLK}"/>
<circle cx="{CX}" cy="{CY}" r="{RG*0.956}" fill="white"/>
{lens}{band}
<circle cx="{CX}" cy="{CY}" r="{RG*0.921}" fill="none" stroke="white" stroke-width="{RG*0.07}"/>
<g font-family="Inter" font-weight="900" text-anchor="middle">
 <text x="{CX}" y="{CY+45}" font-size="126" fill="white" letter-spacing="3">GRENAL</text>
 <text x="{CX}" y="{CY-RG*0.40}" font-size="58" fill="{BLK}" font-family="Inter Display" font-weight="800">1903</text>
 <text x="{CX}" y="{CY+RG*0.40+42}" font-size="58" fill="{BLK}" font-family="Inter Display" font-weight="800">1909</text>
</g>
<!-- estrelas -->
{star(CX-140,CY-R1-38,38,'#9C7A4E')}{star(CX,CY-R1-62,44,'#A9A9A9')}{star(CX+140,CY-R1-38,38,GOLD)}
</svg>'''
open('grenal_v3.svg','w').write(svg)
