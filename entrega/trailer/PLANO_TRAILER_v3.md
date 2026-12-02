# TRAILER v3 — "a Ilha de Barloth sendo destruída" (02/12)
Diretiva nova do diretor: a estrutura anterior foi descartada.
- **Não há protagonista: a protagonista é a ilha.**
- Sem narração em voz: poucos textos, escritos sobre a própria imagem.
- Sem telas pretas entre as cenas.
- Trilha própria.

## 1. Análise dos materiais (feita e confirmada pelo diretor)
**O mapa** (`material/producao/minisserie/trailer_v3_origem/mapa_politico_ilha_de_barloth.png`) tem 4 províncias, separadas pelas fronteiras grossas. As 4 cidades do trailer ficam **uma em cada província**:

| Cidade | Província | Capital da província | Bandeira da província |
|---|---|---|---|
| Santa Clarissa (extremo sul) | **Santa Barbara** | Ánchora | **A**: aspa roxa sobre branco, escudo com a santa coroada (cálice, palma, espada) |
| Cruz Formosa (noroeste) | **St. Albans** | Henryton | **C**: azul, cruz branca, aspa dourada (a cruz de Santo Albano) |
| Monte Calvário (centro-sul) | **Aurum Port** | Porto São Grande | **B**: azul sobre ouro, pescador e mineiro, navio, picareta e pá, "ONE AND ALL" |
| Aulton (centro-norte) | **Casmiron** | Casmiron City (capital nacional) | **D**: listras vermelhas e brancas, chaves cruzadas douradas |

- As associações das bandeiras e a divisão foram **confirmadas pelo diretor** (02/12). A bandeira D foi deduzida por eliminação e também foi confirmada.
- **A santa de Santa Clarissa** é a santa da bandeira A (decisão do diretor). Ela aparece na estátua da praça da igreja.
- **A divisão em duas** (decisão do diretor) é **OESTE = St. Albans + Santa Barbara** × **LESTE = Casmiron + Aurum Port**. A linha é a fronteira grossa que **já existe** no mapa, sem fronteira inventada.

## 2. Pesquisa de pacotes (baixados, com licença verificada; registro em `material/producao/minisserie/ASSETS.md`)
| Pacote | Licença | Pra quê |
|---|---|---|
| Medieval Church (Daniel74 / hreikin, OpenGameArt) | CC0 | **a igreja de Santa Clarissa**: românica, com torre-lanterna, campanário com SINO e absides. As texturas foram religadas no Blender (`tools/blender/igreja_texturas.py`) |
| Medieval Village MegaKit (Quaternius) | CC0 | casas de Santa Clarissa (pedra, reboco, telha redonda) e as casas rurais de Monte Calvário (madeira, carroça) |
| Retro Medieval Kit (Kenney) | CC0 | pedra antiga, colunas quebradas, muralha fortificada (Cruz Formosa) |
| Castle Kit (Kenney) | CC0 | torres e muralhas do forte de Cruz Formosa, recoloridas pra pedra/concreto |
| Retro Urban Kit (Kenney) | CC0 | prédios de tijolo, paredes quebradas, asfalto danificado, caminhões, barreiras (Aulton e Cruz Formosa) |
| Low Poly PSX Bunker Pack (juggypuggy), já no projeto | CC0 | sacos de areia, caixas de munição, barris, capacetes, rádio (Cruz Formosa) |
| Low poly tank assets (pixelmannen, OpenGameArt) | CC0 | o tanque abandonado (Cruz Formosa) |
| Modular Character Outfits – Fantasy (camponês/camponesa) + Universal Base Characters (Quaternius) | CC0 | a **população civil** de Monte Calvário, com as animações da Universal Animation Library (correr, andar rápido, olhar pra trás, carregar coisas…) |
| LowPoly Animated Animals (Quaternius) | CC0 | vacas, cavalos, ovelhas e porcos **fugindo** (animação de corrida própria) |
| PVFX Foundry (nerijs), já no projeto | CC0 | fumaça, explosões, brasas |

O que a pesquisa **não** encontrou com licença livre: um pacote de base militar completo (o melhor é CC-BY 4.0 e o download não é direto) e uma cidade já destruída. Por isso, a diretiva manda **destruir cidades normais**:
- uma ferramenta de **fratura** quebra os modelos em pedaços;
- os pedaços despencam (a torre da igreja) ou viram entulho (Aulton);
- fogo, fumaça, cinza e luz completam a destruição.

