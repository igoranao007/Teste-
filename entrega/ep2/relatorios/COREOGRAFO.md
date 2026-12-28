# RELATÓRIO DO COREÓGRAFO · 28/12
Plano das lutas da Parte 2. Só plano, nada foi animado.
**Ordem:** Parte 1 = R06 (Luan × Quazin, do zero). Depois R07, R08/R09, R12 e R13.

Marcas usadas: **[APROVAR]** = precisa do teu sim. **[FAZER]** = não existe clipe, tem que ser feito à mão.
Tempo = segundos da cena. Posição = [x, z] no piso do terraço (a porta da escada fica em z 6,8; o rasgo da mureta em z −9).

---

# PARTE 1 · R06 · LUAN × QUAZIN NO TERRAÇO · 2:30
A versão da página 303 sai inteira até a máscara. Do primeiro golpe até o Luan bater na parede são **1:58 de briga**, dos 0:06 aos 2:04.

## A ideia em 5 linhas
1. **O Quazin não quer brigar, quer a porta da escada.** Tem um menino esperando lá embaixo. O Luan não deixa. Por isso a briga anda pelo terraço e ninguém espera a vez.
2. **O Luan briga sujo:** água, tábua, cascalho, grade, vareta, porta. **O Quazin briga de boxe**, e duas vezes tem o Luan no chão e não termina.
3. **O olho:** o Quazin está ganhando. Um míssil passa pro lado da farmácia e ele levanta a cabeça pra ver se a luz verde ainda está acesa. Está. É nesse alívio que a adaga vem de baixo, no desespero, sem mira.
4. **Com um olho só** ele erra por um palmo. Aí muda: entra na água de propósito e usa o **barulho da poça** pra saber onde o Luan está.
5. **O corte:** a lâmina dele está emperrada desde a queda. O Luan esmaga o braço dele na porta de aço, e é a pancada do Luan que solta a lâmina. Ele mesmo causou o próprio corte.

## Como cada um chega e como sai
| | Chega (fim do R05) | Quer | Teme | Sai |
|---|---|---|---|---|
| **Quazin** | ombro esquerdo furado, lâminas emperradas, [0,35, −0,15] | descer | o menino sozinho | olho direito perdido, de joelhos, longe da porta |
| **Luan** | braço direito queimado, costela batida, [−2,7, 2,6] | que o Quazin não saia dali | parar e ter que pensar | barriga aberta, encostado na porta que ele fechou |

## As cinco viradas
| Tempo | Virada | Causa que a gente vê |
|---|---|---|
| 0:15 | O Quazin sai de baixo | a mão dele acha uma tábua |
| 0:30 | O Quazin ganha e **não termina** | ele abaixa o punho e vai pra porta |
| 1:01 | **O olho** | ele olha a luz verde, o Luan acha a adaga |
| 1:24 | O cego acha o outro | ele escuta a poça |
| 1:57 | **A barriga** | a porta solta a lâmina emperrada |

