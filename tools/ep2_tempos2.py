"""TRAILER DO EP2, versão 2 — linha do tempo única (som, imagem e legendas leem daqui). Cada plano: (página, começo dentro da página, duração). FALAS: id → (página, segundo dentro da página)."""
PLANOS = [('161-ep2-vhs', 0, 13.8), ('172-ep2-lab2', .6, 13.0), ('173-ep2-porta2', 0, 9.1), ('164-ep2-cidade', .2, 6.4), ('175-ep2-tvs2', 0, 8.7), ('176-ep2-pedro2', 0, 7.4),
          ('177-ep2-dom2', 0, 19.5), ('preto', 0, 1.3), ('178-ep2-quazin', 0, 11.3), ('179-ep2-chegada', 0, 14.9), ('180-ep2-mascara', 0, 19.6), ('169-ep2-final', 0, 11.4)]
T0, t = {}, 0.0
for p, a, d in PLANOS: T0[p[:3]] = t - a; t += d          # T0[pág] + segundo local = segundo no trailer
TOTAL = t
FALAS = {'i1': ('172', 9.0), 'i2': ('173', 3.1), 'i3': ('175', .7), 'i4': ('176', 1.4), 'i5': ('177', .7), 'd1': ('177', 15.1), 'q1': ('178', 5.9), 'o1': ('179', 8.3), 'q2': ('180', 9.0)}
# LEGENDAS: (fala, de, até, texto) em segundos dentro da fala (até None = fim da fala + .45). * = voz em off (itálico)
LEG = [('i1', 0, None, 'Gaul... precisamos conversar.'), ('i2', 0, 2.2, '*Sei que você está sumido há um bom tempo.'), ('i2', 2.3, None, '*Há quatro anos.'), ('i3', 0, None, '*E a guerra... já começou.'),
       ('i4', 0, 1.25, '*O Dom se rebelou.'), ('i4', 1.3, None, '*Ele não aceitou que estava errado.'), ('i5', 0, 1.6, '*Ele se separou de nós.'), ('i5', 1.7, None, '*E ninguém sabe onde ele está.'),
       ('d1', 0, 2.2, 'Você sabia disso, Igor!'), ('d1', 2.3, None, 'A culpa é tua!'), ('q1', 0, .7, 'Por quê?!'), ('q1', .74, None, 'Por que estão fazendo isso?!'),
       ('o1', 0, 2.5, 'Você está no lado errado, Quazin.'), ('o1', 2.55, None, 'Você ainda tem chance de ficar vivo.'), ('q2', 0, 2.3, 'Sangue de inocentes está em suas mãos.'), ('q2', 2.35, None, 'Jamais estarei ao lado de genocidas.')]
em = lambda pag, s: T0[pag] + s
if __name__ == '__main__': print({k: round(v, 2) for k, v in T0.items()}, 'TOTAL', TOTAL)
