# AUDITORIA — CENA 68 v8 (porta) · Sala do Igor v7 · 01/12

Entregas:
- `entrega/ep1/68-porta_v8.mp4` (55,5 s);
- `entrega/ep1/sequencia_sala_do_igor_v7.mp4` (fora do git, como as outras sequências; 2 min 18 s: 63 v3, 64 v3, 65 v5, 66 v4, 67 v7, **68 v8**).

Preservado: a v7 (`index_v7.html`, `68-porta_v7.mp4`, sequência v6). Provas de antes e depois em `auditoria_sala_v7/`.

## A. Problemas (notas do diretor + conferência)
| # | Nota | O que era |
|---|---|---|
| 1 | "Quando o Adryan fecha a porta tá vazio lá" | Atrás da porta não existia nada: só preto. |
| 2 | "Qual a lógica dele cair na katana de longe" | Ele estava a ~1,5 m da porta quando a lâmina entrou e mesmo assim se jogava no chão. |
| 3 | "Nem tem som de tiro (não pega o genérico)" | O disparo estava cortado em 900 Hz e baixo: só sobrava o "pang" na chapa. |
| 4 | "Nem ouvi o coração e a respiração" | O coração ficava em 100–400 Hz, faixa que caixinha de celular não reproduz. A respiração era sintetizada e baixa. |
| 5 | "Dnv o Gusta fantasma" | Achei **duas** causas. (a) Ao fechar a porta (22–23,6 s), pedaços dele entravam e saíam pela borda da tela. (b) Depois da queda, o amassado dos chutes, visto do chão, virava uma bolha verde com cara de cabeça. Confirmei disparando um raio da câmera naquele ponto da tela: ele bate na malha do amassado. |
| 6 | "Efeitos visuais" | Os tiros e os chutes quase não tinham efeito. |
| 7 | Conferência | Acima da porta aparecia um vazio preto, porque a sala não tem teto. Isso aparece quando ele olha pra cima, do chão. |

## B. Pesquisa
- **Bala em porta de aço:**
  - mantida a pesquisa da v7 (testes DTIC e UL 752): a bala não atravessa;
  - do lado de dentro a chapa vibra e fica um calombo pequeno;
  - **o amassado de chute em aço é raso**, de poucos centímetros.
- **Tiro "não genérico":**
  - "The Free Firearm Sound Library" (Still North Media, CC0): gravações de campo de armas reais a 96 kHz.
  - Usei a **Carl Gustav M45**, submetralhadora 9 mm, cerca de 600 tiros por minuto.
  - Os disparos de cada rajada foram **medidos na gravação**: 4,252 / 4,356 / 4,458 s e assim por diante. Os furos na porta seguem esses tempos.
  - Atrás do aço e num corredor de concreto: cortei os agudos acima de 2,8 kHz e acrescentei o eco curto do corredor.
- **Coração e respiração reais:** Freesound, todos CC0, com licença conferida na página de cada som (`LICENCAS.txt`).
- **Tensão sem mostrar o atacante:** luz por baixo da porta com a sombra dos pés e sombras numa escada. Opção minha de encenação: o atacante continua sem aparecer.

## C. Causas
1. O cenário terminava na parede da porta.
2. Na v7 ele recuava no primeiro chute e ficava longe.
3. Escolha minha de filtrar o tiro demais.
4. Faixa de frequência do coração e volume da respiração.
5. (a) A coreografia do Gusta puxando a porta. (b) A malha do amassado tinha luz própria, mais escura e diferente da porta.
6. Os efeitos eram mínimos.
7. A sala nunca teve teto: nas outras cenas a câmera não olha pra cima.

## D. Correções
1. **Corredor de concreto:** 7 m, canos, luminárias de grade (uma falhando) e uma escada no fundo com luz vindo de cima. **Duas sombras descem a escada** enquanto ele olha, com um zoom no olhar. Também há passos descendo a escada, gravados e abafados.
2. **No silêncio (37–41 s) ele vai até a porta:**
   - respira ofegante, anda devagar e olha **a fresta de baixo**;
   - lá aparece a sombra dos pés, que se **arrastam** pro lado onde a lâmina vai entrar;
   - ele levanta o olhar e prende a respiração; só se ouve o coração;
   - **a lâmina passa a ~22 cm do rosto** → ele se joga pra trás e cai. Ele se aproxima depois que os tiros e os chutes param.
