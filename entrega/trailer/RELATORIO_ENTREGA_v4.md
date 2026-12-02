# Trailer v4 — Relatório de entrega (Documento Mestre §15)

**Arquivos:**
- `entrega/trailer/TRAILER_OFICIAL_v4.mp4`: 1920×1080, 30 fps, 1:53 (113,2 s).
- `entrega/trailer/TRAILER_OFICIAL_v4_720p.mp4`: versão para celular.

Os vídeos ficam fora do git. Montagem em `tools/trailer_v4.py`, trilha em `tools/trilha_v4.py`, créditos em `CREDITOS_v4.txt`.

## 1. O que mudou em cada cidade
| cidade | antes (v3) | v4 |
|---|---|---|
| Santa Clarissa | casas medievais (MegaKit), muralha | Cidade de tijolo dos anos 90 em grade de quarteirões (347 prédios), rua comercial com lojas PSX (incluindo as de letreiro impróprio), mobiliário urbano, carros dos anos 80/90. Praça com a igreja histórica: torres e alto da fachada desabados, **estátua da santa da bandeira A sem a cabeça** e o **vitral** com a santa. Incêndios em vários pontos com luz nas fachadas, fumaça no horizonte. A abertura mostra a MESMA cidade de dia e intacta. |
| Cruz Formosa | muralha de castelo | Avenida de 4 faixas e bairros de concreto em volta de um **quartel compacto**: guarita, cancela quebrada, barreiras, dentes de dragão, alojamentos e um hangar desabados, viaturas queimadas, crateras, cerca arrebentada. **Estádio do Cruz Formosa F.C.** destruído (torre de iluminação tombada, cobertura caída, cratera na arquibancada, rombo no muro). Na praça, **o escudo do clube** (imagem do diretor, sem alteração) partido no chão: o plano do choque. |
| Monte Calvário | vila de fantasia, camponeses | Estrada rural, centrinho de comércio, casas de formatos variados recuadas com cerca e árvore, **beco brasileiro** (Gataki), posto (Retro World do diretor), postes com fiação, celeiro, silo e roça. Casas queimando, fumaça atrás das casas, **23 civis fugindo** (12 personagens diferentes, 6 comportamentos). |
| Aulton | ruínas genéricas | A cidade mais densa: 451 prédios, arranha-céus Kenney convertidos para PSX, bulevar. Metade dos prédios altos com o topo arrancado (corte irregular, cada um diferente), entulho, carros queimados, colunas de fumaça altas, cinza caindo. **Nenhum NPC.** Close no ursinho largado. |

## 2. Assets e licenças
Tudo está em `REGISTRO_ASSETS_v4.md` (três rodadas) e `CREDITOS_v4.txt`. Resumo:
- **Grátis:** Quaternius, Kenney, Valsekamerplant, GamePip e Screaming Brain (CC0). veryitchyboi, the_Atr0city, Elbolilloduro, Zenthrall, Gataki, jamzuz e Lothbrok (uso permitido). zsky2000, Studio NIK (ursinho) e Sam Grady (CC BY, creditar).
- **Música:** Crowshade (CC BY 4.0), Svirls/TheRealSwirls (CC BY), CAPTNPHANTOM (crédito opcional).
- **Efeitos:** Freesound, todos CC0.
- **Cedido pelo diretor:** 3D Retro World, postes elétricos, PSX Daysky.
- **Arte original do projeto:** bandeiras, mapa, escudo do CFFC e logos.
- **Nada pago foi comprado.** Os pagos encontrados estão listados no registro.

