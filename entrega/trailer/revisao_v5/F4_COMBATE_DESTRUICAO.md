# Revisão V5 — Fase 4: combate e destruição (protocolo §15)

**Regra seguida (Diretiva §6.1):** em toda destruição importante, a cadeia visual **ameaça → disparo/impacto → explosão → dano → consequência**. Quem dispara nunca é mostrado nem identificado.

As cenas v4 (110–117) estão intactas. Cada cena v5 é uma cópia nova:

| Cena v5 | Origem v4 | Vídeo (fora do git) |
|---|---|---|
| 120 Santa Clarissa (`?modo=antes` / `?modo=depois`) → 121 / 124 | 110 | `out/121-v5-sc-antes.mp4`, `out/124-v5-sc-depois.mp4` |
| 125 Cruz Formosa | 111 | `out/125-v5-cruz-formosa.mp4` |
| 127 Monte Calvário | 112 | `out/127-v5-monte-calvario.mp4` |
| 128 Aulton | 113 | `out/128-v5-aulton.mp4` |

## 1. Santa Clarissa (120/121/124)

### Problema
Na v4 só havia fumaça e carros um pouco sujos, sem origem visível. O diretor apontou três coisas:
- os carros precisavam estar "bem destruídos, quase o local todo";
- a rua precisava de buracos;
- a explosão era um disco laranja liso.

### O que mudou
- **ANTES:** o míssil aparece com rastro, atinge o prédio e vem a explosão. O prédio desaba de verdade:
  - estouro de poeira;
  - cortina que desce junto com o topo;
  - onda de poeira que rola pela rua.
- **DEPOIS:** mesma câmera do ANTES, com os carros abandonados onde pararam, agora carcaças:
  - amassados e queimados;
  - pneus no chão, um capotado;
  - entulho em volta.
- **Rua:** crateras de granada (`GU.crateras`), com:
  - buraco e borda de asfalto levantada;
  - área queimada e rachaduras;
  - pedaços soltos.
- **Atmosfera:** cinza caindo e brasas subindo dos focos.
- **Explosão:** a bola de fogo agora é irregular (`fogoTex`). O miolo é amarelo-branco e a borda laranja vira fumaça preta.

## 2. Cruz Formosa (125)

### Problema
Tanques parados num campo aberto. O diretor perguntou: "ele tá atirando pra quem? Precisa ter contexto e motivo."

### O que mudou: a cena vira uma troca de fogo
1. A defesa, atrás das barreiras, atira primeiro.
2. O tanque 1 responde.
3. Um míssil antitanque acerta o tanque 1.
4. O tanque 2 atira na posição de onde veio o míssil.
5. A infantaria acompanha os tanques.

### Detalhes
- **Soldados mirando:** IK de 2 ossos, com o fuzil no ombro.
- **Mortes:**
  - os defensores são jogados pela explosão (clipe `knockdown_fall`, já a partir da queda);
  - um atacante cai atingido enquanto corre.
- **Câmera:** treme (rotação, não deslocamento) nos disparos e impactos. A força cai com a distância.
- **Tanques:** poeira das esteiras; a torre gira até o alvo; disparo com clarão e recuo.
- **Traçantes:** só acendem longe da câmera, para não passarem rente à lente.
- **Avenida:** carcaças e crateras.

## 3. Monte Calvário (127)

### Problema
Na v4 a cidade já aparecia queimando, sem origem. Os civis eram do script antigo (caminhada de lado, corrigida na F3).

### O que mudou: três mísseis, cada um com rastro no céu
| Tempo | Plano | Alvo |
|---|---|---|
| 2,3 s | geral | pizzaria do norte |
| 3,9 s | geral | loja de penhores |
| 7,3 s | travelling | loja de neon da direita, a ~18 m da câmera, que o espectador vê inteira antes |

Em cada impacto:
- clarão que ilumina a rua;
- bola de fogo e fragmentos;
- o topo desaba com poeira;
- o fogo e a fumaça **nascem no ponto atingido**.

O foco de fogo da v4 que já ardia nessa loja foi retirado: agora ele nasce do míssil.

