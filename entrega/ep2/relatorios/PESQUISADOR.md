# RELATÓRIO DO PESQUISADOR · 28/12

Li a tua crítica, os diagnósticos, o roteiro v3 e o que as bibliotecas já fazem. Não instalei nada e não mexi no projeto. Onde deu, **testei em vez de só ler**. "Trabalho" é pequeno, médio ou grande.

---

## OS 5 QUE MAIS MUDAM O EPISÓDIO

**1. Captura de movimento de DUAS pessoas, e gente levantando do chão de verdade.**
Está na CMU, a mesma fonte da luta atual. Só usamos clipes de uma pessoa até hoje. Uso livre. Trabalho médio.

**2. Medidor de "essa voz é dele?".**
Já está neste computador, dentro do Chatterbox. Medi 121 falas da Parte 2 em 23 segundos e apareceram **4 suspeitas** (lista no problema 4). Licença MIT. Trabalho pequeno.

**3. Fumaça, explosão, raio e portal feitos em programa de cinema, grátis.**
CGHEVEN e Unity Labs, os dois CC0 (livre, sem crédito obrigatório). Tem até **raio correndo em volta de uma pessoa em pé**, que é o Metalis. Trabalho pequeno a médio.

**4. Prédio que quebra em pedaços de verdade.**
three-pinata, licença MIT. Acaba com o "prédio cai igual a caixote". Trabalho médio.

**5. Conferidor de luta: corpo dentro de corpo e golpe que não encosta.**
Não achei pronto. Mas as peças já vêm no Three.js que usamos. Trabalho médio, sem baixar nada.

> **Aviso: o disco está quase cheio.** No começo da pesquisa tinha uns 500 MB livres; no fim, 124 MB, com os renders rodando. **Precisa liberar espaço antes de tudo.** Os achados 1, 2, 4 e 5 são leves. O 3 cabe se baixar só as folhas de quadros, uma de cada vez.

---

## 1 · LUTA ENTRE DOIS CORPOS, QUEDA E LEVANTAR

### Dois corpos gravados juntos (CMU)
- **Link:** http://mocap.cs.cmu.edu · em BVH: https://github.com/una-dinosauria/cmu-mocap
- **Licença:** uso livre, inclusive comercial. O texto que acompanha os arquivos diz que a CMU não põe restrição. Já temos o crédito.
- **Conferi:** li os arquivos e medi os pares. Têm o mesmo número de quadros e os dois corpos estão no mesmo espaço. Ou seja: o puxão de um bate com o tranco do outro.

| Par (A + B) | O que é | Serve pra |
|---|---|---|
| 18_05 + 19_05 | A puxa B pelo cotovelo, B resiste | Luan puxando o Quazin; Torcedora segurando o Davi |
| 18_03 + 19_03 | A puxa B, B resiste | impedir de chegar na porta (R06) |
| 22_12 + 23_12 | A tropeça em cima de B | trombada, os dois sem ar |
| 22_17 + 23_17 | queda de braço | trava de lâminas, força contra força (só o tronco) |
| 22_20 + 23_20 | A levanta um banco pra bater em B | briga suja com objeto |
| 22_01 + 23_01 | A levanta B do chão pela mão | ajudar a levantar |
| 22_10 + 23_10 | A protege uma criança do perigo | Torcedora e Davi |

- **O que melhora na tela:** hoje cada boneco toca o clipe dele e a gente acerta a distância na mão. Com par, um reage ao outro.
- **Limite:** nos puxões, os pulsos ficam a 16–37 cm um do outro. A mão ainda precisa ser levada até o ponto certo com o `MC.puxa`. E são cenas de atuação, **não de luta**: não tem soco nem lâmina.
- **Trabalho:** médio. `tools/mocap_converter.py` já lê esse formato. Falta tocar dois clipes com a mesma origem.

### Levantar do chão
- **Descoberta:** os nossos `levanta_a`, `b` e `c` (139_16, 17 e 18) são o mesmo tipo de cena: levantar com cuidado e já parar em posição de guarda. Os movimentos são iguais aos 77_16, 17 e 18. Por isso todo mundo levanta parecido.
- **Trocar por estes, da mesma fonte:**

