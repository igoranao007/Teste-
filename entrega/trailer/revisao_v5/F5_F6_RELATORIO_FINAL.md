# Revisão V5 — Fases 5 e 6: montagem, áudio, revisão final (Diretiva Mestra §13–§15)

**Entregável:**
- `entrega/trailer/TRAILER_OFICIAL_v5.mp4` (1080p) e `TRAILER_OFICIAL_v5_720p.mp4`, fora do git.
- Duração: **1:57,5** (a v4 tinha 1:53,2; o limite aprovado é 2:00).
- Montagem: `tools/trailer_v5.py`. Trilha: `tools/trilha_v5.py`. Créditos: `entrega/trailer/CREDITOS_v5.txt`.
- O montador e a trilha da v4 ficam como estavam.

**Como foi conferido:**
- Assisti o vídeo final inteiro em folhas de 2 quadros por segundo (235 quadros, 0:00 a 1:57).
- Olhei em tamanho real os letreiros, o Aulton depois, a bandeira de St. Albans e a poeira de Monte Calvário.
- No áudio, medi o volume em janelas de 3 s ao longo do trailer.
- Para os 11 disparos e impactos, comparei o instante em que o som sobe com o clarão na imagem (janelas de 50 ms).
- **Limite honesto:** eu não escuto o áudio. A sincronia e os níveis foram medidos, não ouvidos. Vale o diretor ouvir.

## 1. A montagem (Fase 5)
| tempo | plano | o que acontece | texto |
|---|---|---|---|
| 0:00 | 117 abertura | o país de cima, de dia, a cidade inteira | UM PAÍS. |
| 0:06 | 121 Santa Clarissa antes | a rua viva (pedestres, carros); a ameaça; míssil 0:15; impacto na igreja 0:17,4 e 0:18,6; fuga | SANTA CLARISSA / PROVÍNCIA DE SANTA BARBARA |
| 0:19 | 124 Santa Clarissa depois | a mesma rua à noite: carcaças, crateras, fogo | — |
| 0:28 | 125 Cruz Formosa | tanques avançam; tiro 0:32,1; míssil antitanque 0:33,3→0:34,1; resposta 0:37,9; o escudo partido | CRUZ FORMOSA / PROVÍNCIA DE ST. ALBANS |
| 0:44 | 127 Monte Calvário | o entorno em chamas; mísseis 0:46,7 · 0:48,3 · 0:51,7; a fuga dos civis | MONTE CALVÁRIO / PROVÍNCIA DE AURUM PORT |
| 1:03 | 128 Aulton | mísseis nas torres 1:04,7 · 1:06,3 · 1:10,4; o ursinho | AULTON / PROVÍNCIA DE CASMIRON |
| 1:16 | 129 Aulton depois | a cidade arrasada, os mortos | — |
| 1:25 | 126 bandeiras | as 4 bandeiras, cada uma destruída de um jeito | NENHUMA IDENTIDADE SOBROU. |
| 1:37 | 106 · 105 · 106 | Barloth rasga → o mapa parte → as brasas, o título, a estreia, a Toca (**iguais à v4**) | DUAS PARTES. · título |

**Passagens:** dissolve de 0,4 a 0,8 s, sempre sobre fumaça, clarão, poeira ou fogo. Não há tela preta.

**Ajuste só na montagem:** o Aulton depois ganhou um pouco de luz (gama 1,18). Com a vinheta e o contraste do acabamento, os corpos sumiam. A cena em si não mudou.

**Letreiros:**
- Ficam embaixo à esquerda, dentro do quadro, em Cinzel: o nome da cidade grande, um fio e a província menor.
- Cada um fica 3,6 s na tela, com entrada e saída suaves.
- As cidades e províncias foram conferidas no mapa oficial e seguem a decisão do diretor de 2/12.

**Trilha — só duas músicas:**
- "Post-Dream" (Crowshade) vai de 0:00 ao impacto na igreja (0:17,4).
- "Doom Approaches" (Svirls) vai do impacto até o fim.
  - Como a faixa tem 15 s, ela repete em laço com emenda cruzada de 1,2 s.
  - O volume baixa no escudo e no Aulton depois e sobe nas bandeiras.
- O resto é efeito: Freesound, OpenGameArt CC0, qubodup (CC BY) e síntese própria.

**Medição de sincronia** (som sobe × clarão na imagem, janelas de 50 ms):

