# Revisão V5 — Fase 3: NPCs (protocolo §15)

**Vídeo de teste:** `out/121-v5-sc-antes.mp4` (14 s, cena 120 no modo `antes`; fica fora do git). Cópia leve em `entrega/trailer/revisao_v5/F3_teste_npcs_720p.mp4`.

## 1. Cena
Santa Clarissa, rua comercial. Câmera alta, a 4,5 m (como de uma janela do 2º andar), no eixo da rua, avançando devagar até a igreja no fim da rua.

## 2. Problemas encontrados

### a) O corpo andava de lado
O problema estava no retarget das capturas Motifect para o esqueleto Mixamo. O diretor viu isso na imagem: "ele tá andando todo errado".

A causa: no repouso, a captura fica de frente para −Y e o personagem para +X. As rotações iam em espaço de mundo sem compensar os 90° entre os dois. Resultado:
- as pernas balançavam na direção da caminhada;
- tronco e quadril ficavam virados 90°;
- no navegador, o personagem andava de lado, com as pernas abrindo para os lados.

**Isso também afeta a v4.** Os civis de Monte Calvário saíram do mesmo script.

### b) Velocidade errada
A velocidade de deslocamento vinha da média da captura. Isso tinha dois defeitos:
- a perna do personagem tem outro comprimento;
- as corridas da captura aceleram e param: a média do "sprint" dava 1,87 m/s, mas o trecho firme corre a cerca de 4,5 m/s.

### c) Pedestres no asfalto
Quem andava junto ao meio-fio passava por cima de lixeira e orelhão, ou descia para o asfalto.

## 3. Alterações

### `tools/blender/animar_bvh.py`
- Mede a frente de cada esqueleto pelo quadril em repouso (esquerda − direita).
- Gira todas as rotações e o deslocamento para a frente do personagem.
- O log registra o giro: 89–92° nos 12 personagens.
- Reexportados em `civis_v5b/`. Os arquivos anteriores não foram apagados.

### `lib/vida.js`
- **Giro do corpo:** medido em cada clipe, para o corpo olhar para onde anda.
- **Recorte do ciclo:** só no trecho de ritmo constante da captura, nunca na arrancada nem na parada.
- **Velocidade:** medida pelo pé de apoio do próprio ciclo, neste personagem. Medido no Character_08: caminhada 1,45 m/s e sprint 4,48 m/s. Os outros 11 são medidos do mesmo jeito em cena.
- **Emenda do ciclo:** suavizada com os quadros da captura que vêm antes do início do ciclo.
- **Contorno do mobiliário:** as rotas desviam de orelhão, lixeira e hidrante, com curva suave.
- **Conferência antes de entrar em cena:** uma pessoa só entra se, ao longo do tempo:
  - não encosta em obstáculo (folga de 0,3 m);
  - não chega a menos de 0,8 m de outra pessoa;
  - não passa na frente de carro andando (retângulo do carro com folga);
  - não chega ao fim da rota correndo no lugar.

## 4. Testes

| teste | resultado |
|---|---|
| Perfil, quadro a quadro, sobre piso quadriculado (`videos/122-v5-teste-andar`) | **Antes:** pernas quase paradas, corpo de lado. **Depois:** passada completa, calcanhar, braços em oposição. Ver `F3_caminhada_antes_depois.jpg` e `F3_corrida_perfil.jpg`. |
| Pé de apoio (posição no mundo a cada quadro) | Caminhada: o pé fica em x = −1,40 ± 0,01 m por 0,5 s, enquanto o corpo anda 0,5 m. Sprint: 2,47–2,49 m por 6 quadros. Na emenda da corrida, o salto de 0,6 m num quadro sumiu. |
| Conferência das rotas na cena | 25 de 25 pedestres aceitos, 3 com ajuste automático pequeno. |
| Vídeo de 14 s | Ver o item 5. |

## 5. O que o vídeo mostra
- **0–6 s, a rua viva:**
  - 25 pedestres em rotas diferentes nas duas calçadas, na faixa de pedestre, na transversal e na praça;
  - dois conversando parados e um parado olhando em volta;
  - carros descendo a mão única.
- **6,3–9,2 s, a ameaça:** cada pessoa percebe num tempo diferente, para e se vira para o céu atrás da igreja. Os carros freiam, um depois do outro.
- **9,4 s, o primeiro míssil:** rastro no céu.
- **10–12,6 s, a fuga em tempos diferentes:**
  - uns correm rua acima, na direção da câmera;
  - outros entram na transversal;
  - os da praça fogem para longe da igreja.
- **11,5 s, o impacto na igreja:** clarão, bola de fogo, fragmentos, poeira. O alto da igreja desaba no mesmo corte usado no "depois".
- **12,7 s, o segundo impacto:** no alto do prédio da esquina leste. O topo desaba para a rua e a fumaça sobe.

## 6. Pendências (não escondo)
- **Prédio da esquina:** o desabamento ainda sai em cacos grandes e escuros, que parecem "vidro". Vou refazer na Fase 4, com mais poeira e pedaços menores.
- **Míssil 2:** o rastro quase não aparece no enquadramento.
- **Sem som:** o vídeo de teste não tem áudio (a trilha é a Fase 5).
- **Diversidade no quadro:** os pedestres usam 12 personagens. Com 25 pessoas, alguns se repetem.
- **Monte Calvário:** a cena da v4 ainda usa os civis com o erro. Será refeita com os `civis_v5b`.
