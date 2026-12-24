"""EP2 cena 10 (A briga): som inteiro. uso: python tools/som_ep2_c10.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 211 e 212 (flashback))"""
import sys; from somcena import *
C = Cena('c10', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota; FIM = C.dur
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.4, i=SALA, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k)); ls = np.linspace
TL = 2.55; PC = e(35) - 1.05; TF = f(35) + .42; FB0 = f(14) + 1.0; FB1 = f(20) + .9; FOLHA = e(33) - 1.7; AJ = f(36) + 2.0; PEGA = AJ + 1.5; FAIS = e(37) - 1.9; ESM = f(38) + .5
OMB = e(16) + .5; RI = e(16) + 5.6; TAPA = e(18) + .3; ESTENDE = f(18) + .3; APERTO = e(19) - .9; DOI = e(20) - .45; LARGA = e(20) + 1.1
# ── o salão das armas: ar parado, vitrines, luz falhando
A('sala_3', 0, FB0, .15, ent=.05, sai=.4, fx=lp(1100)); A('sala_3', FB1, TF - FB1, .15, ent=.4, sai=.02, fx=lp(1100)); A('servidor_1', 0, FB0, .035, ent=.3, sai=.4, fx=lp(900)); A('servidor_1', FB1, TF - FB1, .035, ent=.4, sai=.02, fx=lp(900)); A('sala_3', TF + 9, FIM - TF - 9, .10, ent=5, sai=.2, fx=lp(900))
for i, t in enumerate(np.arange(.1, TL, .31)): P('passos_1', t, .34, a=[1.0, 2.3, .35, 1.65][i % 4], d=.3, fx=af(1.12, eco(.6, SALAO)))
[P('arfa_%d' % (1 + i), .3 + .75 * i, .2, d=.6) for i in range(3)]
# ── sai do chão: a mão do Dom fecha no ar
P('sub_1', TL - .1, .55, d=2.6, sai=1.2); P('sonico_1', TL - .05, .22, d=1.0, fx=af(.8)); P('estrangula_1', TL + .2, .24, d=1.6); [P('luzoff_%d' % (1 + i % 3), TL + .25 + .28 * i, .20, (-1) ** i * .4, d=.35, fx=eco(.5, SALAO)) for i in range(5)]
FORCA = [(TL, FB0, .10), (FB1, f(24), .05), (e(25), PC, .05), (PC, TF, .26)]; [A('vibra_1', a, b - a, g, ent=.5, sai=.3) for a, b, g in FORCA]; [A('zumbido_1', a, b - a, g * .6, ent=.8, sai=.3, fx=lp(400)) for a, b, g in FORCA]
[P('pano_%d' % (1 + i % 3), t, .12, d=.7) for i, t in enumerate((TL + .8, e(1) + .6, e(5), e(8) + 7, e(12) + .2, e(13) + .5))]; P('servo_1', e(3) - .8, .03, d=.6, fx=af(1.3)); P('estrangula_2', e(8) + 7.4, .12, d=1.2); P('respira_2', f(11) + .4, .20, d=1.8)
P('clunk_2', f(11) + 1.3, .20, d=.4, fx=eco(.4)); P('sub_2', e(12) - .05, .40, d=2.0, sai=1); P('estrangula_3', e(12) + .3, .16, d=1.0); [P('vidro_%d' % (1 + i % 3), t, .12, .4, d=1.0, fx=eco(.5, SALAO)) for i, t in enumerate((e(12) + .4, e(14) + .6))]
# ── a cena do vidro, agora COM som: hall claro, dois homens, a mão
P('whoosh_2', FB0 - .4, .30, d=.9, ent=.4, sai=.3); A('sala_1', FB0 + .3, FB1 - FB0 - .3, .16, ent=.8, sai=.6); A('multidao_1', FB0 + .3, FB1 - FB0 - .3, .035, ent=.8, sai=.6, fx=lp(1400))
[P('passos_1', FB0 + .5 + .58 * i, .16, (-1) ** i * .15, a=[.35, 1.0, 1.65, 2.3][i % 4], d=.45, fx=eco(.45)) for i in range(4)]; P('pano_1', OMB, .16, d=.6); P('respira_3', RI, .10, d=.9); P('peito_1', TAPA, .18, d=.4); P('pano_2', ESTENDE, .14, d=.7); P('pano_3', APERTO - .2, .16, d=.6); P('peito_2', APERTO + .15, .20, d=.3)
P('trinca_1', DOI, .16, d=.5, fx=lp(2200)); P('vibra_1', DOI - .3, .14, d=1.3, ent=.3, sai=.4); P('pano_1', LARGA, .2, d=.6); P('whoosh_1', FB1 - .4, .30, d=.9, ent=.4, sai=.3)
# ── a folha
P('papel_3', FOLHA + .2, .30, d=1.0); P('papel_1', e(33) + .5, .26, d=.9); P('papel_2', f(33) - 1.2, .16, d=.7)
# ── o computador explode; "a culpa é tua"; a mão fecha
P('riser_1', PC - 1.2, .20, d=1.2, ent=.6, sai=.03); P('expl_m_1', PC, .85, d=3, sai=.4); P('expl_l_1', PC, .40, d=2, sai=.5); P('vidro_1', PC + .05, .45, .3, d=1.6); [P('faisca_%d' % (1 + i % 3), PC + .3 + .5 * i, .24, .4, d=.7) for i in range(5)]; por(C.X, grave(2.4, 80, 28, 1.8), PC, .8); A('fogo_1', PC + .4, TF - PC - .4, .16, ent=.4, sai=.02)
P('trinca_2', TF - .30, .50, d=.28, sai=.03); P('metal_1', TF - .22, .50, d=.22, sai=.02)
#   ···  TF → nove segundos sem som nenhum (a cabeça se solta)  ···
Q0 = TF + 5.0; [por(C.X, grave(.26, 58, 36, 12), t, .16) for t in np.arange(Q0, e(36) - .2, 1.1)]; P('respira_1', e(36) - 1.6, .22, d=1.4)
P('peito_3', AJ + .5, .26, d=.6, fx=lp(1600)); P('pano_3', AJ + .1, .18, d=.8); P('clunk_2', PEGA + .1, .22, d=.4, fx=af(.9)); P('servo_2', PEGA + .7, .05, d=.8, sai=.5, fx=af(.7)); [P('faisca_%d' % (1 + i % 3), FAIS + t, .30 - .05 * i, .1, d=.6) for i, t in enumerate((0, .35, 1.2, 2.6))]; P('curto_1', FAIS + .1, .24, d=1.2, sai=.6); A('fogo_1', AJ, FIM - AJ - .3, .06, ent=3, sai=.2)
P('respira_2', f(37) + .3, .24, d=1.4); P('trinca_3', ESM - .25, .55, d=.8); P('metal_2', ESM - .1, .60, d=1.2, fx=af(.85)); P('curto_2', ESM, .34, d=1.2); P('impacto_1', ESM, .40, d=1.4, sai=.6); por(C.X, grave(2.0, 76, 28, 2), ESM, .6)
P('estatica_1', FIM - .5, .30, d=.5, ent=.2, sai=.02); P('clunk_1', FIM - .12, .34, d=.12, sai=.02)
# ── música: raiva baixa → quase paz → o vidro (piano) → o argumento → tudo sobe → NADA → piano sozinho → raiva
C.golpe(TL, .50); C.cama(TL, f(2) - TL + 1, (26, 38), 56, 1.1); nota('violT', TL, 5, 74, 62); [nota('celloS', TL + 1.4 + 1.6 * i, 1.6, n, 46) for i, n in enumerate([38, 41, 40, 38, 44, 43])]
C.cama(e(3), e(7) - e(3), (29, 36), 44, .9); [nota('celloS', e(4) + 1.7 * i, 1.7, n, 44) for i, n in enumerate([41, 44, 43, 41, 46, 44])]; C.cama(e(7), f(7) - e(7) + .4, (34, 41), 34, .7); [nota('piano', e(7) + t, 4, n, 34) for t, n in [(.6, 65), (2.8, 62), (5.0, 58), (7.2, 57)]]
C.cama(e(8), f(8) - e(8) + 1, (31, 38), 50, 1.0); [nota('cello', e(8) + 2.4 * i, 2.5, n, 48 + 4 * i) for i, n in enumerate([50, 53, 55, 58, 57])]; nota('violT', e(8) + 5, f(8) - e(8) - 4, 74, 54)
[nota('piano', e(9) + t, 4, n, 34) for t, n in [(.2, 62), (2.0, 58)]]; C.cama(e(11), f(11) - e(11) + 2.2, (34, 41, 50), 40, .9); [nota('cello', e(11) + 1.9 * i, 2.0, n, 48) for i, n in enumerate([53, 55, 57, 58, 60, 62])]; nota('viol', e(11) + 4, f(11) - e(11) - 2, 70, 44); [nota('piano', f(11) + t, 4, n, 38) for t, n in [(.1, 74), (1.2, 70), (2.2, 65)]]
C.golpe(e(12) - .05, .36); C.cama(e(12), FB0 - e(12), (26, 38), 58, 1.1); [nota('celloS', e(12) + .4 + 1.3 * i, 1.3, n, 56) for i, n in enumerate([38, 41, 44, 43, 41, 46, 44, 48, 50])]; C.cresc(FB0, 2.2, .24)
C.cama(FB0 + .6, OMB - FB0, (38, 45), 32, .6); [nota('piano', e(15) + t, 4, n, 36) for t, n in [(0, 69), (2.2, 66), (4.4, 62)]]; C.cama(RI - 1, FB1 - RI + .6, (32, 39), 44, .9); [nota('cello', e(16) + 4 + 2.4 * i, 2.5, n, 44) for i, n in enumerate([51, 50, 48, 47, 46])]; nota('violT', e(18), e(20) - e(18), 75, 44); nota('trompa', e(20) - .4, 2.4, 44, 58)
C.cama(e(21), f(23) - e(21) + 1, (31, 38), 50, 1.0); [nota('cello', e(21) + 2.5 * i, 2.6, n, 48) for i, n in enumerate([50, 49, 46, 43, 45])]; nota('violT', f(21) - 2.5, 5, 74, 50); [nota('piano', e(24) + t, 4, n, 36) for t, n in [(.3, 62), (2.0, 65), (3.8, 67)]]
C.cama(e(25), f(29) - e(25) + 2, (34, 41), 44, .9); [nota('cello', e(25) + 2.3 * i, 2.4, n, 44 + 2 * i) for i, n in enumerate([53, 51, 50, 48, 50, 51, 53, 55, 56, 58])]; nota('viol', e(29) + 2, f(29) - e(29) - 1, 70, 48)
C.cama(e(30), f(32) - e(30) + 1.4, (29, 36), 48, 1.0); [nota('piano', e(30) + 1.9 * i, 4, n, 36) for i, n in enumerate([60, 63, 65, 68, 67, 63, 60])]; nota('violT', e(32), f(32) - e(32) + 1.4, 77, 50)
C.cama(FOLHA, PC - FOLHA, (26, 33), 62, 1.2); [nota('celloS', e(33) + 1.5 * i, 1.5, n, 50 + 3 * i) for i, n in enumerate([38, 41, 44, 45, 47, 50, 53, 56, 57, 59])]; nota('viol', f(33) - 7, 7.2 + PC - f(33), 74, 70); C.golpe(PC, .6); C.cama(PC, TF - PC + .3, (24, 36), 82, 1.4); [nota('violT', PC, TF - PC, n, 84) for n in (81, 82)]; nota('trompa', PC + .2, TF - PC - .2, 48, 84); nota('tuba', PC + .2, TF - PC - .2, 36, 84)
[nota('piano', e(36) + t, 4, n, 34) for t, n in [(2.4, 62), (4.4, 58), (6.4, 57)]]; C.cama(AJ, FAIS - AJ, (34, 41), 34, .7); C.cama(FAIS + .6, f(37) - FAIS, (31, 32), 46, .9); nota('violT', FAIS + .4, f(37) - FAIS, 81, 40)
C.cama(e(38) - .8, FIM - e(38) + .4, (26, 38), 78, 1.3); [nota('celloS', e(38) - .4 + .42 * i, .40, (38, 38, 41, 38, 44, 43, 41, 38)[i % 8], 80) for i in range(int((ESM - e(38) + .4) / .42))]; nota('trompa', e(38), ESM - e(38), 45, 78); C.golpe(ESM, .55)
W = lambda x: x * np.interp(np.arange(len(x)) / SR, [0, TF + .02, TF + .05, Q0 - .02, Q0 + .4, 1e4], [1, 1, 0, 0, 1, 1])[:, None]          # nove segundos: o ouvido do Dom apaga
C.fecha(sys.argv[3], GE=1.0, sala={**{f'c10_{i:02d}': (SALAO, .10) for i in range(1, 39)}, **{f'c10_{i:02d}': (SALA, .14) for i in range(15, 21)}}, fm=lambda m, x: (W(m), W(x)))