## A TABELA
### 1 · A água (0:00 a 0:17)
| Tempo | Quem | Ação | Clipe ou jeito de fazer | Consequência | Câmera | Som |
|---|---|---|---|---|---|---|
| 0:00–0:02 | os dois | Caídos, como o R05 deixou. Água escorrendo, planador soltando faísca. | poses finais do R05 (lista `TOM`) | a adaga aparece debaixo d'água em [−1,4, −0,3], ninguém repara | aberta do alto, parada | água, faísca, vento |
| 0:02–0:04,6 | Quazin | Mão no chão, levanta de costas pro Luan. Tenta a lâmina direita: **estala, sai dois dedos e trava.** | `ergue` (0 → 1,06 → 1,5), lâmina em 0,08 | fica plantado: está sem lâmina | baixa, no braço; sobe com ele | estalo de metal, duas vezes |
| 0:04,6–0:06 | Quazin | Vê a lâmpada da escada. Manca pra lá. Os pés passam na frente do rosto do Luan. | `m_walk_tired`, de [0,35, −0,15] a [0,5, 1,7] | o olho do Luan abre | rente ao chão, Luan perto, pés passando | passos na poça |
| 0:06,3 | Luan | Sai do chão direto na cintura dele. | `ergue` até 1,02 (joelho e mão no chão), emenda em `investida`; braços na cintura por `MC.puxa` | **primeira pancada** | mesma, só acompanha | corpo, ar saindo |
| 0:06,7 | Quazin | Cai de costas e os dois escorregam um metro na água. | `queda_costas` a partir de 0,2 (bate em 0,6); deslize até [1,4, 1,2] | tábuas voam, onda na poça | de lado, desliza junto | água, tábua |
| 0:07,5–0:10,5 | Luan | Montado, três socos: direita (0:08), esquerda (0:09), esquerda (0:10). O primeiro machuca a **própria mão queimada** no bico. | **[FAZER]** montada: Quazin em `voa_costas` parado em 0,36; Luan ajoelhado (`TE.ajoelhar`), mãos por `MC.puxa` | ele troca de mão; Quazin tapa dois, o terceiro entra | baixa, na altura do ombro do Quazin | osso no bico; soco abafado |
| 0:10,5–0:14,5 | Luan | Pega a crista da máscara e **vira a cara dele dentro da poça**. Bolha no bico. | mesma montada, mão direita na crista | ele está se afogando em três dedos d'água | bem perto da água, dois rostos | som some debaixo d'água |
| 0:12–0:14,5 | Quazin | Mão esquerda procura no chão, às cegas. Acha uma tábua. | `MC.puxa` na esquerda | é a mesma busca que o Luan vai fazer com a adaga | segue a mão, sem cortar | unha no concreto |
| 0:15,0 | Quazin | Tábua no braço queimado. Ela **quebra**. | esquerda por `MC.puxa`; tábua vira duas mais lascas | Luan rola pro lado, braço solto | um passo atrás, os dois inteiros | madeira partindo |
| 0:15–0:17 | os dois | Levantam escorregando. O Quazin tosse água pelo bico. | Luan `rola` (de 0,7) e Quazin `m_crouch_rise_up` | ninguém fica limpo | respira: 2 s aberta | tosse, pingo |

### 2 · De pé (0:17 a 0:42)
| Tempo | Quem | Ação | Clipe ou jeito de fazer | Consequência | Câmera | Som |
|---|---|---|---|---|---|---|
| 0:17–0:18,6 | Quazin | Tenta a lâmina de novo. Nada. Sobe os punhos. O Luan já está vindo. | `boxe_b` (início) | é na mão mesmo | meia distância, de lado | estalo seco |
| 0:18,6 | Luan | Soco por baixo, na costela. | `soco_baixo` espelhado (bate em 0,54) | Quazin dobra: `leva_peito` | mesma | seco, oco |
| 0:19,5 e 0:20,0 | Quazin | Jab e direto. **Boxe de verdade.** | `jab` (0,30) e `direto` (0,32) | Luan: `leva_cabeca` duas vezes, recua 1,6 m em `m_stagger_backward` | chega um pouco, sem corte | dois estalos |
| 0:21,8 | Luan | Mão no entulho e **cascalho na cara dele**. | agacha (`gancho` 0–0,2), joga com `arremessa` (0,35) | Quazin tapa o rosto, 1 s sem ver | atrás do Luan, a pedra vai pra longe da lente | pedrinha na máscara |
| 0:22,5 | Luan | Aproveita e acerta o queixo. | `gancho` (0,27) | Quazin gira, máscara torta, conserta com a mão | de lado | soco pesado |
| 0:23,5–0:25,2 | os dois | O segundo gancho vem. O Quazin entra por dentro, agarra o casaco e gira com ele. | Luan `gancho`; Quazin `arremessa` com as duas mãos no casaco (`MC.puxa`) | os pés do Luan saem do chão | acompanha a volta | tecido, pés raspando |
| **0:25,3** | Quazin | **Joga ele na caixa de ar.** | Luan `voa_costas` até a caixa [6,2, −4,6]; tampa amassada **[FAZER]** | a chapa entra, a grade da hélice cai e **fica assim até o fim** | aberta, vê o voo inteiro | lataria, grade rodando |
| 0:26–0:30 | Quazin | Chega em cima, punho armado. O Luan nem tapa o rosto. **O Quazin abaixa o punho** e vira pra porta. | `m_walk_confident`, `soco_reto` parado em 0,3, desarma | ele tinha a luta e largou | **respira:** 3 s só nos dois | chuva de poeira, respiração |
| 0:31,8 | Luan | Arranca a grade solta e bate nas costas dele. | Luan `ergue` rápido; `corte_1h` com a grade na mão | Quazin num joelho | por trás dos dois | metal nas costas |
| 0:32,5–0:36 | Luan | Pula nas costas, braço no pescoço. | **[FAZER]** gravata: Luan preso às costas, antebraço por `MC.puxa`, pernas soltas | Quazin levanta com ele pendurado | gira meio círculo, devagar | garganta fechando |
| 0:36,6 e 0:38,0 | Quazin | Corre **de ré** e esmaga ele na mureta. Duas vezes. | `m_stagger_backward` acelerado até a mureta leste [8,6, −1] | pedaço da mureta cai pra fora; costela do Luan; **ele não larga** | de lado, vê a queda lá embaixo | pedra, depois nada: é alto |
| 0:39–0:41,6 | os dois | Um assobio. Os dois param de apertar ao mesmo tempo e olham pra cima. | cabeça e peso por `MC.atuar` | um míssil vem baixo | sobe com o olhar | assobio crescendo |

