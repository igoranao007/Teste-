# RELATÓRIO DO ROTEIRISTA · 28/12
EP1 + EP2 Parte 1 + EP2 Parte 2 (roteiro v3, R01 a R14)

## VEREDITO
1. **A história é boa e a Parte 1 está forte.** Quase todo problema sério está na Parte 2, e quase todo ele cai em cena que ainda não foi feita.
2. **O que mais falta:** dizer que a mãe do Luan morreu, dizer por que o Oliveira segura o Quazin, mostrar onde o Davi está quando a farmácia apaga, e o Phantom ter boca de Phantom.
3. **As falas não estão ruins, mas estão todas "arrumadinhas".** Quase todo mundo fecha a cena com uma frase curta e seca. Isso é o que dá cara de IA.

## COMO LER
- 🔴 grave · 🟡 médio · ⚪ detalhe
- **[DIRETO]** pode fazer sem perguntar · **[APROVAR]** muda coisa aprovada ou acrescenta história, precisa do teu ok
- **PRONTA** = EP1, Parte 1, R01 a R04. **BARATA** = R05 em diante.
- Nas prontas, o Quazin de galo e o Luan de máscara de gás **não têm boca aparecendo**. Trocar fala deles é só voz e legenda. Quem tem boca (Davi, Torcedora, Igor, Ittu) precisa refazer o plano.
- Os tempos da Parte 1 são do arquivo completo. Os da Parte 2 são de dentro da cena.

---

# 1. OS PROBLEMAS, DO PIOR PRO MENOR

### 🔴 1 · Ninguém fala que a mãe do Luan morreu
**Onde:** R04, R05, R06. As pistas são "Minha mãe ficou doente" (Parte 1, 26:15) e "Ele mandou a minha mãe sentar e esperar" (R04).

**O que está errado:** a única fala que dizia que ela morreu ("ela vai continuar morta", `falas_p2.py` linha 43) saiu da v3. Pior: no R04 o Quazin pergunta "Tu contou pra tua mãe?", como se ela estivesse viva.

**Por que incomoda:** quem assiste entende "ele matou um cara porque a mãe pegou fila". O Luan pode ser mau, mas tem que dar pra entender. E a tua ordem ("Quazin achando ridículo matar o inocente por vingança, pra ele desequilibrar") ficou fraca: no R05 o Luan perde a cabeça sem o Quazin falar nada.

**Conserto:**
- **R04 fica como está.** O "Não fala dela" passa a ser a hora em que o Quazin saca que ela morreu.
- **R05, entre 42,6 e 48,4 s** (a mão voltou na asa, ele está subindo). Cabe sem mexer em nenhum golpe:
  **QUAZIN (gritando no vento):** "Amanhã tu acorda e ela continua morta, cara! E o moleque ficou igual a tu!"
  **LUAN:** "Morre! Morre logo!" (já existe)
  Se não quiser gravar, a versão antiga já está gravada e tem 4,6 s.
- **R06, depois de "Tu quer que eu peça desculpa?":**
  **LUAN:** "Ela morreu naquela cadeira. Sentada. E ele lá, entregando formulário."

Assim ele não se arrepende e a gente entende a raiva. **[DIRETO]** no R05 (é fala que você pediu). **[APROVAR]** a fala nova do R06, porque ali é a imagem do trailer. **O R06 está sendo montado agora: decidir logo.**

### 🔴 2 · A gente não sabe onde o Davi está quando a farmácia apaga
**Onde:** fim do R02 e R09.

**O que está errado:** o R02 acaba com o Davi e a Torcedora **no meio da rua**, do lado do pai. No R09 o míssil apaga a farmácia, e no R14 o Quazin fala "ele tava lá dentro". Ninguém mostrou ele voltando pra dentro.

**Por que incomoda:** é a morte mais pesada do episódio. Se a pessoa ficar pensando "mas ele não tava na rua?", perde o soco. Também fica estranho a Torcedora ver míssil no céu e continuar ali com a criança.

**Conserto (R07, sem fala, uns 5 s):** quando o Quazin olha lá pra baixo, a gente vê bem pequeno a Torcedora **entrando na farmácia com o menino no colo**. A porta fecha. Aí no R09 é só a luz apagar. A morte continua sem aparecer. **[DIRETO]**, cena não feita.

### 🔴 3 · "Eu fiz igual tu falou" é mentira: o pai mandou fazer o contrário
**Onde:** R02, 40,9 s (`falas_p2.py` linha 6).

**O que está errado:** o Davi fala "Pai, eu achei a farmácia. Eu fiz igual tu falou". O pai nunca falou de farmácia. O que ele falou foi: "Fica aqui com a dona do milho... Não sai daqui, hein?" (30:55). Quem levou o menino pra farmácia foi o Quazin.

**Por que incomoda:** é a única fala grande do menino na cena mais triste, e quem prestou atenção na Parte 1 vai notar.

**Conserto:** o pai fez uma promessa de verdade: "Quando chegar no doze, eu já voltei" (31:09). Ela nunca foi cobrada.
**DAVI:** "Pai, já passou do doze. Tu falou que voltava no doze."

**[APROVAR]** PRONTA: regravar a voz e refazer só o plano da boca. É o conserto que mais vale o preço nas prontas.

