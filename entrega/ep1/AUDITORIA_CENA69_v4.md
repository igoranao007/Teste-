# AUDITORIA — CENA 69 KESSINBURGH (v3 → v4), 30/11

**Pedido do diretor**: "refaz o esqueleto do Zangão" · "melhora a tela do alerta / mapa mais tecnológico, zoom, cidade com botão vermelho
piscando" · "praticamente todos os modelos tá bugado" (mãos do Dod como lâminas pretas aos 0:20) · "analisa cada frame antes de mandar".

**Método**: cada personagem visto de perto em vários ângulos, isolado numa página de teste quando foi preciso achar a causa; medições dos
ossos (posição da mão × alvo); o vídeo final inteiro extraído a **3 quadros/s (98 quadros, 4 folhas)** e lido quadro a quadro; closes em
resolução cheia de cada trecho suspeito. Provas antes/depois nos mesmos instantes: `auditoria69/7..9_v4_*.jpg`.

## Defeitos achados e corrigidos

| ID | Onde (v3) | Defeito | Causa REAL (medida) | Correção (v4) | Prova |
|---|---|---|---|---|---|
| DOD-MAO-12 | 18–23 s | mãos do Dod como lâminas pretas | só IK de braço, sem pegada: a mão ficava chapada | pegada de verdade (V.pegar): lápis entre polegar e indicador, mão esquerda espalmada no papel / na caneca | folha 2 do v4 |
| ZAN-RIG-13 | 13–18 s | o Zangão sem braços nem mãos; a lata flutuando | o braço dele mede ~16 cm e nasce a ~36 cm do centro (corpo de boneco): a lata "na frente do peito" estava **fora do alcance**; o IK enterrava as mãos na barriga | esqueleto v3 com dedos; ele **come direto da lata**: a lata presa na ponta do toco direito, erguida até o canto da boca (ângulos testados um a um — pra dentro, a lata some e a manga rasga) | `9_v4_zangao_entrada_antes_depois.jpg` |
| ZAN-LATA-14 | (correção) | a lata sumia dentro da luva | a lata ficava no centro da luva-toco | a lata na PONTA do toco; lata de rótulo claro (a verde se confundia com a farda) | idem |
| ENT-LUVA-15 | 13–18 s, 26–28 s | mãos do Entrada como borrões pretos espetados | a textura da luva no arquivo animado é quase preta (RGB médio 37,38,41); a ficha aprovada diz **"luvas oliva com palma de couro"**; e fechar os dedos além de 0,15 puxa vértices (pontas) | luva retingida pro oliva da ficha (elenco: `tingir`, só a textura, mesmo modelo); fechamento 0,15 | idem |
| ENT-LATA-16 | 13–18 s | a lata dele dentro do colete; a colher parecia solta | lata a 27 cm do eixo da coluna (dentro do colete grosso) | lata na altura do peito, à frente; colher de sopa (~16 cm) presa entre polegar e indicador, mergulha inclinada na lata e vai à boca; a cabeça inclina menos (escondia o rosto) | idem |
| COR-RIS-17 | 10,7–13,5 s | a risada do Corsa não aparecia; braço esticado reto até o mouse | (1) a linha da cabeça-pra-trás estava **dentro de um comentário** (código morto); (2) o mouse ficava ~20 cm além da mão | código restaurado e amplitude legível (bico pra cima); ele se **inclina** pra frente pro mouse (cadeira 5 cm à frente, joelhos sob o tampo, conferido de lado); na risada solta o mouse, a mão vai à barriga e a outra **bate na coxa** | `8_v4_corsa_risada_antes_depois.jpg` |
| CAM-AB-18 | 0–0,5 s | primeiro quadro com faces internas e uma forma branca | a câmera nascia a 10 cm da coluna do Dod, que está de costas pra ela: **dentro do tronco** | nasce a 35 cm (fora do colete): close limpo da farda | `7_v4_abertura_antes_depois.jpg` |
| CAM-AB-19 | 4,6–5,1 s | a cabeça do Zangão "brotava" de baixo do quadro | o dezoom passava perto e acima dele | a câmera recua junto à parede esquerda e só depois desliza pra direita: o Zangão entra pela lateral, inteiro; a câmera fica abaixo do forro | idem |
| TEL-20 | 25,2–26,6 s | o mapa do alerta pouco tecnológico | — | painel de satélite com grade, varredura, mira, zoom até **Casmiron City** e **ponto vermelho piscando** com ondas | folha 3 do v4 |

## Conferido sem defeito
Telão (barras → preto → cartão com o ponto vermelho), reações (Entrada e Zangão param e viram; o Corsa sai do teclado e vira; o Dod vira),
plano final com os quatro, Dod no close (lápis, caneca), luvas do Corsa (cor de couro claro — sem o problema do Entrada).

## Limitações (ditas com clareza)
- **Zangão**: anatomia de boneco (braço-toco). Ele não alcança a boca com colher; por isso come direto da lata. É o que o corpo dele permite
  sem esticar o modelo (o modelo é definitivo e não foi alterado).
- **Entrada**: só a COR da luva mudou (pra bater com a ficha); malha, esqueleto e textura de desenho são os mesmos.
- O Dod tem cabeça de gato preta: o rosto fica escuro mesmo iluminado.