| Clipe | Trecho | Como levanta |
|---|---|---|
| **114_02** | 6,4 a 10,2 s | mãos no chão, joelhos, **um pé na frente**, sobe. O mais natural |
| **114_11** | 13,5 a 19,5 s | devagar, acabado. Bom pra ferido |
| 111_06 | 6,5 a 10,2 s | rola, apoia as duas mãos, empurra |
| 113_08 | 12,0 a 13,6 s | rápido, apoiado numa mão só. Bom no meio da briga |
| 111_12 | inteiro | deitar no chão devagar |

- Medi altura do quadril, das mãos e dos joelhos nesses trechos. **Não vi no boneco ainda:** tem que passar pela página de teste antes.
- **Trabalho:** pequeno. São linhas novas em `material/mocap-luta-lista.json`.

### Queda com peso
- **Rapier** (física), https://github.com/dimforge/rapier · Apache 2.0 · versão de 25/09/2026 · 15 MB · roda sem placa de vídeo.
- Exemplo de boneco de pano em Three.js: https://github.com/mattvb91/rapierjs-ragdoll · o README diz MIT, mas não tem arquivo de licença. Usar só como referência.
- **O que melhora:** o corpo que bate no chão, na mesa ou na parede dobra conforme bate.
- **Cuidado:** nosso render pula pra qualquer segundo, e física não pula. Tem que simular uma vez, gravar as posições e tocar a gravação.
- **Trabalho:** grande. Só vale pra 2 ou 3 quedas principais.

---

## 2 · MÃOS

**Não existe biblioteca pronta que feche os dedos em volta de um objeto em Three.js.** Procurei e não achei. O nosso `lib/mao.js` + `lib/pega.js` já está na frente do que é público.

- **O que falta fazer (sem baixar nada):** hoje a pose da mão é escolhida ("punho", "pinça"). O certo é cada dedo dobrar aos poucos e **parar quando encostar no objeto**. O `pega.js` já mede distância até a superfície, então a peça difícil existe. Trabalho médio.
- **Movimento de cotovelo e joelho com limite:** https://github.com/upf-gti/ik-threejs · MIT · tem dobradiça, que impede o cotovelo de virar ao contrário. O autor marca como "em desenvolvimento". Só se o nosso der problema. Trabalho médio.

---

## 3 · ACHAR BUG SOZINHO ANTES DE RENDERIZAR

Já temos `qa.mjs`, `trancos_luta.mjs`, `confere_pega.mjs`, `qa_flutuando.mjs` e `qa_maos.mjs`. O buraco: o `qa.mjs` só avisa quando dois personagens estão **a menos de 30 cm**. Isso apita em todo agarrão e não pega braço dentro de barriga.

**O que montar:**
1. Cada corpo vira umas 14 cápsulas (braço, antebraço, coxa, tronco, cabeça).
2. Em cada quadro, medir cápsula de um contra cápsula do outro. Entrou mais de 3 cm, avisa.
3. No instante de cada golpe, medir o contrário: se o punho **não** chegou no corpo, avisa também.
4. Objeto na mão: longe mais de 3 cm por mais de 2 quadros, avisa.

- **Base:** `Capsule.js` e `OBB.js` já vêm no Three.js instalado (MIT).
- **Precisão maior, se precisar:** https://github.com/gkjohnson/three-mesh-bvh · MIT · versão de 09/12/2026 · 2,6 MB. Tem uma parte nova pra corpo com esqueleto, que o autor avisa que ainda pode mudar.
- **O que melhora:** a lâmina entrando sem o outro sentir (4:48) e os corpos se misturando na facada (4:03) apareceriam antes do render.
- **Trabalho:** médio. Não desenha nada, então roda rápido.

---

## 4 · VOZ

### Medir se o timbre trocou (testado, funciona)
O Chatterbox tem um pedaço de 5,7 MB que transforma a voz em "impressão digital". Já está no disco. **Testei nas falas escolhidas da Parte 2:** fala do mesmo personagem dá em volta de **0,88**; o personagem errado mais parecido dá **0,76**.

**Suspeitas pra alguém OUVIR:**

