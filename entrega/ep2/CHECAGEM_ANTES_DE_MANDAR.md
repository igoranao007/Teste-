# Checagem antes de mandar qualquer cena (o que o diretor já corrigiu e não pode voltar)

**Movimento**
- Ninguém parado feito estátua. Em cada plano a pessoa tem um motivo e o corpo mostra: olha, ouve, decide, reage. Vale também pra quem só escuta.
- Mão encosta no que pega. Pé no chão. Nada flutua, nenhum braço some.

**Som**
- Nenhuma voz que não seja fala do roteiro. Passar o detector de voz na mixagem: só pode acusar nos tempos das falas.
- Som de engasgo, gemido, multidão, rádio e sirene é gravação de fora: conferir o que a pessoa fala antes de usar.
- Banidos: `engasga_1` (fala "Mercy!"), `arfa_1/2/3` (barulho de roupa e almofada).
- Voz sempre acima do fundo, sem trocar de timbre no meio.

**Cena**
- Chegada, meio e depois. Sem corte seco. Luta com objetivo, virada e fala curta dentro do golpe.
- Míssil caindo nas cenas de guerra. Mesma cidade destruída em todas.
- Ver em quadro grande e em sequência, do começo ao fim, no arquivo final.

## Regras que entraram depois da Parte 1 (v3)
- **"Do zero" é do zero:** se o diretor mandou refazer, a coreografia, a ordem e a câmera são novas. Da versão velha só ficam lugar e modelo. Comparar golpe por golpe com a antiga antes de mandar.
- **Lógica do movimento:** ninguém sai de cena e volta sem motivo. O Luan cerca e rodeia.
- **Fundo de cada plano:** nada de chão vazio nem fim do mapa. Dar uma volta de câmera livre em cada cenário.
- **Nada boiando:** fogo, laje, papel, objeto na mão e corpo levantando.
- **Ninguém atravessa ninguém:** medir a posição dos dois em cada golpe.
- **Rosto conta a emoção:** lágrima no rosto (não no braço) e só a partir da hora certa.
- **Ver em movimento:** depois de renderizar, folha com 4 quadros por segundo da luta inteira.
- **Avisar o diretor** quando uma entrega que ele espera ainda está rodando.

## Conferência com ferramenta (toda montagem)
- `node tools/confere_bracos.mjs <video>`: braço/mão que some ou atravessa.
- `python3 tools/junta_pedacos.py <video> <som> <saida>`: quadro faltando entre pedaços aparece aqui.
- Folha de quadros da cena inteira (1 por segundo) aberta e olhada, mais foto de perto das mãos.
- Preto, congelado e silêncio (`blackdetect`, `freezedetect`, `silencedetect`): só pode aparecer onde foi de propósito.
- Volume: pico até −1 dB; cena vizinha sem salto grande.