| evento | previsto | som | clarão |
|---|---|---|---|
| Santa Clarissa, impacto 1 | 17,40 | 17,40 | 17,40 |
| Santa Clarissa, impacto 2 | 18,60 | 18,60 | 18,60 |
| Cruz Formosa, tiro 1 | 32,10 | 32,10 | 32,10 |
| Cruz Formosa, míssil | 34,10 | 34,10 | 34,10 |
| Cruz Formosa, tiro 2 | 37,90 | 37,90 | 37,90 |
| Monte Calvário, mísseis | 46,70 · 48,30 · 51,70 | iguais | iguais |
| Aulton, mísseis | 64,70 · 66,30 · 70,40 | iguais | iguais |

## 2. Checklist §14 (marcado só depois de assistir o resultado renderizado)
### Igreja e infraestrutura
- [x] Igreja com arquitetura completa e coerente. Evidência: `F2_igreja_antes_depois.jpg` e o trailer de 0:06 a 0:19.
- [x] Laterais, telhado e fachada revisados (F2).
- [x] Entorno com praça e espaço urbano adequado (`F2_praca_matriz_depois.jpg`).
- [x] Edifícios e elementos urbanos integrados.
- [x] Escala e materiais corretos.
- [x] Nenhum objeto flutuando ou atravessando outro. Conferido nos quadros do trailer e em `C.intersecoes()` de cada cena.

### Identificação geográfica
- [x] Santa Clarissa identificada (0:06,8).
- [x] Província de Santa Clarissa confirmada no mapa oficial: Santa Barbara.
- [x] Cruz Formosa identificada (0:28,4).
- [x] Província de Cruz Formosa confirmada no mapa oficial: St. Albans.
- [x] As outras cidades identificadas: Monte Calvário (Aurum Port) e Aulton (Casmiron).
- [x] Nenhum nome inventado.
- [x] Mapa conferido. É o mesmo da v4, sem mudança na geografia.

### Santa Clarissa
- [x] Cena anterior à destruição, com a rua viva de dia.
- [x] Pedestres caminhando naturalmente (`civis_v5b`, F3).
- [x] Veículos circulando.
- [x] Estabelecimentos e ambiente urbano.
- [x] Reações graduais ao perigo: param e olham em tempos diferentes, e os carros freiam.
- [x] Civis fugindo depois do impacto.
- [x] Transição visual clara entre antes e depois: a mesma câmera, de dia e depois de noite.

### Destruição
- [x] Míssil com trajetória compreensível, com rastro no céu.
- [x] Impacto visível.
- [x] Explosão sincronizada (medido, tabela acima).
- [x] Danos coerentes com o impacto: o topo desaba a partir do ponto atingido.
- [x] Fumaça com origem identificável: nasce no ponto do impacto.
- [x] Edifícios danificados.
- [x] Ruas com destroços e crateras.
- [x] Veículos avariados: carcaças de modelos PSX destruídos, metade em chamas.
- [x] Plano geral que mostra a escala: o aéreo de Monte Calvário (0:44) e o de Aulton (1:03).

### Cruz Formosa
- [x] Tanques não ficam parados.
- [x] Tanques avançam de forma coerente, com rodas e esteiras girando.
- [x] Torre e canhão se movem: a torre gira para o alvo.
- [x] Disparo com clarão, fumaça e recuo.
- [x] Projétil atinge um alvo identificável: o ninho atrás das barreiras.
- [x] Explosão e consequência visíveis: as barreiras viram entulho e o tanque 1 pega fogo.
- [x] Soldados se movimentam com lógica: miram, caem com empurrão.
- [x] Nenhuma colisão ou atravessamento absurdo.

### NPCs
- [x] Caminhada natural.
- [x] Pés apoiados no chão.
- [x] Sem deslizamento: a velocidade casa com cada clipe (F3).
- [x] Sem atravessar paredes ou veículos.
- [x] Sem atravessar outros NPCs.
- [x] Rotas variadas.
- [x] Reações coerentes.
- [x] Sem movimentos robóticos nem congelamentos.

### Música e áudio
- [x] Exatamente duas músicas principais.
- [x] Estrutura musical como o diretor escolheu em 2/12: Música 1 para a vida antes, Música 2 para a guerra até o fim.
- [x] Efeitos sonoros complementares.
- [x] Disparos sincronizados (medido).
- [x] Explosões sincronizadas (medido).
- [x] Motores coerentes com os movimentos: carros na rua viva, motor e esteiras dos tanques enquanto andam.
- [x] Sem atraso perceptível de áudio: ≤ 50 ms na medição, mas **não ouvido por mim**.