| Fala | Quem | Nota | Por quê |
|---|---|---|---|
| **p20_02** "Eu lembro." | Pedro | 0,68 | parece mais o Ittu (0,78) do que o Pedro |
| **r12_02** "Eu toquei duas vezes." | Dom | 0,68 | muito longe das outras falas dele |
| **r04_02** "Moço? É tu, moço?" | Quazin | 0,80 | empata com o Luan (0,81); é sussurro, pode ser só isso |
| **r05_01** "Morre logo!" | Luan | 0,75 | é grito, pode ser só isso |

- **Limite:** o número só aponta. Grito, sussurro e fala com menos de 1 segundo caem mesmo estando certos. Quem decide é o ouvido.
- **Trabalho:** pequeno. Um programa que roda antes de cada mixagem.
- **Segunda opinião, se precisar:** ECAPA, https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb · Apache 2.0 · 83 MB.

### Consertar o timbre sem regravar (testado, resultado misto)
O Chatterbox também troca a voz de um áudio pronto mantendo a atuação (MIT, já no disco).

| Fala | Antes | Depois |
|---|---|---|
| Dom, r12_02 | 0,68 | **0,83** |
| Luan, r05_01 | 0,75 | 0,78 |
| Pedro, p20_02 | 0,68 | 0,71 |

Cada fala levou de 60 a 85 segundos. Melhorou bem só no Dom, e não ouvi o resultado. **Pro Pedro, melhor regravar.**

**A melhor ideia aqui:** pra choro, dor e grito, alguém de vocês **atua de verdade no celular** e o programa passa pra voz do personagem. Máquina nenhuma chora bem em português ainda. Só com voz de quem autorizou.

### Outras vozes
- **VoxCPM2** (o que já usamos): continua a melhor escolha. Apache 2.0, português na lista oficial, aceita instrução de emoção. O próprio autor diz que o resultado varia e manda gerar de 1 a 3 vezes.
- **Chatterbox só de português do Brasil:** https://huggingface.co/ResembleAI/Chatterbox-Multilingual-pt-br · MIT · 10/06/2026 · uns 3,2 GB. Serve pro Igor e pro Dom, que ainda usam a versão geral antiga. **Não cabe no disco hoje.** Trabalho pequeno depois de liberar espaço.

---

## 5 · EFEITOS

### CGHEVEN (já usamos um fogo deles)
- **Licença:** cada página abaixo diz "Free license", CC0, em 1K e 2K. A versão 4K é paga, e não precisamos.
- **Trabalho:** pequeno por efeito. As folhas de quadros entram quase direto no `lib/vfx.js`. Os outros vêm em vídeo e precisam virar folha.

