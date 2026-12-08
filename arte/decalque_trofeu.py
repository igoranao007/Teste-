"""Troféu Suruga Bank decalcado da foto (coordenadas da foto 275x581), estilo limpo da 1ª versão.
uso: decalque.py saida.svg [contorno]   ('contorno' = só as linhas em vermelho, para conferir sobre a foto)"""
import sys
MODO_CONTORNO = len(sys.argv) > 2

def curva(pts, t=.5):
    """Catmull-Rom -> Bézier passando exatamente pelos pontos (trecho aberto, sem o M)."""
    out = []
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) * t / 3, p1[1] + (p2[1] - p0[1]) * t / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * t / 3, p2[1] - (p3[1] - p1[1]) * t / 3)
        out.append(f'C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]},{p2[1]}')
    return ' '.join(out)

def caminho(*trechos, fechar=True):
    """junta trechos suaves; onde um trecho encontra o outro vira quina"""
    d = f'M{trechos[0][0][0]},{trechos[0][0][1]} '
    for tr in trechos:
        d += curva(tr) + ' '
    return d + ('Z' if fechar else '')

CONT = '#151515'
P = dict(base='#dcdcdc', sombra='#c4c4c4', escuro='#a9a9a9', fundo='#9c9c9c', claro='#efefef')
O = dict(base='#f8e7a0', sombra='#ead27a', claro='#fffbe8', texto='#e9c24a', linha='#7a5a00')

defs, corpo = [], []
n = [0]
def forma(d, cor, det='', w=2.2, cont=True):
    n[0] += 1; i = f'f{n[0]}'
    defs.append(f'<path id="{i}" d="{d}"/><clipPath id="c{i}"><path d="{d}"/></clipPath>')
    if MODO_CONTORNO:
        corpo.append(f'<use href="#{i}" fill="none" stroke="#e00000" stroke-width=".6"/>'); return
    corpo.append(f'<use href="#{i}" fill="{cor}"/>')
    if det: corpo.append(f'<g clip-path="url(#c{i})">{det}</g>')
    if cont: corpo.append(f'<use href="#{i}" fill="none" stroke="{CONT}" stroke-width="{w}"/>')
def solto(s):
    if not MODO_CONTORNO: corpo.append(s)
def area(d, cor, op=1): return f'<path d="{d}" fill="{cor}" opacity="{op}"/>'
def risco(d, cor='#fff', w=2, op=.75): return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{w}" opacity="{op}"/>'

# ================= PÉ PRETO =================
forma(caminho([(38,522),(34,530),(33,537),(40,546),(70,553),(150,557),(230,553),(262,546),(272,537),(270,529),(265,522)],
              [(265,522),(210,530),(150,533),(90,530),(38,522)]), '#4a4a4a',
      risco('M44,545 C80,553 150,556 200,553', '#8c8c8c', 2, .8) + area('M215,520 L280,520 L280,560 L215,560 Z', '#363636'))

# ================= CONE DA BASE =================
CONE = caminho([(68,411),(110,417),(150,419),(190,417),(234,411)],
               [(234,411),(242,428),(250,452),(257,481),(262,510),(264,524)],
               [(264,524),(210,530),(150,532),(90,530),(38,524)],
               [(38,524),(40,508),(45,480),(53,452),(61,428),(68,411)])
forma(CONE, P['base'],
      area('M205,405 L280,405 L280,540 L240,540 C236,490 222,440 205,405 Z', P['sombra']) +
      area('M38,512 C90,522 210,522 264,512 L270,540 L30,540 Z', P['sombra']) +
      risco('M60,440 C53,470 48,495 45,515', '#fff', 4, .8) +
      risco('M74,445 C69,468 66,488 64,505', '#fff', 1.8, .6) +
      risco('M236,450 C240,470 243,488 245,505', '#fff', 1.6, .5))
solto(risco('M40,512 C90,522 210,522 262,512', CONT, 1.1, 1))

