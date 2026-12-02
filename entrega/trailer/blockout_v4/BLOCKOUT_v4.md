# Trailer v4 — Etapa C (blockout das 4 cidades)

Documento Mestre §5 pede "montar o quarteirão primeiro". Cada cidade tem uma folha com 4 vistas (geral, médio, detalhe e uma
vista extra) e o resultado da checagem geométrica automática, que verifica se as caixas de prédios se cruzam a mais de 0,3 m.

| cidade | cena | prédios | interseções entre prédios | identidade (Doc §4) |
|---|---|---|---|---|
| Santa Clarissa | `videos/110-v4-santa-clarissa` | 347 | 0 | rua comercial que desce até a praça da igreja histórica; quarteirões de tijolo; crepúsculo quente |
| Cruz Formosa | `videos/111-v4-cruz-formosa` | 339 | 0 | avenida de 4 faixas que termina no portão de um quartel cercado pela cidade; luz fria de chumbo |
| Monte Calvário | `videos/112-v4-monte-calvario` | 70 | 0 | estrada rural, centrinho de comércio, casas recuadas com cerca e árvore, posto, postes com fiação, roça |
| Aulton | `videos/113-v4-aulton` | 451 | 0 | a mais densa e alta (vira a mais devastada na etapa E); bulevar; veículos queimados; nenhum NPC |

Folhas: `110-v4-santa-clarissa.jpg`, `111-v4-cruz-formosa.jpg`, `112-v4-monte-calvario.jpg` e `113-v4-aulton.jpg`, nesta pasta.

## Como a cidade é montada (`lib/cidade.js`)
- **grade**: ruas nas linhas da grade, com cruzamentos e trechos esticados para fechar sem buraco. Cada quarteirão leva prédios em
  todo o contorno, de frente para as quatro ruas, e o miolo fica de pátio. Avenidas de 4 faixas são opcionais.
- **ladoDaRua**: prédios encostados pela fachada na calçada. Cada um é medido já girado. Se passar do fim do trecho ou invadir
  outro prédio, é trocado por outro; se nenhum couber, fica um vão de 6 m, como um beco.
- **lotes**: casas rurais recuadas, com cerca na frente (com o vão do portão) e árvores nas laterais do quintal.
- **postes**: postes de madeira com 3 fios que fazem barriga entre um e outro.
- **tinge**: tira a cor de brinquedo dos pacotes de cor chapada (militar, casas Shuriken) e puxa para verde-oliva, concreto ou ferrugem.

## Bugs corrigidos nesta etapa (com evidência)
1. **Prédios fora do lugar**: a caixa usada para apoiar e alinhar era medida já com a posição e a rotação do grupo, mas o ajuste
   era aplicado como local. Uma loja da rua principal foi parar em x=36 em vez de x=6. Agora a caixa é medida na origem.
   Conferido pelas posições de todas as peças, listadas em `window.__LISTA`.
2. **Sobreposições** (Rusty_Brick_Walkup × Downtown, de 1 a 4 m): agora toda peça é checada contra os prédios já postos antes de
   ficar. Resultado: 0 nas 4 cidades.
3. **Câmera atravessando prédios**: o travelling era uma reta na diagonal. Agora segue curvas por cima do eixo das ruas.
4. **Z-fighting entre a praça e o chão ao longe**: o `near` da câmera passou para 0,3 m.
5. **Carros atravessados na faixa**: foram girados 90°.

## Ainda NÃO feito (próximas etapas, não declarar pronto)
- D: vestir cada cidade. Inclui árvores e bancos em Santa Clarissa, estátua da santa na praça, vitral, uma guarita melhor em Cruz
  Formosa e o objeto abandonado do close de Aulton (o cubo de carro amassado não serve).
- E: destruição, fogo com luz local, fumaça e colapso, Aulton a mais devastada.
- F: NPCs em Monte Calvário. G: bandeiras. H: câmera e transições. I: áudio. J/K: QC e checklist §14.
- 7 sons do Freesound ficaram bloqueados por limite de acesso; tentar de novo na etapa I.