### 🔴 4 · O que o Oliveira quer? Ele parece vilão de fase
**Onde:** R07, linhas 122 a 126 do roteiro v3.

**O que está errado:** ele diz "Você ainda tem chance de ficar vivo" e "Eu não posso deixar você descer", mas nunca por quê. Aí arrasta o Quazin por três prédios. Você já reclamou de "luta de videogame" que começa do nada, e o motivo é esse.
Tem mais: **ele chama o Quazin pelo nome**, e na Parte 1 ninguém fala esse nome em voz alta. E "lado errado" pra um cara que não está em lado nenhum.

**Conserto (nenhuma frase do trailer muda):**
- A mira do Oliveira aparece antes da fala: **ALVO: QUAZIN**. Ela já existe na luta aprovada, é só usar antes.
- O Quazin responde como gente:
  **OLIVEIRA:** "Você está no lado errado, Quazin. Você ainda tem chance de ficar vivo."
  **QUAZIN:** "Que lado, cara? Eu vim trabalhar de galo."
- **OLIVEIRA:** "Ainda não acabou lá embaixo. Eu não posso deixar você descer."

Essa última fala resolve tudo: ele sabe que **ainda falta míssil** e está tentando salvar o Quazin. O Quazin não entende, continua andando, e o Oliveira segura ele à força. No R09 o míssil cai e a gente entende: ele salvou o homem e o homem perdeu o menino. **[DIRETO]** a mira. **[APROVAR]** as duas falas novas.

### 🔴 5 · O Phantom não tem cara de Phantom
**Onde:** R12 e R13.

**EP1:** ele **não tem nenhuma fala**. Só a foto, a cadeira e as pistolas. Então a primeira vez que a gente ouve o Phantom é no R12, e é ali que o personagem nasce.

**Parte 2 hoje:** ele começa bem ("Tu explodiu a minha parede, cara!", o quadrinho de 89, "Tu entra e a casa inteira fica sabendo"). Mas durante o tiro ele fica **mudo**, e depois vira um capanga assustado. No R13, "Foi mal, garoto. Não é nada contigo" qualquer vilão falaria.

**Conserto:** cena toda reescrita na **parte 3** deste relatório. O Dom não muda: sério, sem rir. **[APROVAR]**

### 🔴 6 · O Nicolas tem 14 anos na ficha do EP1
**Onde:** EP1, uns 21 s de filme, na tela: "NOME: NICOLAS · IDADE: 14 ANOS". E o R13, linhas 247 a 263.

**O que está errado:** a regra da série é que criança não morre na tela. O R13 mostra ponta de lâmina saindo do peito dele e ele agonizando na tela. A idade dele ficou "em aberto" nas tuas anotações (`MINISSERIE_NOTAS.md`, linha 392), mas a ficha já está publicada. Também pode dar restrição de idade no YouTube.

**Conserto, mantendo o que você pediu (perfurado, sangrando, agonizando, susto):**
- O golpe fica **todo no rosto do Metalis**: som, três gotas, o sorriso. Isso já está escrito e é o melhor plano da cena. Não precisa do plano da lâmina no peito.
- Depois, o Nicolas aparece em detalhe: a mão apertando a camisa, a lanterna no chão, a respiração.
- O Corsa chega e **a gente vê que ele ainda respira**. Não fica dúvida de morte na tela.
- As duas lâminas podem aparecer na sombra da parede da cabana, que a v2 já tinha.

**[APROVAR]** Escolhe: assim, ou mudar a idade dele daqui pra frente.

### 🔴 7 · O R11 diz que a guerra inteira "era a memória do Igor". Não pode ser
**Onde:** R11, linha 184.

**O que está errado:** o Igor nunca viu o Quazin, o Davi, o Luan nem o Oliveira. Ele estava trancado no porão. Não pode ser memória dele. E ele fala "a guerra... já começou" **dois anos depois** dela começar.

**Conserto, sem gravar nada do Igor (a voz é tua):**
- Preto. **DOIS ANOS DEPOIS**. O bunker azul.
- O gravador está **tocando uma fita velha**: é a tua voz do trailer ("Gaul... precisamos conversar... E a guerra... já começou"). A guerra com cara de fita entra por cima.
- A fita acaba. O Igor de hoje, mais acabado, aperta REC e fala a confissão ("Naquela noite o Dom entrou na televisão..."). Volta a fita e apaga.

Agora "já começou" faz sentido, porque é fita antiga, e a gente **sente** os dois anos. **[DIRETO]** as falas são as mesmas, só muda a ordem. Se o R11 for vendido como "lembrança" em qualquer lugar, tirar.

### 🔴 8 · As lâminas e a força do Quazin aparecem sem explicação
**Onde:** R03 em diante, e o R08 ("levanta com o poder").

**O que está errado:** na Parte 1 ele é um cara que cai na escada de fantasia. Na Parte 2 tem duas lâminas enormes, cai de prédio, atravessa três prédios e pega fogo de energia. A explicação das lâminas estava na v2 e saiu. A do poder nunca existiu.

