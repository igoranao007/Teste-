"""EP2 · PARTE 1 — lê as falas direto do roteiro aprovado (entrega/ep2/ROTEIRO_EP2_PARTE1.md): uma fonte só pra voz, legenda e boca.
uso: python3 tools/falas_ep2_p1.py            → lista (id, quem, texto)
ids: c02_01 = cena 2, primeira fala. IGNORA o que é só ação."""
import re, os, json, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEM = {'IGOR': 'igor', 'GAUL': 'gaul', 'DOM': 'dom', 'MOBOS': 'mobos', 'ITTU': 'ittu', 'NARRADOR': 'narrador', 'REPÓRTER': 'reporter', 'OLIVEIRA': 'oliveira', 'LUAN': 'luan', 'GUSTA': 'gusta', 'PEDRO': 'pedro', 'QUAZIN': 'quazin', 'DONA CÉLIA': 'celia', 'MENINO': 'menino'}
def falas(arq='entrega/ep2/ROTEIRO_EP2_PARTE1.md'):
    t = open(os.path.join(R, arq), encoding='utf-8').read(); F = []
    for n, corpo in re.findall(r'### CENA (\d+) ·(.*?)(?=\n### CENA |\Z)', t, re.S):
        for k, (q, tx) in enumerate(re.findall(r'\*\*([^*\n]+?)(?: \([^)]*\))?:\*\* "([^\n]+)"', corpo), 1): F.append((f'c{int(n):02d}_{k:02d}', QUEM[q], tx))
    return F
# como se ESCREVE pro programa de voz ler certo (a legenda continua igual ao roteiro)
# RETOQUE: fala que o programa lia errado → jeitos de escrever, um por tomada nova (a partir da 4ª do Igor / 3ª dos outros)
RETOQUE = {'c02_12': ['Eu sei, eu assinei os papéis. Os outros trêze morreram da doença.', 'Eu sei, eu assinei os papéis. Os outros trêizi morreram da doença.', 'Eu sei, eu assinei os papéis. Os outros treze, eles morreram da doença.'], 'c02_23': ['Rapaz? Que rapaz?', 'Mas que rapaz?', 'Quê? Que rapaz, Gaúl?'], 'c02_15': ['Tava. E eu nem encostei nela. O á érre gê não faz nada do zero, ele tira de quem tiver mais perto.', 'Tava. E eu nem encostei nela. O a-erre-gê não faz nada do zero, ele tira de quem tiver mais perto.']}
BASE = {'c02_12': 3, 'c02_23': 3, 'c02_15': 2}
def dito(tx, id='', i=0):
    if id in RETOQUE and i >= BASE[id]: tx = RETOQUE[id][(i - BASE[id]) % len(RETOQUE[id])]
    for a, b in [('Gaul', 'Gaúl'), ('Mobos', 'Móbos'), ('ARG', 'A R G'), ('1952', 'mil novecentos e cinquenta e dois'), ('1980', 'mil novecentos e oitenta'), ('1991', 'mil novecentos e noventa e um'), ('Barloth', 'Bárlot'), ('Research Center', 'Risârtch Cênter'), ('Research', 'Risârtch')]: tx = tx.replace(a, b)
    return tx
if __name__ == '__main__':
    for f in falas(): print(*f, sep=' | ')
