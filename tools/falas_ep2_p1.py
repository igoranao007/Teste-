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
RETOQUE |= {'c11_10': ['Expurgo...', 'Expúrgo.', 'Êxpurgo.', 'Vai se chamar Expurgo.'], 'c11_08': ['Eles vão sair. Eu vou pedir direito.', 'Vão sim. Eu vou pedir direito.'], 'c05_07': ['Dominó não tem peça repetida, Igor. Tu trouxe peça de casa?', 'Dominó, não vem repetido, Igor! Tu trouxe peça de casa?'], 'c05_11': ['E tu, falou o quê?', 'E tu falou o que pra ela?'], 'c05_16': ['É... Deve ter sido.', 'É, deve ter sido sorte.'], 'c05_17': ['Eu te vi com o Mobos hoje no corredor. Vocês tavam bem, hein? Apertando a mão.'] * 2, 'c05_20': ['Não. Tu vai ficar bravo comigo. Joga aí.', 'Não, porque tu vai ficar brabo comigo. Joga aí.'], 'c05_22': ['Fala, ué.', 'Então fala.'], 'c10_03': ['Quem foi que te contou?', 'Quem te contou isso?', 'Quem foi que te falou isso?'], 'c10_04': ['Tu tá pendurado aí, e é isso que tu quer saber?'] * 2, 'c10_06': ['Tu falou de dominó, Igor!'] * 2, 'c10_10': ['Tu não deve saber nem o nome deles.', 'Aposto que tu nem sabe o nome deles.', 'Tu nem sabe o nome deles, né?'], 'c10_13': ['Eu só soube das fábricas ontem de noite! E tu? Tu andou do lado dele três meses! Eu vi vocês apertando a mão!'] * 2, 'c10_14': ['Eu fui implorar pra ele!', 'Eu fui lá implorar pra ele!', 'Eu fui pedir pra ele parar! Eu implorei!'], 'c10_17': ['E as pessoas da ala?', 'E as pessoas daquela ala?', 'E as pessoas que tavam lá dentro?'], 'c10_22': ['E aí tu matou ele.', 'E aí, tu matou ele.'], 'c10_25': ['E a menina do hospital? Tu quer que eu volte lá e fale o quê pra ela?'] * 2, 'c10_29': ['Os treze não mereciam. Mas e um cara igual ao Mobos? E um que mata por dinheiro? Se um desses paga pela vida daquela menina, me explica onde é que isso tá errado.'] * 2, 'c10_33': ['Isso é a tua letra. Não contar ao catorze. Tu tá preocupado com quem escolhe? Tu passou três meses escolhendo por mim. E nem o meu nome tu escreveu.'] * 2, 'c10_38': ['Nem pra isso tu veio, Igor? Tu sempre escapa! Sempre!'] * 2 + ['Nem aqui tu veio, Igor? Tu sempre escapa! Sempre!'], 'c09_01': ['Presidente? Mobos? É o Igor. Eu vou entrar, tá?'] * 2}
BASE = {k: 1 for k in RETOQUE} | {'c02_12': 3, 'c02_23': 3, 'c02_15': 2}
def dito(tx, id='', i=0):
    if id in RETOQUE and i >= BASE[id]: tx = RETOQUE[id][(i - BASE[id]) % len(RETOQUE[id])]
    for a, b in [('Gaul', 'Gaúl'), ('Mobos', 'Móbos'), ('ARG', 'A R G'), ('1952', 'mil novecentos e cinquenta e dois'), ('1980', 'mil novecentos e oitenta'), ('1991', 'mil novecentos e noventa e um'), ('Barloth', 'Bárlot'), ('Research Center', 'Risârtch Cênter'), ('Research', 'Risârtch')]: tx = tx.replace(a, b)
    return tx
if __name__ == '__main__':
    for f in falas(): print(*f, sep=' | ')