# colar (degrau) e tampa
forma(caminho([(72,405),(110,399),(150,397),(190,399),(230,405)],
              [(230,405),(233,411)], [(233,411),(190,417),(150,419),(110,417),(68,411)], [(68,411),(72,405)]),
      P['escuro'], area('M180,395 L240,395 L240,420 L180,420 Z', P['fundo']), w=1.8)
forma(caminho([(90,402),(95,391),(110,386),(150,384),(190,386),(205,391),(212,402)],
              [(212,402),(150,409),(90,402)]), P['base'],
      area('M175,380 L215,380 L215,410 L182,410 Z', P['sombra']) + risco('M100,397 L106,389', '#fff', 1.8, .85) +
      risco('M114,387 C130,385 145,385 160,385', '#fff', 1.4, .7), w=1.8)

# escrita, emblema e textos
if not MODO_CONTORNO:
    solto('<path id="arco" d="M93,431 Q151,442 209,431" fill="none"/>')
    solto(f'<text font-family="DejaVu Sans" font-weight="bold" font-size="17" fill="{O["texto"]}" stroke="{O["linha"]}" '
          f'stroke-width=".7" paint-order="stroke"><textPath href="#arco" textLength="116" lengthAdjust="spacingAndGlyphs">CHAMPIONS</textPath></text>')
    CHAMA = 'M179,443 C168,449 158,457 157,467 C156,477 162,483 170,482 C178,481 184,475 183,468 C182,462 177,459 175,455 C173,451 175,447 179,443 Z'
    solto('<g transform="translate(-17,0)">')
    solto(f'<path d="{CHAMA}" fill="{O["texto"]}" stroke="{O["linha"]}" stroke-width=".9"/>')
    solto(risco('M176,449 C170,455 168,462 172,467', O['claro'], 1.3, .9))
    solto(f'<circle cx="165.5" cy="473" r="6.3" fill="{O["claro"]}" stroke="{O["linha"]}" stroke-width=".9"/>'
          f'<path d="M165.5,470.3 l2.5,1.8 -1,2.9 -3,0 -1,-2.9 Z" fill="{O["linha"]}"/>')
    solto('</g>')
    solto('<path id="arco2" d="M99,487 Q151,495 203,487" fill="none"/>')
    solto(f'<text font-family="DejaVu Sans" font-weight="bold" font-size="7" fill="{O["texto"]}" stroke="{O["linha"]}" '
          f'stroke-width=".35" paint-order="stroke"><textPath href="#arco2" textLength="104" lengthAdjust="spacingAndGlyphs">SURUGA bank Championship</textPath></text>')
    for y, x0, x1 in ((496, 107, 195), (502, 117, 185), (508, 129, 173)):
        solto(risco(f'M{x0},{y} Q{(x0+x1)/2},{y+4} {x1},{y}', '#9a9a9a', 1.3, .9))

# ================= FITA PRATA TORCIDA =================
FITA = caminho([(86,153),(110,148),(130,145),(150,142),(172,140),(193,138)],
               [(193,138),(178,150),(165,162),(152,178),(142,193),(135,208),(129,225),(126,245),(125,265),(126,285),
                (128,305),(132,330),(139,352),(147,372),(156,392),(160,398)],
               [(160,398),(124,398)],
               [(124,398),(110,384),(100,368),(92,345),(86,318),(83,290),(82,260),(82,230),(83,200),(84,175),(86,153)])
VERSO = caminho([(112,147),(130,145),(150,142),(172,140),(193,138)],
                [(193,138),(178,150),(165,162),(152,178),(142,193),(135,208),(129,225),(126,245),(125,265),(125,278)],
                [(125,278),(110,281),(92,277)],
                [(92,277),(91,258),(95,236),(100,212),(105,188),(109,166),(112,147)])