## 3. Efeitos implementados e como foram testados
| efeito | implementação | teste |
|---|---|---|
| Luz de fogo local | 6 luzes pontuais por vértice no motor PS1 (`P.fogoLuz`), tremendo | Quadro da cena 71 (EP1) **idêntico** pixel a pixel antes e depois (diferença máxima 0). Fachadas laranja nos quadros de Santa Clarissa e Monte Calvário. |
| Fumaça | colunas de sprites (`lib/guerra.js` `focos`) | Na 1ª versão a fumaça saía como "colar" de bolinhas → colunas mais largas e densas, com menos vento. No QC do trailer, a câmera atravessava fumaça em Santa Clarissa (0:12–0:16) → corrigido (colunas da rua mais baixas e translúcidas) e conferido de novo a 2 quadros/s. |
| Prédios desabados | `arrasar`: tesselação (triângulos de até 2,5 m), fratura com corte irregular, cacos assentados no chão, queimado | Cacos em lascas de 30 m → tesselação. Igreja branca (cor de vértice normalizada) → convertida antes. Ambos conferidos em render. |
| Estádio destruído | fratura em blocos de 4 m (`lib/estadio.js`) | "Riscos" atravessando a cena (caixas de 100 m) → caixas subdivididas. Conferido. |
| Civis | retarget Motifect → rig Mixamo (`tools/civis_v4.sh`) | Braços presos em T → `ALINHAR=1` (só os braços). Buraco na cintura → restringido aos braços. Conferido em folha de 4 poses. Colisão: o caminho de cada pessoa é amostrado antes de entrar; nenhuma atravessa carro, poste, loja ou outra pessoa. |
| Checagem geométrica | `C.intersecoes()` em todas as cidades | **0 interseções** entre prédios nas 4 cidades (folhas em `blockout_v4/`). |

## 4. Bandeiras
- Usei os **arquivos originais** das 4 bandeiras provinciais e da nacional, sem redesenhar, em tecido (`lib/bandeira.js`).
- Cada bandeira provincial fica no cenário v4 da sua cidade. Aparece **inteira e reconhecível** antes de ser destruída:
  - A (Santa Barbara) queima;
  - C (St. Albans) rasga;
  - B (Aurum Port) cai;
  - D (Casmiron) vira cinza.
- Os cortes aceleram: 3,6 → 3,2 → 2,8 → 2,4 s.
- A bandeira nacional rasga e o rasgo vira a rachadura do mapa: Oeste (St. Albans + Santa Barbara) × Leste (Casmiron + Aurum Port).

## 5. Problemas encontrados e corrigidos (com evidência no histórico do git)
- Prédios deslocados: a caixa era medida com o grupo já posicionado.
- Sobreposições entre fileiras e na grade.
- Lotes que passavam do fim do trecho: uma cerca atravessava a estrada.
- Jipe em FBX pedindo texturas inexistentes (404 no render) → convertido para GLB.
- Câmeras atravessando prédios, carros e fumaça.
- TV de tubo preta (só textura emissiva) → removida.
- Ursinho todo marrom-escuro (cor-base de um material só) → cor por grupo de material.
- Faixa verde nos arranha-céus (paleta lida reduzida) → paleta lida em tamanho cheio.
- O scipy sumiu após o reinício do processo → reinstalado.

## 6. Limitações que continuam
- **A mixagem não foi ouvida por ninguém** (eu não ouço áudio). Conferi níveis (−19,5 LUFS integrado, pico −1,0 dBFS, sem clipping) e sincronia por análise de energia (impactos 20–70 ms do corte), mas o equilíbrio musical precisa do ouvido do diretor.
- **O trailer foi conferido por amostragem**, não assistido em tempo real: 1 quadro por segundo do trailer inteiro (`qc_v4/`) e 2 quadros por segundo em Santa Clarissa. Não dá para afirmar que não haja algum problema entre os quadros vistos.
- **Construído aqui, sem modelo pronto:**
  - o estádio é procedural; não achei estádio PSX gratuito sem login;
  - a guarita também foi construída aqui.
- **Limitações de imagem:**
  - os civis vêm de capturas de 6 s: na fuga cada pessoa aparece no máximo ~6 s;
  - Aulton é escura e cinzenta (pedido do Documento), mas sem tela escura;
  - o vitral continua inteiro numa fachada desabada.
