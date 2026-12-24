"""EP2 cena 2 (As duas plantas): som inteiro. uso: python tools/som_ep2_c02.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 202)"""
import sys; from somcena import *
C = Cena('c02', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota
BANC = f(4) + .35; PEGA, CORTA, GOTA = BANC + 1.5, BANC + 2.75, BANC + 4.7; CAI = GOTA + .55; CRES = CAI + .35; LEITO = f(15) + 2.1; VOLTA = f(17) + .55; RETA = e(19) - .1; MESA = f(19) + 1.3; FIM = f(25) + .5; CELA1 = e(24) + 1.5; CELA2 = e(24) + 5.4; GH = e(15) + 2.2
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.5, i=SALAO, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k))
# ── ambiente da sala (some na enfermaria e na cela)
for a, b in [(0, LEITO), (VOLTA, RETA), (MESA, CELA1), (CELA2, C.dur + .4)]: A('sala_1', a, b - a, .17, ent=.06, sai=.06); A('vibra_1', a, b - a, .035, ent=.06, sai=.06)
# ── a caneta no papel, a porta, os passos, o Gaul digitando até ouvir
P('caneta_1', .05, .75, -.2, d=1.75, sai=.05); P('papel_1', 1.72, .35); P('porta_2', 1.75, .30, .3, d=2.4, fx=eco(.4))
for i, t in enumerate(np.arange(2.05, 7.2, .56)): P('passos_1', t, .34 + .03 * (i % 2), .12 * (-1) ** i, a=[.35, 1.0, 1.65, 2.3][i % 4], d=.45, fx=af([1, .95, 1.04, .98][i % 4], eco(.35, SALA)))
A('teclado_1', 1.95, e(1) + .55 - 1.95, .22, ent=.05, sai=.05); P('pano_1', e(1) + .7, .22, d=.8); A('teclado_1', f(2) - .1, .0 + 1.0, .0); P('papel_3', e(3) + .3, .22, d=1.6); P('pano_2', f(3) + .3, .25); P('respira_1', f(3) + .25, .30, d=.9, sai=.3); P('clunk_2', BANC - .5, .10, fx=af(1.3))
# ── a planta: corta, pinga, cresce, a outra seca
P('passos_1', BANC + .15, .25, a=.35, d=.45); P('passos_1', BANC + .6, .25, a=1.0, d=.45); P('pano_1', PEGA - .5, .25, d=.8); P('corta_2', CORTA - .04, .8); P('seca_3', CORTA, .30, a=0, d=.25); P('vidro_3', GOTA - 1.0, .10, d=.5, fx=af(1.4)); P('gota_2', CAI - .02, .85, fx=eco(.5, SALA)); P('teleporte_1', CAI + .05, .20, fx=af(1.5, eco(.5)))
P('cresce_1', CRES + .1, .60, -.25, sai=.5, fx=af(1.1)); P('cresce_1', CRES + 1.3, .40, -.2, sai=.6, fx=af(1.35)); A('enxame_1', CRES, 2.9, .10, ent=.5, sai=.8, fx=af(1.5, lp(5000))); P('seca_1', CRES + .5, .16, .35, d=2.4, ent=.4, sai=.8, fx=af(1.25))         # quase não se ouve: a outra secando
P('pano_1', e(8) + .3, .16, d=.8); P('pano_2', e(10) + .1, .22); P('passos_1', e(10) + .5, .2, a=1.65, d=.45); P('respira_3', f(11) + .1, .16, d=1.3)
P('seca_1', f(13) + .5, .34, .3, d=1.4, sai=.5, fx=af(.9)); P('folha' if False else 'seca_3', f(13) + 1.5, .12, .3, d=.5)
# ── o que elas fazem de verdade: a sala desliga, o enxame puxa a vida de uma pra outra
P('luzoff_3', GH - .05, .35, d=.6); u = f(15) + .5 - GH; A('enxame_2', GH, u + .3, .42, ent=1.2, sai=.15, fx=lambda y: vari(y, np.linspace(.9, 1.45, 20))[: len(y)]); A('vibra_1', GH, u + .3, .16, ent=.6, sai=.1, fx=af(.6)); P('seca_1', GH + .8, .45, .4, d=3.6, ent=.5, sai=1); P('cresce_1', GH + 1.8, .45, -.4, sai=.6); P('desliga_1', f(15) + .5, .30, d=1.0)
# ── enfermaria: catorze bipes fora de compasso
A('sala_3', LEITO, VOLTA - LEITO, .30, ent=.05, sai=.05)
bip = lambda t, g, pan, r=1.0: P('bip_1', t, g, pan, d=.16, sai=.05, fx=af(r, eco(.35)))
def bips(a, b, g, para=None):
    for i in range(7):
        t = a + .11 * i + .05; k = 0
        while t < min(b, para(i) if para else b): bip(t, g * (1 - .08 * i), -.6 + .2 * i, .86 + .05 * i); t += .86 + .045 * i; k += 1