**Conserto:**
- **Lâminas (R03):** voltar as duas falas **já gravadas** (`falas_p2.py` linhas 33 e 34), na hora em que ele crava na parede:
  **LUAN:** "Que porra é essa?" / **QUAZIN:** "Isso é de subir em torre de refletor. Pra pendurar bandeira."
  Os dois estão de máscara: é só som e legenda. **[DIRETO]**
- **Poder:** não explicar. Transformar em pergunta, no pós-créditos, e isso vira o motivo do Ittu:
  **ITTU:** "Tu caiu de um prédio e levantou. Caiu de outro, levantou. Eu quero ver onde é que fica isso."
  **[APROVAR]**

### 🟡 9 · Por que a mensagem do Dom toca às seis da manhã?
**Onde:** R10, linha 169. "Um rádio velho chia e liga sozinho."

**Falta:** o motivo. O Igor cortou o sinal às dez. Do jeito que está, parece fantasma.

**Conserto:** na Parte 1 a mensagem era **gravada** ("Já tá gravando?" / "Tá. A luzinha acendeu."). Usar isso:
**OLIVEIRA:** "Cortaram de dentro da Barloth Research, um minuto depois das dez. A gravação ficou presa lá. Voltou a luz, ela tocou sozinha."
**[DIRETO]**, BARATA.

### 🟡 10 · Por que o Dom não esperou mais?
**Onde:** Parte 1, 26:44. As fábricas ligam às **seis** e ele atira à **meia-noite**. Tinha mais cinco horas pra avisar o povo.

**Conserto:** não mexer na Parte 1. Usar o furo **contra o Dom** no R10:
**OLIVEIRA:** "Dava pra ter esperado até as cinco, senhor."
*O Dom não tem resposta.*
O que era furo vira a culpa dele. Combina demais com o EP1: "Eu preciso que ele esteja errado... e ele está errado" (EP1, 7:44). **[APROVAR]**

### 🟡 11 · O míssil era só nas fábricas, mas cai na cidade inteira a noite toda
**Onde:** R01 a R09. O alvo eram onze fábricas. Aí cai em bar, escritório, farmácia.

**Conserto:** você quer míssil caindo, então fica. Só falta alguém reparar. No R10, trocar a fala da "janela da base" (que conta o que a gente já viu) por:
**OLIVEIRA:** "O último caiu numa farmácia, senhor."
*A mão dele está fechada. A gente sabe que é o relógio.*
**[APROVAR]**

### 🟡 12 · A Gusta fez uma pergunta e a Parte 2 não responde mais
**Onde:** Parte 1, 29:42 a 29:58: "e se ele tava avisando alguma coisa?" / "Precisam do quê?" / "Amanhã eu ligo pra ele."

**O que está errado:** a resposta era a cena 18B, que não está na v3. Você criticou a população de manhã e o cara cavando, não essa.

**Conserto:** 25 s no começo do R10. A mensagem sai em todas as TVs do porão, o Igor no chão, o telefone:
**GUSTA:** "Igor... era isso que ele ia falar?" *(ele não responde)*
**GUSTA:** "A minha irmã mora do lado de uma fábrica. Ela não atende."
Já está gravado (linhas 73 e 74) e o Igor não fala. **[APROVAR]**

### 🟡 13 · O gás do Luan não tem regra
**Onde:** R04, a ilusão. A fala "Tu não vai bater nele **de novo**, vai?" confunde: o Quazin nunca bateu no pai.

**Regra que já existe na imagem, só falta uma frase:** é gás, só pega em lugar fechado, a máscara do Luan protege, cada um vê quem dói, e some quando a janela abre.

**Conserto (R04, 53,2 s da ilusão):**
**LUAN:** "Tá vendo ele aí, né? Todo mundo vê alguém."
PRONTA, mas ele está de máscara: só voz e legenda. **[DIRETO]**

### 🟡 14 · Dom e Phantom: o que cada poder faz
**Dom.** Você quer dúvida, então não explicar. Mas a gente precisa sentir que tem lógica:
- **O que entra, sai.** Quatro tiros entram, quatro saem. Já está assim no R12 e é ótimo.
- **A lâmpada falha quando ele usa.** Já vem da Parte 1 (o elevador, 17:23 em diante). Manter sempre.
- **Falta uma semente.** Em 1991 ele só tem força. Um plano no R10: ele fica nervoso, a lâmpada falha, e a caneta que caiu da mesa **cai do teto**. Ninguém fala nada. **[APROVAR]**

**A katana.** No R12 a ponta "sumiu" e fica fincada na porta. Quatro horas depois, no R13, as duas lâminas estão inteiras.
**Conserto:** a ponta sai pelo batente **do outro lado da sala**, ainda presa. Ele puxa e ela volta inteira. Fica mais legal e mostra a fenda. **[DIRETO]**

**Phantom se regenera.** Hoje só acontece. Ele mesmo resolve com piada (ver parte 3): "Relaxa que o ombro fecha. A roupa é que não."

