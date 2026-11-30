# KESSINBURGH — REVISÃO TÉCNICA DA V4 → V5 (30/11)

Entrega: `entrega/ep1/69-kessinburgh_v5.mp4` (50,0 s · 30 qps · 1500 quadros). A V4 continua preservada (`69-kessinburgh_v4.mp4`,
`videos/69-ep1-kessinburgh/index_v4.html`, `cena69_v4()` no som).
Decisão do diretor nesta revisão: **o Zangão da cena é o MILITAR** (a folha descrita era a do original; perguntei e foi mantido o militar).

## Etapa 1 — Inventário
| Personagem | Arquivo usado na cena 69 | Referência | Rig |
|---|---|---|---|
| Dod | `dod/modelo/dod_farda_v4_anim_v2.glb` + cabeça de gato (`T.dod`) | `dod/inspecao/folha_dod_v4.jpg` | corpo base + dedos |
| Corsa | `corsa/corsa_militar_anim_v2.glb` | `corsa/folha_corsa_militar.jpg` | base + dedos |
| Entrada | **`entrada/entrada_militar_anim_v3.glb` (novo: luvas)** | `entrada/folha_entrada_militar.jpg` | base + dedos |
| Zangão | **`zangao/zangao_militar_anim_v4.glb` (novo: mitene)** | `zangao/folha_zangao_militar.jpg` (+ `folha_zangao_original.jpg` p/ rosto/bigode/proporção) | 22 ossos + dedos (v3) |
Cenário: pacote "Low Poly PSX Bunker" (itch.io, juggypuggy, CC0). Som: `tools/som_ep1.py` → `audio/synth.py`; vídeos do Corsa em `referencia/derivados/` (fora do git).

## Etapa 2 — Comparação com as fichas (`auditoria69/12_v5_fichas_x_cena.jpg`)
Cada personagem foi carregado EXATAMENTE como a cena carrega e fotografado de frente, 3/4, lado, costas, rosto e sentado, ao lado da ficha.
- **Os quatro modelos batem com as fichas** (cabeça, rosto, roupa, acessórios, paleta, escala) e **cada personagem usa um único arquivo em todos os planos** — não há troca de modelo entre planos.
- **Zangão**: gorro, olhos, bigode Chaplin, colete MOLLE, porta-carregadores, águia na manga, braço-toco: iguais à ficha militar (e rosto/bigode/proporção iguais à original).
  Rig: andar, correr, sentar, gesticular, olhar em volta e pegar na mesa testados no v2 × v3 → deformação idêntica (os dedos novos não quebraram nada).
- **O defeito real estava nas MÃOS** (confirmando o "parece um cotoco"): luvas primitivas de fábrica — Entrada 46 triângulos por mão (dedos em lasca), Zangão 13 (bolota sem polegar). Corsa (54/mão) e Dod leem bem.

## Etapa 3 — Diagnóstico (V4) e Etapa 5 — Correção
| # | Problema na V4 | Causa (medida) | Correção na V5 | Prova |
|---|---|---|---|---|
| 1 | Mãos do Entrada e do Zangão "cotoco"/invisíveis | luvas de 46 e 13 triângulos por mão | **luvas modeladas** no Blender sobre os ossos existentes (`tools/blender/luvas_novas.py`): Entrada = palma, 4 dedos com 3 falanges, polegar, punho, oliva com palma de couro (ficha); Zangão = mitene com polegar e punho escuro (oliva da ficha) | `10_v5_luvas_antes_depois.jpg` |
| 2 | Ritmo acelerado (10 planos em 31,6 s; reações de 1,0 s; cartão de alerta 1,45 s na tela) | tempos curtos | **linha do tempo de 50 s** com fator por plano: abertura ×1,27 · Corsa ×1,5 · mesa ×1,5 · Dod ×1,4 · base quieta ×2,5 · chiado ×1,6 · CARTÃO ×2,55 (3,7 s na tela) · reações ×1,8 (1,8 s cada) · final ×2 | folhas a 3 qps |
| 3 | Zangão e Entrada em volta de um caixote com latas | composição | **MESA de refeição** (mesa do pacote, sob a luminária), frente a frente: pratos de ágata, canecas, talheres, chaleira, latas abertas, pão na tábua | `11_v5_mesa_antes_depois.jpg` |
| 4 | Refeição sem ações reais | atuação | Entrada come DO PRATO (o tronco inclina pra alcançar), pega a CANECA pela alça e bebe (a caneca só sai da mesa quando a mão fecha), olha o relógio da parede, olha o Zangão; o Zangão leva a lata à boca e olha o Entrada | idem |
| 5 | Risada do Corsa discreta | amplitude | mais sacudida + 3 tapas na coxa (som no mesmo quadro) | folha 14–19 s |
| 6 | Close do Dod escuro (de costas pra luz) | chave vinda das costas dele | **luz por plano** (chave pela frente do Dod; do lado do monitor no Corsa); ambiente geral mais claro | folha 26–31 s |
| 7 | Fim do travelling da mesa cortava a cabeça do Zangão | enquadramento | travelling refeito, os dois inteiros até o corte | idem |
| 8 | Plano final: câmera parada 4 s com todos imóveis | — | avanço lento pro telão mantendo os quatro em quadro | folha 45–49 s |
| 9 | **Áudio dos vídeos do Corsa vazava depois do clique** (Igor +0,55 s, pardal +0,35 s) — som "atrasado" | arquivos mais longos que o tempo do vídeo na tela | cada áudio cortado (com fade de 40 ms) exatamente no clique | durações 1,95 s / 1,80 s = tempo na tela |
| 10 | **Ambiente do bunker sumia aos 6 s** | o loop tem 6,2 s e tocava uma vez | loop emendado até o fim | janelas de 0,5 s: sem silêncio indevido |
| 11 | Colheradas do Zangão sem colher | som da v3 | sons do talher só nas colheradas do Entrada (calculadas pelo ciclo dele); caneca volta pra mesa com som; relógio 1 tique/s | — |