3. **Tiros:** 3 rajadas reais, 10 disparos, mais o "pang" de cada bala na chapa. A luz da fresta **pisca a cada disparo**.
4. **Coração e respiração:**
   - Coração real acelerado, realçado em 180 Hz e 1,2 kHz pra ser ouvido no celular.
   - Respiração real: ofegante, assustada e o susto. No fim, o coração mais lento continua até o preto.
5. **Gusta:**
   - Ele só **abre caminho**: sai de quadro de uma vez, em ~0,5 s. O Adryan fecha a porta sozinho, de frente pro corredor, e a folha de aço fecha a vista como uma cortina.
   - Os amassados agora têm a mesma luz da porta, 1,2 a 2,7 cm de fundo e só os vincos desenhados.
6. **Efeitos visuais:**
   - nuvem de pó em cada bala e pó caindo do batente;
   - **jatos de pó pelas frestas** a cada chute, mais pó do teto, a luminária balança e pisca;
   - na lâmina: **anel de pó** e explosão de faíscas;
   - no corte: **gotas de aço derretido** caindo e **fumaça** subindo.
7. Teto de concreto perto da porta.
8. **Fim:** a lâmina recua, a luz entra pelo corte e a tela escurece (53,9–54,9 s) com o coração.

## E. Testes (medidos)
| Teste | Antes (v7) | Depois (v8) |
|---|---|---|
| Atrás da porta (22–23,6 s) | preto | corredor e sombras (`01_…jpg`) |
| Pedaço do Gusta na borda, varredura dos ossos a cada quadro (`tools/varre_ator.mjs`) | 22,0–23,6 s: pedaços entrando e saindo | sai inteiro até 21,98 s e não volta até o fim (0 quadros) (`03_…jpg`) |
| "Bolha" no quadro do chão (raio da câmera) | bate no amassado, que parecia uma cabeça | vincos na cor da porta (`02_…jpg`) |
| Sincronia som × imagem no MP4 final | tiros −50 a +80 ms | **1º disparo de cada rajada: 0 / 0 / 0 ms**; os outros seguem a gravação |
| | — | chutes +12 / +18 / +30 / +30 ms |
| | — | porta batendo +4 ms |
| | — | katana +5 ms |
| Nível no silêncio (RMS) | coração quase inaudível | respiração ofegante −15,5 dB · aproximação −22,7 · só o coração −21,2 (falas −16,3; katana −8,7) |

## F. Pendências e limitações (sem esconder)
- **O que vem depois da 68 é decisão sua.** Hoje a tela escurece e a sequência acaba; a próxima cena é a 69 (Kessinburgh). Uma cena contínua, como os três fugindo pela sala secreta que o Igor abriu, **mudaria a história** e precisa da sua autorização.
- **As sombras na escada e os pés na fresta foram ideia minha.** Mostram que tem gente lá fora sem mostrar o atacante. Se não quiser, eu tiro.
- **A fresta de luz é pequena no quadro.** Os pés aparecem bem quando ele olha pra baixo (39–40 s); no resto da cena ela é detalhe.
- **Na sala continuam pendentes:** luz monocromática (63–66), a nuca do Igor na 65/67 e a decoração.

## v9 (mesmo dia): mão na fala e o próprio corpo — `68-porta_v9.mp4`, `sequencia_sala_do_igor_v8.mp4`
- **Pedido (com 3 fotos do diretor):** mostrar a mão do Adryan em primeira pessoa quando ele fala ("ninguém fala parado") e mostrar o próprio corpo, até os pés, quando ele olha pra baixo.
- **Mão na fala:**
  - Na única fala dele na sala, "Mas é o Nicolas, ele tá só!" (68, 5,2 s), a mão direita entra por baixo, à direita, como na foto.
  - Ela vai na direção do Igor, sobe e desce no ritmo do volume da voz e bate mais forte no "ele tá só!". A cabeça também balança com a fala.
- **Limitação do modelo:** a mão dele é uma **luva sem dedos separados**. Tentei apontar com o indicador dobrando os outros dedos, e a malha amassou (testado e descartado). Por isso o gesto é com a mão aberta.
- **Corpo olhando pra baixo** (`lib/bunker.js`, vale pra todas as cenas em primeira pessoa):
  - quem olha pra baixo inclina o pescoço, então o olho vai 13 cm pra frente e 7 cm pra baixo;
  - na aproximação ele olha os próprios pés andando e a lente abre (como a visão de verdade): aparecem o peito, o braço, o short e as pernas, e depois a fresta com os pés do atacante.
- **Prova:** `auditoria_sala_v7/05_v9_mao_falando_e_corpo_olhando_pra_baixo.jpg`. O som é o mesmo da v8.