### 🟡 15 · O R12 não bate com o final do EP1
Conferi os quadros da casa no EP1.
- **Ele já termina o EP1 com as duas pistolas apontadas.** No R12 "as pistolas saem do coldre". Começar com elas já na mão. A pegada no coldre pode ser quando ele troca pelas katanas. **[DIRETO]**
- **Por dentro é casa com parede de tijolo, tapete vermelho e janela grande.** A cabana por fora precisa ter pelo menos uma parede de tijolo e essa janela. **[DIRETO]**
- **O EP1 não tem música alta.** Pelo plano da cena é silêncio e relógio de pêndulo (não ouvi o som). Tirar a "música alta" do R12. A campainha não funciona, e isso vira piada (parte 3). **[APROVAR]**, porque você pediu a campainha tocando.
- **Ele é vermelho no EP1 e amarelo no R13**, no mesmo dia. Também vira piada (parte 3).

### 🟡 16 · O tempo e o lugar do bloco de 1993
**O que está errado:** você pediu a data (24 de julho de 1993) e a v3 não tem. R12 e R13 são duas cabanas no mato, de noite, uma atrás da outra: vai confundir. E o EP1, **na mesma noite**, tem posto funcionando e cidade acesa em Casmiron, enquanto o R12 mostra país destruído.

**Conserto, só com letreiro:**
- R11: **DOIS ANOS DEPOIS**
- R12: **24 DE JULHO DE 1993** e o nome de um lugar das fábricas, longe de Casmiron (você escolhe no mapa). O posto queimado não pode parecer o posto do EP1.
- R13: **CASMIRON CITY · 4 HORAS DEPOIS**. Fecha com o "4 HORAS ANTES" do EP1.

E o Metalis ajuda: as 212 pessoas passaram **fugindo** (parte 3). **[DIRETO]**

### 🟡 17 · O Corsa cai do céu sem explicação
No EP1 ele só aparece rindo de vídeo no computador, em Kessinburgh, e não fala. Na v3 saiu o pedacinho que ligava as duas coisas: a cadeira dele girando, o vídeo rodando, a janela aberta (cena 289, 6 s).
**Conserto:** voltar esses 6 s no meio do R13, quando o Nicolas pede ajuda. **[DIRETO]**

### 🟡 18 · Os 826 dias: o Quazin ainda não sabe do Davi?
**Onde:** R14. Passaram mais de dois anos e ele pergunta do menino como se fosse ontem. E a frase final, "Quem tá no controle aqui sou eu", é a fala mais de cartaz do episódio. O cara está sem braço numa mesa, a gente já sabe quem manda.

**Conserto (o gesto que você pediu fica igual):**
**QUAZIN:** "Como é que tu sabe o nome dele?!"
*O Ittu arruma a luva.*
**ITTU:** "Tu me perguntou isso ontem."
***Clique.***

Explica o tempo, mostra que ele esquece e ouve essa notícia **todo dia**, e não responde a pergunta. Escrever "826" na etiqueta da fita: a conta bate, de 20 de abril de 1991 até a noite do EP1. **[APROVAR]**

### 🟡 19 · A fita prometida pro Gaul
O Gaul pediu: "grava uma fita e deixa **no armário da estação**" (11:24). Na Parte 2 o Igor só empilha fita.
**Conserto:** último plano do R11, a mão dele deixando a fita no armário. **As outras não estão mais lá.** No R14, o Ittu está ouvindo uma delas. Duas cenas sem fala e a gente fica: o Gaul está vivo, ou o Ittu está pegando as fitas? **[APROVAR]**

### ⚪ 20 · Coisas menores
- **R09:** a v3 cortou "o Luan chegou aqui" da fala do Dom. Sem isso, como ele sabe que existe um homem? Voltar a versão gravada (`falas_p2.py` linha 62). **[DIRETO]**
- **R06:** o Quazin grita "Por que estão fazendo isso?!" depois do Luan já ter contado o motivo. A fala é do trailer e fica. Ele tem que gritar **olhando a cidade**, não o Luan. **[DIRETO]**
- **Legenda:** desde que o pai fala "Davi", a legenda pode ser DAVI, e não MENINO. **[DIRETO]**
- **R04 e R06:** a adaga do Luan ficou no peito do pai e ele luta com mais duas. Mostrar bainha na perna. **[DIRETO]**
- **R10:** o Luan teve a barriga aberta e está comendo maçã. Deixar a maçã na mão, com uma mordida só, e ele pálido. **[DIRETO]**
- **De onde o Dom tirou base, drone e míssil no mesmo dia?** Logo da Barloth Research nas paredes e nos mísseis já responde. Uma fala no R10 ajudaria os dois: **OLIVEIRA:** "Eu era segurança daquele prédio. Eu larguei tudo pra vir atrás do senhor." **[APROVAR]**
- **Wallen e Gaul:** "Wallen Gaul" só é dito uma vez (0:54 da Parte 1). Escrever o nome inteiro na etiqueta da fita do R11. **[DIRETO]**

---

# 2. R07 A R14: DESENVOLVE OU CORRE?

