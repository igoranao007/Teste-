"""EP2 parte 1 v3 — falas que ENTRAM nos Blocos 1 e 2. (id, quem, texto da legenda, como se fala | None, direção (vox) ou (exagero, cfg, temperatura) (cb))"""
V3B = [
 # regravadas: saíram com defeito na v2
 ('c03_03', 'mobos', 'Levantou como? Eu vi a ficha desse rapaz. Ele não tinha nem um mês de vida.', None, 'low, intrigued, serious boss'),
 ('c05_17', 'igor', 'Te vi com o Mobos hoje no corredor. Vocês tavam bem, hein? Apertando a mão.', None, (.45, .5, .7)),
 ('c10_06', 'dom', 'Tu falou de dominó, Igor!', None, (.75, .4, .75)),
 # 4 · o aperto de mão: ele tava indo contar
 ('c04_10', 'igor', 'Dom, senta aí que eu preciso te falar um negócio... Não.', None, (.5, .45, .75)),
 ('c04_11', 'igor', 'Dom, lembra dos outros treze? ...Não, assim também não.', None, (.5, .45, .75)),
 ('c04_12', 'mobos', 'Igor! Esse pudim aí é pra mim?', None, 'cheerful, friendly boss, surprised to see him'),
 ('c04_13', 'igor', 'É... é do Dom.', None, (.45, .45, .75)),
 ('c04_14', 'mobos', 'Bom rapaz, o Dom. Entende as coisas rápido.', None, 'satisfied, calm, slightly cold'),
 # 8 · o Dom sozinho com as fichas (lendo baixinho, contente)
 ('c08_20', 'dom', 'Dona Lourdes.', 'Dona Lourdes.', (.35, .5, .65)),
 ('c08_21', 'dom', 'João. Cícero.', 'João... Cícero.', (.35, .5, .65)),
 ('c08_22', 'dom', 'Dona Rita. Antônio.', 'Dona Rita... Antônio.', (.35, .5, .65)),
 # 5 · o dominó
 ('c05_30', 'dom', 'Semana que vem eu trago o meu. O meu tá completo.', None, (.45, .5, .7)),
 ('c05_31', 'igor', 'Combinado.', None, (.45, .5, .7)),
 # 6B · hoje
 ('c6b_01', 'dom', 'Não, mãe, tô comendo direito. ...Tô. Hoje foi pudim.', None, (.45, .5, .7)),
 ('c6b_02', 'dom', 'O Igor? O Igor é gente boa demais, mãe. É ele que fica de olho em mim. ...Tá. Eu falo pra ele que a senhora mandou um beijo.', None, (.45, .5, .7)),
 ('c6b_03', 'igor', 'Amanhã. Amanhã eu conto.', None, (.35, .45, .7)),
 # 7 · a TV do refeitório
 ('c07_10', 'funcionaria', 'Dom... tu era amigo dele, não era?', None, 'low voice, careful, sad for him'),
 # 8C · a porta
 ('c8c_01', 'mobos', 'Entra, rapaz. Fecha a porta.', None, 'friendly but cold, inviting him in'),
 # 10B · a chuva
 ('c0b_10', 'oliveira', 'O senhor quer que eu pare?', None, 'low, respectful, careful'),
 ('c0b_11', 'dom', 'Não. Segue.', None, (.4, .5, .7)),
 # 11 · o expurgo: por que o Luan volta
 ('c11_60', 'luan', 'Eu trabalhei numa dessas. Dois anos. Entro lá de olho fechado.', None, 'dry, cold, matter of fact'),
 ('c11_61', 'oliveira', 'E saiu por quê?', None, 'curious, flat'),
 ('c11_62', 'luan', 'Minha mãe ficou doente.', None, 'quiet, dry, hiding the pain'),
 # 12 · as duas horas que ele desperdiçou
 ('c12_20', 'gusta', 'Igor... e se ele tava avisando alguma coisa?', None, 'worried, on the phone at night, low voice'),
 ('c12_21', 'igor', 'Ele tava contando da cura, Gusta.', None, (.45, .5, .7)),
 ('c12_22', 'gusta', 'Ele falou "vocês precisam". Precisam do quê?', 'Ele falou, vocês precisam. Precisam do quê?', 'worried, thinking, on the phone'),
 ('c12_23', 'igor', '...Amanhã eu ligo pra ele.', None, (.4, .45, .7)),
]
