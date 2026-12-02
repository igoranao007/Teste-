# AUDITORIA — TRAILER v2 (02/12)
Arquivo: `entrega/trailer/TRAILER_OFICIAL_v2.mp4` (1920×1080, 30 fps, 61,0 s, AAC 192k) + cópia leve `TRAILER_OFICIAL_v2_720p.mp4`.
Os vídeos ficam fora do git, e os arquivos da v1 continuam no lugar. Montador: `tools/trailer_v2.py` (o da v1, `tools/trailer_oficial.py`, não foi alterado).

## O que mudou da v1 pra v2
| | v1 (reprovada) | v2 |
|---|---|---|
| Planos | 6 (um plano longo por cena) | **22 planos novos** (cenas 90–94) + a bandeira aprovada (85, sem mudança) |
| Voz | clonada (soava IA) | **a gravação original do diretor**, frase por frase, como rádio militar |
| Acabamento | 16:9 cheio | faixas 2,39:1, gradação, vinheta, granulação |
| Som | trilha + voz | + uma batida grave a cada ato, o som de cada plano, o fogo sob a bandeira, sucção + batida na logo e na data |
| Logo e data | a logo entrava no meio da última fala | a logo entra **na batida, logo depois da última fala** (50,75 s); a data vem na 2ª batida (52,2 s) |

## Conferência (com evidência)
- **Imagem:** folha com um quadro por plano: `auditoria_v2/folha_planos_v2.jpg`. Na primeira folha, dois planos estavam ruins e foram refeitos antes da entrega:
  - o bico no tanque (13,5 s): um bloco preto tapava o quadro. Agora o plano é de lado, com o bico encaixado na portinhola;
  - o mouse visto de cima (22 s): a mão tapava tudo. Agora o plano é de lado e de trás, com a mão no mouse em cima da mesa.
- **Voz:** o Whisper, rodando na mixagem final (com a trilha por baixo), entendeu as frases:
  - 11,0 s "A paz acabou."
  - 19,1 s "A Ilha de Barloth foi separando em dois."
  - 30,6 s "Éramos tão unidos,"
  - 38,3 s "tão caótico."
  - 43,0 s "Eu não sei o que fazer,"
  - 45,6 s "mas a única coisa que eu sei é que Deus tenha piedade da Ilha de Barloth."
  
  O Whisper errou nomes próprios ("Balócte"), o que é normal com música por baixo.
- **Volume (dB RMS por segundo):** a fala fica entre −12 e −16 dB por cima da trilha abaixada. Depois que a trilha some (51–55 s), o fogo e as batidas ficam entre −31 e −41 dB, e a vinheta é silenciosa.

## Limitações (honestas)
- A trilha é o áudio do teaser da A24: no YouTube, o Content ID pode bloquear o vídeo ou mandar a monetização pro dono da música.
- Três sons são CC-BY e o crédito é obrigatório na descrição: `CREDITOS_SONS_v2.txt`.
- O estilo é PS1 low-poly, então os planos de detalhe (mão, mouse) são simples de propósito; a leitura vem do enquadramento e do movimento.
- Nos planos escuros (abertura aérea, base vazia), a granulação e a compressão do YouTube podem escurecer um pouco mais.