- **R07 · CORRE.** Chegada, conversa, três prédios e a volta em 1:50. Dar **2:20**. Falta o silêncio depois que levam o Luan.
- **R08 · BOA.** Só três falas por cima, nenhum golpe muda. Não pôr mais.
- **R09 · CORRE MUITO.** Míssil, menino, rádio, mentira e relógio em 50 segundos. É o fim emocional da noite. Dar **1:30**: 8 s no rosto do Oliveira depois do clarão, e um tempo antes do "Morreu".
- **R10 · REPETE.** Seis horários numa conversa só (dez, dez, dez e um, onze e cinquenta e nove, seis, seis). Cortar o que a gente já viu e pôr as falas novas dos itens 9, 10 e 11. O tempo fica igual.
- **R11 · BOA** com o conserto do item 7. Dar **1:50**.
- **R12 · BOA.** Tem chegada, virada e depois.
- **R13 · BOA, com um tranco.** Falta o Corsa vindo (item 17).
- **R14 · BOA.** Deixar escrito que começa com a fita do Igor tocando: "...e ninguém sabe onde ele está". A v3 só fala em clique.
- **Do R10 pro R11:** 3 a 4 segundos de preto e silêncio antes do letreiro.

---

# 3. O PHANTOM NOVO (R12 E R13)
**[APROVAR]** Tudo BARATO, nada foi feito. As falas do Dom marcadas com ✔ já estão gravadas.

### R12 · PHANTOM × DOM
*Ele já está com as duas pistolas apontadas, igual ao fim do EP1.*

**DOM:** "Phantom... podemos conversar?" ✔
**PHANTOM:** "Conversar? Tu explodiu a minha parede, cara!"
**DOM:** "Eu toquei duas vezes."
**PHANTOM:** "Tá quebrada! Eu tô escondido, pra que que eu vou consertar campainha?"

*O Dom dá um passo.*
**PHANTOM:** "Opa. No tapete, não."
*O Dom pisa no tapete. O Phantom atira.*

*Nada. Ele olha a pistola.*
**PHANTOM:** "Ué."
*Mais três tiros. Nada.*
**PHANTOM:** "Eu juro que eu sei atirar."

*A caneca estoura.*
**PHANTOM:** "Minha caneca!"
*O teto. Ele vira. A terceira entra no ombro, por trás.*
**PHANTOM:** "Ai! Essa era minha! Fui eu que atirei essa!"

*O ombro fecha. A bala cai no chão.*
**PHANTOM:** "Relaxa que o ombro fecha. A roupa é que não."

*Katanas. Ele ataca. O Dom está sentado do outro lado. A ponta da lâmina sai pelo batente da porta. Ele puxa, ela volta.*
**PHANTOM:** "Não, peraí. Tu tava aqui. ...E essa cadeira é minha."
*O Dom não responde.*
**PHANTOM:** "Tu é o Dom, né? O do cartaz. No cartaz não dá pra ver a tua cara, eu achei que era a impressora."

**DOM:** "Eu preciso tirar um homem de um lugar muito bem guardado. Me falaram que você consegue entrar em qualquer casa sem ninguém ver." ✔
**PHANTOM:** "Já tu, não. Tu entra e a casa inteira fica sabendo."
*Nada.*
**PHANTOM:** "Nada? Essa foi boa, vai."
**DOM:** "O nome dele é Igor." ✔
**PHANTOM:** "Igor da cabeça de gato? O da Toca do Anão?"
**DOM:** "Você conhece." ✔
**PHANTOM:** "Ele pegou emprestado o original da minha primeira revista. O original, cara, desenhado à mão! Falou que devolvia sexta. Isso foi em 89."
**DOM:** "Ele sempre deixa pra depois." ✔

**PHANTOM:** "Tá, e eu ganho o quê?"
**DOM:** "O quadrinho."
**PHANTOM:** "...Isso foi piada?"
*Silêncio.*
**PHANTOM:** "Não, né. Tu não faz isso."

**PHANTOM:** "E se ele reagir? Porque eu ia adorar que ele reagisse."
**DOM:** "Eu preciso dele vivo." ✔
**PHANTOM:** "Vivo também sangra."
**DOM:** "Vivo." ✔
**PHANTOM:** "Vivo. Beleza. Que horas a gente sai?"

*A cadeira vazia, balançando. A porta não abriu.*
**PHANTOM:** "...E a minha parede, quem paga?"
*Ele conta as balas: no chão, na estante, no teto.*
**PHANTOM:** "Uma, duas, três... cadê a quarta?"
***A lâmpada estoura. Preto.***
**PHANTOM (no escuro):** "Achei."

> São só duas falas novas do Dom: a das "duas vezes", que já estava na v3, e "O quadrinho". Ele não ri e não explica nada. O nervoso do Phantom continua lá, só que ele fica nervoso **falando**.

**Se quiser ousar:** ele percebe as letras do EP1. **PHANTOM:** "E que letrinha roxa era aquela do teu lado?" É engraçado, mas quebra o clima de terror. Eu deixaria de fora.

### R13 · A CABANA
*As lâminas já saíram. O Phantom aparece, de amarelo, limpando a katana.*
**PHANTOM:** "Quatro horas pra achar outra roupa. Já sujou."
*Pro Nicolas, indo embora:*
**PHANTOM:** "Foi mal aí, campeão. Hoje tá todo mundo entrando sem bater."
**PHANTOM:** "Metalis, o gato tem que sair vivo. Desse aqui ninguém falou nada."
*Ele some.*