| Efeito | Onde entra |
|---|---|
| [Raio em volta de pessoa em pé](https://cgheven.com/assets/thor-lightning-human-arc-01-front) | **Metalis tremendo (R13)**. É azul, tem que pintar de amarelo |
| [Arco elétrico em anel](https://cgheven.com/assets/electric-arc-bolt-08) | anel do Oliveira, borda de fenda |
| [Arco elétrico fino](https://cgheven.com/assets/electric-arc-bolt-01) | planador pifando |
| [Explosão de artilharia com coluna de fumaça preta](https://cgheven.com/assets/artillery-explosion-02-front) | míssil caindo longe em todas as cenas |
| [Portal, folha de quadros 8×8](https://cgheven.com/assets/magic-portal-02-front-flipbook-8x8) | base pra fenda do Dom |
| [Onda de energia de cima](https://cgheven.com/assets/energy-shockwave-02-top) | pisão do Oliveira |

**Sobre o Dom:** tu pediu que o poder não fosse óbvio. Portal grande não. Usar **pequeno, 3 a 5 cm, sem cor**, só entortando o fundo.

### Unity Labs (fumaça e explosão)
- **Link:** https://unity.com/pt/blog/engine-platform/free-vfx-image-sequences-flipbooks · **CC0** · de 2016 · 28 efeitos.
- **Conferi que os links ainda abrem:** as 5 folhas que testei têm de 2,7 a 4,6 MB. Cabe no disco.
- **Pegar:** `Explosion02`, `Explosion01-nofire` (poeira de prédio), `WispySmoke01` a `03`.
- **O que melhora:** a fumaça do gás no escritório, que hoje corta o corpo com borda reta.
- **Trabalho:** pequeno. Reduzir pra 64 px por quadro e 32 cores pra ficar PS1.

### Prédio quebrando: three-pinata
- **Link:** https://github.com/dgreenheck/three-pinata · **MIT** · versão 2.0.1, de 11/11/2025 · 0,3 MB.
- Quebra um objeto em pedaços irregulares a partir do **ponto da batida**, com material diferente por dentro (tijolo, ferro). Tem número fixo de sorteio, então quebra sempre igual em todo quadro.
- Ele só corta. A queda dos pedaços a gente anima.
- **Trabalho:** médio.

### Sangue
Não achei pacote CC0 bom em estilo PS1. Melhor: marca colada na roupa com `DecalGeometry.js`, que já vem no Three.js, mais as gotas do `fxcena.js`. Trabalho pequeno.

---

## 6 · CENÁRIO

| O quê | Link | Licença | Tamanho | Observação |
|---|---|---|---|---|
| 7 arranha-céus em ruína | https://opengameart.org/node/122405 | CC0 | 38 MB | bom pro fundo da cidade. De 2021 |
| 3 prédios destruídos, rua, entulho | https://opengameart.org/node/71246 | CC0 | 13 MB | o autor avisa que não é tão leve; reduzir |
| Interior de casa, 123 peças | https://quaternius.com/packs/ultimatehomeinterior.html | CC0 | não informa | **apartamento da mesa posta (R07)** |
| Kit de apocalipse, 60 peças | https://quaternius.com/packs/zombieapocalypsekit.html | CC0 | não informa | rua e posto queimado |
| Móveis Kenney, 140 peças | https://kenney.nl/assets/furniture-kit | CC0 | não informa | reserva |
| Casa de toras com móveis simples | https://opengameart.org/content/log-house | CC0 | 1,4 MB | **cabana do Phantom** |
| Mata escura retrô | https://opengameart.org/content/3d-retro-low-poly-woods-level-models | CC0 | 1,3 MB | mata da cabana, já no estilo |
| Cabana retrô com mais de 40 objetos antigos | https://opengameart.org/node/122750 | **CC BY-SA 4.0** | 23 MB | a mais bonita. Exige crédito, e o modelo mudado tem que sair com a mesma licença |

- Quaternius e Kenney vêm lisos e coloridos. Precisam da nossa textura e da nossa névoa, senão parecem desenho.
- **Trabalho:** médio por cenário.
- **Fim de mapa não se resolve com pacote.** Se resolve com a volta de câmera livre, que já está na nossa checagem.

---

## 7 · SONS

Todos **CC0** no freesound.org, com a página de cada um aberta. Nenhum aparece nos nossos créditos. **Não ouvi nenhum:** tem que escutar antes, ainda mais os que têm voz.

| Pra quê | Som |
|---|---|
| Lâmina raspando em lâmina | [815764](https://freesound.org/s/815764/) · [873762](https://freesound.org/s/873762/) · [244258](https://freesound.org/s/244258/) |
| Dois corpos se agarrando | [575410](https://freesound.org/s/575410/) |
| Passo de armadura | [770065](https://freesound.org/s/770065/) (feito com talher no cinto; engrossar pro Oliveira) |
| Parede quebrando | [827432](https://freesound.org/s/827432/) (marreta em parede) |
| Ferro gemendo antes de o prédio cair | [380005](https://freesound.org/s/380005/) |
| Bala sumindo no Dom | [877966](https://freesound.org/s/877966/) (som ao contrário que corta no pico) · [720112](https://freesound.org/s/720112/) |
| Dom ou Phantom sumindo | [880778](https://freesound.org/s/880778/) |
| Planador passando | [623015](https://freesound.org/s/623015/) |
| Lâmina no corpo do Nicolas | [739188](https://freesound.org/s/739188/) (melancia e carne rasgando) |
| Risada do Metalis | [405613](https://freesound.org/s/405613/) (só de referência; a risada tem que ser na voz dele) |
| Homem segurando o choro | [852987](https://freesound.org/s/852987/) |

**Reforço de pancada:** [Kenney Impact Sounds](https://kenney.nl/assets/impact-sounds), 130 sons, CC0.
**Trabalho:** pequeno, o baixador já existe (`tools/freesound_cc0.py`).

---

## 8 · RENDER MAIS RÁPIDO (testei nas cenas da Parte 2)

Outras tarefas rodavam junto, então os números são aproximados.

**Onde o tempo vai:** o JavaScript quase não pesa. Pesa desenhar.

- **Achado:** nas 4 cenas que medi, de 60% a 87% dos triângulos desenhados vêm da **cidade do fundo**, mesmo quando ela está atrás da câmera. Em `lib/barloth_noite.js` ela é colada em 3 malhas gigantes que nunca são cortadas.
- **Teste:** cortei a cidade em blocos de 24 metros, só na memória. O desenho ficou **de 10% a 25% mais leve** em 4 dos 5 testes, e uns 7% no outro. A imagem saiu **idêntica em 4 de 5**. Na R05 deu diferença e precisa ser olhada.
- **Trabalho:** pequeno, num lugar só.

**O que não resolveu:**
- **Trocar o motor de desenho (llvmpipe):** um site conta que ficou 4 vezes mais rápido (https://microlink.io/blog/webgl-without-a-gpu). Aqui, sem instalar nada, **não ganhou** e às vezes piorou.
- **Tirar a foto na metade do tamanho e ampliar:** a imagem sem compressão sai idêntica, mas aí não ganha tempo. Com compressão ganha uns 20% e borra a cor. Bom **só pra prévia**.

**Conclusão honesta:** não achei milagre. O que mais economiza é achar o bug antes de renderizar (problema 3).

---

## PROCUREI E NÃO VALE A PENA

- **LAFAN1 (Ubisoft):** tem luta e queda ótimas, mas a licença **proíbe material derivado** (CC BY-NC-ND). Nosso repositório é público. Fora.
- **Bandai Namco:** tem luta, mas só uso não comercial, segundo a busca. Não vi par de luta. Não compensa.
- **Inter-X:** pares com dedos, inclusive agressão. Só pra pesquisa e precisa pedir autorização.
- **Jiu-jítsu em par (RTK):** pago, US$ 99 por gravação, segundo a busca. Não abri a página.
- **Pacotes de golpe em dupla (Fab, itch.io):** os que apareceram na busca são pagos ou sem licença clara.
- **OmniVoice (voz):** tem risada e suspiro, mas o modelo é só não comercial (CC BY-NC) e os exemplos são pra placa de vídeo.
- **Chatterbox Turbo:** tem marca de risada e tosse, só em inglês.
- **Seed-VC:** arquivado pelo dono em novembro de 2025. O que já temos faz o mesmo.
- **Explosão grande de gás e onda de fumaça da CGHEVEN:** pagas.

---

## O QUE NÃO CONSEGUI CONFERIR

- **itch.io inteiro:** hoje pede verificação de robô. Não burlei, então **não recomendo nada de lá**. Se quiser, abre no celular e me manda o link: "Human Basic Motions FREE" (Kevin Iglesias). A busca diz que tem cair e levantar. A licença eu não vi.
- **Site oficial da CMU:** fora do ar hoje. A licença eu li na cópia do GitHub.
- **HDM05 (captura alemã, CC BY-SA 3.0 segundo a busca):** a página recusou o acesso.
- **GitHub pela API:** bloqueado aqui. Li pela web, então de alguns projetos não sei a data da última mudança.
- **Não ouvi som nem voz, e não vi os clipes no boneco.** Tudo o que é ouvido ou olho precisa passar por alguém antes de entrar.

---

## ORDEM QUE EU SEGUIRIA

1. Ouvir as 4 falas suspeitas (só ouvir).
2. Converter 114_02, 114_11 e 113_08 e ver no boneco.
3. Montar o conferidor de luta **antes** de animar R06 e R07.
4. Testar um par (18_05 + 19_05) num agarrão da R06.
5. Raio do Metalis e fumaça nova.
6. Prédio quebrando na R07.