forma(FITA, P['base'],
      f'<path d="{VERSO}" fill="#adadad"/>' +
      risco('M186,142 C168,154 152,170 140,190', '#bdbdbd', 1.6, .9) +
      risco("M131,232 C128,250 127,262 127,274", "#8a8a8a", 1.8, .9) +
      area('M120,282 C124,320 136,360 160,400 L175,400 L175,280 Z', P['sombra']) +
      risco('M89,175 C87,195 86,215 87,232', '#fff', 2.4, .85) +
      risco('M92,292 C94,325 102,352 116,380', '#fff', 3, .8) +
      risco('M104,300 C106,325 112,345 122,364', '#fff', 1.4, .6))
solto(f'<path d="M112,147 C109,166 105,188 100,212 C95,236 91,258 92,277 C110,281 118,280 125,278" fill="none" stroke="{CONT}" stroke-width="1.3"/>')

# ================= LÂMINA DOURADA =================
LAM = caminho([(112,193),(125,196),(138,203),(150,211),(161,221),(171,236),(179,252),(185,270),(189,290),(190,310),
               (188,330),(183,350),(175,368),(165,383),(152,395),(145,399)],
              [(145,399),(116,399)],
              [(116,399),(126,388),(136,375),(145,360),(151,343),(155,325),(157,305),(156,285),(153,265),(148,247),
               (141,231),(132,216),(122,203),(112,193)])
forma(LAM, O['base'],
      area('M175,225 C188,255 194,295 190,335 C186,365 172,388 150,402 L210,402 L210,220 Z', O['sombra']) +
      risco('M140,214 C153,232 161,256 163,282', O['claro'], 2.6, .95) +
      risco('M164,300 C164,325 159,345 150,362', O['claro'], 1.6, .9))
solto('<ellipse cx="142" cy="399" rx="24" ry="3.2" fill="#000" opacity=".18"/>')

# ===== conversão: foto nova (615x1181, mais nítida) -> coordenadas do desenho =====
def T(pts): return [(round(x * .475 + 5.1, 1), round(y * .475 + 15.4, 1)) for x, y in pts]

# ================= HASTE (decalcada da foto nova) =================
def gomo(x0, x1, y0, y1, bojo=0, x0b=None, x1b=None, frisos=()):
    x0b = x0 if x0b is None else x0b; x1b = x1 if x1b is None else x1b
    d = (f'M{x0},{y0} C{x0-bojo},{y0+(y1-y0)*.3:.1f} {x0b-bojo},{y0+(y1-y0)*.7:.1f} {x0b},{y1} L{x1b},{y1} '
         f'C{x1b+bojo},{y0+(y1-y0)*.7:.1f} {x1+bojo},{y0+(y1-y0)*.3:.1f} {x1},{y0} Z')
    w = x1 - x0
    det = (area(f'M{x0+w*.62:.1f},{y0-3} L{x1+bojo+3},{y0-3} L{x1+bojo+3},{y1+3} L{x0+w*.62:.1f},{y1+3} Z', P['sombra']) +
           risco(f'M{x0+w*.22:.1f},{y0+1.2} L{x0b+(x1b-x0b)*.22:.1f},{y1-1.2}', '#fff', 1.6, .85) +
           ''.join(risco(f'M{x0-5},{fy} L{x1+5},{fy}', '#9a9a9a', .9, 1) for fy in frisos))
    forma(d, P['base'], det, w=1.5)
gomo(138, 166.6, 131.8, 137.5)                                     # anel do pé
gomo(141.9, 162.8, 115.2, 131.8, frisos=(120.5, 125, 128.6))       # coluna com frisos
gomo(137, 165.6, 110.4, 115.2, x0b=141.9, x1b=160.9)               # afunilamento
gomo(130.5, 171.8, 100.9, 110.4, bojo=2.5)                         # colar largo
gomo(140.5, 159.5, 94.5, 100.9, x0b=143, x1b=157)                  # pescoço embaixo da tigela

