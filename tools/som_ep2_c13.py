"""EP2 cena 13 (Fim de jogo): som inteiro. uso: python tools/som_ep2_c13.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 215 (até o título) + 216 (chamada))"""
import sys; from somcena import *
C = Cena('c13', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota; FIM = C.dur
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.4, i=SALA, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k)); ls = np.linspace
import os; V0 = f(10) + .3; TV = V0 + 2.05; PZ = TV + .95; TP = PZ + 1.95; T0 = e(11) - 2.4; R0 = e(11) - 1.35; F = f(11); TM = F + 8.2; DOM = F + 13; SALAT = F + 18.4; ACHA = F + 22.4; PULA = F + 24.2; LAM = F + 25.5; CLARO = F + 30.2; PENA = F + 31.6; CHAO = F + 40.4; Z = F + 47
DA = e(2) - 1.75; MORDE = [f(1) + 1, f(3) + .9, f(3) + 2.4, f(5) + 1.1, f(6) - 1.2, f(8) + .7, f(8) + 2.1, e(9) + 3.2, e(9) + 6.4, e(9) + 9.2]
# ── a rua depois do jogo: tudo isto SOME em T0
A('torcida_1', 0, 9, .16, ent=.02, sai=4, fx=lp(2600)); A('multidao_1', 0, T0, .13, ent=.6, sai=.12, fx=lp(3200)); A('multidao_2', 0, T0, .07, ent=.6, sai=.12); A('rua_1', 0, T0, .08, ent=.6, sai=.12, fx=lp(1800)); A('torcida_2', 20, T0 - 20, .035, ent=6, sai=.12, fx=lp(1100)); P('apito_1', 1.2, .07, .5, d=1.0, fx=lp(2200)); P('carro_1', 11, .10, d=5, ent=1, sai=2, fx=lp(1800)); P('carro_2', 47, .08, d=5, ent=1, sai=2, fx=lp(1600)); P('crianca_1', 30, .05, .5, d=4, sai=1.5)
P('pano_1', DA - .4, .12, d=.8); P('papel_1', DA, .16, d=.7); [P('mastiga_%d' % (1 + i % 3), t - .05, .11, -.15, a=.2, d=1.3, sai=.5) for i, t in enumerate(MORDE)]; [P('clunk_2', t, .08, .3, d=.3, fx=af(1.3)) for t in (5.6, e(1) + 2.2, 38, e(9) - 2.4)]
P('risoj_3', f(8) - .5, .26, -.15, d=2.3, sai=.5, fx=af(.95)); P('risoj_2', f(7) + .1, .24, .2, d=1.8, sai=.4)
P('estatica_2', e(9) - 1.0, .16, .3, d=1.4, sai=.3, fx=lp(3400)); [P('peito_1', e(9) + t, .12, .3, d=.25) for t in (-.7, -.45, 3.1, 3.3)]; P('estatica_1', e(9) + 2.8, .12, .3, d=1.1, sai=.3, fx=lp(3400))
P('mascara_1', TV - .6, .30, -.1, d=1.0); [P('passos_1', PZ + .35 + .24 * i, .22, -.4 + .08 * i, a=[1.0, 2.3, .35, 1.65][i % 4], d=.24, fx=af(1.1)) for i in range(6)]; P('derrapa_1', TP - .2, .10, d=.5, fx=af(1.3)); P('tombo_3', TP + .45, .40, d=1.0); P('peito_2', TP + .5, .26, d=.4); P('risoj_1', TP + .55, .42, .2, d=max(.6, T0 - TP - .55), sai=.05); [P('clunk_2', TP + .95 + .33 * i, .10, d=.2, fx=af(1.5)) for i in range(4)]
#   ···  T0: 00:00, o som some  ···
[por(C.X, grave(.30, 56, 36, 10), T0 + 1.0 + 1.1 * i, .10) for i in range(2)]
# ── os onze riscos: bonito, longe; a rua aplaude
for i in range(11): P('foguete_%d' % (1 + i % 3), F + .2 + .28 * i, .075, (i - 5) / 7, a=0, d=4.5, ent=1.2, sai=2.4, fx=lp(850))
A('missil_1', F + .5, 12, .07, ent=3, sai=3, fx=lp(500)); P('aplauso_1', F + 4.6, .13, d=5, ent=1.4, sai=2.2, fx=lp(3000)); P('mascara_2', TM - .1, .20, d=1.0); P('respira_3', TM + 1.3, .12, d=1.6)
A('vibra_2', DOM, SALAT - DOM, .10, ent=1.2, sai=.3); A('missil_2', DOM, SALAT - DOM, .10, ent=.6, sai=.3, fx=lp(400)); P('vidro_luz_1', DOM + .6, .06, d=2.4, ent=.6, sai=1.2)
A('estatica_1', SALAT, ACHA - SALAT, .16, ent=.03, sai=.05, fx=lp(4000)); [P('estatica_3', SALAT + t, .16, d=.3, sai=.05) for t in (.9, 1.5, 2.6, 3.3)]; P('arfa_1', SALAT + 2.2, .16, d=.8)
A('missil_3', ACHA, CLARO - ACHA, .26, ent=3.5, sai=.02, fx=lp(1400)); A('foguete_1', ACHA + 1, CLARO - ACHA - 1, .20, ent=3, sai=.02, fx=lp(2200)); P('mascara_3', PULA + .55, .30, -.4, d=.8); P('clunk_1', PULA + .6, .22, -.4, d=.4); P('pano_3', PULA + .1, .34, d=.8); P('peito_3', PULA + .7, .3, d=.5)
[P('lamina_%d' % (1 + i % 3), LAM + .075 * i, .26, (-1) ** i * .5, d=.7, fx=af(.8 + .04 * (i % 8))) for i in range(14)]; P('pena_1', LAM, .40, d=1.6); P('espada_1', LAM + 1.1, .30, d=1.4); A('ventania_1', LAM + .6, CLARO - LAM - .6, .20, ent=2.4, sai=.02); P('riser_3', CLARO - 3.6, .40, d=3.6, ent=1.4, sai=.01)
por(C.X, grave(.5, 90, 30, 6), CLARO - .02, .9)
#   ···  clarão: silêncio de verdade  ···   só a pena queimando
P('chama_1', PENA + .7, .035, d=min(9, CHAO - PENA - .6), ent=2.4, sai=.8, fx=lp(3600))
P('braam_1', CHAO, .60, d=5, sai=2); P('impacto_1', CHAO, .70, d=2.5, sai=1.2); P('sub_1', CHAO, .60, d=4, sai=2); por(C.X, grave(3.4, 80, 26, 1.2), CHAO, .9)
# ══ CHAMADA DA PARTE 2 (página 216): cada plano com o som dele, batida nos cortes, tudo corta no preto
K = Z; LJ, PL, AD, BF, AN, BA, AS, PR = [K + t for t in (.35, 3.7, 6.3, 7.9, 9.5, 11.9, 14.7, 17.6)]
P('desabe_1', LJ, .34, d=1.6, sai=.6, fx=lp(2600)); P('raspa_2', LJ + .5, .34, d=1.6, fx=af(.55)); P('pedra_1', LJ + 1.1, .36, d=2.0, sai=.5); A('fogo_1', LJ, BA - LJ, .16, ent=.3, sai=.1); P('forca_1', LJ + 1.2, .20, d=1.6, sai=.5)
A('ventania_2', PL, AD - PL, .30, ent=.3, sai=.05); P('aviao_1', PL, .30, d=2.6, ent=.5, sai=.4, fx=af(1.4)); P('whoosh_2', PL + .9, .30, d=1.0, ent=.3, sai=.4)
P('espada_2', AD + .05, .28, d=.8); P('corte_1', AD + .62, .60, d=.9); P('whoosh_1', AD + .55, .40, d=.6, ent=.05); P('zumbe_1', AD + .8, .16, d=.8, sai=.3)
P('dino_1', BF - .1, .55, d=1.7, sai=.2, fx=af(.8)); P('jato_1', BF, .50, d=1.6, sai=.15); A('chama_2', BF, AN - BF, .40, ent=.1, sai=.05); por(C.X, grave(1.5, 60, 34, 1.4), BF, .5)
P('vidro_luz_2', AN, .34, d=2.4, ent=.2, sai=.4); P('vidro_luz_3', AN + .8, .30, d=1.6, ent=.2, sai=.3); [P('metal_%d' % (1 + i % 3), AN + .25 + .26 * i, .22, (-1) ** i * .5, d=.3, fx=af(1.1 + .05 * i)) for i in range(8)]; P('escudo_1', AN + 2.0, .30, d=.4)
P('tiro_1', BA - .03, .75, d=1.0, sai=.6); P('sonico_2', BA + .15, .24, d=1.4, ent=.1, sai=.6, fx=af(.6)); A('vibra_2', BA + .4, AS - BA - .4, .16, ent=.8, sai=.03); [por(C.X, grave(.26, 58, 36, 11), BA + .7 + .85 * i, .30) for i in range(3)]; P('zumbe_2', BA + .9, .10, d=1.8, ent=.5, sai=.1)
[P('lamina_%d' % (1 + i % 3), AS + .62 + .035 * i, .24, (-1) ** i * .5, d=.6, fx=af(.75 + .05 * (i % 7))) for i in range(12)]; P('espada_3', AS + .75, .40, d=1.4); P('trovao_1', AS + .8, .55, d=2.2, sai=.4); A('ventania_3', AS, PR - AS, .26, ent=.2, sai=.02); P('riser_2', PR - 2.2, .34, d=2.2, ent=.8, sai=.01)
P('respira_1', K + 18.2, .07, d=.8, fx=lp(1500)); P('impacto_2', K + 22.6, .42, d=2.0, sai=1.2); por(C.X, grave(2.4, 74, 28, 1.6), K + 22.6, .55)
A('chama_1', K + 25.6, 27, .02, ent=2, sai=3, fx=lp(2600))
# música da chamada: tambor marcando, cordas subindo de plano em plano; silêncio; créditos no piano
for i, (a, b, n) in enumerate([(LJ, PL, 40), (PL, AD, 43), (AD, BF, 45), (BF, AN, 46), (AN, BA, 47), (BA, AS, 40), (AS, PR, 52)]):
    C.golpe(a, .34 + .03 * i, d=2.4); C.cama(a, b - a + .1, (n - 12, n), 78, 1.2) if b - a > 2 else nota('tuba', a, b - a, n - 12, 80); nota('trompa', a, b - a - .05, n, 70 + 4 * i); nota('viol', a, b - a - .05, n + 24, 60 + 5 * i)
