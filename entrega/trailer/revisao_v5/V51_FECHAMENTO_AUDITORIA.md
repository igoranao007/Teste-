# Diretiva Final de Fechamento — Etapa A: auditoria da versão-base

**Versão-base:** não recebi nenhum arquivo chamado `TRAILER OFICIAL (1).mp4`. Por isso usei como base a última versão entregue, `entrega/trailer/TRAILER_OFICIAL_v5.mp4`. Se o "(1)" for outro arquivo, a auditoria precisa ser refeita.

**Dados técnicos:**
- Duração: 1:57,5.
- Resolução e cadência: 1920×1080, 30 qps.
- Formato: letterbox 2,39:1.
- Montagem: `tools/trailer_v5.py`. Trilha: `tools/trilha_v5.py`.

**Como foi assistido:**
- O vídeo inteiro em folhas de 2 quadros por segundo.
- Os trechos-problema em tamanho real.
- O volume do áudio medido em janelas de 3 s.

## Sequência
| tempo | cena (arquivo) | cidade / província | o que mostra |
|---|---|---|---|
| 0:00 | 117-v4-abertura | — | o país de cima, de dia — UM PAÍS. |
| 0:06 | 121-v5-sc-antes | Santa Clarissa / Santa Barbara | a rua viva, a ameaça, o míssil, o impacto na igreja, a fuga |
| 0:19 | 124-v5-sc-depois | Santa Clarissa | a mesma rua à noite, destruída |
| 0:28 | 125-v5-cruz-formosa | Cruz Formosa / St. Albans | tanques, tiros, míssil antitanque, resposta, o escudo partido |
| 0:44 | 127-v5-monte-calvario | Monte Calvário / Aurum Port | mísseis no comércio, desabamento, fuga |
| 1:03 | 128-v5-aulton | Aulton / Casmiron | mísseis nas torres, o ursinho |
| 1:16 | 129-v5-aulton-depois | Aulton | a cidade arrasada, os mortos |
| 1:25 | 126-v5-bandeiras | — | as 4 bandeiras provinciais — NENHUMA IDENTIDADE SOBROU. |
| 1:37 | 106 · 105 · 106 | — | Barloth rasga → o mapa parte (DUAS PARTES.) → título, estreia, Toca |

## Elementos aprovados (preservar)
- Título, logo, estreia e a Toca no fim.
- O desenho das 5 bandeiras.
- A cena de Barloth (106).
- O mapa e as fronteiras (105). Não mexo.
- Os letreiros de cidade e província, decididos pelo diretor em 2/12.
- A frase NENHUMA IDENTIDADE SOBROU.
- A estrutura de causa e consequência das 4 cidades (V5).
- O acabamento: faixas, granulação, vinheta.

## Problemas encontrados
| # | tempo | cena | problema | gravidade | onde está o defeito | correção |
|---|---|---|---|---|---|---|
| 1 | 0:17 → fim | trilha | A Música 2 ("Doom Approaches") é uma vinheta de 15 s repetida ~6 vezes. O diretor disse que "não faz muito sentido". | **Alto** | escolha da faixa (só existe esse trecho curto) | Trocar por uma peça orquestral longa, sem laço, mantendo 2 músicas. |
| 2 | 1:25 → 1:50 | trilha | O som "de suspense" nas bandeiras e no mapa (braam distorcido, taiko a cada corte, riser, drones) "ficou ruim", segundo o diretor. | **Alto** | desenho de som | Tirar tudo isso e deixar só o som do que está na tela. |
| 3 | 0:32 e 0:38 | 125 | As mortes dos defensores acontecem a 70–135 m da câmera e quase não se veem. Na prática não existe o "plano de consequência" (§5). | **Alto** | câmera | Corte de ação curto, de frente pro ninho atingido, a ~15 m (respeita o mínimo de ~14 m). |
| 4 | 1:07 → 1:35 | montagem | 28 s sem nenhum texto. O diretor disse "deveria ter mais textos". | Médio | montagem | 3 frases curtas novas, como proposta para o diretor validar. |
| 5 | 0:53,5 → 0:54,5 | 127 | A câmera atravessa a poeira do 3º desabamento e a tela lava por ~1 s. | Médio | efeito (opacidade da poeira) | A poeira cai mais cedo e mais forte quando a câmera chega. |
| 6 | 1:29–1:32 | 126 | O rasgo de St. Albans é discreto: as tiras voam juntas e parecem uma bandeira inteira. | Médio | simulação do pano | Rasgo inteiro até o mastro; a tira de cima se solta e o vento a leva. |
| 7 | 0:06–0:19 | 121 | Com 12 modelos para 25 pessoas, alguns personagens se repetem no quadro. | Baixo | elenco disponível | Não corrigido nesta rodada (ver "permanece"). |
| 8 | 0:15–0:17 | 121 | O rastro do 2º míssil quase não aparece. | Baixo | efeito | Não corrigido nesta rodada (o 1º míssil já mostra a origem). |

Nenhum defeito **crítico**: não encontrei erro de geografia, de bandeira, de continuidade, modelo quebrado nem ação incoerente.

**Itens da diretiva sem defeito encontrado nesta auditoria:** igreja, infraestrutura de Santa Clarissa, vida cotidiana, NPCs, veículos, identificação das cidades e mapa. Já foram corrigidos e conferidos na V5 (relatórios F2–F6).
