# RELATÓRIO DE AUDITORIA — CENA 71 v5 (diretiva geral de qualidade, 01/12)

Arquivo: `entrega/ep1/71-casa-phantom_v5.mp4`
- 54 s, 1920×1080, 30 fps, −16 LUFS.
- Evidências em `auditoria71v5/`.
- **Preservado:**
  - v4 (`71-casa-phantom_v4.mp4`, `index_v4.html`);
  - o modelo `phantom_classica_anim_v3` (blend e glb) **sem nenhuma alteração**;
  - o rig novo foi salvo como v4.

## A. Problemas encontrados
| # | Onde | Problema |
|---|---|---|
| 1 | Phantom (rig) | **Nenhum osso de dedo**: só `hand.L/R` (26 ossos ao todo). A luva TEM 4 dedos e polegar modelados (cerca de 115 vértices por mão, depois da redução de 353 mil pra 7 mil faces), mas não tinha como dobrá-los. Por isso as v3/v4 "seguravam" o quadro só encostando a mão. |
| 2 | Phantom (pulso) | Na mira, a mão girava **149°** (direita) e **122°** (esquerda) em relação ao antebraço, quase tudo em torção. Sem ossos de torção, a malha do pulso estrangulava. Era o "braço deformado" que o diretor viu. |
| 3 | Armas | A v4 usava uma pistola de fora (Poly Haven). O Phantom **já tem duas Malorian nos coldres das coxas** (`LEIA.md` do personagem; malhas `malorian_coldre_L/R`). Era uma quebra de continuidade. |
| 4 | Câmera do retrato | O plano por cima do ombro não mostrava o que ele vê. Câmera no olho → **renderizava o interior da máscara**: a cabeça é uma malha só e o corte de perto estava em 3 cm. |
| 5 | Som da explosão | O transiente vinha **53 ms antes** do clarão (som em 24,98 s; clarão no quadro 751, 25,033 s). |
| 6 | Som do saque | Os cliques da mão pegando a arma vinham 160 ms antes da pegada real. |
| 7 | Cenas antigas | O verificador novo (v3) achou código escondido depois de `//` nas cenas 55, 68 e 70 v2. Não mexi: decisão do diretor. |

