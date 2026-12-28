# DIRETOR ASSISTENTE · Metade 1 REMONTADA (sem a luta do terraço)

## Veredito em 3 linhas
1. **Melhorou muito, mas ainda não manda.** A história agora anda: não achei cena repetida nem salto de lugar que confunda.
2. Sobrou bug de emenda: em **8 cortes ficou um restinho do plano velho, que pisca** (de 1 a 8 quadros). Isso o diretor vai chamar de "bugado". Conserta só na montagem, com os números abaixo.
3. Sobrou bug de boneco na hora mais triste: **o braço do pai morto gira sozinho e o sangue da manga pisca**. Esse pede renderizar 3 planos de novo.

*Como olhei: tudo a 1 quadro/s. A 5–8 quadros/s: a luta do escritório, a entrada na sala, a ilusão, a parede e o voo. Nos cortes suspeitos, quadro a quadro (30/s). Procurei as piscadas com um medidor no vídeo inteiro e conferi cada uma no olho. O som eu só medi (volume), não ouvi.*

---

# 1. OBRIGATÓRIO

## 1A. Piscadas nos cortes (só montagem)
O corte entrou alguns quadros antes ou depois do lugar certo. Abri os arquivos de origem e o número certo é este:

| Tempo | O que se vê | Quadros | Conserto (tempo dentro do arquivo de origem) |
|---|---|---|---|
| **abcn 162,60** | depois do Luan de costas, volta o Quazin deitado por um instante e já corta pra ele de cima | 8 | `x04e` começar em **7.4** (está 7.133) |
| **defn 180,53** | planador longe pisca antes do plano da borda da asa. Bem na aparição da lâmina | 3 | `r05` começar em **41.767** (está 41.667) |
| **abcn 159,57** | o prédio volta e some na poeira | 2 | `r03t` começar em **37.167** (está 37.1, o segundo trecho) |
| **defn 44,40** | Quazin longe pisca entre as costas e o rosto | 2 | `r04i`: primeiro trecho acabar em **7.667** (está 7.7) e o segundo começar em **9.6** (está 9.567) |
| **defn 202,30** | céu vazio pisca entre a queda e o telhado | 2 | `r05` começar em **67.567** (está 67.5) |
| **defn 178,53** | Luan visto de cima pisca entre dois planos dele de costas | 1 | `r05` começar em **38.367** (está 38.333) |
| **abcn 82,97** | o Davi aparece reto, braço esticado, sem o braço do pai. É o resto do bug antigo | 1 | `r02` começar em **54.0** (está 53.967) |
| **abcn 93,90** | o abraço dá um tranco | 1 | `r02` começar em **67.533** (está 67.5) |

**A luta do terraço (`r06n`) foi montada do mesmo jeito.** Não olhei, mas vale conferir os cortes dela quadro a quadro antes de mandar.

## 1B. O braço do pai gira sozinho · abcn 81,0–83,0 · 86,0–88,8 · 91,8–93,9
- **O que se vê:** o Davi segura a mão do pai na cabeça e soluça. A cada soluço, o antebraço do pai **vira em volta dele mesmo em 1 a 4 quadros**: a manga está limpa, aparece cheia de sangue, fica limpa de novo. Acontece em 81,3 · 82,6 · 86,3 · 87,2 · 88,5 · 91,8 · 92,6 · 93,3 · 93,9.
- **Por que incomoda:** é a cena mais triste e o olho vai direto pra manga piscando.
- **Conserto certo:** travar o giro do antebraço do pai nesses 3 planos e renderizar só eles (uns 7 s).
- **Se não der tempo:** encurtar pelos trechos em que a manga não vira. Primeiro plano: ficar só de 81,4 a 82,5. Segundo: acabar em 87,1. Terceiro: não tem trecho limpo, porque é onde a mulher tira a adaga. **Disfarça, não resolve.**

## 1C. O Davi treme os braços em 0,4 s · abcn 84,73–85,20
- **O que se vê:** depois da mão no chão, o corte entra com os braços dele indo pra trás, caindo, pulando pra frente, caindo e indo pra frente de novo. São dois pulos secos, em 84,93 e em 85,03.
- **Conserto (montagem):** tirar **84,73 a 85,20**. No `r02`, acabar o trecho em **55.733** e recomeçar em **56.2**. O plano já entra com ele se abaixando pra pegar a mão.

## 1D. O som some · defn 102,1
- **O que medi:** o volume vai de −20 pra **−66** por uns 0,3 s, bem no corte pro Luan no chão. É o mesmo buraco do relatório anterior (antigo 4:39). Não foi resolvido.
- **Por que incomoda:** parece defeito no arquivo.
- **Conserto:** passar o som ambiente da sala por baixo do corte, de 101,8 a 102,6. Aumentar a cauda pode não bastar: parece que o som do `r04i` já acaba ali e o do `r04l` começa mudo (**suposição**).

