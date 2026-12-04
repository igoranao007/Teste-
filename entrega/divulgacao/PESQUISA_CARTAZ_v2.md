# Cartaz do trailer — v2 (menos "cara de IA")

O diretor achou que a v1 (`cartaz_trailer_amanha_2030`) ficou "muito IA". A v1 continua salva.

## O que a pesquisa mostrou
**O que denuncia arte feita por IA** (Mika Reyes, Wildsite, SmoothUI):
- brilho e neon em tudo;
- texto com degradê ou dourado 3D;
- todo espaço preenchido;
- grade de cartões iguais;
- enfeites sem função, como linhas ao lado do texto e cantos de mira.

Tudo isso estava na v1. As correções recomendadas pelas mesmas fontes:
- cores chapadas, só 2 ou 3;
- muito espaço vazio e um único foco;
- tipo condensado e forte para o título, fonte simples para os detalhes;
- sem brilho.

**Teaser** (Collider, curiosity gap de Loewenstein):
- mostrar o mínimo: uma imagem, uma silhueta ou uma revelação parcial;
- quem faz o trabalho é o mistério, não a quantidade de informação.

**Skibidi Toilet (DaFuq!?Boom!, canal do Telegram):**
- os spoilers são imagens cruas, sem legenda, só com a marca #spoiler, que borra a imagem;
- quando há legenda, ela tem de 1 a 12 palavras ou só um emoji ("😏");
- a data quase nunca aparece ("New episode comes out on the 28th ✅").

