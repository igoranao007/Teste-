# AUDITORIA — TRAILER v3 (02/12) · "a ilha é a protagonista"
Arquivo: `entrega/trailer/TRAILER_OFICIAL_v3.mp4`, 1920×1080, 30 fps, 72,05 s, AAC. Há também uma cópia leve, `TRAILER_OFICIAL_v3_720p.mp4`.
Os vídeos ficam fora do git, e a v1 e a v2 continuam no lugar.
Montador: `tools/trailer_v3.py`. Trilha: `tools/trilha_v3.py`. Plano: `PLANO_TRAILER_v3.md`.

## Conferência contra a diretiva
| Exigência | Como ficou | Evidência |
|---|---|---|
| Sem protagonista; a ilha é o centro | Nenhum personagem conduz o trailer. Os civis de Monte Calvário são multidão: ninguém é seguido. | folha de quadros |
| Mapa, bandeiras e símbolos originais, sem invenção | As bandeiras e o mapa são os arquivos enviados, sem redesenho. A santa da estátua e do vitral é o recorte da própria bandeira A. | `trailer_v3_origem/` |
| Associação bandeira × província | A = Santa Barbara, B = Aurum Port, C = St. Albans, D = Casmiron (confirmado pelo diretor). | plano §1 |
| Divisão em duas sem fronteira inventada | **Oeste** = St. Albans + Santa Barbara, **Leste** = Casmiron + Aurum Port (decisão do diretor). A linha saiu da própria imagem: as fronteiras grossas separam exatamente 4 regiões, e a fenda passa entre os dois grupos. | `mapa_divisao_linha.json`, `mapa_metade_*.png` |
| As 4 cidades diferentes, cada uma com um nível de destruição | **Santa Clarissa**: religiosa (igreja românica queimando, torre do sino desabando, estátua da santa decapitada, vitral, cidade velha em chamas; luz laranja). **Cruz Formosa**: militar (muralha rompida, quartéis desabados, torre de vigia tombada, tanque, capacetes, arame, crateras; luz fria). **Monte Calvário**: rural e humana (~50 civis e animais fugindo, casas e celeiro em chamas, capela no morro). **Aulton**: devastação total, ninguém, sem fogo, cinza e silêncio. | folha de quadros |
| Pacotes pesquisados e transformados em ruína | Pacotes de cidade normal (Quaternius, Kenney, igreja CC0) destruídos aqui com ferramentas próprias: fratura, desabamento, enegrecimento, entulho, fogo, fumaça, cinza (`lib/ruina.js`, `lib/vila.js`). | `ASSETS.md` |
| Multidão sem animação repetida | Correr, trotar, andar carregando trouxa, andar agachado e andar normal; cada pessoa com velocidade, fase, trajeto, roupa, pele e cabelo próprios; algumas olham pra trás. | `lib/multidao.js` |
| Bandeiras em tecido real, cada uma destruída de um jeito | A **queima** devagar, C é **rasgada pelo vento** e desfia, B **cai do mastro**, D é **coberta de cinza** e perde a cor. A física é a mesma da bandeira aprovada. | `lib/bandeira.js`, cena 104 |
| Bandeira nacional mais elaborada, destruição física | Ondula, a câmera chega perto, o fogo vem de 5 focos devagar, rasgos e desfiado, pedaços que se soltam. O brasão continua reconhecível até perto do fim, e nada some por transparência. | cena 106 |
| Texto no lugar da narração, poucas frases, sobre a imagem | 4 frases em Cinzel (OFL), sobre a imagem em movimento: QUATRO PROVÍNCIAS. / NENHUMA CIDADE FOI POUPADA. / UMA NAÇÃO EM RUÍNAS. / ILHA DE BARLOTH FOI DIVIDIDA EM DUAS. | folha de quadros |
| Sem tela preta entre cenas | As transições são fumaça, clarão de explosão, poeira, dissolução e o fogo. O mapa vira a bandeira pelo brilho do abismo. | `trailer_v3.py` |
| Trilha original, evoluindo com as cidades | Síntese mais gravações CC0, sem música de terceiros. Volume medido (dB RMS por segundo) nos momentos-chave: Aulton fica entre −34 e −42; os picos caem na torre desabando (8 s), na explosão do corte (22,7 s), na ruptura (52 s) e no último impacto do título (66,3 s). | medição na seção abaixo |
| Encerramento nascendo da bandeira; sem A24 | A logo oficial surge das brasas da bandeira, depois vem a estreia (11 DE DEZEMBRO DE 2026, 20:30) e por último a Toca do Anão sobre as brasas. | quadros 66,8 / 69 / 71 |

## Medição do som (dB RMS por segundo, mixagem final)
- 0 a 34 s: entre −41 e −11 (abertura, Santa Clarissa, Cruz Formosa e Monte Calvário crescendo).
- 34 a 41 s (Aulton): entre −34 e −42, o quase-silêncio.
- 48 a 53 s: sobe até −8 na ruptura.
- 55 a 65 s (bandeira nacional): fica entre −24 e −37, a música sumindo.
- 66 s: −10, o último impacto. Depois as brasas e o sino da Toca.

## Limitações (honestas)
- O estilo é PS1 low-poly. Tanque, caminhões e prédios são simples, e a lógica de destruição é feita aqui. Parte dos pedaços tem cara de "bloco", o que combina com o estilo, mas não é realismo.
- Alguns sons são substitutos. Exemplos:
  - um impacto metálico é a gravação de um objeto caindo, com o tom abaixado;
  - "gente correndo" é uma gravação de corrida de rua;
  - o fogo da bandeira nacional é uma gravação de "máquina de guerra" mais estalos.
  
  Todos são CC0, mas não foram feitos sob medida. Seis sons que eu queria, entre eles um "braam" cinematográfico, foram pulados porque a página não confirmava a licença.
- A diretiva chegou cortada no item 14 ("3. Analise o mapa."). Segui o que havia até ali.
- Duração: 72 s, um pouco acima dos 50–65 s sugeridos, porque cada cidade precisou de tempo pra ter identidade própria. Dá pra encurtar Monte Calvário e a bandeira nacional se o diretor preferir.
