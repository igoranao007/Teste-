# RELATÓRIO DO ANIMADOR — EP2

## Veredito em 3 linhas

1. **Bloco novo da Parte 2 (cenas 1 a 4, 5:24): NÃO MANDAR AINDA.** Está muito melhor que a versão reclamada, nenhuma cena precisa ser refeita, mas tem bug que aparece.
2. **Os mais graves:** dois "piscos" de quadro sobrando nas emendas (2:58 e 3:32), o Davi some do balcão (0:43), a adaga sobe sozinha (1:35), o Quazin troca de pose de um quadro pro outro na briga (4:45) e a lâmina entra no Luan sem ele sentir (4:48).
3. **Parte 1 v4:** @@P1@@

"Vi" = confirmei nos quadros vizinhos. "Suspeito" = não consegui fechar.

---

## PARTE 2 — bloco novo, cena por cena

### 1. O agarrão — 0:00 a 0:32 — APROVADA
Dá pra entender tudo: agarra, bate no táxi, aperta o pescoço, linha da armadilha, lâmina no planador, queda. A passagem pra farmácia é suave.
- Detalhe (vi): o pulso esquerdo do Luan fica fino demais entre 0:18 e 0:25, a mão parece quase solta. Não segura a entrega.

### 2. O pai e o Davi — 0:32 a 2:04 — CORRIGIR
É a melhor cena do bloco. Ela chega, cobre o corpo, abraça, o míssil passa, a câmera sobe devagar. Respira e emociona.
- **Vi, 0:43.5:** o Davi some do balcão em 1 quadro e fica a prateleira vazia por 0,6 s até cortar. Causa: `videos/295-ep2p2-r02/cena.js` linha 66 (ele some em SAI − 1,2) contra `planos.js`, plano "3 · a porta" (corta em SAI − 0,6). Conserto: igualar os dois tempos.
- **Vi, 1:35.6 a 1:36.3:** a adaga com sangue sobe sozinha ao lado da mão fechada da moça. Causa: `videos/295-ep2p2-r02/index.html` linha 34, `adaga` (sobe 0,26 e faz arco). Conserto: tirar o arco ou prender no punho.
- **Crachá do pai: não flutua mais**, está deitado na camisa. Mas o cordão virou uma ferradura curta com duas pontas soltas, não passa no pescoço (vi, 1:17 a 1:21 e 1:39 a 1:44). Alongar o cordão ou mostrar que arrebentou. Causa: `cena.js`, `PV.em(... solto: true, laco: .15 ...)`.
- Suspeito, perto de 1:41: o cano na barriga some embaixo da manta. Não aparece como erro.

### 3. A parede e o prédio caindo — 2:04 a 2:37 — APROVADA
Garras na parede, pendurado num braço, tiro, míssil, corrida na fachada, salto. Lê bem.
- Detalhes (vi): os riscos na parede param uns 30 cm acima da ponta da lâmina (2:15 e 2:17.6). Nos planos bem abertos de 2:29.7 a 2:31 e 2:32 a 2:33 não dá pra achar ninguém.

### 4a. Entrada no escritório e o Quazin se levantando — 2:37 a 2:58 — CORRIGIR (só o corte)
- **O bug de levantar sumiu.** Olhei a 6 quadros por segundo: deitado, sentado, ajoelhado, em pé, com apoio da mão e peso. Está bom.
- **Vi, 2:37.1 a 2:39.5:** ele está quase tocando a janela e corta pra um escritório vazio por 2,3 s até ele aparecer. O tempo não bate e é tempo morto. Conserto: em `junta14.sh`, começar a entrada (302) por volta de 1,9 s em vez de 0.
- **Vi, 2:58.47 a 2:58.63:** sobram 6 quadros de um plano com a cabeça cortada, e corta de novo. É um "pisco" claro. Causa: `bloco14.sh` pega a conversa a partir de 5,5 s, mas o plano dela só muda em 5,7 (`videos/298-ep2p2-r04/index.html` linha 104). Conserto: começar em 5,7 s (quadro 171).
- **Vi, mesma emenda:** antes ele já está encostado na coluna; depois está uns 2 m pra esquerda, andando até ela de novo.