---

# 2. OPCIONAL (melhora, não segura a entrega)

| Tempo | O que se vê | Conserto simples |
|---|---|---|
| **abcn 155,93–156,47** | ele deitado, e a câmera pula pro outro lado: a cabeça troca de lado. Dura 0,5 s e o mesmo plano volta em 158,17 | tirar: primeiro trecho do `x04e` acabar em **4.667** (está 5.2) |
| **abcn 162,6** | o ronco do prédio cai de uma vez no corte (−20 → −33) | deixar o ronco sumir em 1,5 s por cima do corte |
| **defn 147,20–147,40** | o Quazin cai, sai por baixo do quadro e volta. Ainda é o ioiô, agora bem curto | tirar esses 0,2 s e ir direto pra lâmina cravada |
| **defn 203,43–203,70** | a caixa d'água aparece só 0,27 s antes da batida. Não dá tempo de ver onde vão bater | devolver os 0,3 s que foram cortados do `r05` (68.633 a 68.933) |
| **defn 111,5–112,1** | o Quazin fica com a lâmina no ombro, na mesma pose, enquanto o Luan levanta e chuta. **É o que sobrou de "estátua"** | tirar 111,6–112,1: vai direto pro chute já no ar, na outra câmera |
| **defn 197,3–199,2** | os dois agarrados quase sem mexer, logo depois da turbina | tirar 197,4–197,93 |
| **defn 191,93–192,40** | meio segundo do mesmo plano de 188,5, no meio das facadas | tirar o plano inteiro |
| **defn 182,3–185,5** | o Quazin fala atrás dele e o Luan fica de costas, braços abertos, 3 s sem reagir. Só vira em 186,2 | não mexer na montagem, porque cortaria a fala. Se um dia renderizar: a cabeça dele vira em 184,3 |
| **abcn 95,0–95,2** | o pedaço de madeira cravado no pai some na hora em que ela puxa o casaco | quase ninguém vê. Só se for renderizar a cena de novo |

Encurtar pose na luta (111,5 · 191,9 · 197,3) mexe na coreografia: **precisa do ok do diretor**.

---

# 3. AS QUEIXAS DO DIRETOR, UMA POR UMA

| Queixa | Ainda tem? |
|---|---|
| "cortou cenas" | **Cena, não.** Os cortes novos fazem sentido, mas 8 deles piscam (1A) |
| "repetiu cenas" | **Não achei.** Só o meio segundo dele deitado e o de 191,9 (opcionais) |
| "sem desenvolvimento" | **Não.** Tem chegada, respiro e virada em cada cena |
| "parado feito estátua" | **Quase nada.** 0,6 s em defn 111,5. Em 113,0 ele fica caído no parapeito, mas acabou de levar o chute: normal |
| "deslizando / teletransportando" | Nos trechos de luta que olhei a 6–10 quadros/s, **não achei**. O que parece teletransporte agora são as piscadas |
| "sons de inglês" | **Não sei dizer.** Só meço volume. Alguém precisa ouvir de ponta a ponta |

# 4. OS ITENS DO MEU RELATÓRIO ANTERIOR (só esta parte)

| Item antigo | Situação |
|---|---|
| Entrada na sala (2:37–2:46), corte brusco | **Resolvido** no sentido: prédio cai, ele no chão, poeira, Luan procurando, farol verde. Faltam as 2 piscadas |
| Som morrendo (2:37 · 2:46 · 3:32 · 4:39 · 6:41) | **3:32 resolvido.** 4:39 ainda tem (1D). 2:46 melhorou, ainda cai seco. 6:41 fica na emenda com o terraço: não vi |
| 6. Davi pula e o braço fica em pé | **Quase:** sobrou 1 quadro e o tremor (1A e 1C) |
| 7. Mão do pai 3 vezes | **Melhorou:** o terceiro ficou curto e agora tem função (ela tira a adaga) |
| 8. O planador pega o Luan | **Resolvido.** Ele chama o planador, a gente vê chegar e vê a lâmina cravada. Sobrou o ioiô de 0,2 s |
| 9. Queda da janela duas vezes | **Resolvido** |
| 15. Pontinho no céu | **Resolvido.** Sobrou piscada de 2 quadros |
| 16. Travados no planador | **Melhorou** |
| Turbina tapada pelas costas | **Resolvido:** lâmina, faísca e fogo aparecem (defn 195,6–197) |
| Ele golpeando o ar e quase caindo | **Resolvido** |
| Sala verde e depois escura | **Aceitável** |
| 2B. Parapeito (4:50) | **Aceitável** |

---

# 5. CENA POR CENA

