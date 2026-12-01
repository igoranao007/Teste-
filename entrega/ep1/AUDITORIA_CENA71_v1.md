# AUDITORIA — CENA 71 v1 · A CASA DO PHANTOM · FIM DO EPISÓDIO 1

Arquivo: `entrega/ep1/71-casa-phantom_v1.mp4`. 40 s, 1920×1080, 30 fps, H.264 com AAC, −13 LUFS.
Fonte: `videos/71-ep1-casa-phantom/index.html` e `lib/casaphantom.js`. Som: `tools/som_ep1.py` (função `cena71`).
Plano: `PLANO_CENA71_CASA_PHANTOM.md`. Folha 1 qps: `auditoria71/folha_1fps.jpg`.

## Roteiro (itens 31–36): tudo presente
| Item | Onde | OK |
|---|---|---|
| "4 HORAS ANTES" | 0,6–3,2 s, letreiro batido à máquina (com som de tecla) | ✔ |
| Casa cheia de livros e quadrinhos; quadros com as capas que ELE fez (Star Comics) | plano geral de 3,2–9,4 s; capas emolduradas na parede esquerda e pôster da Star Comics | ✔ |
| Phantom na cadeira **quase caindo**, meio deitado | cadeira inclinada em duas pernas, pés na mesa; balança forte em 18,2–20 s | ✔ |
| Analisa o porta-retrato da mulher de biquíni, mexendo com a mão | duas mãos no quadro (aproxima, afasta, inclina); a direita vai ao queixo em 12–14,6 s; plano por cima do ombro mostrando a FOTO em 15–18 s | ✔ |
| A parede explode atrás dele | 20,6 s: clarão, tijolos voando, câmera tremendo, quadro caindo, luminária piscando, poeira | ✔ |
| A sombra do Dom; o Phantom olha pra trás | silhueta em contraluz de luar no rombo (26 s), olhos vermelhos acendem (26,6 s); o Phantom vira o tronco e a cabeça (22,8–24,2 s) | ✔ |
| DOM: "Phantom, podemos conversar?" | começa em 27,65 s (medido no MP4; marcado em 27,6) | ✔ |
| FIM DO EPISÓDIO 1 | preto em 33,6 s; letreiro de 34,4 a 39,6 s | ✔ |

## Problemas achados na conferência e corrigidos antes da entrega
1. **As mãos não seguravam o porta-retrato.** O rig do Phantom não tem ossos de dedo, então a pegada não fazia nada e as mãos ficavam nos joelhos.
   Corrigi com IK de braço direto até as bordas do quadro. `lib/tgp.js`: `alcancar()` agora aceita rig sem dedos.
2. **O plano por cima do ombro não mostrava a foto**, só a nuca dele. Câmera nova sobre o ombro direito (fov 27): a foto e as duas luvas aparecem.
3. **O Dom sumia**, preto sobre preto. Pus uma bruma de luar lá fora, que acende depois do estouro; agora ele recorta nítido contra ela.
4. **A câmera final estava dentro da cabeça do Phantom.** Agora é um plano com os dois: ele em primeiro plano olhando pra trás, o Dom no rombo.
5. **O letreiro "FIM DO EPISÓDIO 1" ficava por baixo do preto.** A camada do letreiro agora fica por cima.
6. **Uma estante colava na lente** no começo do plano geral. A câmera saiu de perto da parede direita.
7. **O ombro do Phantom aparecia cortado** na borda do plano do Dom. Fiz um enquadramento limpo, pelo outro lado.
8. **A casa estava escura demais** pra ser "quente e acolhedora". A luminária e o ambiente quente subiram um pouco antes do estouro; depois, a luz esfria.
9. **A poeira cobria a tela de pontinhos.** Ela some mais cedo, e as placas coladas na lente são escondidas.

## Som
- **Antes do estouro:**
  - teclas e retorno da máquina no letreiro;
  - grilos lá fora;
  - relógio (1 tique/s);
  - rádio bem baixo;
  - zumbido da luminária;
  - rangidos leves da cadeira;
  - papel quando ele mexe no quadro;
  - rangido forte no "quase cai".
- **Estouro:** explosão gravada, estrondo, boom e sub, a cadeira batendo no chão, 16 tijolos quicando, vidro do quadro, zumbido no ouvido e entulho assentando.
- **Depois:** drone frio, grilos distantes, whoosh quando a silhueta aparece e um toque quando os olhos acendem.
- **Voz:** a fala do Dom passa pela cadeia de vilão, e os olhos dele ardem mais com a voz.
- **Fim:** braam e boom no corte pro preto, sub no letreiro do fim.
- **Mudança no plano:** troquei a chuva por grilos, porque a janela mostra céu limpo com lua (continuidade).

## Voz
d711, tomada 4: "FANTOM. Podemos conversar?" (Whisper 0,94).
- Texto exato, com pausa depois do nome; termina limpo.
- A tomada 1 acrescenta "Why?". A tomada 3 diz "Falando então".

## Licenças
- **Explosão:** "9 Explosion Sounds" de Unnamed (Viktor Hahn), OpenGameArt, **CC BY-SA 3.0**. **Precisa de crédito nos créditos finais.** Já está no ASSETS.md.
- **Demais sons:** pacotes CC0.
- **Modelos:** os definitivos do projeto (Phantom, Dom).