### Civis (`civis_v5b`)
- **1ª leva (travelling):** olham a fumaça no fim da rua. Cada um começa a correr num tempo diferente; os do fim da rua correm logo depois do 3º impacto.
- **2ª leva (plano médio, 11–15 s):** fica na frente da câmera, olha o fogo da loja de neon e foge passando pela câmera. Na v4 essa leva ficava atrás da câmera e não aparecia.
- Nenhuma rota atravessa carro, poste, loja ou outra pessoa. Resultado: 16 aceitos, 0 rejeitados.

### Ajustes depois de olhar os quadros
- **Mísseis invisíveis:** vinham de trás da fumaça, alto demais para o quadro. A origem agora é escolhida para cruzar o quadro da câmera daquele momento.
- **Rua "lavada":** a poeira dos dois desabamentos do plano geral enchia a rua do travelling. Ela fica forte no geral e cai para 25% depois do corte.
- **Câmera cega na poeira:** a do 3º impacto cai para 35% em 1 s, quando a câmera chega nela.

### O entorno queimando (pedido do diretor: "muito fogo ao redor da cidade, clima ambiental")
- **1ª tentativa (descartada):** linhas de fogo correndo no pasto. O diretor: "não faz sentido" — fogo em fila no capim verde, com luz de dia.
- **Agora:** capões de mata atrás das casas (referência: incêndio florestal):
  - a maioria das árvores arde do pé à copa e fica carbonizada (silhueta escura contra o clarão);
  - as árvores de quintal que queimam também ficam carbonizadas;
  - casas, celeiros e feno do entorno em chamas;
  - brasas no ar, no plano geral e na rua.
- **Luz:** a luz do dia some atrás da fumaça. Céu, névoa e luz ambiente em laranja-avermelhado; o pasto fica pardo, chamuscado.
- **Plano geral:** nenhuma árvore entre a câmera e o centro (a primeira versão tapava a cidade com uma copa preta).
- **Mato (pedido do diretor: "tá muito plano… uma grama evidente queimando"):** touceiras de capim e moitas (Retro World) em volta das casas e das matas:
  - perto do fogo, capim já queimado (toco preto);
  - na borda, um anel de chamas, uma a cada 3 m;
  - mais longe, capim seco, cor de palha;
  - fica fora da rua, da estrada lateral e do pátio do posto.

## 4. Aulton (128)

### Problema
A cidade já arrasada, sem nenhum ataque visível. O plano "geral" da v4 ficava atrás do paredão das torres da frente, sem rua e sem céu à vista.

### O que mudou
- **Plano geral (§6.5):** virou aéreo lento. Aparecem ruas, telhados, as colunas antigas e os pontos novos atingidos.
- **Dois mísseis com rastro** acertam duas torres afastadas do bulevar (1,9 s e 3,5 s). O topo desaba com poeira, e o fogo e a fumaça nascem ali.
- **No travelling, um terceiro míssil** vem do fundo da rua e acerta a torre da esquerda (7,6 s).
- **Close do ursinho e abertura final:** iguais à v4. A abertura agora mostra as colunas novas entre as antigas.

### Continuidade
Tirar os 3 alvos do arrasamento estático mudava os sorteios dos outros prédios: os destroços caíam no caminho do travelling e em cima do ursinho. Agora `arrasar` aceita `pular`: o prédio fica de pé, mas consome os mesmos sorteios, e o resto cai exatamente como na v4.

## 4d. Aulton DEPOIS (129)
**Pedido do diretor:**
- "Tem o depois do Aulton?"
- "Aulton é uma cidade muito muito destruída… poderia ter corpos aí no chão carbonizados"
- "Com sangue sim… e detalhes, pra dar maior choque"
- "Tô vendo estruturas intactas… lembra, é a cidade muito muito destruída"

**O que é:** a cena 128 no modo `?modo=depois` (página 129). São 10 s de câmera lenta e baixa pelo bulevar, depois do ataque.

