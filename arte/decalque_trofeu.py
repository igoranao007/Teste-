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
    solto('<path id="arco" d="M106,429 Q166,441 226,429" fill="none"/>')
    solto(f'<text font-family="DejaVu Sans" font-weight="bold" font-size="17" fill="{O["texto"]}" stroke="{O["linha"]}" '
          f'stroke-width=".7" paint-order="stroke"><textPath href="#arco" textLength="116" lengthAdjust="spacingAndGlyphs">CHAMPIONS</textPath></text>')
    CHAMA = 'M179,443 C168,449 158,457 157,467 C156,477 162,483 170,482 C178,481 184,475 183,468 C182,462 177,459 175,455 C173,451 175,447 179,443 Z'
    solto(f'<path d="{CHAMA}" fill="{O["texto"]}" stroke="{O["linha"]}" stroke-width=".9"/>')
    solto(risco('M176,449 C170,455 168,462 172,467', O['claro'], 1.3, .9))
    solto(f'<circle cx="165.5" cy="473" r="6.3" fill="{O["claro"]}" stroke="{O["linha"]}" stroke-width=".9"/>'
          f'<path d="M165.5,470.3 l2.5,1.8 -1,2.9 -3,0 -1,-2.9 Z" fill="{O["linha"]}"/>')
    solto('<path id="arco2" d="M104,487 Q158,495 212,487" fill="none"/>')
    solto(f'<text font-family="DejaVu Sans" font-weight="bold" font-size="7" fill="{O["texto"]}" stroke="{O["linha"]}" '
          f'stroke-width=".35" paint-order="stroke"><textPath href="#arco2" textLength="104" lengthAdjust="spacingAndGlyphs">SURUGA bank Championship</textPath></text>')
    for y, x0, x1 in ((496, 118, 206), (502, 128, 200), (508, 140, 192)):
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

# ================= HASTE =================
def gomo(x0, x1, y0, y1, bojo=0):
    d = (f'M{x0},{y0} C{x0-bojo},{y0+(y1-y0)*.3:.1f} {x0-bojo},{y0+(y1-y0)*.7:.1f} {x0},{y1} L{x1},{y1} '
         f'C{x1+bojo},{y0+(y1-y0)*.7:.1f} {x1+bojo},{y0+(y1-y0)*.3:.1f} {x1},{y0} Z')
    w = x1 - x0
    forma(d, P['base'], area(f'M{x0+w*.62:.1f},{y0-3} L{x1+bojo+3},{y0-3} L{x1+bojo+3},{y1+3} L{x0+w*.62:.1f},{y1+3} Z', P['sombra']) +
          risco(f'M{x0+w*.22:.1f},{y0+1.5} L{x0+w*.22:.1f},{y1-1.5}', '#fff', 1.6, .85), w=1.5)
gomo(134, 161, 133, 140)
gomo(137, 158, 127, 133)
gomo(134, 161, 121, 127)
gomo(136, 160, 113, 121)
gomo(131, 161, 99, 114, bojo=4)

# ================= TIGELA =================
FORA = caminho([(23,43),(30,34),(45,26),(65,19),(90,14),(120,12),(150,11),(180,12),(210,14),(235,19),(255,26),(270,34),(276,42)],
               [(276,42),(272,50),(260,62),(245,72),(228,80),(210,87),(190,93),(172,98),(160,100),(136,100),(122,98),
                (100,93),(80,87),(60,77),(42,63),(28,52),(23,43)])
forma(FORA, P['base'],
      area('M190,60 L285,30 L285,105 L160,105 Z', '#e8edf2') +
      area('M150,104 C190,100 235,85 262,62 L285,60 L285,105 Z', P['sombra']) +
      risco('M34,58 C50,72 70,83 92,90', '#fff', 2.8, .85) +
      risco('M232,74 C248,66 260,56 268,46', '#fff', 1.6, .7))
DENTRO = caminho([(32,43),(45,32),(65,24),(90,19),(120,16),(150,15),(180,16),(210,19),(235,24),(255,31),(266,40)],
                 [(266,40),(262,46),(250,56),(232,67),(212,77),(190,84),(165,88),(150,89),(130,88),(108,84),(85,77),
                  (62,66),(45,56),(35,48),(32,43)])
forma(DENTRO, P['escuro'],
      area('M30,45 C70,34 110,32 150,32 C200,32 240,36 270,44 L270,10 L30,10 Z', P['fundo']) +
      area('M50,40 C60,31 80,26 96,26 L94,52 C78,52 62,48 50,40 Z', '#c9c9c9') +
      area('M200,34 C228,36 250,40 264,45 C254,56 236,64 212,70 Z', '#c4c4c4') +
      risco('M66,62 C90,76 120,84 150,86', '#c4c4c4', 2.2, .9), w=1.4)
# placa e medalhão
forma(caminho([(107,36),(130,33),(160,33),(186,38)], [(186,38),(183,81)], [(183,81),(150,83),(113,82)], [(113,82),(107,36)]),
      '#f4f4f4', area('M168,30 L190,30 L190,86 L166,86 Z', '#e2e2e2'), w=1.4)
solto(f'<ellipse cx="150" cy="65" rx="14" ry="10" fill="{O["texto"]}" stroke="{O["linha"]}" stroke-width="1.1"/>'
      f'<ellipse cx="150" cy="65" rx="10.5" ry="7.3" fill="{O["sombra"]}" stroke="{O["claro"]}" stroke-width=".9"/>'
      f'<path d="M154,58.5 C149,60.5 146.5,63.5 147,66.5 C147.5,69.5 151,70.5 153.5,69.5 C150.5,68.5 149.5,65.5 151,63.5 C152,61.5 153.5,60.5 154,58.5 Z" fill="{O["claro"]}"/>'
      f'<circle cx="150" cy="67.5" r="2" fill="#fff"/>')
# lábio da borda (por cima)
solto(f'<path d="{FORA.split(" C", 1)[0]} {curva([(23,43),(30,34),(45,26),(65,19),(90,14),(120,12),(150,11),(180,12),(210,14),(235,19),(255,26),(270,34),(276,42)])}" '
      f'fill="none" stroke="#fff" stroke-width="1.2" opacity="0" />')
solto(risco('M60,22 C90,15 120,13 150,13', '#fff', 1.4, .9))

svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="16 4 266 558" width="1064" height="2232">'
       '<defs>' + ''.join(defs) + '</defs><g stroke-linejoin="round" stroke-linecap="round">' + '\n'.join(corpo) + '</g></svg>')
open(sys.argv[1], 'w').write(svg)
