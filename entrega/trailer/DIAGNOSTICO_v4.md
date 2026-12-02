# DIAGNÓSTICO — antes do trailer v4 (Documento Mestre, etapa A) · 02/12
Arquivos lidos:
- o Documento Mestre;
- as 6 placas do zip (são esquemáticas, "não é asset final"; todas mostram cidade urbana moderna, com prédios de vários andares e incêndios localizados);
- o EP1 completo (720p legendado, 8 min 51 s; folha de 30 quadros);
- o trailer v3 (quadros em 960 px);
- as referências (Backrooms e Reel, com os cortes medidos);
- o áudio (medido);
- o mapa e as bandeiras.

## O que o EP1 estabelece (continuidade)
- **Mundo moderno, compatível com os anos 1990:** posto de gasolina, sedã, computadores de tubo, camisas de futebol, ternos.
- **Casmiron City:** uma cidade de **prédios de apartamentos** com janelas acesas (EP1, ~2:12).
- **Visual:** PS1 low-poly, noite, verde e vermelho.

As cidades do trailer precisam pertencer a esse mundo. **O v3 não pertence.**

## O que as referências ensinam (medido)
- **Teaser de Backrooms (60,7 s):** só 7 cortes.
  - Um plano CONTÍNUO de 0 a 32,5 s.
  - Depois, planos de 5 e 10 s.
  - Uma rajada de cortes rápidos (47,3–48,0 s).
  - O plano final.
- **Reel (145 s):** 4 cortes, também em planos longos.
- **O v3:** cerca de 25 planos de 2 a 3 s. O ritmo é o oposto das referências.

