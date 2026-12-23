"""TRAILER DO EP2 — linha do tempo única (som e imagem leem daqui). Cada plano: (página, começo dentro da página, duração). FALAS: id → (página, segundo dentro da página)."""
PLANOS = [('161-ep2-vhs', 0, 13.8), ('162-ep2-lab', .6, 13.2), ('163-ep2-porta', 0, 8.0), ('164-ep2-cidade', .2, 6.4), ('165-ep2-tvs', 0, 8.7), ('166-ep2-pedro', 0, 7.4),
          ('167-ep2-dom', 0, 19.2), ('preto', 0, 1.9), ('168-ep2-terraco', 0, 36.6), ('169-ep2-final', 0, 11.4)]
T0, t = {}, 0.0
for p, a, d in PLANOS: T0[p[:3]] = t - a; t += d          # T0[pág] + segundo local = segundo no trailer
TOTAL = t
FALAS = {'i1': ('162', 9.0), 'i2': ('163', 2.9), 'i3a': ('167', .35), 'i3b': ('167', 5.35), 'd1': ('167', 14.0), 'q1': ('168', 6.4), 'o1': ('168', 15.9), 'q2': ('168', 28.3)}
em = lambda pag, s: T0[pag] + s
if __name__ == '__main__': print({k: round(v, 2) for k, v in T0.items()}, 'TOTAL', TOTAL)
