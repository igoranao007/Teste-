"""EP2 parte 1, cena 13L (teste): o Luan no telhado. uso: python tools/som_ep2_c13l.py <falas> <vsco-2-ce> <saida.wav> <pastas…>
O Dom sai do rádio do planador (agudo, com chiado que abre e fecha); a torcida lá embaixo; vento; a música só entra no "Isso te atrapalha?" e para no "Não."."""
import sys, json; from somcena import *; from som_voo import motor
C = Cena('c13l', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota, FIM = C.e, C.f, C.P, C.A, C.nota, C.dur
globals().update({k: v for k, v in json.load(open(f'{R_}/material/ep2/marcas_c13l.json')).items() if k != 'cortes'})
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r)))
# lugar: vento em cima, cidade e gente saindo bem longe; no plano do povo a rua chega mais perto
A('vento_1', 0, FIM, .15, ent=2, sai=3, fx=lp(1500)); A('cidade_1', 0, FIM, .13, ent=2.5, sai=3, fx=lp(1300)); A('estadio_1', 0, MERG, .085, ent=2.5, sai=4, fx=lp(650)); A('multidao_1', e(4) - 1.95, 5.6, .17, ent=.5, sai=.8, fx=lp(2000))
for t, g, p in ((3.2, .10, -.5), (15.4, .08, .5), (33.6, .15, .3), (42.0, .06, -.4)): P('carro_%d' % (1 + int(t) % 3), t, g, p, ent=.4, sai=1.2, d=3.5, fx=lp(900))
# o pano na lâmina: uma passada por vez, com o fio da faca aparecendo em algumas
lim = lambda a, b: [a + i * .806 for i in range(int((b - a) / .806))]
for i, t in enumerate(lim(.5, RAD) + lim(e(2) - .1, e(3) + 1.0)): perto = 1 if t > 12.0 and t < RAD else .62 if t > 6.4 else .30; P('pano_%d' % (1 + i % 3), t, .30 * perto, .1, a=.1, d=.62, ent=.06, sai=.3, fx=af(1.05 + .1 * (i % 2))); (i % 3 == 0) and P('lamina_%d' % (1 + i % 3), t + .1, .085 * perto, .1, d=.7, ent=.04, sai=.45, fx=af(1.12))
# rádio: clique, chiado que abre antes de cada fala e fecha depois
P('clunk_2', RAD - .05, .10, .4, d=.25, fx=af(1.7)); P('bip_1', RAD + .04, .10, .4, d=.35)
for a, b in ((RAD + .12, e(1)), (e(1), f(1) + .35), (e(3) - .35, f(3) + .4), (e(5) - .55, f(5) + 1.5)): A('estatica_1', a, max(.2, b - a), .055 if b - a > .2 else .03, ent=.05, sai=.10, fx=lambda y: filt(filt(y, 'high', 700), 'low', 3400))
for t in (f(1) + .35, f(3) + .4, f(5) + 1.5): P('clunk_3', t, .07, .4, d=.18, fx=af(2.0))
# respiração na máscara, nos planos perto
for i, t in enumerate((7.6, 11.0, 21.6, 36.2, 40.6, 43.6, f(6) + .55)): P('respira_%d' % (1 + i % 3), t, .11, 0, d=1.7, ent=.25, sai=.7, fx=af(.86, lp(1600)))
# o lenço: abre, bate no vento, some no casaco
P('pano_2', LEN - .25, .26, .1, d=.8, ent=.05, sai=.4); A('lona_1', LEN + .3, e(6) + 1.0 - LEN, .045, ent=.5, sai=.5, fx=lambda y: filt(y, 'high', 380)); P('pano_3', PES + .05, .30, .0, d=.9, ent=.05, sai=.4); P('pano_1', PES + .75, .22, .0, d=.6, ent=.05, sai=.3)
# levanta, bainha, anda, sobe, trava os pés
P('pano_1', SOBE + .1, .44, -.1, d=1.0, ent=.08, sai=.5, fx=af(.9)); P('lamina_2', SOBE + 1.02, .34, 0, d=.6, ent=.02, sai=.3, fx=af(.92)); P('trava_1', SOBE + 1.42, .34, 0, d=.3)
for i, t in enumerate((ANDA + .35, ANDA + .92, ANDA + 1.48, ANDA + 2.05, ANDA + 2.55)): P('passos_%d' % (1 + i % 3), t, .30, .1 + .08 * i, d=.42, ent=.004, sai=.2, fx=af(.95, lp(2400)))
P('metal_1', PIS + .92, .42, .1, d=.6, fx=af(.8)); P('metal_2', PIS2 + .52, .46, .1, d=.6, fx=af(.75)); P('trava_2', PIS2 + .62, .42, .1, d=.4)
# liga: sobe a turbina; daqui o motor segue o voo de verdade
P('liga_1', LIGA - .15, .52, .1, sai=.6, fx=af(.95)); P('servo_1', LIGA + .35, .16, .1, d=.9); P('servo_2', TAK - .1, .13, 0, d=.8)
print('rasantes', motor(C, R_, 'c13l', 1.75, desde=LIGA + .1, ate=APAG + .3)); por(C.X, grave(2.0, 74, 32, 1.8), LIGA + .05, .30); P('whoosh_2', MERG - .25, .62, .1, d=1.4, ent=.35, sai=.7, fx=af(.8)); por(C.X, grave(2.4, 82, 30, 1.7), MERG + .95, .75); P('clunk_1', APAG, .05, .2, d=.2, fx=lp(1200))
# música: quase nada; uma nota segura a pergunta, cala no "Não.", volta grave quando ele liga e larga no escuro
C.cama(.8, RAD - .6, (33, 40), 26, .42); C.cama(f(5) + .2, e(6) - f(5) - .5, (33, 40, 41), 34, .85); nota('pianoG', LEN + .6, 4, 57, 34); nota('pianoG', LEN + 2.3, 4, 60, 30); nota('pianoG', LEN + 3.9, 3, 56, 32); C.cama(LIGA, MERG - LIGA + 1.2, (33, 40, 45), 46, 1.0); C.cresc(MERG + .95, 2.2, .20); C.golpe(MERG + .95, .30); C.cama(MERG + 2.0, FIM - MERG - 2.4, (33, 40), 34, .7); nota('pianoG', APAG + .35, 3, 45, 40)
# a voz do Dom passa pelo alto-falantinho; a do Luan fica seca, no ar aberto
SECO = ir(.35, 2600, 9); T_ = np.arange(C.N) / SR; m = np.zeros(C.N)
for n in (1, 3, 5): m = np.maximum(m, np.clip((T_ - e(n) + .06) / .03, 0, 1) * np.clip((f(n) + .5 - T_) / .1, 0, 1))
def fv(v): r = filt(filt(v, 'high', 330, 3), 'low', 3300, 3); r = np.tanh(r * 3.6) / 3.0; r *= np.array([.92, 1.08]); return v * (1 - m[:, None]) + (r * 1.05 + v * .10) * m[:, None]
C.fecha(sys.argv[3], {f'c13l_{n:02d}': (SECO, .05) for n in range(1, 7)}, GM=.8, GE=.62, fv=fv)