- **Ainda vale melhorar:**
  - a fumaça em PS1 é feita de sprites; tem volume, mas não é simulação;
  - as bandeiras nacional e o mapa são as cenas da v3 (sem elementos medievais), não refeitas.

## 7. Onde está tudo
- **Trailer:** `entrega/trailer/TRAILER_OFICIAL_v4.mp4` e `entrega/trailer/TRAILER_OFICIAL_v4_720p.mp4`.
- **Cenas:**
  - `videos/110-v4-santa-clarissa`, `111-v4-cruz-formosa`, `112-v4-monte-calvario`, `113-v4-aulton`;
  - `116-v4-bandeiras`, `117-v4-abertura` (o modo abertura da 110);
  - `105-v3-divisao` e `106-v3-bandeira-nacional`.
- **Folhas de conferência:**
  - `entrega/trailer/blockout_v4/`: blockout, destruição, estádio, escudo, Kenney antes/depois;
  - `entrega/trailer/qc_v4/`: 1 quadro por segundo do trailer final.

## 8. Checklist §14 (evidência)
| item | situação | evidência |
|---|---|---|
| As quatro cidades são visualmente distintas | ✔ | luz, paleta, arquitetura e densidade diferentes (`blockout_v4/etapaE_4_cidades.jpg`) |
| Ambientação dos anos 1990 | ✔ | lojas, orelhão, banca, carros 80/90, postes com fiação |
| Sem estética medieval/fantástica | ✔ | MegaKit, Kenney castle e roupas de camponês removidos; igreja histórica de pedra mantida como patrimônio |
| Cidades não parecem vazias | ✔ | 347/339/70 casas+lojas/451 prédios; folhas de blockout |
| Casas, lojas, ruas, placas, postes, veículos | ✔ | folhas `blockout_v4/*` |
| Sem geometria quebrada | ✔ parcial | 0 interseções (automático); cacos de destruição são intencionais |
| Sem objetos flutuantes ou interseções evidentes | ✔ parcial | checagem automática + QC visual 1 q/s; não verificado entre os quadros |
| Fogo com movimento, variação e iluminação | ✔ | chamas animadas + luz pontual tremendo nas fachadas |
| Fumaça com volume e profundidade | ✔ | colunas de 55 sprites com tamanho/opacidade variáveis |
| Explosões pontuais e sincronizadas | ✔ | 1º estrondo: imagem 10,20 s × som 10,13 s |
| Monte Calvário tem NPCs variados e funcionais | ✔ | 23 civis, 12 personagens, 6 comportamentos, caminho conferido |
| Aulton transmite ausência de vida | ✔ | nenhum NPC; ursinho; amplo vazio |
| Bandeiras preservam os símbolos | ✔ | imagens originais, sem redesenho |
| Bandeiras parecem tecido 3D | ✔ | simulação de pano (`lib/bandeira.js`) |
| Desaparecimento das identidades provinciais | ✔ | 4 destruições diferentes + "NENHUMA IDENTIDADE SOBROU." |
| Divisão da ilha compreensível | ✔ | rachadura Oeste × Leste no mapa + "DUAS PARTES." |
| Sem telas pretas desnecessárias | ✔ | `blackdetect` no quadro útil: **0** ocorrências |
| Transições com ritmo e continuidade | ✔ | clarão, fumaça, rasgo → rachadura, brasas → título |
| Áudio sincronizado e sem clipping | ✔ medido | pico −1,0 dBFS; impactos a 20–70 ms do corte; **não ouvido** |
| A trilha tem identidade própria | **não verificado** | depende do ouvido do diretor |
| Logo da Toca do Anão correta | ✔ | `logo_toca_do_anao.png` original no final |
| Data/horário corretos | ✔ | ESTREIA NO YOUTUBE / 11 DE DEZEMBRO DE 2026 / 20:30 |
| Trailer renderizado e assistido integralmente | ✔ render / **parcial** assistido | renderizado inteiro; conferido por amostragem (1 q/s inteiro + 2 q/s em Santa Clarissa) |