> Explica a roupa amarela, lembra a parede dele e deixa claro que o "vivo" do Dom só valia pro Igor. A piada incomoda, e é pra incomodar.

**Metalis, antes do golpe** (a v3 pede que ele pare no meio da frase, mas não tinha frase):
**METALIS:** "Oi, meu jovem. Lembra de mim? Lá do posto. Rapaz, hoje passaram duzentas e doze pessoas por mim, eu conto, sabe? Tudo fugindo. Só o teu amigo desceu do carro. O resto finge que eu sou um pos—"
*Ele para. O olho vai pro lado. O sorriso cresce.*

**Depois, quando o Nicolas chama o Adryan:**
**METALIS:** "Gente boa, o Adryan. Me deu até moeda."

> "Abriu o vidro" estava errado: no EP1 o Adryan **desce** do carro e dá a moeda em pé.

---

# 4. DÁ PRA SABER QUEM FALA SEM VER O NOME?

**Dá, e está ótimo**
- **Quazin:** brinca quando está com medo, fala "cara", "mlk", "foi mal". Escapa em "Sangue de inocentes está em suas mãos!".
- **Davi:** direto, sem dó ("E virou galo?"). Não escapa em nenhuma.
- **Pai:** baixinho, pensa no filho antes dele ("Ele comeu?"). O melhor texto da série.
- **Dona Célia:** mandona carinhosa.
- **Metalis:** simpático demais, "meu jovem", "meu amigo". Dá medo por ser gentil.
- **Adryan:** sem paciência, mas ajuda.
- **Mobos:** chefe amigão que fala coisa horrível sorrindo.
- **Ittu (Parte 1):** tímido, enrola, se desculpa. No R14 virou outra pessoa: falta alguma coisa daquele Ittu. "Abre a mão, **por favor**" já ajuda, porque é a educação dele num lugar horrível.
- **Pedro:** nervoso, conta demais.
- **Gaul:** ensina mostrando, admite a culpa.

**Mais ou menos**
- **Dom:** em 1991 fala "tu" e é quente. Em 1993 fala "você" e é gelo. **É bom, manter:** com o Phantom ele nunca diz "tu".
- **Oliveira:** "senhor", "você", frase inteira. Consistente, mas fica duro. As falas novas (itens 4, 10 e 11) dão uma pessoa pra ele.
- **Luan:** frio, seco, lembra detalhe ("lenço azul"). Escapa em "Eu ainda não terminei com ele", que é vilão genérico.
- **Igor:** no EP2 fala como gente. No EP1 fala como documento ("procedimentos de sobrevivência"). Não dá pra regravar por capricho, a voz é tua.
- **Gusta:** no EP1 é formal ("iremos morrer"), no EP2 é amiga preocupada. A do EP2 é a certa.

**Não dá**
- **Phantom:** ver parte 3.
- **Corsa:** fala de herói genérico. No EP1 ele é o cara que ri de vídeo bobo.
- **Torcedora:** não tem jeito próprio, mas também não precisa.

---

# 5. FALA POR FALA

### Parte 2: reprovadas, com a fala nova
**R01, R03:** nenhuma reprovada.
**R02 · PRONTA**
- "Pai, eu achei a farmácia. Eu fiz igual tu falou." → **"Pai, já passou do doze. Tu falou que voltava no doze."** (item 3)

**R04 · PRONTA, mas de máscara: só voz**
- "Bate. Tu não vai bater nele de novo, vai?" → **"Tá vendo ele aí, né? Todo mundo vê alguém."** (item 13)
- As outras passam. Conferir no som se o pai fala só "Cadê ele?": o texto mandado pro programa de voz era "Cadê ele? Cadê o Davi?".

**R05 · BARATA**
- Falta o Quazin provocar → fala do item 1.

**R06 · BARATA, em produção**
- "Tu quer que eu peça desculpa?" fica, com a continuação do item 1.
- "Se ele levantasse daquele chão agora, eu fazia de novo" (não está na v3): deixar fora. É fala de vilão explicando que é vilão.

**R07 · BARATA**
- LUAN "Eu ainda não terminei com ele." / OLIVEIRA "Terminou, sim." → **LUAN: "Ele ainda tá em pé."** / **OLIVEIRA: "Você, não."**
- "Eu não posso deixar você descer." → **"Ainda não acabou lá embaixo. Eu não posso deixar você descer."**
- Entra: **QUAZIN: "Que lado, cara? Eu vim trabalhar de galo."**

**R08 · BARATA**
- "Sangue de inocentes está em suas mãos!" Ninguém fala assim no meio de uma briga, muito menos o Quazin. → **"Tua mão tá suja de sangue de gente inocente, cara!"** **[APROVAR]** É do trailer. Se for tua fala do coração, deixa.
- "Eu pedi uma semana pra ele. Ele me deu duas horas." passa. Melhor: **"Eu pedi uma semana. Ele me deu duas horas."** Sem o "pra ele", o Quazin não precisa saber quem é "ele".
- "Tinha gente vendendo milho, cara!" passa. É a melhor da luta.

**R09 · BARATA**
- "Oliveira. Acabou aí?" → **"Oliveira, o Luan chegou aqui. Acabou aí?"** (já gravada)