## 3. Estrutura (~66 s). Cada cidade tem uma destruição diferente
| Tempo | Bloco | O que se vê | Som |
|---|---|---|---|
| 0–6 | **Abertura** | Amanhecer cinzento sobre a ilha, vista do alto: 4 colunas de fumaça subindo em pontos distantes. A câmera desce e **atravessa a fumaça**. Texto: **QUATRO PROVÍNCIAS.** | vento, um drone grave nascendo, um sino muito distante |
| 6–16 | **Santa Clarissa** (religiosa) | **De longe**: a igreja em chamas, e o **campanário desaba** com o sino. **Mais perto**: fogo nas janelas, a fachada danificada, cinzas caindo. **A estátua da santa** na praça, quebrada e com a coroa no chão. Telhados da cidade velha queimando ao fundo | sinos, fogo, a estrutura desabando, coro grave |
| 16–25 | **Cruz Formosa** (militar) | Transição: a fumaça da igreja continua e revela o forte. **Plano geral**: muralhas e torres de vigia destruídas, quartéis de concreto desabados, fumaça. **Detalhes**: o tanque abandonado, sacos de areia rompidos, capacetes no chão, a torre de vigia caída | impactos metálicos, explosões distantes, frequências graves |
| 25–37 | **Monte Calvário** (rural, humana) | Transição: o corte acompanha uma explosão. **De cima**: a multidão fugindo pela estrada de terra. **Acompanhando**: gente correndo em direções e velocidades diferentes, carregando coisas, olhando pra trás; animais fugindo. Casas de madeira e o celeiro pegando fogo, fumaça no horizonte. Texto: **NENHUMA CIDADE FOI POUPADA.** | gritos, passos, animais, alarme, fogo |
| 37–45 | **Aulton** (o fim) | Transição: a fumaça do campo vira poeira parada. A câmera percorre **devagar** uma rua de prédios irreconhecíveis, com entulho, carros queimados e postes apagados. **Ninguém.** Cinza caindo. Texto: **UMA NAÇÃO EM RUÍNAS.** | quase silêncio: vento, um estalo, cinza |
| 45–53 | **As 4 bandeiras provinciais** | Cada uma no seu lugar, cada uma destruída de um jeito, ligadas por cortes de movimento: **A** queimando devagar diante da igreja; **C** **rasgada pelo vento** no mastro do forte; **B** **caindo do mastro** no meio da poeira; **D** coberta de **cinza, perdendo a cor**, no entulho de Aulton | tecido, vento, fogo; a música cresce |
| 53–58 | **A divisão** | O **mapa original** como papel envelhecido. Uma **rachadura** corre pela fronteira oeste/leste, as duas metades se afastam e a luz atravessa a fenda. Texto: **ILHA DE BARLOTH FOI DIVIDIDA EM DUAS.** | crescimento grave, ruptura, impacto |
| 58–66 | **A bandeira nacional** | Ondulando devagar. A câmera chega perto, e o tecido sofre: fogo, rasgos, fumaça, cinza, pedaços que se soltam. Continua reconhecível por boa parte da cena. **Sem narração.** | a música vai sumindo, sobram o tecido, o fogo e o vento; um último impacto |
| 66–72 | **Título** | Das brasas da bandeira nascem **THE GREEN PATH — A SILENT WAR**. Depois: **ESTREIA NO YOUTUBE · 11 DE DEZEMBRO DE 2026 · 20:30**. Por último, a marca da **Toca do Anão** sobre as brasas, que continuam no fundo (sem tela preta) | o eco do impacto, as brasas |

**Transições, sem nenhuma tela preta:**
- através da fumaça (abertura → Santa Clarissa → Cruz Formosa);
- explosão (Cruz Formosa → Monte Calvário);
- poeira (Monte Calvário → Aulton);
- corte pelo movimento da bandeira (de uma bandeira pra outra);
- mapa (das bandeiras → mapa);
- fogo e brasa (mapa → bandeira nacional → título).

**Textos** (no máximo quatro), numa fonte serifada de cinema (Cinzel, licença OFL). Aparecem sobre a imagem em movimento, respeitando o enquadramento.

## 4. Trilha original (sem copiar obra)
A trilha é composta aqui, quadro a quadro, sobre a montagem, com gravações reais de instrumentos e sons de licença livre (sinos, coro, percussão, metal) e síntese para os drones graves. Ela evolui com cada cidade, como pede a diretiva:
- Santa Clarissa: sinos e coro;
- Cruz Formosa: metal e graves;
- Monte Calvário: caos e pulso;
- Aulton: silêncio;
- divisão: crescimento e ruptura;
- bandeira: a música vai sumindo.

Os efeitos sonoros ficam **sincronizados** com o que acontece na imagem.

## 5. Conferência
Antes de entregar:
- uma folha de quadros de cada bloco;
- a conferência dos textos;
- o volume medido por trecho;
- a lista de licenças.

Nada é dado como pronto sem evidência.