### 3 · O míssil e o olho (0:42 a 1:04)
| Tempo | Quem | Ação | Clipe ou jeito de fazer | Consequência | Câmera | Som |
|---|---|---|---|---|---|---|
| **0:42,0** | míssil | Passa por cima e entra no prédio ao lado. | `GU.misseis` e `GU.explosoes`, alvo a 25 m | clarão branco | aberta, os dois pequenos | clarão **sem som** por 0,3 s |
| 0:42,4 | os dois | A onda joga os dois pro meio da poça. | Quazin `cai_rosto`; Luan `voa_costas` | a gravata acabou, e não foi nenhum dos dois | mesma, treme uma vez | pancada grave |
| 0:43,6 | cenário | A **antena** dobra e cai atravessada no terraço, de [5,4, −7,4] até perto de [1,8, −2,6]. Os cabos seguram: ela para inclinada, com a ponta a 1,2 m do chão. | rotação na base **[FAZER]**; varetas soltas | fica ali e vai ser usada | mesma, sem corte | ferro, longo |
| 0:44–0:48 | os dois | Poeira. O Quazin de quatro. **A adaga está a um palmo da mão dele** e ele não vê. Um vulto. | `cai_rosto` → `m_crouch_rise_up`; poeira de `luta_fx` | a adaga fica plantada pela segunda vez | **respira:** 3,5 s, adaga na frente, ele atrás | ouvido apitando |
| 0:48,2 | os dois | Se acham no tato: mão na gola, os dois ao mesmo tempo. Escorregam e rolam. | **[FAZER]** `u_Roll` nos dois, presos pela gola, até [−0,9, −0,1], do lado da adaga | água pra todo lado | rente à água, acompanha o rolo | água, tecido |
| 0:50,5–0:55 | Quazin | Fica **em cima**, antebraço na garganta. Está ganhando. | montada invertida, mesma pose do começo | os calcanhares do Luan raspam | de lado, baixa, os dois rostos | ar que não vem |
| 0:53 | Luan | Enfia o **polegar no furo do ombro** dele. | `MC.puxa` na direita, `MC.dedos` | Quazin grita e **não larga** | mesma | grito preso |
| 0:55–0:58 | Luan | A mão esquerda bate no chão procurando. Os dedos acham o **cabo da adaga**. | `MC.puxa`; `AD.punho` na esquerda | a gente vê, o Quazin não | desce pra mão, volta pro rosto dele no mesmo movimento | cabo no concreto |
| 0:58,2–1:00,6 | Quazin | Outro míssil cruza o céu, pro lado da farmácia. Ele **levanta a cabeça.** O verde continua aceso na fumaça. O braço afrouxa. | cabeça e tronco por `MC.atuar` | ele respira aliviado | do rosto dele pro verde, um plano só | longe; o verde não faz som |
| **1:00,9** | Luan | Puxa ar e golpeia pra cima, sem mirar. **O olho direito.** | braço esquerdo por `MC.puxa`, 0,25 s do chão ao rosto; `facada` da 303 dá a conta da ponta | a luz daquele olho pisca e apaga | de lado, **os dois inteiros, sem close da ponta** | um som só, curto. A música para |
| 1:01,2 | Quazin | No reflexo, o cotovelo acerta o pulso do Luan. A adaga **voa, escorrega e cai pelo rasgo da mureta.** | cotovelo por `MC.puxa`; adaga com física | não tem mais adaga | segue a adaga até sumir | metal rodando, depois nada |
| 1:01,5–1:04 | os dois | Quazin cai de lado, mãos no olho. O Luan tosse e nem consegue aproveitar. | `cai_rosto` (final) e `TE.ajoelhar`; Luan de quatro (`ergue` em 0,9) | os dois quebrados | **respira:** 2,5 s aberta | só água |