## B. Pesquisas feitas (fontes consultadas)
- **Rig de dedos em Blender (Python):** referência da API — [Armature Operators](https://docs.blender.org/api/current/bpy.ops.armature.html) (criação de ossos e parentesco).
  - Os pesos foram passados por vértice (`vertex_groups.add`) e a rolagem dos ossos por `EditBone.align_roll`.
  - O mesmo método já tinha sido validado no projeto (`tools/blender/zangao_dedos.py`, Zangão v3).
- **Primeira pessoa sem ver a própria cabeça:**
  - discussões de three.js e Unreal sobre esconder a cabeça (camadas / malha separada) e sobre o corte de perto. Ex.: [three.js forum — hiding head](https://discourse.threejs.org/t/requesting-help-with-showing-object-in-reflector-but-hiding-it-from-environment-in-hubs/17370), [Unreal — first person inside head hide](https://forums.unrealengine.com/t/first-person-inside-head-hide/1965165), [VIVERSE first-person](https://pmndrs.github.io/viverse/tutorials/first-person).
  - Como a cabeça do Phantom é a mesma malha do corpo, a opção aplicável é o **corte de perto** só nesse plano.
- **Pegada por contato:**
  - artigos de animação de mão e objeto: [Ye & Liu (contato + IK)](https://www.cs.washington.edu/homes/todorov/courses/amath579/reading/YeLiu.pdf), [Contact Edit (CMU)](https://ar5iv.labs.arxiv.org/html/2305.02051), [TU Delft VR hand](https://studiolab.ide.tudelft.nl/vrhand/animations.html).
  - Ideia aplicada: definir os **pontos de contato** no objeto (polegar na frente, dedos atrás, em oposição) e resolver as juntas até encostar.
- **Torção do antebraço:**
  - a solução padrão de rigging, sem ossos de torção, é **distribuir a torção** pro antebraço (pronação/supinação) e deixar o pulso só com a dobra;
  - é o mesmo princípio que o projeto já usava em `T.poses` (`torcaoAnte`, 70% no antebraço).
- **Sincronismo:**
  - limiar de percepção de som/imagem — som adiantado acima de cerca de 40–45 ms já é perceptível (recomendações de broadcast ITU-R BT.1359 / EBU R37).
  - Foi a régua usada pra medir cada evento.

## C. Causas
1. A redução do modelo manteve a geometria dos dedos, mas o pipeline (`tools/blender/phantom.py`, passo 3) **não criou ossos de dedo**, e isso está documentado no `LEIA.md`.
2. A orientação da mão era aplicada toda no osso `hand`, e a rotação em volta do eixo do braço caía inteira no pulso.
3. A pistola foi escolhida sem consultar a ficha do personagem.
4. Câmera no olho com corte de perto de 3 cm, dentro de uma malha única.
5. A explosão foi posta em `T_EX − 0,02`, mas o primeiro quadro com clarão é o de 25,033 s, porque o quadro de 25,000 s ainda é "antes".

## D. Correções feitas
1. **`tools/blender/phantom_dedos.py`** → `phantom_classica_anim_v4.blend/.glb` (o v3 fica intacto):
   - ossos `dedos.01/.02` e `polegar.01/.02` nas duas mãos, **medidos na própria luva**: os dedos separados começam a 5,5 cm do pulso e a ponta fica a 10 cm; o polegar tem 28–31 vértices, com centro a 2,5 cm à frente e a 3,9 cm do pulso;
   - pesos só nos vértices que já eram da mão, com transição suave;
   - as 129 animações continuam intactas;
   - `E4.ator('phantom_v4')`.
2. **Pegada por contato** (`videos/71-ep1-casa-phantom/index.html`):
   - os eixos reais da mão são lidos na pose de descanso (palma pra baixo, polegar pra frente);
   - a palma encosta na lateral do quadro, na metade de baixo, olhando pra dentro e inclinada 0,5 pra trás;
   - o ângulo dos dedos e do polegar é **procurado** medindo a distância das pontas até os alvos de contato.
3. **Torção distribuída:** 85% da torção vai pro antebraço. A rotação do pulso caiu de **149° → 38°** (mira) e fica em **44–64°** no quadro.
4. **Armas:** ele saca as **Malorian dele**:
   - a mão vai à coronha **medida no coldre** (0,5 s);
   - pega (a arma some do coldre e aparece na mão);
   - os dedos fecham no cabo;
   - estica e mira (0,9 s), com uma pequena assentada no fim;
   - braços retos e pulso quase reto, como a foto de referência.
5. **Primeira pessoa (16–19 s):**
   - câmera no olho dele (osso da cabeça + 9 cm pra cima, 8,5 cm pra frente), recalculada a cada quadro depois da pose;
   - corte de perto de 14 cm só nesse plano;
   - vê-se o porta-retrato nas mãos, as pernas apoiadas na mesa e a luminária, como no painel de referência.
6. **Som:**
   - explosão em `T_EX + 0,035/0,04/0,05` (camadas);
   - vidro do quadro no chão em 25,69 s (o quadro toca o chão em 25,689 s);
   - cliques do saque em +0,58 s, quando a mão pega;
   - engatilhar em +1,52 s, quando os braços assentam.

## E. Testes feitos (reproduzidos e medidos)
| Teste | Antes | Depois |
|---|---|---|
| Dobra dos dedos no Blender (±70°) | — | −70° fecha pra palma, sem rasgar (`02_teste_dobra_dedos.png`); +70° dobrava pra trás (sentido descartado) |
| Distância ponta→alvo, mão direita | sem dedos: não havia contato | dedos a 1,4 cm **atrás** da face (−1,4 cm; face em −0,8): encosta sem atravessar · polegar 1,5 cm **na frente** · pulso 1,9 cm pra fora da lateral |
| Profundidade dos dedos (antes do ajuste de inclinação) | −0,2 cm: **dentro** da espessura do quadro (atravessando) | −1,4 cm: atrás |
| Rotação do pulso na mira | 149° / 122° | 38° / 34° |
| Plano em primeira pessoa (corte 3 cm → 14 cm) | interior vermelho da máscara | imagem limpa (`04_corte_perto_primeira_pessoa.jpg`) |
| Explosão: som × clarão (MP4 final) | 24,98 × 25,033 s (som 53 ms adiantado) | **25,033 × 25,033 s** |
| Surto do Dom: som × clarão | — | energia sobe a partir de 31,02 s × clarão 31,033 s |
| Voz do Dom | 38,27 s (marcada 38,2 + 0,10 s de silêncio no arquivo) | igual (correto) |
| Pegada nas 6 vistas do painel do diretor | — | `06_pegada_6_vistas.jpg` ao lado de `06b_referencia_diretor_6_vistas.png` |
| Folhas de 3 quadros por segundo da cena inteira | — | lidas inteiras, sem defeito novo |

## F. Pendências e limitações (sem esconder)
- **A luva tem cerca de 115 vértices.** Os dedos dobram como um bloco (os 4 juntos) e a dobra é facetada, como num PS1, não com a definição da referência pintada. Ossos separados por dedo não melhorariam com tão poucos vértices. A alternativa seria **refazer as mãos a partir do modelo original** (353 mil faces) com mais polígonos nas mãos, mas isso mexe no modelo definitivo e **precisa da sua autorização**.
- **Os alvos de contato não são atingidos com exatidão:** a ponta dos dedos fica 1,4 cm para dentro do alvo e o polegar 2,6 cm abaixo do alvo. A pegada é coerente (dedos atrás, polegar na frente, sem atravessar), mas não é perfeita.
- **A cabeça e o corpo são uma malha só.** Em primeira pessoa, uso o corte de perto, e o lado da máscara pode aparecer numa borda se ele virar muito a cabeça. Testei só o plano do retrato.
- **A auditoria completa dos outros personagens (diretiva, item 5) ainda não foi feita nesta etapa.** Ela fica como próximo passo, uma cena por vez, com o mesmo método (rig, pesos, contato, sincronismo medido).
- **As cenas 55, 68 e 70 v2 têm código escondido depois de `//`** (achado do verificador). A correção espera a sua decisão.