## Defeitos (defeito · onde · causa · correção · como testar)
| # | Defeito | Onde | Causa | Correção | Teste |
|---|---|---|---|---|---|
| 1 | **Arquitetura MEDIEVAL**: casas de enxaimel e telha (fantasia) | v3: Santa Clarissa e Monte Calvário (`lib/vila.js` com o Medieval Village MegaKit) | **confirmada**: eu escolhi um pacote medieval | trocar por casas, lojas e prédios modernos (anos 90); o MegaKit sai do trailer | folha por cidade; item "sem medieval" do checklist |
| 2 | **Muralha e torres de castelo** em Cruz Formosa | v3: cena 101 (Kenney Retro Medieval Kit) | **confirmada**, idem | base militar moderna: quartéis de concreto, cerca de arame, guarita, portão com cancela, ligada a bairros civis | plano geral mais plano da via de acesso |
| 3 | **Roupa de camponês de fantasia** nos civis | v3: Monte Calvário (Quaternius Outfits – Fantasy) | **confirmada** | civis com roupa comum (calça, camisa, jaqueta, vestido): pesquisar pacotes; alternativa: o elenco civil do EP1 | close de 6 civis lado a lado |
| 4 | **Cidades vazias**: casas soltas sobre um piso liso; sem rua, calçada, meio-fio, poste, fiação, placa, loja, carro, ônibus, lixeira, banco | v3: todas | **confirmada**: só montei casas e nenhum elemento urbano | montar o **quarteirão primeiro** (blockout de ruas e calçadas), depois fachadas, comércio, letreiros, postes e fiação, veículos, mobiliário | planos geral, médio e detalhe por cidade |
| 5 | **Fogo artificial**: a mesma chama pequena em quase toda janela; não ilumina paredes nem chão | v3: Santa Clarissa, Monte Calvário (`RU.chamas` + a luz global da cena) | **confirmada**: a luz do fogo é uma só para a cena inteira (luz de vértice global), e os focos foram distribuídos por janela, não por incêndio | poucos incêndios, de tamanhos diferentes, cada um com chama em camadas, brasas subindo, **luz local** (falsa, por vértice ou mancha no chão e na parede) e fumaça saindo do próprio foco | render curto de cada incêndio, com e sem o foco |
| 6 | **Fumaça**: às vezes vira manchas; na transição Monte Calvário → Aulton o quadro fica ~1 s quase cinza liso | v3: 34,0–34,6 s | **confirmada**: véu opaco (0,95) + dissolução | fumaça mais transparente na transição; a próxima cidade aparece ATRAVÉS dela | quadro a quadro da transição |
| 7 | **Geometria ruim**: (a) Aulton feita de blocos 1×1 empilhados, com cara de caixote; (b) o asfalto em placas soltas que parecem flutuar; (c) a torre de vigia tombada atravessa caixas; (d) pedaços da fratura sem volume (cascas) no quartel e na torre da igreja; (e) blocos caídos cravados no chão | v3: cenas 103, 101, 100 | **confirmada** nos quadros 38,0 s, 21,5 s e 11,5 s | prédios com laje e espessura, interior escuro e fachada de verdade; entulho com volume; checar interseções pelo bounding box | verificação geométrica (§5) com captura |
| 8 | **Veículos de brinquedo**: tanque genérico, caminhões Kenney (um é um contêiner); nenhum carro, ônibus ou caminhão dos anos 90 nas cidades | v3: Cruz Formosa, Aulton | **confirmada** | pesquisar veículos dos anos 90 (civis e militares); reaproveitar o sedã do EP1 com variações | close de cada veículo |
| 9 | **Bandeiras "deformadas"** (citado no documento) | v3: cena 104 | **parcial**: as proporções estão certas (3:2), mas cada bandeira tem só 2 s, entra já torta pelo vento ou caindo, e o brasão fica pequeno e quase ilegível. **Não encontrei deformação de textura** | primeiro a bandeira RECONHECÍVEL (pano estendido, brasão legível), só depois a destruição; mais tempo por bandeira | quadro da bandeira inteira, comparado com o arquivo original |
| 10 | **Telas pretas** | v1 e v2: o "mergulho" com preto entre os atos (v2: 7,5 s, 16,5 s, 29 s, 37 s) | **confirmada** (v1/v2). O v3 não tem tela preta, mas troca de cidade sempre pela mesma dissolução | as 4 transições da placa 06: travelling que revela, fumaça na lente, match cut, corte no impacto | lista de transições com o quadro antes e depois de cada uma |
| 11 | **Sincronização de som** | v3: medido atraso 0,000 s e pico 0,84 (sem clipping). v2: o áudio acaba 5,4 s antes do vídeo | **não reproduzi atraso por medição**. Hipótese: sons sem fonte visível (batidas graves nos cortes do v2) e sons substitutos (uma gravação de "máquina de guerra" usada como fogo, no v3) | cada som com fonte visível e com o instante tirado do próprio evento da cena (tabela de eventos); nada de som "genérico" sem imagem | envelope do áudio × instante do evento visual, evento por evento |
| 12 | **Época anos 90 não aparece** | v3: todas | **confirmada**: nenhum orelhão, TV de tubo, letreiro, ônibus ou posto | props e veículos de época | checklist de época por cidade |
| 13 | **Duração 72 s**, com muitos planos curtos | v3 | **confirmada** | ~60 s; menos planos, mais longos (como a referência) | timeline |

## O que dá pra aproveitar do v3
1. A física de tecido das bandeiras e os modos de destruição (`lib/bandeira.js`).
2. A divisão do mapa, extraída da imagem original (cena 105).
3. A igreja histórica, que é permitida, só que agora numa cidade moderna.
4. As ferramentas de fogo, fumaça e cinza, a serem melhoradas.
5. O sistema de multidão, com outros modelos.
6. A trilha original, que será refeita nos novos tempos.

## Pontos que dependem do diretor
Nenhum bloqueante agora. A data de estreia "11 de dezembro de 2026, 20:30" veio da diretiva anterior do diretor, então o ano não foi inventado. As frases do documento são sugestões, e vou usá-las ou ajustá-las.