| Cena | Tempo | Veredito | Em uma linha |
|---|---|---|---|
| R01 O agarrão | abcn 0–32 | **APROVADA** | sobe, respira no alto, fala, explode, cai |
| R02 O pai | abcn 32–119 | **APROVADA com conserto** | 1B, 1C e duas piscadas |
| R03 A parede | abcn 119–153 | **APROVADA** | raspa, pendura, vê a luz, foge, o prédio cai, pula |
| R03/R04E A sala | abcn 153–172 | **CORTE BRUSCO** | só pelas duas piscadas. Tirando, aprovada |
| R04 Conversa | defn 0–37 | **APROVADA** | planos de 3 a 4 s, está no ponto |
| R04I Ilusão | defn 37–102 | **APROVADA com conserto** | uma piscada e o som em 102,1 |
| R04L Briga | defn 102–144 | **APROVADA** | muda de quem ganha, tem dor e silêncio |
| R05 Voo e queda | defn 144–209 | **CORTE BRUSCO** | só pelas três piscadas. Tirando, aprovada |

# 6. AS EMENDAS DE MONTAGEM

| Tempo | O que liga | Nota |
|---|---|---|
| abcn 31,9 | fusão: queda → pontinho verde no céu da farmácia | natural |
| abcn 36,4 | farmácia → o pai na rua | natural |
| abcn 82,97 | mão que cai | **brusca** (piscada) |
| abcn 93,9 | abraço → plano aberto | **brusca** (tranco leve) |
| abcn 118,9 | fusão: rua quieta → planador | natural |
| abcn 153,5 | pulo → ele entrando pela janela | natural |
| abcn 156,47 | ele no chão → prédio caindo | natural |
| abcn 158,17 | prédio → ele, a sala treme | natural |
| abcn 159,57 | poeira | **brusca** (piscada) |
| abcn 162,60 | Luan procura → ele no chão | **brusca** (piscada e som) |
| abcn → defn | ele anda pro pilar → ele perto do pilar | aceitável (a luz muda um pouco) |
| defn 36,7 | gás cobre a tela | natural |
| defn 44,4 | costas → rosto | **brusca** (piscada) |
| defn 102,07 | Luan no chão dos dois lados | natural na imagem, **brusca no som** |
| defn 121,4 · 122,6 · 124,0 · 125,4 | Luan caído → Quazin caído → os dois → Quazin levanta | natural |
| defn 144,4 | caindo → caindo, outro ângulo | natural |
| defn 176,03 | fogo → Luan saindo da fumaça | natural |
| defn 178,53 | ele olha pra trás → as costas | **brusca** (piscada) |
| defn 180,53 | silêncio → borda da asa | **brusca** (piscada) |
| defn 192,4 · 197,97 | mesma ação, outro lado | aceitável |
| defn 202,30 | queda → telhado | **brusca** (piscada) |
| defn 203,43 | telhado → caixa d'água | aceitável (rápido demais) |

Nos outros cortes, de dentro das cenas, não vi nada que incomode.

# 7. ESTÁ BOM, NÃO MEXER
- **abcn 10–25:** os dois no alto, os pés pendurados, "Aqui já tá longe".
- **abcn 42–78:** o menino passando por baixo do braço dela, a rua inteira, "Eu fiz igual tu falou", o rosto do pai.
- **abcn 101–119:** o plano aberto longo. O silêncio está certo.
- **abcn 134–136:** ele pendurado olhando a luz verde.
- **abcn 161–170:** Luan do lado de fora procurando, o farol passando por cima dele no chão. Agora a gente entende onde cada um está.
- **defn 5–28:** a conversa inteira.
- **defn 45–100:** a ilusão. O pé no caco e "Ele não tá aqui" funcionam muito bem.
- **defn 116–127:** os dois na janela, o míssil, o silêncio no chão, os dois levantando devagar.
- **defn 133–142:** "Tu contou pra tua mãe?" e o rosto parado do Quazin.
- **defn 146–150:** o planador chegando e a lâmina cravada embaixo da asa. Plano novo, ótimo.
- **defn 176–182:** Luan comemorando sozinho e a lâmina aparecendo na borda.

# 8. O QUE É SUPOSIÇÃO
- O motivo do silêncio em defn 102,1 (não abri o som dos arquivos de origem).
- "O diretor vai perceber a piscada de 1 quadro": as de 2 ou mais, com certeza. As de 1, talvez, mas o conserto custa o mesmo.
- O diretor já ter aprovado as poses de luta que sugiro encurtar: não sei.

Provas em imagem: `/tmp/claude-0/s/504344572810/scratchpad/rev/dv_prova_piscadas.jpg`, `dv_prova_piscadas2.jpg`, `dv_prova_braco_pai.jpg` e `dv_prova_davi.jpg` (mesma pasta).