**R10 · BARATA**
- "O sinal foi cortado de dentro da Barloth Research..." → item 9.
- "Da janela da base dava pra ver o estádio aceso..." → **"O último caiu numa farmácia, senhor."** (item 11)
- "Então o senhor viu." continua funcionando depois da fala do Dom "Tu acha que eu não pensei nisso?".
- Entra: **"Dava pra ter esperado até as cinco, senhor."** (item 10)

**R11 · voz do diretor**
- Nenhuma reprovada. **Não pedi fala nova do Igor em nenhuma cena.**

**R12 e R13 · BARATAS**
- Ver parte 3.
- CORSA "Aguenta aí, garoto. Não fecha o olho." é a fala de resgate de todo filme. → **"Calma, calma, calma. Aperta aqui. Mais forte. ...Isso, garoto."** Quem está socorrendo dá ordem, não faz frase.
- NICOLAS "Chama... o Adryan... por favor..." passa.
- "Eu tô vendo o teu olho, não adianta se esconder!" passa.

**R14 · BARATA**
- "Não tinha lugar seguro. Foi assim nas onze cidades." → **"Caiu em cima. Nas onze cidades foi assim. Abre a mão, por favor."** A dele é resposta de cartaz, essa é de quem está ocupado.
- "Isso eu não vou te responder. Quem tá no controle aqui sou eu." → **"Tu me perguntou isso ontem."** (item 18)
- "Não puxa. Eu acabei de costurar." e "Davi, né? Morreu." passam. São as mais assustadoras do episódio.

### Parte 1: PRONTA, não mexer
Li todas as cenas que entraram no arquivo final. Nenhuma fala justifica refazer. Três têm um pouco de cara de texto escrito, só pra saber:
- 23:00 "Hoje é o Mobos. Amanhã... é um ladrão. Daqui a um ano..." é trio certinho. O enforcamento quebrando a frase salva.
- 20:57 em diante, a briga é um debate muito organizado. Funciona porque os treze nomes vieram antes.
- 46:22 "O resto tu resolve comigo" é fala de filme de ação.

### EP1: PRONTO, só registro
São as falas mais duras da série, e são do teu roteiro. Eu **não** refaria:
- DOM 7:11 "ele faz de tudo em prol dos seus objetivos" → como gente: "Vocês conhecem ele. Se precisar, ele vende a mãe."
- DOM 7:19 "Pra ele não existem limites éticos." → "Ele não para."
- GUSTA 5:14 "se ficar na rebeldia, iremos morrer" → "Se tu abrir essa porta, morre todo mundo."
- IGOR 5:07 "O Nicolas conhece os procedimentos de sobrevivência." → "Ele sabe se virar." (voz tua)
- LUAN 7:23 "já que sabemos a localidade" → "A gente já sabe onde ele tá. Por que não mata logo?"

---

# 6. REPETIÇÕES

**Boas, são de propósito. Deixar**
- "Gaul... precisamos conversar" (P1 1:14, e R11) com "Phantom... podemos conversar?" (EP1 8:35, e R12). É a marca da série.
- Igor: "semana que vem", "Amanhã eu conto" (12:43), "Amanhã eu ligo pra ele" (29:58). É o defeito dele.
- "Fecha o olho e me conta o teu gol" (39:46) com os olhos do Quazin que não fecham mais (R14).
- "Eu avisei" (35:11) com o rádio do R10.

**Ruins. Consertar na Parte 2**
1. **"Foi mal"**: Quazin pro Davi, 39:28 (`c14d.json`), e Phantom pro Nicolas, R13. Virou "Foi mal aí, campeão".
2. **"Garoto"**: Phantom e Corsa na mesma cena. Só o Corsa fica.
3. **"Como é que tu...?!"**: Phantom no R12 e Quazin no R14, duas vezes. A do Phantom saiu.
4. **"Terminar"**: "não terminei com ele", "Terminou, sim" (R07), "Termina isso e vem" (R13). Saiu das duas.
5. **"Tu prometeu"**: Luan 47:56 (`c15d.json`) e o pai na ilusão (`r04i.json`, 38,8 s). Funciona, mas **chega**: não usar no R09 nem no R14.
6. **"Me esperando"**: "tem um moleque esperando ele ali na esquina" (46:05), "Ele tá te esperando" (R04), "Tem um menino me esperando" (R09), "eu falei que voltava" (R14). A do R09 é a que importa. No R14, trocar por: **"O menino... cadê o menino? Ele tá na farmácia."**
7. **"Olha pra mim"**: Quazin 39:09 e 46:47. Não usar com o Corsa.
8. **"Eu fui no hospital essa semana"**: Dom 4:56 e 6:48. Pronta, deixa.
9. **"Não. Não, não, não."**: Igor 9:37, Dom 16:10, Dom 23:53. Pronta. Não usar mais.
10. **EP1, 3:47 e 3:56:** "Então... o ARG-14." e "Então é isso. O ARG-14." Nove segundos.
11. **EP1, 5:07 e 5:14:** "Ele vai ficar bem", Igor e Gusta, quase juntos.
12. **EP1, 0:10, 0:13, 3:05 e 3:15:** "não é qualquer", "qualquer pessoa", "qualquer lugar".