# ================= TIGELA (decalcada da foto nova) =================
TOPO = T([(42,66),(60,52),(100,44),(160,40),(230,38),(304,37),(380,38),(450,40),(510,44),(550,50),(570,60)])
FUNDO = T([(570,60),(565,72),(540,100),(505,125),(460,145),(410,160),(360,170),(335,174),(304,175),(280,174),
           (250,170),(200,158),(150,142),(105,122),(70,98),(50,80),(42,66)])
forma(caminho(TOPO, FUNDO), P['base'],
      area(caminho(T([(330,150),(420,140),(500,110),(560,65),(600,60),(600,190),(320,190)]), fechar=True), P['sombra']) +
      risco(caminho(T([(70,100),(110,126),(160,146),(215,160)]), fechar=False), '#fff', 2.6, .85) +
      risco(caminho(T([(470,148),(520,120),(552,90)]), fechar=False), '#fff', 1.4, .7))
BOCA_FUNDO = T([(553,58),(530,86),(490,108),(440,126),(380,138),(304,142),(230,138),(170,126),(120,108),(80,86),(57,62)])
BOCA_TOPO = T([(57,62),(100,52),(160,47),(230,45),(304,44),(380,45),(450,47),(510,52),(553,58)])
forma(caminho(BOCA_TOPO, BOCA_FUNDO), '#cfcfcf',
      area(caminho(T([(62,64),(120,60),(200,62),(285,80),(280,120),(220,124),(150,112),(100,92)]), fechar=True), P['escuro']) +
      area(caminho(T([(548,60),(500,60),(420,64),(360,82),(372,118),(430,118),(490,100),(530,80)]), fechar=True), P['escuro']) +
      area(caminho(T([(90,70),(150,66),(215,70),(150,90)]), fechar=True), P['fundo']) +
      area(caminho(T([(520,64),(470,66),(420,72),(470,86)]), fechar=True), P['fundo']) +
      risco(caminho(T([(120,58),(200,52),(260,50)]), fechar=False), '#fff', 1.4, .8), w=1.4)
# medalhão levantado no centro da tigela
MX, MY = T([(304, 118)])[0]
solto(f'<ellipse cx="{MX}" cy="{MY + 2.2}" rx="24.5" ry="7" fill="#000" opacity=".15"/>')
solto(f'<ellipse cx="{MX}" cy="{MY}" rx="23" ry="11.5" fill="{P["base"]}" stroke="{CONT}" stroke-width="1.4"/>')
solto(f'<path d="M{MX-23},{MY} A23,11.5 0 0 0 {MX+23},{MY} L{MX+23},{MY+2} A23,11.5 0 0 1 {MX-23},{MY+2} Z" fill="{P["sombra"]}" stroke="{CONT}" stroke-width="1.1"/>')
solto(f'<ellipse cx="{MX}" cy="{MY - .6}" rx="17" ry="8" fill="{O["texto"]}" stroke="{O["linha"]}" stroke-width="1"/>')
solto(f'<g transform="translate({MX-6},{MY-7.4}) scale(.36)">'
      f'<path d="M22,0 C11,6 3,14 3,24 C3,33 9,39 17,40 C25,40 30,34 29,27 C28,22 24,20 22,17 C20,12 21,6 22,0 Z" fill="{O["claro"]}" stroke="{O["linha"]}" stroke-width="1.6"/>'
      f'<circle cx="15" cy="30" r="7" fill="#fff" stroke="{O["linha"]}" stroke-width="1.6"/></g>')
solto(risco(f'M{MX-15},{MY-5} C{MX-9},{MY-8} {MX-2},{MY-9} {MX+4},{MY-9}', '#fff', 1.2, .8))
# brilho da borda fina
solto(risco(caminho(T([(110,44),(200,40),(300,39)]), fechar=False), '#fff', 1.4, .9))

svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="16 22 266 540" width="1064" height="2160">'
       '<defs>' + ''.join(defs) + '</defs><g stroke-linejoin="round" stroke-linecap="round">' + '\n'.join(corpo) + '</g></svg>')
open(sys.argv[1], 'w').write(svg)
