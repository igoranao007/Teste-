# Diretiva Final de Fechamento — relatório da v5.1 (Etapas B–E)

**Arquivo final:**
- `entrega/trailer/TRAILER_OFICIAL_v51.mp4` (1080p) e `TRAILER_OFICIAL_v51_720p.mp4`, fora do git.
- Duração 1:57,5, 1920×1080, 30 qps.
- Montagem: `tools/trailer_v51.py`. Trilha: `tools/trilha_v51.py`. Créditos: `entrega/trailer/CREDITOS_v51.txt`.
- A v5 e os montadores dela continuam intactos.
- Auditoria (Etapa A): `V51_FECHAMENTO_AUDITORIA.md`.

**Como foi conferido (resultado renderizado, não a timeline):**
- O MP4 final inteiro, em 5 folhas de 2 quadros/s (0:00–1:57,5).
- Os 3 trechos corrigidos, nos MP4 de cada cena, a 6–10 quadros/s (em movimento).
- Os 3 textos novos em tamanho real.
- Sincronia: o instante em que o som sobe × o clarão na imagem, em 11 eventos (janelas de 50 ms).
- Volume em janelas de 3 s.
- **Limite:** eu não escuto o áudio. A trilha foi medida, não ouvida, e precisa da escuta do diretor.

## 1. Correções feitas (com o tempo no vídeo)
| # | tempo | o que mudou | prova |
|---|---|---|---|
| 1 | 0:09 → 1:57,5 | **Música.** Continuam só 2 músicas, agora duas peças orquestrais longas de Kevin MacLeod (CC BY 4.0), **sem laço**. Música 1 "The Parting": a vida antes; some enquanto a ameaça cresce. Música 2 "Devastation and Revenge": o zumbido escuro entra com a ameaça (0:09), a orquestra entra **exatamente no impacto da igreja** (0:17,4, medido), a parte orquestral cobre a guerra até 1:29,7 e o fecho da própria faixa (guitarra e voz de luto) leva as bandeiras, Barloth, o mapa e o título até o último segundo. | medição abaixo |
| 2 | 1:25 → 1:50 | **Som das bandeiras e do mapa.** Saíram o braam distorcido, os taikos a cada corte, o riser, os drones e o "Machine War". Ficou só o que está na tela: fogo (Santa Barbara), pano estalando no rasgo (St. Albans), o pano caindo (Aurum Port), vento e cinza (Casmiron), o pano de Barloth e um tremor de terra contido quando o mapa racha. | `tools/trilha_v51.py` |
| 3 | 0:32,1 e 0:38,0 | **Cruz Formosa: plano de consequência.** Depois do tiro no plano aberto, um corte de ~1,1–1,5 s de frente pro ninho atingido, a ~15 m (respeita o mínimo de ~14 m). Dá para ver a explosão no meio dos defensores e quem é jogado longe. Depois volta pro aberto. | `V51_antes_depois.jpg` (linhas 1–2) |
| 4 | 0:53,5 → 0:54,5 | **Monte Calvário: a poeira.** A do 3º desabamento cai para 10% antes de a câmera chegar. A rua, as lojas e os civis ficam visíveis; as colunas de fumaça continuam. | `V51_antes_depois.jpg` (linha 3) |
| 5 | 1:29,9 → 1:32 | **St. Albans: o rasgo.** Agora vai até o mastro, a tira de cima se solta e o vento a leva; a bandeira termina em farrapos. O desenho da bandeira não mudou. Nova opção `arranca` em `lib/bandeira.js`; o que já existia continua igual. | `V51_antes_depois.jpg` (linha 4) |
| 6 | 0:20 · 0:59 · 1:18 | **Mais textos** (pedido do diretor): **TUDO MUDOU.** (Santa Clarissa depois), **UMA CIDADE APÓS A OUTRA.** (saída de Monte Calvário), **NADA FICOU DE PÉ.** (Aulton depois, em cima, para não cobrir os corpos). Mesma tipografia das outras frases, 3,5–4,2 s cada. | `V51_textos_novos.jpg` |

**Sincronia medida no MP4 final** (som sobe × clarão):

