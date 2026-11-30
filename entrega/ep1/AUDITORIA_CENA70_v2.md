# CENA 70 — BASE DO DOM — v2 (30/11)

Entrega: `entrega/ep1/70-base-dom_v2.mp4` (73,4 s). v1 preservada (`70-base-dom_v1.mp4`, `videos/70-ep1-base-dom/index_v1.html`, `lib/basedom.js`).

## Pedidos do diretor → o que foi feito
| Pedido | Feito | Prova |
|---|---|---|
| Pesquisar gestos humanos / um pacote de animação (muita repetição) | **3 pacotes baixados**: Motifect *Emotes & Social* (30) e *Daily Life* (40), Quaternius *UAL 2* (CC0). Os 70 gestos Motifect foram passados pro esqueleto do Dom, do Luan e do Oliveira (`tools/animar_gestos_v3.sh` → `*_anim_v3.glb`): falar com as mãos, explicar, "nem pensar", braços cruzados, mão no queixo, dar de ombros, negar/acenar com a cabeça, sentar ereto… Cada fala usa um gesto diferente, com mistura de 0,45 s entre eles; a virada pro Dom usa o passo de giro (`m_turn_180`), sem rodar parado no lugar | `auditoria70/4_gestos_motifect_luan.jpg` |
| Ambiente mais escuro, sombrio | concreto escuro, luz baixa e quente só na mesa de guerra; as fontes são o telão e os monitores | folhas a 3 qps |
| Braço e mão do Dom pretos | o Dom é **silhueta inteira** (corpo, braços, mãos, chapéu, véu); um fio escuro de contraluz (a cor dos monitores) desenha só os braços e as mãos, pros gestos lerem em silhueta | `auditoria70/1_dom_v1_x_v2.jpg` |
| O Dom não pode falar de costas pros dois; tem que estar à frente, em outro lugar | nova sala (`lib/basedom2.js`): telão no fundo com Oliveira e Luan; o Dom na OUTRA PONTA, num estrado, de frente pra eles; os dois **viram** pra ele depois da primeira pergunta | idem |
| Dedo fazendo o gesto de "não" | no "não, não, não, não" a mão sobe ao lado da cabeça (fora da aba do chapéu, pra ler em silhueta), o indicador esticado balança e a cabeça nega junto | idem (48 s) |
| As mãos juntas tipo Sasuke estavam erradas | refeito: cotovelos abertos apoiados na mesa (mesa de comando alta, porque o braço do modelo é curto), antebraços em V, mãos entrelaçadas na frente da boca (fora do véu) | idem (69,5 s) |
| O Oliveira tem mandíbula: deve mexer a boca | osso `jaw` novo (`tools/blender/mandibula_oliveira.py`, 223 vértices da mandíbula de baixo); calado fica de boca quase fechada, falando abre com a voz | `auditoria70/3_mandibula_oliveira.jpg` |
| Livros repetidos; falta sentido de guerra | estantes de 3 tipos diferentes (já com livros variados) e nada repetido em sequência; **mesa de guerra** com o mapa de Barloth, alfinetes, blocos de tropa e régua; arsenal com suportes de fuzis/submetralhadora, armários, caixas de munição, baú, sacos de areia, cilindros; estação de rádio, quadro de mapas, prateleira com kit médico, capacete, máscara de gás, caixa de ferramentas | `auditoria70/5_sala_de_guerra_iluminada.jpg` |

## Verificação
- Vídeo inteiro a 3 qps (220 quadros) lido; closes do Dom (com modo de inspeção em cinza, pra ver as mãos), da boca do Oliveira e dos gestos.
- Achados e corrigidos na conferência: os olhos sumiam atrás do véu preto; as mãos e o dedo se perdiam contra a carcaça preta dos monitores (atrás do Dom ficou um painel aceso); as mãos entrelaçadas ficavam dentro do véu e os cotovelos apontavam pra dentro; as armas estavam atrás dos suportes; rostos escuros demais nos planos de fala; plano do Oliveira de costas.
- Pés no chão: os gestos novos flutuavam 8–17 cm (o `aterrar.py` só tratava os clipes antigos) → corrigido; QA: 127 clipes OK em cada personagem (os 2 avisos restantes já existiam na v2 e não são usados).
- Áudio (MP4 final): cada fala começa a ±0,2 s do previsto; pico −3,4 dBFS. Passos e armadura na virada.

## Limitações
- Silhueta pura de frente esconde o que está na frente do corpo; por isso o fio de contraluz nos braços (o Dom continua preto).
- A mesa do Dom é alta (o braço dele mede 20 cm até o cotovelo: numa mesa baixa os cotovelos não apoiam).