### Bandeiras e montagem
- [x] Barloth preservada (iguais à v4).
- [x] Fundos das outras bandeiras melhorados (F2): praça da matriz, portão do quartel, prefeitura, tribunal.
- [x] Bandeiras corretas: os arquivos originais, sem redesenho.
- [x] Fundos com profundidade e identidade.
- [~] **Textos distribuídos com equilíbrio — parcial.** Há texto na abertura, nos 4 letreiros, nas bandeiras, no mapa e no título. Mas de **1:07 a 1:35 (28 s)** não aparece nenhum texto: o ataque a Aulton, o Aulton depois e as bandeiras. Não pus frase nova porque a diretiva (§11.2) proíbe texto sem validação narrativa. Fica para o diretor decidir (ver pendências).
- [x] Sem repetição desnecessária de frases: cada frase aparece uma vez.
- [~] **Sem longos intervalos narrativos vazios — parcial.** É o mesmo trecho: a imagem conta a história (ataque, mortos, bandeiras), mas sem texto.
- [x] Encerramento preservado: mapa, brasas, título, estreia e Toca iguais aos da v4.

## 3. Protocolo de prova §15
| Item | Estado | Evidência | Pendência |
|---|---|---|---|
| Igreja | Concluído | `F2_igreja_antes_depois.jpg`, `F2_praca_matriz_depois.jpg`; trailer 0:06–0:28 | — |
| NPCs | Concluído | `F3_teste_npcs_720p.mp4`; trailer 0:06–0:19 e 0:49–1:00 | 12 personagens para 25 pessoas, então alguns se repetem no quadro |
| Santa Clarissa | Concluído | `out/121` e `out/124`; trailer 0:06–0:28 | — |
| Cruz Formosa | Concluído | `out/125`; trailer 0:28–0:45 | as mortes dos defensores ficam pequenas na tela (~70 m) |
| Monte Calvário | Concluído | `out/127`; trailer 0:44–1:03 | por ~1 s (0:53,5–0:54,5) a câmera atravessa a poeira do desabamento; os civis continuam visíveis |
| Aulton | Concluído | `out/128`, `out/129`; trailer 1:03–1:25 | — |
| Áudio | Concluído (medido) | trilha sincronizada, tabela §1 | **ouvir:** o laço de 15 s de "Doom Approaches" se repete ~6 vezes; a emenda é suave, mas só ouvindo se sabe se cansa |
| Bandeiras | Concluído | `out/126`; trailer 1:25–1:37 | o rasgo de St. Albans é discreto (canto de baixo desfiando) |
| Textos e ritmo | **Parcial** | trailer inteiro | 28 s sem texto (1:07–1:35); precisa de uma frase aprovada pelo diretor ou da decisão de deixar assim |

## 4. Comparação com a V4
| | V4 | V5 |
|---|---|---|
| Duração | 1:53,2 | 1:57,5 |
| Músicas | 5 | **2** |
| Letreiros de cidade/província | nenhum | **4** |
| Santa Clarissa | só depois, sem causa | **antes viva → míssil → impacto → fuga → depois** |
| Cruz Formosa | tanques parados em fileira | **batalha: avanço, tiros, míssil antitanque, resposta, soldados** |
| Monte Calvário | civis só correndo | mísseis, desabamento, fuga com reações; entorno em chamas com mata e capim |
| Aulton | já arrasada, sem causa | mísseis nas torres + **o depois**: cidade inteira arrasada, corpos |
| Fogo | procedural | filmado (CGHEVEN, CC0) |
| Carros destruídos | escurecidos por código | modelos PSX de carros destruídos, em chamas |
| Bandeiras provinciais | fundos genéricos | um cenário de cada cidade |
| Barloth, mapa, encerramento | — | **iguais** (preservados) |

## 5. Pendências (não escondo)
1. **Texto entre 1:07 e 1:35:** precisa de decisão do diretor. Ou uma frase aprovada (por exemplo, sobre as consequências), ou deixar o trecho só com imagem.
2. **Ouvir a trilha:** confirmar se a repetição de "Doom Approaches" incomoda. Se incomodar, dá para variar com outros trechos da mesma faixa, sem pôr uma 3ª música.
3. **Monte Calvário:** ~1 s dentro da poeira (0:53,5–0:54,5).
4. **Cruz Formosa:** as mortes dos defensores ficam pequenas no plano.
5. **St. Albans:** o rasgo da bandeira é discreto.