| tempo | o que é | som × clarão |
|---|---|---|
| 0:17,40 e 0:18,60 | impactos na igreja | iguais |
| 0:32,10 | tiro 1 | iguais |
| 0:34,10 | míssil antitanque | iguais |
| 0:37,90 → 0:38,10 | tiro 2 → impacto | o som do tiro em 37,90 (clarão da boca no plano aberto); o corte vem em 38,0 e o impacto em 38,10, som e clarão juntos |
| 0:46,70 · 0:48,30 · 0:51,70 | mísseis em Monte Calvário | iguais |
| 1:04,70 · 1:06,30 · 1:10,40 | mísseis em Aulton | iguais |

## 2. Checklist de aceitação (§15)
| Critério | Resultado |
|---|---|
| Trailer assistido integralmente após a última renderização | **APROVADO** para a imagem (folhas a 2 qps + trechos em movimento). O áudio foi **medido, não ouvido**. |
| Igreja de Santa Clarissa revisada | **APROVADO** (V5 F2; não mudou nesta rodada) |
| Infraestrutura urbana de Santa Clarissa convincente | **APROVADO** (V5 F2/F3) |
| Vida cotidiana antes do ataque | **APROVADO** (pedestres, carros, sino — 0:06–0:17) |
| Transição para a destruição compreensível | **APROVADO** (vida → ameaça → míssil → impacto → fuga → depois, à noite; agora com TUDO MUDOU.) |
| Danos urbanos com consequências visíveis | **APROVADO** |
| Cruz Formosa apresenta batalha legível e dinâmica | **APROVADO** (agora com plano de consequência de perto nos dois impactos) |
| Tanques e veículos com animações corretas | **APROVADO** (V5 F4; não mudou) |
| NPCs sem deslizamento ou atravessamentos visíveis | **APROVADO** (V5 F3; os NPCs não mudaram) |
| Cidades e províncias identificadas corretamente | **APROVADO** (letreiros decididos em 2/12, conferidos no mapa oficial) |
| Bandeiras fiéis aos modelos oficiais | **APROVADO** (imagens originais; só mudou o jeito de rasgar St. Albans) |
| Barloth preservada | **APROVADO** (imagem igual à v4/v5; só o som embaixo dela mudou) |
| Mapa e fronteiras conferidos | **APROVADO** (cena 105 intocada) |
| Apenas as duas trilhas principais mantidas | **APROVADO — com ressalva:** continuam só 2 músicas, mas **trocadas**, porque o diretor disse que a anterior "não faz muito sentido". A diretiva pede para não trocar sem motivo; aqui o motivo foi o próprio diretor. **Precisa da escuta dele.** |
| Efeitos sonoros sincronizados | **APROVADO** (11 eventos medidos) |
| Textos legíveis e com duração adequada | **APROVADO** tecnicamente. As 3 frases novas são **propostas** e aguardam validação narrativa do diretor. |
| Ritmo sem intervalos desnecessários | **APROVADO** (o maior trecho sem texto caiu de 28 s para ~13 s, todo de ação) |
| Encerramento e identidade visual preservados | **APROVADO** (título, estreia e Toca iguais) |
| Exportação final conferida | **APROVADO** (1:57,5, vídeo + áudio, 1080p e 720p) |

## 3. O que permanece (com justificativa)
1. **Escuta da trilha:** eu só meço o áudio. O diretor precisa ouvir se "The Parting" e "Devastation and Revenge" fazem sentido. Se não fizerem, a troca é rápida: a imagem não muda, só a trilha.
2. **As 3 frases novas** (TUDO MUDOU. / UMA CIDADE APÓS A OUTRA. / NADA FICOU DE PÉ.) são propostas minhas. Para trocar ou remover qualquer uma, basta editar uma linha.
3. **Repetição de personagens em Santa Clarissa** (baixo): são 12 modelos para 25 pessoas. Corrigir exige mais modelos de civis do mesmo estilo.
4. **Rastro do 2º míssil em Santa Clarissa** (baixo): é discreto, mas o 1º já mostra de onde vem o ataque.
5. **Cruz Formosa, 0:38:** no 1º quadro do plano de perto, o projétil do tanque passa perto da câmera e aparece como uma barra clara. É coerente (o tiro chegando), mas fica marcado aqui para o diretor avaliar.