### 4 · Um olho só (1:04 a 1:36)
| Tempo | Quem | Ação | Clipe ou jeito de fazer | Consequência | Câmera | Som |
|---|---|---|---|---|---|---|
| 1:04–1:06 | Quazin | **Levanta primeiro**, com raiva. | `m_crouch_rise_up`, tronco aberto | ele vem | baixa, ele cresce no quadro | respiração no bico |
| 1:06–1:07,4 | Quazin | O que ele vê: **a metade direita da tela é preta**, o Luan parece mais perto do que está. | câmera na cabeça, metade escura | a gente entende o problema | olho dele, só esta vez | um ouvido abafado |
| 1:07,9 | Quazin | Direto. **Para um palmo antes do rosto.** | `direto` com folga de 0,45 m | o Luan nem precisou desviar | de lado, vê o vão entre os dois | vento |
| 1:08,8 | Quazin | Gancho. Erra e acerta o **mastro tombado**. | já perto de [1,5, −1,9]; `gancho` com alvo no mastro | abre a mão dele | mesma | ferro cantando |
| 1:09,5–1:11 | Luan | Olha o buraco na máscara. **Entende.** Anda em volta, sempre pro lado escuro. | `m_sidestep_dodge`, `u_Walk_Loop` de lado | caçador e caça | gira com ele, mesmo sentido | passo na poça |
| 1:11,8 | Luan | Soco no rim, do lado cego. | `soco_baixo` (0,54) | Quazin vira e não tem ninguém | por trás do Quazin | oco |
| 1:13,3 | Luan | Chute atrás do joelho. | `mawashi_l` (0,45), alvo a canela | num joelho | mesma | seco |
| 1:14–1:15,5 | Luan | Arranca uma **vareta da antena**. | `gancho` lento (agachado) e `MC.puxa` | arma nova, veio do míssil | de baixo | alumínio torcendo |
| 1:16,2 e 1:17,8 | Luan | Duas nas costas. A segunda no ombro furado. | `corte_1h` | Quazin quase no chão | aberta, vê a vareta inteira | assobio e pancada |
| 1:18,5–1:23,5 | Quazin | **Para de atacar.** Vai de ré até o meio da poça [0, 0,8]. Baixa a base, vira o rosto pra direita, mão esquerda aberta na frente. Fica quieto. | `guarda`, pé plantado, cabeça virada 35° | o Luan acha que ele desistiu | **respira:** 5 s, chega devagar até a água | tudo some, fica a gota |
| **1:24,0** | os dois | Um círculo na água, **do lado escuro**. Ele não vira o rosto. A mão já foi. **Pega a vareta no ar.** | Luan `corte_1h`; Quazin `bloqueia` (0,33), mão por `MC.puxa` | o Luan perde o lado cego | água primeiro, sobe até a mão, sem corte | pisada na poça, estalo na palma |
| 1:25,0 | Quazin | Puxa. Encosta a mão esquerda no peito dele: **essa é a régua.** Direto no rosto. | esquerda presa no peito; `direto` | agora acerta | de lado, a régua visível | soco cheio |
| 1:26,2 | Quazin | Régua de novo. Gancho no corpo. | `gancho`, alvo `spine.001` | Luan dobra. O ombro do Quazin sangra de esticar o braço | mesma | ar saindo |
| 1:27,2 | Quazin | Joelho. | **[FAZER]** `boxe_b` por cima, joelho por `C.pe` até a barriga | Luan sai do chão um dedo | mesma | abafado |
| **1:28,4** | Quazin | **Cabeçada de bico.** | igual à da luta aprovada (cabeça e tronco) | trinca o filtro da máscara do Luan; ele cai: `queda_costas` | um passo atrás, queda inteira | osso e plástico |
| 1:29,5–1:36 | Quazin | De novo tem ele no chão. De novo **não termina**. Vai pra porta com a mão na frente do rosto. Tropeça numa tábua que não viu, do lado direito. | `m_walk_tired`, `m_stumble_recover`, até [1,2, 5,7] | ele só quer descer | **respira:** de costas pra gente, a lâmpada na frente | passo torto, zumbido da lâmpada |

