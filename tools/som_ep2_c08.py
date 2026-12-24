"""EP2 cena 8 (Nove e dezessete): som inteiro. uso: python tools/som_ep2_c08.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 209)"""
import sys; from somcena import *
C = Cena('c08', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota; FIM = C.dur
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.4, i=SALA, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k)); ls = np.linspace
ENTRA = 2.8; ANDA = f(3) + .25; MESA = ANDA + 2.95; SOLTA = MESA + .9; LEV = f(10) + .5; EMPE = LEV + 2.1; LARGA = e(12) - 1.7; TREME = f(12) + .3; FLUT = e(14) - .3; CAI = e(15) + 2.72; JUNTA = f(15) + .4; ACHA = JUNTA + 2.7; LE = ACHA + 1.5; GOTA = FIM - 3.0
T0 = SOLTA + .6; PG = [T0, T0 + 2.3, T0 + 4.7, e(5) + .5, e(6) + 0.60, e(6) + 2.28, e(6) + 4.02, e(6) + 5.90]
# ── a sala vazia do Gaul: o silêncio dela, a luminária rangendo, chuva na janela
A('sala_2', 0, FIM - .3, .15, ent=.6, sai=.4, fx=lp(1400)); A('chuva_1', 0, FIM - .5, .045, ent=1.5, sai=.6, fx=lp(1200)); A('zumbido_2', 0, FIM - .5, .025, ent=1, sai=.4, fx=lp(700)); [P('chave_1', t, .05 * k, a=.4, d=1.6, ent=.4, sai=.7, fx=af(.8)) for t, k in ((.3, 1.4), (2.2, 1), (4.4, .7))]
P('papel_1', 1.9, .14, d=.9)
# ── o Ittu entra com a caixa, leva um susto, anda até a mesa
P('porta_1', ENTRA, .30, .4, d=1.1, fx=eco(.35)); [P('passos_1', ENTRA + .7 + .55 * i, .15, .4 - .08 * i, a=[.35, 1.0, 1.65][i % 3], d=.45, fx=eco(.3)) for i in range(3)]; P('arfa_1', e(1) - .5, .10, .3, d=.5)
[P('passos_1', ANDA + .15 + .52 * i, .15, .3 - .1 * i, a=[.35, 1.0, 1.65, 2.3][i % 4], d=.45, fx=eco(.3)) for i in range(5)]; P('clunk_1', SOLTA - .4, .26, .1, d=.4, fx=af(.8))
for i, t in enumerate(PG): P('raspa_1', t + .1, .08, .2, d=.35, fx=lp(2200)); P('papel_%d' % (1 + i % 3), t + .25, .08, .2, d=.6); P('clunk_2', t + 1.15, .15, .2, d=.28, fx=af(.85, lp(2200)))
[P('papel_%d' % (1 + i % 3), t, .11, -.15, d=.8) for i, t in enumerate((f(3) + 1.2, e(6) + 4.15, e(6) + 4.82, e(6) + 5.63, e(6) + 6.57, e(7) + .3))]
# ── levanta; o livro cai da mão do Ittu
P('raspa_2', LEV + .2, .18, -.1, d=1.0, fx=lp(1800)); P('pano_3', LEV + .3, .18, d=.9); [P('passos_1', EMPE + .2 + .7 * i, .13, a=.35 + .65 * i, d=.5, fx=eco(.35)) for i in range(2)]; P('clunk_3', LARGA + .42, .40, .2, d=.5, fx=eco(.5)); P('papel_2', LARGA + .5, .2, .2, d=.6)
# ── as mãos tremem: coração, os aparelhos daquele dia; as fichas saem do lugar
for t in np.arange(TREME, CAI, .82): k = min(1, (t - TREME) / 9); por(C.X, grave(.22, 62, 40, 14), t, .10 + .16 * k); por(C.X, grave(.18, 55, 38, 16), t + .25, .06 + .10 * k)
[P('monitor_1', e(13) + 1.03 + .46 * i, .035 + .0025 * i, (-1) ** i * .4, d=.22, sai=.05, fx=af(.9 + .05 * (i % 4), eco(.5, SALAO))) for i in range(20)]; A('vibra_1', TREME, CAI - TREME, .16, ent=6, sai=.3); A('zumbido_1', e(13) + 2.58, CAI - e(13) - 2.58, .12, ent=6, sai=.15)
P('tosse_2', e(14) - .5, .0); P('riser_1', FLUT - .6, .18, d=min(4, CAI - FLUT + .6), ent=1, sai=.1, fx=lp(2600)); A('enxame_2', FLUT, CAI - FLUT, .12, ent=1.2, sai=.2, fx=lp(3200)); [P('papel_%d' % (1 + i % 3), FLUT + .3 + .6 * i, .16, (-1) ** i * .5, d=.7) for i in range(int((CAI - FLUT) / .6))]
P('desliga_1', CAI - .05, .16, d=.8); [P('papel_%d' % (1 + i % 3), CAI + .1 + .10 * i, .20, (-1) ** i * .5, d=.6) for i in range(7)]; por(C.X, grave(1.8, 66, 28, 2.4), CAI, .42); P('respira_2', CAI + .6, .18, d=1.8)
# ── junta as fichas, acha a folha, lê; a gota
[P('papel_%d' % (1 + i % 3), JUNTA + .3 + .55 * i, .16, d=.8) for i in range(4)]; P('papel_3', ACHA + .1, .30, d=1.0); P('respira_3', LE + .8, .16, d=1.6); P('arfa_2', LE + 2.6, .07, d=.7); P('gota_1', GOTA + .55, .50, d=.9, fx=eco(.7, SALAO)); P('gota_2', FIM - .32, .55, d=.32, sai=.02, fx=eco(.5, SALAO))
# ── música: piano sozinho; o relógio (nota repetida) entra com "nove e dezessete"
C.cama(.3, e(1) + 1.5, (36, 43), 32, .6); [nota('piano', e(4) + t, 4, n, 36) for t, n in [(.4, 60), (2.4, 63), (4.6, 67), (7.0, 65), (9.0, 60)]]; C.cama(e(4), f(5) - e(4) + 1, (36, 43), 32, .6)
C.cama(e(6) + 3.89, LEV - e(6) - 3.62, (32, 39), 40, .8); [nota('piano', t, 1.4, 72, 28 + min(26, .5 * i)) for i, t in enumerate(np.arange(e(7) - .2, LARGA, 1.0))]; nota('violT', e(10) + 1.32, LARGA - e(10) - 1.32, 75, 40); [nota('cello', e(10) + 0.66 + 2.3 * i, 2.4, n, 46) for i, n in enumerate([48, 47, 44, 43])]
C.cama(TREME, CAI - TREME, (29, 36), 60, 1.2); [nota('celloS', TREME + 1 + 2.2 * i, 2.4, n, 48 + 5 * i) for i, n in enumerate([41, 43, 44, 48, 51, 53])]; nota('viol', e(13) + 3.44, CAI - e(13) - 3.44, 72, 60); nota('violT', e(14) - .2, CAI - e(14), 80, 72); C.cresc(CAI, 2.0, .26)
C.cama(CAI + 2.2, FIM - CAI - 2.6, (32, 39), 36, .7); [nota('piano', JUNTA + t, 4, n, 36) for t, n in [(.4, 67), (2.8, 63), (4.6, 60), (6.6, 56)]]; nota('cello', LE, max(2, GOTA - LE), 44, 48)
C.fecha(sys.argv[3], sala={f'c08_{i:02d}': (SALA, .16) for i in range(1, 16)})