## O que mudou na v2
- **Fora:** brilho, degradê nas letras, moldura neon, cantos de mira, granulação, vinheta e linhas decorativas.
- **Imagens:** os quadros saíram crus do render, ampliados em pixel duro (sem suavizar), como o próprio PS1.
- **Cores:** preto, off-white e as cores da própria logo.
- **Fontes:** Big Shoulders (condensada) para a data e IBM Plex Mono para os nomes.
- **Versão A:** só o Dom, ocupando o cartaz, com "???" pequeno e a data embaixo.
- **Versão B:** o Dom grande com "???". Embaixo, 6 quadros pixelados como spoiler (estilo #spoiler) com os nomes. O Phantom aparece como "???".

Fonte editável: `cartaz_v2_fonte_A.html` / `cartaz_v2_fonte_B.html`. As imagens ficam fora do git, em `hd/` na pasta temporária.

## v3 (pedido do diretor: mais imagens, sem censura, e as do trailer)
- **Formato:** 1080×1920 em 2× (2160×3840), vertical para status e stories. Mesmo estilo seco da v2: sem brilho, sem degradê, só preto, off-white e a logo.
- **Topo:** o Dom grande com "???".
- **Episódio 1:** os 11 quadros, todos nítidos. O Phantom aparece como "???" num quadro duplo.
- **Trailer:** 8 quadros, tirados dos renders das cenas em 1080p.
  - Santa Clarissa: antes (o impacto na igreja) e depois.
  - Cruz Formosa: o tanque e o ninho atingido.
  - Monte Calvário.
  - Aulton: os mísseis nas torres e o ursinho.
  - A bandeira de Santa Barbara queimando.

## v4 (escolha do diretor)
- Só as 12 imagens que o diretor mandou; o trailer saiu.
- 4:5, 2160×2700.
- O Dom fica grande e nítido, com "???".
- As outras 10 ficam pixeladas como spoiler, com o nome embaixo.
- Só o porta-retrato (Phantom, "???") fica nítido, num quadro duplo.

## v5
- As 12 imagens do EP1 e os 8 quadros do trailer juntos, todos pixelados como spoiler.
- Ficam nítidos só o Dom e o porta-retrato (Phantom).
- Vertical, 2160×3840.

## v6 (escolha do diretor)
- As 12 imagens do EP1, pixeladas.
- Só o Dom e o porta-retrato ficam nítidos.
- Só 2 quadros do trailer, nítidos e escolhidos pelo diretor:
  - Santa Clarissa (a rua com a igreja);
  - Cruz Formosa (o escudo partido).
- Vertical, 2160×3840.

## BIFF rework (anúncio da federação)

- **Escudo:** o oficial, sem nenhuma alteração (`biff_escudo_oficial.png`).
- **Logo:** o logo BIFF chanfrado, com a linha cortando as letras, aprovado pelo diretor (`biff_rework_logo.svg`).
- **Destaque:** REWORK ocupa a largura inteira da imagem, esticado na vertical e cortado na borda de baixo.
  - Referência: os pôsteres de Paula Scher para o Public Theater, com tipo gigante, cortes e faixas de tipos de madeira.
- **Cores de tinta de risografia:**

  | Cor | Código |
  |---|---|
  | Amarelo | #FFE800 |
  | Azul | #0078BF |
  | Vermelho vivo | #F15060 |
  | Vermelho do logo | #E2231A |
  | Papel | #F2EEE4 |

  - A faixa vermelha passa por baixo do REWORK em sobreposição (multiply), como duas tintas impressas uma sobre a outra.
  - Uma textura de grão de papel cobre a imagem toda.
- **Sem "nova era":** é o nome de outra federação.
- **Fontes da pesquisa:**
  - MoMA, *The Public Theater 95-96* (https://www.moma.org/collection/works/8840)
  - typeroom.eu (https://www.typeroom.eu/war-lust-type-paula-scher-the-public-theater-pentagram)
  - Cores de risografia do MICA (https://shingraduate.mica.edu/lab/node/153)
  - Ajax / Smörgåsbord (https://www.itsnicethat.com/articles/smorgasbord-studio-ajax-brand-identity-graphic-design-project-080925)

### BIFF rework v2 (seguindo o modelo do anúncio do rival, VDF Genesis)

- **Mesma estrutura do anúncio do rival:**
  - fundo preto;
  - contorno do país esfumaçado e brilhando;
  - sigla pequena nas cores da bandeira;
  - palavra gigante no centro;
  - frase espaçada atravessando o meio da palavra.
- **Identidade própria da BIFF:**
  - o contorno é a Ilha de Barloth, tirado do mapa político oficial (`mapa_politico_ilha_de_barloth.png`);
  - o logo BIFF chanfrado aprovado, com uma letra em cada cor da bandeira: vermelho, branco, caracal e branco;
  - REWORK na fonte Tektur, que tem cortes chanfrados como o logo;
  - a faixa vermelha com bordas pretas é o braço horizontal da cruz da bandeira, e passa por dentro das letras;
  - a frase na faixa é "BARLOTH ISLAND F.F.", texto tirado do próprio escudo;
  - o escudo oficial, sem alteração, embaixo, como assinatura.

### BIFF rework v3 (fundo próprio, pra não parecer cópia do VDF)

- **Por que mudou:** o fundo preto com vinheta cinza era igual ao do VDF. Agora é um céu em faixas de cor chapada, no espírito dos céus coloridos de Morioh (JoJo parte 4).
  - Do roxo-noite no topo, passa por violeta, magenta e rosa, até pêssego e amarelo no horizonte.
  - As faixas são separadas, como céu pintado em animação, e não um degradê liso.
  - Pontos de retícula de quadrinho na parte de baixo.
- **Sombra:** REWORK, o logo e a frase ganharam sombra dura em roxo escuro (#24124F), sem desfoque, no estilo de letreiro de mangá.
- **Mantido da v2:**
  - o contorno da ilha;
  - o logo com a linha de corte, agora feita por máscara pra funcionar sobre qualquer fundo;
  - a faixa da cruz da bandeira dentro de REWORK;
  - o escudo oficial intacto.

## FNEJ — Federação New Era Japan (proposta nova, fora da série)

- **Logo do diretor intacto:** o caracal e o letreiro japonês da Toca do Anão no mesmo lugar. Só tirei o fundo cinza (`fnej_logo_recorte.png`).
- **Fundo de página de mangá**, diferente do céu da BIFF e do preto do VDF:
  - papel creme;
  - linhas de concentração (集中線) saindo do logo;
  - silhueta do Japão com retícula magenta. O contorno vem do Natural Earth 1:50m, domínio público; ficaram só as ilhas principais.
- **FNEJ:** gigante na fonte Dela Gothic One (OFL, guardada em `lib/fonts/`), preta, com contorno de papel e sombra dura magenta.
- **Faixa preta:** "FEDERAÇÃO NEW ERA JAPAN", com NEW ERA em magenta.
- **Textos em japonês que são PROPOSTA minha:**
  - 新時代 ("nova era") na vertical, à esquerda;
  - ゴゴゴ (onomatopeia de tensão, no clima JoJo);
  - 日本新時代連盟 (Nihon Shin-Jidai Renmei, "Federação Japonesa da Nova Era") no selo de baixo.
- **Cores:** magenta #E4007F (o do logo), preto #111 e papel #F6F1E7.

## BIFF × FNEJ — EM 2027 (imagem única)

- **Formato:** 16:9, 3840×2160.
- **Divisão:** uma diagonal com linha preta e um filete creme; BIFF rework à esquerda, FNEJ à direita.
- **Cada lado manteve o próprio mundo:**
  - BIFF: céu estilo Morioh, contorno da ilha, logo, REWORK com a faixa da cruz e o escudo oficial.
  - FNEJ: papel de mangá, linhas de concentração, retícula do Japão, o logo intacto, FNEJ e a faixa.
- **"EM 2027":** selo preto embaixo, em cima da divisão, com sombra vermelha da BIFF de um lado e magenta da FNEJ do outro.
- **Saiu pra caber:** o selo 日本新時代連盟 (era proposta).