### 5 · A porta (1:36 a 2:04)
| Tempo | Quem | Ação | Clipe ou jeito de fazer | Consequência | Câmera | Som |
|---|---|---|---|---|---|---|
| 1:36–1:38,8 | Luan | No chão, vê ele indo. Levanta em três tentativas. Corre torto. | `ergue`, `m_start_sprint`, `u_Sprint_Loop` | ele não consegue deixar | Quazin na porta ao fundo, Luan sobe na frente | tosse, corrida na água |
| 1:37,2–1:39,4 | Quazin | A mão vai na maçaneta e **pega o ar**. Na segunda acha. Põe o braço direito no vão. | `u_Interact`, `MC.puxa` | está a um passo de sair | perto, do lado de fora | aço |
| **1:39,6** | Luan | Entra de ombro na porta de aço. **Ela fecha no antebraço dele.** | `investida`; `folha` gira de 1,15 até 0,18 | preso | de lado, vê porta, braço e os dois | aço em osso |
| 1:40,5–1:43 | os dois | O Quazin puxa e não sai. Bate na porta com a testa, com o ombro. O Luan segura com o corpo inteiro, bota escorregando. | Luan `u_Push_Loop`; Quazin tronco por `MC.atuar` | força contra força | chega devagar | aço rangendo |
| 1:43,6 e 1:44,6 | Quazin | Com a mão livre, a ruim, dois socos na cara dele. | `jab` | Luan cospe e continua | mesma | fraco, molhado |
| 1:46–1:48 | Luan | Abre um palmo e **bate de novo**. | `u_Push_Loop`, folha 0,18 → 0,45 → 0,15 | dentro do vão escuro, algo **estala diferente** | desce pro braço | o mesmo estalo do começo, agora inteiro |
| 1:48–1:51 | Quazin | Para de puxar. Olha pro braço. Olha pra ele. **Ele já sabe. O Luan não.** | cabeça por `MC.atuar` | a gente vê um fio de aço no escuro | **respira:** 3 s nos dois rostos | silêncio |
| 1:51–1:55 | Luan | Encosta a testa na dele. Quer ver a cara. Abre a porta pra terceira. | tronco e cabeça; mão na folha | ele abre a própria saída da lâmina | mesma, sem corte | respiração dos dois |
| **1:55,6** | Quazin | O braço sai com a **lâmina aberta**. Um corte só, curto, de lado. | `corte_a` (0,33), lâmina 0,08 → 1 | **a barriga** (`barriga` acende) | de lado, na altura do peito; o casaco esconde o corte | tecido. Só tecido |
| 1:56–2:00,5 | Luan | **Não percebeu.** Dá mais um soco: acerta, fraco. Outro: a mão só encosta no peito dele e fica. Olha pra baixo. | `direto` normal, `direto` a 0,5 de velocidade, mão parada | a briga acabou antes dele saber | **respira:** um plano, 4,5 s | o segundo soco não faz barulho |
| 2:01 | Quazin | Olha a própria lâmina. Ela recolhe sozinha. | lâmina 1 → 0 | ele não queria | mesma | mola |
| 2:01,6 | Luan | Com o que sobrou, **empurra ele pra longe da porta** com as duas mãos. | `u_Push_Loop` + golpe no peito | a porta continua dele | abre | bota no concreto |
| 2:01,8–2:05,5 | Quazin | Vai de ré sem ver nada, bate na tábua e **cai de joelhos** em [0, 0]. | `leva_peito`, `m_stagger_backward`, pose `joelho` da 303 | seis metros longe da saída | aberta, os dois no quadro | passos, joelho na poça |
| 2:03,5 | Luan | As costas acham a parede. Mão na barriga. **A imagem do trailer.** | função `encosta` da 303 | fecha a porta com o próprio corpo | mesma | pano no concreto |