## Etapa 6 — Auditoria
- **Imagem**: o vídeo final inteiro extraído a 3 qps (150 quadros, 7 folhas) e lido; trechos alterados depois relidos a 6 qps; closes em resolução cheia das mãos (comer, beber, segurar).
- **Sincronia (medida no MP4 final, quadro da imagem × subida do som)**: Homer + clique −16 ms · chiado do telão −33 ms · cartão + tom de atenção −33 ms ·
  corte pro preto: o som cai de −19 pra −34 dBFS no mesmo quadro (+38 ms) · Igor→pardal: clique programado no quadro da troca (o detector mede +93 ms porque o clique fica sob o áudio do vídeo).
  Tudo dentro de ±1 quadro (33 ms), exceto o caso do detector explicado. Não há atraso fixo na faixa. Pico −0,78 dBFS, −14 LUFS.
- **Falas**: a cena não tem falas (decisão do diretor de 24/11: o quarteto de Kessinburgh não fala) → nada a sincronizar de voz/boca.

## Lista de verificação (ordem de produção)
| Item | Estado |
|---|---|
| Inspeção completa do vídeo | **Corrigido e verificado** (150 quadros + trechos a 6 qps + closes) |
| Modelos de todos os personagens × fichas | **Verificado**: arquivos corretos e consistentes; mãos do Entrada/Zangão **corrigidas** |
| Zangão × referência (folha) + rig 22 ossos | **Verificado** (militar, por decisão do diretor); mitene nova; rig testado |
| Demais personagens | **Verificado**: Dod e Corsa sem defeito de modelo; Entrada com luvas novas |
| Ritmo / tempo de câmera | **Corrigido e verificado** (31,6 → 49 s de ação) |
| Naturalidade (início/fim de movimento, pausas, intenção) | **Parcialmente corrigido**: transições suaves e ações com intenção; continua sendo animação por poses/IK sobre o laço "sentado" (sem captura de movimento) |
| Mesa e refeição | **Corrigido e verificado** |
| Direção de câmera | **Corrigido e verificado** (sem câmera dentro de modelo; sem cortes de personagem nos planos revistos) |
| Áudio: atraso/sincronia | **Corrigido e verificado** (vazamentos eliminados; medido ±1 quadro) |
| Áudio: efeitos, ambiente, picos, silêncios | **Corrigido e verificado** |
| Iluminação | **Corrigido e verificado** (Dod legível; alerta vermelho sem esconder os modelos) |
| Continuidade e física | **Verificado nos closes** (talher na mão, caneca só sai quando a mão fecha, lata na mitene, joelhos sob o tampo) |
| Objetos de itch.io (pratos/talheres/comida) | **Não feito**: o pacote do bunker (itch.io) deu mesa, canecas, chaleira, latas e pote; pratos, talheres e comida foram modelados no estilo PS1. Dá pra trocar por um pacote CC0 do itch.io se o diretor preferir |

## Limitações (ditas com clareza)
- O Zangão é um boneco de braço-toco: ele não alcança a mesa com o braço esticado nem a boca com talher — come da lata. Isso é a anatomia da referência.
- As luvas novas são geometria nova presa ao esqueleto existente (o corpo, a roupa e o rosto não mudaram).
- A cena não tem falas, então não houve sincronia labial a conferir.