**Destruição:**
- Nenhum prédio fica inteiro. Todos quebram, até os baixos (a partir de 3 m), e sobra de 3 a 22% da altura. Os 3 prédios-alvo também viram toco.
- O corte é quase reto. Com o corte inclinado de antes, um canto de cada torre ficava de pé até perto da altura original, como uma lança. Da rua, aquilo parecia um prédio inteiro.
- Crateras, montes de entulho, os carros largados queimados (sem lataria vermelha), fogo nos destroços, brasas, cinza mais densa, luz mais escura e fria.

**Corpos:**
- 10 civis (`civis_v5b`) na pose final da queda (`knockdown_fall`).
- Metade carbonizados (pretos, com uma mancha escura embaixo).
- A outra metade com a roupa suja de poeira, poça de sangue e respingos. Um tem o rastro de quem se arrastou.
- Dois ficam perto do caminho da câmera: um carbonizado no começo do plano e um arrastado no fim. No fim o olhar da câmera desce para o chão.
- Nível PS1: silhueta, poça e mancha, sem mutilação.

**Bug resolvido:** a animação de queda é do soldado, cujo esqueleto está em centímetros. Aplicada direto no civil, jogava o corpo a 50 m de altura (por isso, no 1º teste, só as poças apareciam). Agora a posição do quadril é convertida para metros, e as outras posições de osso ficam as do civil.

**Ferramenta:** `arrasar` ganhou `inclina`, `ruido` e `minAlt`. Os padrões ficam iguais aos de antes, então nenhuma cena já aprovada muda.

## 4b. Fogo real (todas as cenas v5)
O fogo procedural ("muito feio", segundo o diretor) foi trocado por fogo filmado: "Ground Fire 03 – Side", da CGHEVEN (CC0), convertido numa animação de 64 quadros que repete sem pulo. Cada chama roda numa fase diferente e metade sai espelhada. As cenas v4 continuam com o fogo antigo.

## 4c. Carros destruídos (pedido do diretor: "parece que você fez em código")
- **O que era:** as carcaças de Santa Clarissa e Cruz Formosa eram o carro inteiro amassado e escurecido por código; em Aulton havia um sedã liso, branco e preto, do pacote de ruínas.
- **Agora (`GU.destroco`):** quando há destruição, o carro sai e entra no lugar um **modelo de carro destruído** de pacote PSX do itch.io, no mesmo lugar e tamanho, chamuscado; metade pega fogo com as chamas reais.
  - hatchback queimado (the_Atr0city, mesmo pacote do hatchback inteiro);
  - sedã destruído (G@mingAssets).
- **Descartados depois de testar:** o carro queimado sem teto do GGBotNet (de cima parecia uma caixa), o TinCan destruído perto da câmera (virava um bloco escuro) e o pacote "PSX Cars" do MrNibo (cores chapadas, com o mesmo jeito de código).
- **Vitrine:** `videos/991-vitrine-carros` mostra todos os carros disponíveis lado a lado.

## 5. Ferramentas
- `tools/fotos-dbg.mjs`: vários quadros de uma cena com JS de depuração injetado antes do carregamento.
- `lib/guerra.js`:
  - `crateras`;
  - `explosoes` com fogo irregular e fragmentos;
  - `tanque` com poeira das esteiras;
  - `misseis` com opções por item (`corRastro`, tamanhos, quanto some);
  - `arrasar` animado (`t0`), com `corPoeira` e `pular`.
- `lib/vida.js`: `morre` (queda com empurrão, arco e giro, a partir de um ponto do clipe).

## 6. Limitações conhecidas (não escondidas)
- **Cruz Formosa:** as mortes dos defensores são pequenas na tela (~70 m). O fuzil mirando fica um pouco à frente do peito.
- **Santa Clarissa ANTES (121):** só mostra a explosão nova depois de re-renderizar.
- **Balaclava:** os dois pacotes de soldado usam.
- **Crateras em Cruz Formosa:** aparecem menos no plano geral (de cima e de longe).
- **Monte Calvário:** por ~1 s, entre 9 e 10 s, a câmera passa dentro da poeira do 3º desabamento. Os civis continuam visíveis correndo nela.
- **Aulton:** o início do travelling tem entulho em primeiro plano, igual à v4.
- **Som:** nenhum vídeo da F4 tem som ainda. O som (sincronizado com cada clarão) entra na montagem (F5).