### 6 · O fim (2:04 a 2:30)
| Tempo | Quem | Ação ou fala | Jeito de fazer | Câmera | Som |
|---|---|---|---|---|---|
| 2:06,5–2:11 | Quazin | Tira a máscara. Põe no chão, o furo virado pra gente. | `joelho` e `K.mask` da 303, como estão | a mesma da 303 | bico no concreto |
| 2:12–2:14,3 | **QUAZIN** | **"Por quê?! Por que estão fazendo isso?!"** Grita olhando **a cidade**, não o Luan. | pronta na 303, mudar só o olhar | frente dele, cidade atrás | eco |
| 2:14,5–2:17 | Luan | Olha a mão cheia de sangue. | pronta na 303 | a da mão | água |
| 2:17–2:18,6 | **LUAN** | **"Tu quer que eu peça desculpa?"** | pronta | rosto | |
| 2:20,3–2:25,3 | **LUAN** | **"Ela morreu naquela cadeira. Sentada. E ele lá, entregando formulário."** Sem olhar pra ele. | cabeça encostada na parede | mesmo plano, não corta entre as duas falas | vento |
| 2:26–2:30 | os dois | Ninguém fala. A poça **treme em círculos**. De novo. | água de `terraco_r` | baixa, máscara e poça | passo pesado longe. Entra o R07 |

## Riscos de bug e como evitar
1. **Montada (0:07 e 0:50) é a parte mais difícil:** um corpo entra no outro. Fazer essa pose primeiro, parada, com foto de três lados. Joelhos do Luan por fora do quadril dele, palmo de folga no peito. Se não ficar boa, avisar antes de animar o resto.
2. **Gravata (0:32):** o Luan tem que ser filho das costas do Quazin, não seguir por conta própria. Dura 6 s. Medir antebraço e pescoço com `PG.mede`.
3. **Mão na tábua, na grade, na vareta e na porta:** o objeto segue a mão a partir do quadro do contato. A mão encosta antes de fechar. Nada muda de mão sem a gente ver.
4. **Lâmina do Quazin:** fica em 0,08 (presa) das duas mãos até 1:55. Se aparecer aberta em qualquer clipe, a virada morre. As duas adagas: conferir que só existe **uma** no terraço e que ela some depois de 1:01.
5. **Porta:** hoje a `folha` é parada (giro 1,15). Precisa girar e voltar pra 1,15 no fim, senão não bate com o trailer nem com o R07. O batente fica em x 1,2 e o Luan encosta em x 0,02: ele escorrega 1 m pela parede entre 2:01,6 e 2:03,5.
6. **O que quebrou fica:** antena caída, caixa de ar amassada, grade no chão, pedaço da mureta leste, tábua partida, vareta. Tudo isso continua no começo do R07.
7. **Não usar** `levanta_a/b/c` (feias) nem chute alto do Luan. `mawashi_l` aqui é só na altura do joelho.
8. **Pé escorregando:** na água pode, no seco não. Nos dois empurrões (mureta e porta) travar o pé no chão.
9. **Olho certo:** é sempre o **direito** dele (esquerda da tela, visto de frente). Conferir decalque, luz, metade preta e lado por onde o Luan anda.
10. **A luz verde não se vê da rua:** do meio do terraço o chão da cidade fica escondido. Usar o verde **na fumaça e nos vidros do prédio em frente**, pelo rasgo da mureta (z −9). O mesmo verde volta no R07 e apaga no R09.
11. **Fim do R05:** nas fotos que tirei aos 72,6 e 73,5 s, os dois não aparecem no chão. Conferir antes de emendar.
12. **Peso da cena:** são 2:30. Renderizar por parte (as 6 da tabela), com a pose final de uma sendo a inicial da outra.

## Precisa do teu sim
- **[APROVAR]** O Quazin leva a facada **porque olhou a luz da farmácia**.
- **[APROVAR]** A lâmina emperrada que a porta solta.
- **[APROVAR]** O plano de 1,4 s com metade da tela preta.