bips(LEITO, VOLTA - .05, .20); P('passos_1', LEITO + .3, .0)
# ── as treze linhas, uma atrás da outra; a última estica até o corte
A('sala_3', RETA, MESA - RETA, .34, ent=.02, sai=.03); bips(RETA, RETA + 2, .24, lambda i: RETA + .3 + ((i * 5) % 13) * .11)
for i in range(13): t = RETA + .3 + ((i * 5) % 13) * .11; A('reta_1', t, MESA - t, .030, a=1 + i * .2, ent=.02, sai=.04, fx=(lambda r: lambda y: vari(np.concatenate([y, y]), r)[: len(y)])(.84 + .027 * i))
P('luzoff_1', RETA + .35, .45, d=1.4, fx=eco(.5)); P('clunk_2', RETA + 1.0, .5, fx=af(.7, eco(.8))); P('lencol_1', RETA + 2.2, .40, d=1.2, ent=.1, fx=eco(.4)); P('metal_1', MESA - .02, .0)
# ── de volta: só a sala, a respiração dos dois, a mão na mesa
P('respira_2', MESA + .5, .22, -.2, d=2.2); P('pano_1', e(20) - .6, .2, d=.8); P('pano_2', e(21) + .2, .2); P('respira_1', f(21) + .1, .20, .3, d=.8, sai=.3); P('pano_1', e(22) + 1.5, .2, d=.8)
# ── a cela: concreto, a lâmpada, a colher no potinho
d = CELA2 - CELA1; A('sala_3', CELA1, d, .40, a=20, ent=.02, sai=.03, fx=lp(700)); A('vidro_luz_2', CELA1, d, .10, ent=.02, sai=.03); P('metal_3', CELA1 - .02, .26, d=1.8, sai=1, fx=af(.72, eco(.9, CELA))); P('vidro_3', CELA1 + .75, .10, .1, d=.18, fx=af(1.7, eco(.5, CELA))); P('vidro_3', CELA1 + 2.15, .13, .1, d=.18, fx=af(1.6, eco(.5, CELA))); P('gota_1', CELA1 + 1.5, .22, .5, fx=eco(1.0, CELA)); P('gota_1', CELA1 + 3.2, .18, .5, fx=af(.95, eco(1.0, CELA))); P('pano_1', CELA1 + 2.35, .2, d=.7, fx=eco(.4, CELA))
P('respira_2', e(25) - 1.7, .20, .1, d=1.6)
# ── ele pega a prancheta e anota; o risco vira o bipe
P('papel_2', FIM + .05, .40); A('caneta_2', FIM + .5, 2.9, .75, ent=.03, sai=.15); A('sala_1', C.dur - .1, .1, 0)
for k in range(4): bip(FIM + 3.0 + k * .95, .16 + .16 * k, 0, 1)
# ═══ MÚSICA ═══  ré menor, quase nada; o tema de esperança (ré maior) aparece quando a folha cresce e quebra quando ele conta dos treze
C.cama(1.9, 7.5, (38, 45), 34, .75); [nota('piano', t, 3, n, v) for t, n, v in [(2.4, 69, 52), (4.3, 70, 42), (5.7, 65, 46)]]
h = CRES - .1; C.cama(h - 3.5, 5, (38, 45), 30, .5)
for t, n, v in [(0, 74, 50), (.62, 78, 54), (1.24, 81, 58), (1.86, 86, 62), (3.1, 85, 50), (3.7, 81, 48)]: nota('piano', h + t, 3, n, v)
nota('viol', h + .8, 4.6, 74, 40); nota('viol', h + .8, 4.6, 66, 38); nota('cello', h + .4, 5.2, 50, 48); nota('cello', h + .4, 5.2, 57, 44)
q = e(9) - .2; [nota('piano', q + t, 3, n, v) for t, n, v in [(0, 74, 44), (.9, 78, 46), (1.8, 81, 50), (2.6, 86, 58)]]; q = e(10); nota('viol', q, f(10) - q + 1.0, 78, 58); nota('viol', q, f(10) - q + 1.0, 81, 54); nota('trompa', q + .2, f(10) - q + .5, 62, 52); nota('cello', q, f(10) - q + 1, 50, 60); nota('piano', q + .6, 3, 90, 50)
q = f(10) + .9; nota('piano', q + .3, 4, 62, 48); C.cama(q, f(12) + 1 - q, (38, 41), 38, .9); nota('piano', f(11) + .15, 4, 57, 54); nota('piano', f(11) + .15, 4, 45, 50); C.golpe(f(11) + .15, .20)
q = f(13) + .3; nota('violT', q, e(14) - q + 1.4, 82, 34); nota('violT', q, e(14) - q + 1.4, 81, 34); nota('piano', q + 1.1, 3, 58, 46)
C.golpe(GH, .30); n = max(4, int(u / .3)); [nota('celloS', GH + k * u / n, .2, [50, 50, 53, 50, 52, 50, 49, 50][k % 8], 40 + 62 * k / n) for k in range(n)]; nota('violT', GH + .5, u - .5, 86, 60); nota('violT', GH + .5, u - .5, 87, 56); nota('cello', GH, u, 38, 66); C.cresc(f(15) + .5, 2, .42)
C.cama(LEITO - .2, VOLTA - LEITO + .4, (38, 44), 44, 1.0); [nota('cello', LEITO + .6 + k * 1.6, 1.7, n, 58) for k, n in enumerate([57, 56, 53]) if LEITO + .6 + k * 1.6 < VOLTA]
q = f(18) - .1; nota('violT', q, 1.0, 81, 44); C.golpe(RETA + .3, .55, 4, 'gongHit_f'); C.cama(RETA, MESA - RETA + .3, (37, 44), 52, 1.2); nota('violT', RETA + .4, MESA - RETA - .4, 88, 58); nota('violT', RETA + .4, MESA - RETA - .4, 87, 54); C.cresc(MESA, 2, .40)
# silêncio depois do corte; o piano volta uma nota de cada vez
[nota('piano', MESA + t, 4, n, v) for t, n, v in [(1.6, 69, 40), (2.9, 65, 36)]]; q = e(20) + .8; nota('cello', q, 5, 50, 40); nota('cello', q + 5, 4, 46, 40)
C.cama(e(21) + 1, f(21) - e(21), (38, 45), 36, .7); [nota('piano', e(21) + 4.4 + t, 3, n, 42) for t, n in [(0, 70), (.7, 69), (1.4, 65)]]
# cela: violoncelo sozinho (o tema do DOM, devagar)
[nota('cello', CELA1 + t, l, n, v) for t, l, n, v in [(0, 1.4, 50, 62), (1.4, .6, 53, 58), (2.0, 1.9, 52, 62), (3.9, 2.2, 45, 56)]]; nota('baixo', CELA1, 3.8, 38, 46)
q = FIM; nota('piano', q + .5, 3, 69, 44); nota('piano', q + 1.6, 3, 70, 46); C.cama(q, C.dur - q, (38, 39), 44, 1.0); nota('violT', q + 1.5, C.dur - q - 1.9, 81, 46); C.cresc(FIM + 3.0, 2, .25)
C.fecha(sys.argv[3], sala={'c02_17': (SALA, .22), 'c02_19': (SALAO, .22)}, cortes=[(f(15) + .5, LEITO - .05, .15), (MESA - .02, MESA + 1.5, .0)])