[nota('celloS', LJ + .30 * i, .28, (40, 40, 43, 40, 47, 46, 43, 40)[i % 8] + (5 if LJ + .30 * i > AS else 0), 70 + min(20, i)) for i in range(int((PR - LJ - .05) / .30)) if not BA + .2 < LJ + .30 * i < AS - .3]; [P('tambor_%d' % (1 + i % 3), LJ + .6 * i, .30, d=.6) for i in range(int((PR - LJ - .1) / .6)) if not BA < LJ + .6 * i < AS - .3]; C.cresc(PR, 2.4, .5)
q = K + 25.8; TEMA = [(0, 52), (1.5, 59), (3.0, 64), (4.5, 67), (6.2, 66), (7.8, 62), (9.4, 59), (11.0, 64), (12.6, 71), (14.2, 69), (15.8, 67), (17.4, 64), (19.2, 62), (21.0, 59), (23.0, 64)]; [nota('piano', q + t, 5, n, 46) for t, n in TEMA]; C.cama(q, 13, (40, 47), 46, 1.0); C.cama(q + 12, 14.5, (36, 43), 48, 1.0); [nota('cello', q + 6 + 3.0 * i, 3.1, n, 50) for i, n in enumerate([55, 54, 52, 50, 48, 52])]; nota('violT', q + 12, 13, 76, 40)
# ── música: samba não dá, então piano leve de fim de jogo; morre no 00:00; o tema cresce até o clarão
[nota('piano', 1.2 + t, 3, n, 42) for t, n in [(0, 67), (.5, 71), (1.0, 74), (1.8, 76), (2.6, 74), (3.6, 71), (4.6, 69), (5.4, 67)]]; C.cama(.6, 7, (43, 50), 30, .6)
[nota('piano', f(3) + .4 + t, 3, n, 38) for t, n in [(0, 71), (.6, 74), (1.2, 79), (2.0, 76)]]; [nota('piano', e(5) + t, 3, n, 34) for t, n in [(.2, 67), (1.6, 71), (3.0, 69)]]; C.cama(e(9) + 1.5, f(10) - e(9), (40, 47), 34, .7); [nota('cello', e(9) + 3 + 2.6 * i, 2.7, n, 40) for i, n in enumerate([55, 54, 52, 50])]; [nota('piano', V0 + .3 + .42 * i, 2, n, 42) for i, n in enumerate([67, 71, 74, 79, 78, 74, 71, 74, 79])]
C.cama(F + .4, 8.4, (43, 50, 59), 40, .8); [nota('piano', F + .8 + t, 5, n, 40) for t, n in [(0, 79), (1.4, 78), (2.8, 74), (4.2, 71), (5.8, 74)]]; [nota('viol', F + 1.4 + 2.2 * i, 2.4, n, 44) for i, n in enumerate([71, 74, 78])]
C.cama(TM - .3, 5.4, (40, 47), 46, .9); [nota('cello', TM + 2.3 * i, 2.4, n, 50) for i, n in enumerate([52, 50])]; nota('violT', TM + .6, 4.4, 76, 48)
C.cama(DOM, SALAT - DOM, (36, 43), 58, 1.1); [nota('trompa', DOM + .4 + 2.4 * i, 2.5, n, 60) for i, n in enumerate([43, 46])]; nota('violT', DOM, SALAT - DOM, 79, 52); C.cama(SALAT, ACHA - SALAT, (34, 41), 52, 1.0); [nota('celloS', SALAT + 1.3 * i, 1.3, n, 58) for i, n in enumerate([46, 45, 43])]
C.cama(ACHA, CLARO - ACHA, (28, 40), 80, 1.4); [nota('celloS', ACHA + .30 * i, .28, (40, 40, 43, 40, 47, 46, 43, 40)[i % 8], 60 + min(34, 2 * i)) for i in range(int((CLARO - ACHA - .1) / .30))]; [nota('viol', ACHA + .6 + 1.8 * i, 1.9, n, 62 + 7 * i) for i, n in enumerate([71, 74, 76, 79])]; [nota('trompa', PULA + 1.5 * i, 1.6, n, 74 + 4 * i) for i, n in enumerate([47, 50, 52, 55])]; [nota('tuba', PULA + 1.5 * i, 1.6, n, 78) for i, n in enumerate([28, 31, 33, 35])]; [P('tambor_%d' % (1 + i % 3), PULA + .6 * i, .28 + .02 * i, d=.8) for i in range(10)]; C.golpe(PULA, .4); C.golpe(LAM, .45); C.cresc(CLARO, 2.6, .5)
C.golpe(CHAO, .7, d=5); C.cama(CHAO + .1, Z - CHAO, (28, 40), 80, 1.3); [nota('trompa', CHAO + .15, 5.4, n, 84) for n in (47, 52)]; nota('viol', CHAO + .15, 5.6, 76, 80); [nota('piano', CHAO + 1.2 + .9 * i, 4, n, 50) for i, n in enumerate([88, 83, 79, 76])]
t_ = lambda x: np.arange(len(x)) / SR
W = lambda x: x * np.interp(t_(x), [0, T0 - .02, T0 + .12, T0 + .5, CLARO, CLARO + .10, PENA + .4, PENA + .6, Z - .3, Z, PR - .01, PR + .03, K + 17.9, K + 18.2, 1e4], [1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1])[:, None]
C.fecha(sys.argv[3], GE=1.0, sala={**{f'c13_{i:02d}': (SALA, .02) for i in range(1, 11)}, 'c13_11': (SALA, .05), 'c13_12': (SALAO, .40)}, fm=lambda m, x: (W(m), W(x)))
