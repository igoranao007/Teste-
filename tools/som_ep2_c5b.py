"""EP2 parte 1 v2, cena 5B (A sala vazia): som inteiro. uso: python tools/som_ep2_c5b.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 224)"""
import sys; from somcena import *
C = Cena('c5b', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota; FIM = C.dur; ls = np.linspace
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); hp = lambda q: (lambda y: filt(y, 'high', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.3, i=SALA, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k))
CHEGA = f(1) + .1; PORTA = CHEGA + .75; ENTRA = PORTA + .45; OLHA = f(2) + .3; BANC = OLHA + 2.4; ARM = BANC + 2.6; IMP = ARM + 2.3; PEGA = IMP + 2.5; LE = PEGA + 1.3; REL = LE + 3.0; TREME = REL + .5; CORRE = f(3) - .15; FORA = CORRE + 1.75; BATE = FORA + 3.35; VENTO = BATE + 1.0
# ── chuva no vidro do corredor, a cidade embaixo, trovão longe; no laboratório ela some e fica o zumbido das máquinas
A('chuva_1', 0, ENTRA + .4, .13, ent=.8, sai=.5, fx=lp(3800)); A('chuvaforte_2', 0, ENTRA + .3, .07, ent=.8, sai=.5, fx=lp(1300)); A('sala_1', 0, ENTRA, .07, ent=.5, sai=.4, fx=lp(900)); P('trovao_1', 4.75, .16, -.3, d=3.6, ent=.02, sai=1.6, fx=lp(700))
A('servidor_1', ENTRA, FORA - ENTRA, .085, ent=.5, sai=.12, fx=lp(1500)); A('zumbido_1', ENTRA, FORA - ENTRA, .06, ent=.8, sai=.12, fx=lp(420)); A('chuva_1', ENTRA + .2, FORA - ENTRA - .2, .022, ent=.6, sai=.1, fx=lp(600)); [P('monitor_1', t, .018, .4, d=.25, fx=lp(2200)) for t in np.arange(ENTRA + 1.2, IMP - .5, 2.9)]
# ── passos no corredor, a mão na porta, a porta de correr
D_ = .53
for i, t in enumerate(np.arange(.35, CHEGA - .1, D_)): P('passos_1', t, .17 + .03 * (i % 2), -.1 + .2 * (i % 2), a=[.35, 1.0, 1.65, 2.3][i % 4], d=.45, fx=eco(.35, SALA, 3600))
P('tique_2', 1.5, .05, .1, d=.1); P('tique_3', e(1) + 2.2, .05, .1, d=.1); P('pano_2', CHEGA + .1, .08, d=.6); P('clunk_2', PORTA - .05, .16, d=.35, fx=af(1.2)); P('porta_2', ENTRA - .02, .26, d=1.2, sai=.4, fx=lp(3600)); P('hidra_1', ENTRA, .10, d=.9, sai=.3, fx=lp(2400)); P('hidra_1', ENTRA + 3.4, .07, d=.8, sai=.3, fx=lp(1600))
for i, t in enumerate([ENTRA + .35, ENTRA + .9, ENTRA + 1.45, ENTRA + 2.0, OLHA + 1.5, OLHA + 2.05, BANC + .1, ARM + .15, IMP + .8, IMP + 1.3, IMP + 1.8]): P('passos_1', t, .15, .06 * (-1) ** i, a=[1.0, 2.3, .35, 1.65][i % 4], d=.45, fx=eco(.5, SALAO, 2600))
P('papel_2', OLHA + 1.6, .12, -.1, d=.7); P('papel_1', BANC + .05, .08, .1, d=.6)
# ── a impressora, o papel, o relógio
P('teclado_2', IMP - .25, .0001, d=.1); A('servo_2', IMP + .05, 1.75, .16, ent=.03, sai=.08, fx=af(1.25)); [P('tique_%d' % (1 + k % 3), IMP + .1 + k * .075, .11, .25, d=.06, fx=af(1.5)) for k in range(22)]; P('bip_1', IMP - .15, .10, .25, d=.3); P('papel_3', PEGA - .1, .30, .1, d=.7); P('pano_1', PEGA + .3, .08, d=.6); P('papel_2', LE + .1, .14, d=.6)
P('tique_1', REL + .1, .22, d=.15, fx=af(.8)); P('coracao_1', REL + .2, .26, d=2.2, sai=.4, fx=lp(260)); P('coracao_2', e(3) - .9, .30, d=2.4, sai=.4, fx=lp(260))
# ── a sala treme: hélice lá em cima, vidro tilintando, poeira
A('heli_1', TREME - .2, FORA - TREME + .3, .20, a=2, ent=1.8, sai=.12, fx=lp(420)); por(C.X, grave(3.6, 46, 38, .9) * np.linspace(0, 1, int(3.6 * SR))[:, None] if grave(3.6, 46, 38, .9).ndim > 1 else grave(3.6, 46, 38, .9), TREME, .16)
for i in range(16): P('vidro_luz_%d' % (1 + i % 3), TREME + .3 + i * .23, .035 + .015 * (i % 3), -.35 + .1 * (i % 4), a=.2 + .1 * (i % 5), d=.3, ent=.01, sai=.2, fx=af(1.5 + .13 * (i % 4))); 
P('respira_1', PEGA + .5, .16, d=1.5); P('arfa_1', e(3) - 1.0, .20, d=.9)
# ── larga o papel e corre: passo pesado, corredor de novo, a barra da porta, a chuva inteira
P('papel_1', CORRE, .20, d=.6); [P('corre_1', CORRE + .25 + .30 * k, .0001, d=.1) for k in range(1)]
for i, t in enumerate(np.arange(CORRE + .3, FORA - .05, .30)): P('passos_2', t, .26, .05 * (-1) ** i, a=[.35, 1.0, 1.65][i % 3], d=.32, fx=eco(.4, SALAO, 3200))
P('porta_2', CORRE + .55, .20, d=1.1, sai=.3, fx=lp(3000)); A('chuva_1', FORA - .05, BATE - FORA + .1, .16, ent=.1, sai=.1, fx=lp(4000)); A('chuvaforte_2', FORA - .05, BATE - FORA + .1, .09, ent=.1, sai=.1, fx=lp(1400)); A('heli_1', FORA - .05, BATE - FORA + .1, .12, a=4, ent=.2, sai=.1, fx=lp(700)); P('trovao_2', FORA + 1.3, .22, .3, d=3.0, ent=.02, sai=1.2, fx=lp(1100))
for i, t in enumerate(np.arange(FORA + .15, BATE - .1, .285)): P('passos_2', t, .30, .07 * (-1) ** i, a=[.35, 1.0, 1.65][i % 3], d=.32, fx=eco(.35, SALA, 4200))
for i, t in enumerate([FORA + .7, FORA + 1.7, FORA + 2.6]): P('arfa_%d' % (1 + i % 3), t, .15, d=.8, sai=.2)
P('clunk_3', BATE - .06, .46, d=.6, fx=af(.9)); P('porta_3', BATE - .02, .42, d=1.3, sai=.5); P('metal_1', BATE + .32, .22, .3, d=1.0, sai=.5, fx=af(.8))
A('chuvaforte_1', BATE, FIM - BATE, .26, ent=.10, sai=.15, fx=lp(7000)); A('chuva_1', BATE, FIM - BATE, .16, ent=.10, sai=.15); A('heli_1', BATE, FIM - BATE, .34, a=1, ent=.12, sai=.12); A('ventania_1', BATE, FIM - BATE, .26, ent=.10, sai=.15); P('trovao_3', BATE + .35, .34, d=4.2, ent=.01, sai=1.6); P('lona_1', VENTO, .16, d=1.6, sai=.5); P('arfa_2', VENTO + .5, .12, d=.8)
# ── música: quase nada no corredor; uma nota errada quando a sala aparece vazia; sobe na corrida
C.cama(.4, ENTRA - .2, (33, 40), 28, .7); [nota('piano', .8 + t, 4, n, 30) for t, n in [(0, 69), (2.2, 65), (4.6, 64)]]
C.cama(ENTRA + .3, TREME - ENTRA, (31, 37), 40, .9); [nota('cello', t, 2.6, n, 46) for t, n in [(OLHA, 49), (BANC, 48), (ARM, 46), (PEGA, 45)]]; nota('violT', BANC, 4.8, 73, 36); nota('violT', PEGA, REL - PEGA + 1.5, 74, 44); [nota('piano', t, 3.5, n, 36) for t, n in [(OLHA + .2, 61), (ARM + .2, 58), (LE + .2, 57)]]
C.cama(TREME, FIM - TREME - .2, (29, 36), 62, 1.1); [nota('cello', CORRE + .1 + k * .31, .30, [41, 41, 44, 41, 46, 41, 44, 48][k % 8], 72) for k in range(int((BATE - CORRE) / .31))]; nota('violT', FORA, BATE - FORA + .4, 77, 62); C.cresc(BATE, 2.0, .30); por(C.X, grave(2.0, 78, 32, 2.2), BATE, .5)
C.fecha(sys.argv[3], GM=.6, GE=.75, sala={'c5b_01': (SALA, .10), 'c5b_02': (SALAO, .16), 'c5b_03': (SALAO, .10)})
