# AUDITORIA TÉCNICA — CENA 69 KESSINBURGH (v2 → v3), 30/11

**Método**: (1) o vídeo v2 inteiro extraído a 3 quadros/s (4 folhas) e analisado plano a plano; (2) inspeção de cada personagem de perto
em vários momentos (`auditoria69/0_personagens_diagnostico_v2.jpg`); (3) correção; (4) o v3 renderizado e comparado com o v2 em
**tiras de movimento** (8 quadros ao longo de cada trecho, não um quadro isolado) — `entrega/ep1/auditoria69/1..6_*.jpg`.

**Nota de identificação**: o personagem sentado na estação entre ~18 e 23 s, com cabeça de gato preto, cérebro laranja e orelhas, é o
**DOD** (o Zangão é o de cabeça grande em forma de ovo, comendo no caixote). Os critérios da seção 3 da ordem de serviço foram aplicados
ao Dod; os mesmos critérios, a todos.

## Defeitos achados no v2 (gravidade: P0 quebra a cena · P1 grave · P2 visível · P3 detalhe)

| ID | Prio | Onde (v2) | Defeito | Origem | Correção (v3) | Prova | Estado |
|---|---|---|---|---|---|---|---|
| DOD-ATU-01 | P1 | 0–6 s e 18–21,5 s | Dod CONGELADO: pose idêntica aos 3,0 s e aos 19,5 s; só a mão do lápis mexia; rosto nunca visto (de costas, virado pra parede) | animação: só o laço "sentado" + IK do lápis | atuação com intenção: escreve (cabeça baixa) → ergue o olhar pro radar e se inclina → aponta na tela → mexe no rádio; respira; câmera nova de FRENTE (do lado da parede) | `4_dod_antes_depois.jpg` | CORRIGIDO |
| COR-ATU-02 | P1 | 9,5–13 s | a "risada" do Corsa não se lia (câmera atrás dele; movimento mínimo) | animação + câmera | cabeça pra trás, tronco sacode, a mão esquerda bate na mesa 2×; câmera de frente pro rosto | `2_corsa_antes_depois.jpg` | CORRIGIDO (a tela do Homer fica na borda nesse plano; aparece inteira no plano anterior) |
| COR-ATU-03 | P2 | 6–9,5 s | Corsa parado entre os cliques | animação | a mão desliza o mouse, a cabeça acompanha a tela | tira 2 | CORRIGIDO |
| ZE-ENQ-04 | P1 | 13–18 s | a cabeça do Zangão cortada na borda e cobrindo metade do quadro; o comer dele não aparecia | câmera | plano com os DOIS inteiros, aproximação lenta (sem zoom) | `3_zangao_entrada_antes_depois.jpg` | CORRIGIDO |
| ZE-ATU-05 | P2 | 13–18 s | Zangão/Entrada só repetindo o ciclo de colher | animação | mastigam depois da colher; o Zangão suspira e olha o Entrada; o Entrada olha o relógio; no chiado do telão os dois param a colher e erguem a cabeça | tiras 3 e 5 | CORRIGIDO |
| CAM-AB-06 | P1 | 0–6 s | abertura muito fechada: o espaço da base nunca era estabelecido (terminava num canto, só o Dod) | câmera | o dezoom sai da farda (exigido pelo roteiro) e CONTINUA até um plano que estabelece a base: Dod, Zangão, Entrada, Corsa e o telão | `1_abertura_antes_depois.jpg` | CORRIGIDO |
| CAM-AL-07 | P1 | 21,5–25 s | a interrupção começava DEPOIS do corte (o espectador não via a sala reagir); tremor e zoom artificiais no plano do telão | câmera/edição | o telão CHIA dentro do plano geral (a sala pisca, todos erguem a cabeça) e só então corta pro telão (barras → preto → cartão), com a câmera PARADA | `5_alerta_antes_depois.jpg` | CORRIGIDO |
| LUZ-08 | P1 | 26–31 s | reações escuras: rostos virados pro telão sem luz (o preenchimento vinha de trás deles) | iluminação | no alerta a luz de preenchimento vem DO TELÃO; ambiente vermelho mais claro | `6_reacoes_final_antes_depois.jpg` | CORRIGIDO |
| CAM-FIM-09 | P1 | 29,5–31 s | o plano final mostrava só 2 dos 4 (Dod e Corsa fora), com a cabeça do Zangão tapando a esquerda | câmera | plano final alto, centrado: os QUATRO olhando o telão | tira 6 | CORRIGIDO |
| CAM-REA-10 | P2 | 26–29 s | reações do Corsa e do Dod vistas de trás | câmera | câmeras do lado do telão: o rosto deles ao virar | tira 6 | CORRIGIDO |
| COR-RIG-11 | P2 | (correção) | primeira tentativa da risada esticava o pescoço do Corsa (rotação forte no spine.004) | rigging/animação | a inclinação vai pro osso da cabeça; o pescoço gira pouco | tira 2 | CORRIGIDO |

## Integridade dos modelos (todos inspecionados)
- **Dod, Corsa, Entrada, Zangão**: mesmas malhas, texturas, uniformes e acessórios em todos os quadros e planos; nenhuma peça some ou
  aparece; escala coerente entre planos. Nenhum modelo foi trocado ou reconstruído.
- Já corrigidos na v2 e mantidos: a mão "apagada" do Corsa (pegada de verdade no mouse/teclado); o Zangão 20% menor (pedido anterior).

## Limitações (ditas com clareza)
- **Zangão**: o esqueleto dele não tem dedos (só o dedo médio) — a mão é uma luva; a pegada dele na lata/colher é mais simples que a dos
  outros. Não é corrigível sem refazer o rig.
- **Corsa** tem cabeça de pássaro sem boca: a risada é toda de corpo (cabeça, tronco, mão), não de rosto.
- O **Dod** trabalha virado pra parede (a estação fica lá): pra ver o rosto, a câmera fica no canto entre a mesa e a parede.
- Os personagens sentados usam o laço de animação "sentado" + ajustes por osso; não há captura de movimento.