### 4b. A conversa — 2:58 a 3:32 — CORRIGIR (só a saída)
A conversa funciona: ele escondido na coluna, o Luan do lado de fora no planador, granada, chute.
- **Vi, 3:31.97 a 3:32.03:** 3 quadros sobrando de outro plano (escritório sem gás, mão perto do bico). Causa: o trecho vai até 39,1 s e o plano muda em 38,99 (`298`, linha 118). Conserto: terminar em 38,95 ou antes.
- **Vi, 3:32.07:** de um tufo de gás no chão pula pra sala inteira verde, e a pose muda junto. É o corte brusco que sobrou. Conserto: deixar o gás crescer 1 a 2 s antes, ou uma fusão curta.

### 4c. A ilusão com o pai — 3:32 a 4:39 — CORRIGIR (pouco)
Ideia forte e bem desenvolvida. O crachá está pendurado certo aqui.
- **Vi, primeiro quadro de vários planos (3:51.4, 3:54.9, 3:57.0, 4:10.4, 4:13.0, 4:15.9, 4:17.0):** a fumaça muda de cara por 1 quadro só, e em alguns o corpo clareia ou fica meio transparente. Dá um tique no corte. Causa: `videos/300-ep2p2-r04i/index.html` linha 16, a função `gas` calcula a transparência pela posição da câmera ANTES de a câmera do plano novo ser colocada (`lib/cena.js` linhas 83 a 85: `K.cada` roda antes do `cam`). Conserto: chamar `gas(t)` depois da câmera.
- **Vi, 4:18.2 a 4:18.7** (também 3:54.9 e 4:13.7): a fumaça corta o Quazin com borda reta, metade da camisa e da cabeça apagada, crista em dois tons. É a placa de fumaça atravessando o corpo. Conserto: afastar as placas do personagem ou apagar as que chegam a menos de 1 m dele.
- **Vi, 4:35.77 a 4:35.83:** a câmera entra dentro do Quazin por uns 2 quadros (tela de pano preto, depois vazio) quando ele avança. Conserto: cortar 3 a 4 quadros antes (plano `PISA + .75` até `ACE + .30`).
- Detalhe (vi): na facada do Luan os corpos se misturam uns quadros (4:03.7 a 4:03.9).
- **Legenda incompleta:** ver as vozes.

### 4d. A briga — 4:39 a 5:24 — CORRIGIR
Tem começo, meio e fim, e os dois se levantam sem bug (4:40 a 4:42 e 5:04 a 5:07). A lâmina presa na coluna é ótima. O que ainda pega:
- **Vi, 4:45.90 a 4:45.97:** no corte nas costas, com a câmera parada, o Quazin passa de curvado e de costas pra em pé e de frente em 2 quadros. Parece teleporte. Causa provável: `videos/301-ep2p2-r04l/index.html` linha 30, `[T.corteQ, 'leva_peito', { mix: .05 }]`: a emenda de 0,05 s é curta demais pra girar o corpo. Conserto: mix de 0,2 a 0,25, ou trocar de plano no golpe.
- **Vi, 4:48.27 a 4:48.53:** a lâmina do Quazin entra na barriga do Luan e ele não reage. De novo em 4:49.07 a 4:49.2, no ombro e no braço. Causa: mesma página, linhas 31 a 33 e 54: a defesa só é puxada pro ponto certo por volta de `b1` e `b2`; no meio a lâmina desce pelo corpo. Conserto: afastar o Luan uns 40 cm entre os golpes ou subir a lâmina na volta.
- **Vi, 4:50.93:** um papel gigante tapa um terço da tela por 1 quadro. Mesmo defeito da fumaça: o papel desvia da câmera do plano anterior (linha 66, `EC.em` recebe a câmera antiga).
- **Vi, 4:50.3 a 4:51.5:** no peitoril o Quazin fica duro que nem tábua. O antebraço parece atravessar o peitoril (suspeito).
- **Parado demais (vi):** 4:52.7 a 4:55.9 (adaga no olho, 3 s) e 5:00.6 a 5:02.9 (2,3 s num close ruim: ombro e capuz branco, rosto fora do quadro; plano `T.olho - .55`, linha 90). Encurtar o segundo pra 1 s ou virar a câmera pro rosto.
- A trava de lâminas (5:10 a 5:22) são 12 s quase no lugar. A conversa segura, é aceitável.
- O fim: vidro quebra, eles caem, 0,3 s sem ninguém e acaba seco. Serve de gancho se a próxima cena colar; se mandar o bloco sozinho, pôr um fade.

---
@@VOZ@@
