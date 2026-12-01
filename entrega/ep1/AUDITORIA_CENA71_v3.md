# AUDITORIA — CENA 71 v3 · CASA DO PHANTOM · FIM DO EPISÓDIO 1

Arquivo: `entrega/ep1/71-casa-phantom_v3.mp4`
- 54 s, 1920×1080, 30 fps, −16 LUFS.
- Os mesmos tempos e planos da v2.
- **Preservado:** `71-casa-phantom_v2.mp4`, `index_v2.html` e a função de som `cena71_v2`.
- **Fontes da v3:** `videos/71-ep1-casa-phantom/index.html` e `tools/som_ep1.py` (função `cena71_v3`).

## Pedidos do diretor (01/12, sobre a v2) → feito
| Pedido | Feito |
|---|---|
| "Os sons parecem de IA: pega da internet algo que impacte" | **Todo o som agora é gravação real** (0 sons sintetizados, 135 trechos). Os sons foram baixados do OpenGameArt com a licença conferida página por página (`tools/oga.py`). |
| "As mãos segurando o porta-retrato estão bem erradas" + a foto de referência | Ver abaixo. |
| "O chapéu do Dom tá bugado, se mexendo, às vezes saindo na cabeça" | Ver abaixo. |
| "O Dom precisa exalar pequenas partículas em volta do corpo" | 380 faíscas miúdas nascem de 16 ossos do corpo dele, sobem e se abrem, indo de amarelo a laranja e vermelho até apagar. |
| "Luz amarelada (beirando o laranja) marcando em volta do Dom" | Um **contorno amarelo-alaranjado** em volta da silhueta inteira (corpo, chapéu, cajado), pulsando de leve, mais um **halo quente** atrás dele. |

**O som gravado, por momento:**
- **Abertura:** máquina de escrever real; grilos; relógio de pêndulo que **para** no suspense.
- **Suspense:** cadeira de escritório rolando e rangendo; caneca tilintando (vidro); **coração** acelerando; estalos elétricos na luminária; ronco de terra subindo; um tremor de terra a cada rastro de ゴゴゴ.
- **Antes do estouro:** o ar sugado (a explosão gravada tocada **ao contrário**).
- **Explosão:** duas gravações em camadas, mais a mesma explosão mais grave pra dar peso; tijolo, madeira e vidro quebrando; o porta-retrato caindo; entulho assentando.
- **O poder chegando:** eletricidade real estalando.
- **O surto do Dom:** explosão grave, magia sombria e terremoto; o entulho **subindo** (queda de pedra ao contrário); os olhos acendendo; o zumbido de campo de força como aura.
- **To Be Continued:** um golpe seco no congelamento; vento na seta; ambiência sombria; estrondo grave no preto.

**A pegada do porta-retrato** (igual à referência):
- As duas mãos ficam nas laterais, na metade de baixo do quadro.
- O pulso fica abaixo do quadro, os dedos atrás e o polegar na frente, do lado dele.
- Na hora do queixo, a palma vira pro rosto.
- Como o rig do Phantom não tem ossos de dedo, a mão inteira é orientada: os dedos apontam pela lateral e a palma vira pro quadro, torcida 0,6 pra frente.
- **No estouro ele LARGA o quadro:** o quadro voa pro lado, gira e cai deitado no chão, com a foto pra cima. As mãos ficam livres.
- Isso acaba com aquele jeito estranho de segurar o quadro no peito.

**O chapéu do Dom:**
- **Causa:** na v2, uma substituição minha deixou um comentário `//` no meio da linha. Com isso, a pose do Dom, a flutuação e os acessórios **não rodavam**, e o aceno da cabeça **acumulava a cada quadro**. A cabeça girava sem parar e o chapéu atravessava.
- **Conserto:**
  - a linha foi refeita;
  - os olhos e o "miolo" agora ficam presos no osso da cabeça e acompanham a pose;
  - o verificador `tools/sintaxe.py` agora procura código escondido depois de `//`.

## Achado do verificador novo em cenas antigas (NÃO mexi; decisão do diretor)
- **55 (tela mogg):** `I.animar(t)` ficou depois de um `//`.
- **68 (porta):** um trecho depois de `//`, mas dentro de um bloco desligado (sem efeito).
- **70 v2 (base do Dom, aprovada):** `Dom.olhos.rotation.y = ry` ficou depois de um `//`. A orientação dos olhos não era aplicada a cada quadro (no vídeo aprovado eles aparecem certos de frente).

## Sincronismo
A voz do Dom começa em 38,3 s (marcada em 38,2). Explosão em 25,0 s, surto em 31,0 s, congelamento em 45,0 s.

## Créditos dos sons (CC-BY; vão nos créditos do episódio)
- "2 High Quality Explosions" e "Rumble/explosion" — **qubodup** (CC-BY 3.0)
- "Electricity Sound Effects" — **digitl** (CC-BY 3.0)
- "Force field electric hum" — **Varkalandar** (CC-BY 3.0/4.0)
- "Clock ticking" — **christoph** (CC-BY 3.0)
- "Office Chair Roll Sfx" — **Nicole Marie T** (CC-BY 4.0)
- "Background Rumble Noise" — **gryc** (CC-BY 3.0)
- "Wooden Debris" — **spookymodem** (CC-BY 3.0)
- "9 Explosion Sounds" — Unnamed (Viktor Hahn) (CC BY-SA 3.0)

Os demais sons são CC0: rubberduck, cinameng, mieki256, qubodup (magia, ambiência, coração), Cassie-OrbitGames, pyranostudios e Wolfgang_.