**O vício que mais dá cara de IA: um repete a palavra do outro pra responder**
- "Ele me dava bom-dia" / "com um cara que te dava bom-dia" (R04)
- "esperando ele" / "Ela também esperou" (46:05 e 46:08)
- "Eu ainda não terminei" / "Terminou, sim" (R07)
- "Eu preciso dele vivo" / "Vivo também sangra" / "Vivo." / "Vivo. Beleza." (R12)

Uma vez é bom. Quatro vezes vira fórmula. Deixei a do R04, que é a melhor, e a do R12, que é piada.

**O outro vício: acabar com frase seca**
"Não é meu." "Não. Segue." "Eu avisei." "Terminou, sim." "Eu lembro." "Acabou, senhor." "Vivo." É o jeito do Dom e do Oliveira. Quando o Luan, o Corsa e o Ittu também fazem, ficam todos iguais. **Regra pras cenas novas: só o Dom e o Oliveira fecham com frase seca.**

---

# 7. RESPOSTAS DIRETAS

- **Por que Quazin e Luan brigam? Dá pra entender só assistindo?** Metade. O lado do Quazin sim: ele prometeu e o Luan matou o pai. O do Luan só com os consertos do item 1.
- **O que o Oliveira quer?** Obedecer sem se sentir assassino. Hoje isso só aparece na mentira do R09. Com o item 4, aparece na luta inteira.
- **O que o Dom sabe e quer?** Está claro e é o melhor vilão da série. Ele **viu** as luzes, sabe que errou, e precisa que o Igor seja o culpado. O fim do R10 com a fala do EP1 fecha perfeito.
- **Os poderes?** Gás: falta uma frase. Dom: a lógica existe, falta uma semente. Phantom: falta a piada do ombro.
- **Os dois anos?** Hoje é só um letreiro. Com a fita velha tocando, dá pra sentir.

**O que fica aberto pro EP3 (e está bom ficar):** o Gaul está vivo? O que o Quazin tem? Como o Ittu sabia o nome do Davi? O Phantom pega o Igor? O Nicolas sobrevive? O que o Oliveira faz com o relógio? O Dom vai descobrir que ele mentiu? A culpa do Pedro.

**Cuidado:** o Ittu sabe do Davi, está com a fita do Igor e está com o Quazin que o Oliveira levou. No EP3 isso tudo precisa de **uma** resposta só. Decidir agora qual é, mesmo sem contar.

---

# 8. NÃO MEXER
- **O pai e o filho.** "Ele comeu?" / "Comeu milho." / "Fala que... que tinha fila." É o coração do episódio.
- **O dominó inteiro**, com a peça repetida.
- **O Dom ao telefone com a mãe**, e a poça de água na porta.
- **O Ittu contando dos treze** (15:57).
- **O final da Parte 1.** "Ele vai me perguntar quem foi."
- **R02 sem música e quase sem fala.** A mão na cabeça que escorrega vale mais que qualquer texto.
- **A ilusão do pai no R04.** A melhor ideia nova da Parte 2.
- **A luta aprovada, golpe por golpe.**
- **O Oliveira mentindo** e o "Devagar com ele".
- **A quarta bala na lâmpada.**
- **As gotas de sangue no rosto do Metalis** e a risada cortada no meio.
- **Acabar no clique do gravador.**

---

# 9. O QUE DECIDIR (só responder o número)
1. **R06, urgente:** entra "Ela morreu naquela cadeira. Sentada. E ele lá, entregando formulário."?
2. **R02:** trocar a fala do Davi pelo "já passou do doze"? (refaz um plano)
3. **R07:** "Eu vim trabalhar de galo" e "Ainda não acabou lá embaixo"?
4. **R12 e R13:** o Phantom novo? E a campainha quebrada?
5. **R13:** o golpe só no rosto do Metalis, por causa dos 14 anos do Nicolas?
6. **R10:** "Dava pra ter esperado até as cinco", "O último caiu numa farmácia", a Gusta no telefone, a caneta que cai do teto, e o Oliveira contando que era segurança?
7. **R14:** acabar em "Tu me perguntou isso ontem"? E o motivo do Ittu?
8. **R11 e R14:** a fita no armário da estação?
9. **R08:** trocar "Sangue de inocentes está em suas mãos!"?

---

## O QUE EU CONFERI E O QUE FALTOU
- **EP1:** não existe um roteiro final num arquivo só. Usei a legenda completa (`entrega/ep1/EP1_the_green_path_legendas_v1.srt`, 62 falas), os planos das cenas, as anotações e quadros do vídeo montado. O `ROTEIRO_v4.md` é mais velho e tem coisa que já mudou. O arquivo `d_ep1.ass` só tem a última fala do Dom, não o episódio.
- **Os tempos do EP1** são da legenda e podem ter diferença de segundos pro vídeo final.
- **Parte 1:** todas as falas pelos arquivos de texto finais das cenas, mais um quadro a cada 30 s.
- **Parte 2:** R01 a R04 por quadros a cada 5 s. R05 e R06 pelo texto e pelo código. R07 a R14 só no papel.
- **Não ouvi nenhum áudio.** Timbre, sotaque e emoção da voz ficam com o Animador.
