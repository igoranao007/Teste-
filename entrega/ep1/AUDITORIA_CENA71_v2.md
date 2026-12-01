# AUDITORIA — CENA 71 v2 · CASA DO PHANTOM · FIM DO EPISÓDIO 1

Arquivo: `entrega/ep1/71-casa-phantom_v2.mp4`
- 54 s, 1920×1080, 30 fps, H.264 com AAC, −15 LUFS.
- **Preservado:**
  - v1: `71-casa-phantom_v1.mp4`, `videos/71-ep1-casa-phantom/index_v1.html`, `lib/casaphantom.js`;
  - função de som `cena71`.
- **Fontes da v2:**
  - `videos/71-ep1-casa-phantom/index.html`
  - `lib/casaphantom2.js`
  - `lib/vfx.js`
  - `tools/som_ep1.py` (função `cena71_v2`)
- **Plano:** `PLANO_CENA71_v2.md`. **Folha 1 qps:** `auditoria71v2/folha_1fps.jpg`.

## Pedidos do diretor (01/12)
| Pedido | Feito |
|---|---|
| "Parece um bloco", virar uma CASA com modelos do itch | ✔ |
| Cadeira como as das referências (escritório) | ✔ |
| Suspense total | ✔ |
| Entrada do Dom com estilo e efeitos visuais, "nível Doutor Destino" | ✔ |
| Letras ゴゴゴ (JoJo) no Phantom e no Dom | ✔ |
| "To Be Continued" antes do fim | ✔ |

**A casa:**
- **Paredes:** papel de parede listrado, lambri de madeira com régua, rodapé, sanca, forro.
- **Janela e porta:** cortinas vinho com vara; porta com batente e maçaneta; interruptor e tomada; lustre.
- **Sala** (Swickster, itch.io): sofá xadrez, mesa de centro com tapete, abajur de pé, cômoda com abajur, relógio de pêndulo e aquecedor.
- **Planta:** Akneeee, itch.io.
- **Cadeira:** de escritório giratória com rodinhas (SillyShrimp, itch.io), com o couro recolorido pra **vermelho**.
  - Ela inclina pelos rodízios de trás ("quase caindo").
  - Ela é empurrada pelo estouro.
  - Ela **gira** pro Phantom ficar de frente pro Dom.

**Suspense:**
- o relógio de pêndulo para de tiquetaquear;
- a caneca treme no tampo;
- a luminária falha;
- um coração acelera;
- um ronco grave sobe;
- luz vermelha vaza pelas juntas dos tijolos, que vibram;
- a câmera treme de leve;
- o ar é "sugado" (som ao contrário) logo antes do estouro.

**A entrada do Dom** (efeitos do PVFX Foundry, CC0, recoloridos em vermelho-sangue):
- raios vermelhos estalando na fumaça antes de ele aparecer;
- um SURTO (explosão de sombra e onda de choque) que sopra a poeira;
- ele surge flutuando 28 cm acima do chão, com aura de fogo vermelho nos pés, brasas e névoa;
- 16 pedaços de tijolo levitam e giram em volta dele, só atrás e dos lados, nunca na frente do corpo;
- os olhos acendem com um estouro de brilho;
- vinheta vermelha e contra-plongée.

**As letras ゴゴゴ:**
- **Desenho:** glifo desenhado por mim, com traço anguloso, gradiente índigo→magenta e contorno preto.
- **Como entram:** em rastro diagonal (grande em cima, menores embaixo), uma por uma e tremendo.
- **Onde aparecem:** na parede (suspense), ao lado do Phantom antes do estouro, no Dom, no Phantom quando a cadeira gira, e nos dois no plano final.
- **Resolução:** 1/4 da tela, o mesmo pixel do PS1.
- **Som:** um rufar grave a cada letra.

**To Be Continued:**
- O quadro congela em sépia aos 45 s.
- A seta preta com a letra de mão entra da esquerda.
- O som é de fita parando, corte e swoosh.
- A seta é desenho próprio, e a fonte Patrick Hand é Google Fonts, SIL OFL.

## Problemas achados na conferência e corrigidos antes da entrega
1. **A cadeira estava de costas** (encosto entre ele e a mesa). A frente do modelo é −z, então tirei o giro de 180°.
2. **Um `sed` meu comentou a linha** que prendia a cadeira no grupo do giro; a cadeira ficou parada fora do lugar. Refiz a linha.
3. **Faltava o recuo de −0,48 da cadeira** (os pés não alcançavam a mesa). Restaurei.
4. **A cor da cadeira saía errada** (preta, depois branca). A textura original é cinza de **16 bits** e o PIL estourava pra branco. Agora leio os 16 bits.
5. **O encosto tampava a foto** no plano por cima do ombro. Câmera nova pelo lado direito.
6. **Um disco preto aparecia no rombo antes do Dom.** Era o "miolo" (oclusor da cabeça) visível sozinho; já existia na v1. Agora ele só aparece junto com o Dom.
7. **As letras ゴゴゴ do primeiro quadro de cada corte** eram projetadas com a câmera do corte anterior. Corrigido.
8. **O anel de choque vermelho e o surto** viravam blocos gigantes de pixel. Diminuí.
9. **O risco de brilho dos olhos** aparecia acima do chapéu na vista de baixo. Tirei; agora o próprio olho estoura de brilho.
10. **O entulho e os raios passavam na frente do corpo do Dom.** Agora ficam só atrás e dos lados.
11. **O plano dos dois não mostrava o Phantom** (ele estava atrás da câmera). Câmera nova, medida pelas posições reais.
12. **A câmera de abertura nascia dentro do relógio de pêndulo.** Mudei o ponto de partida.
13. **A luz vermelha nas juntas** só aparecia depois do plano da parede. Adiantei.
14. **A fumaça branca chapada** agora é cinza-terra.
15. **As letras finas demais** ganharam um glifo mais grosso e maior.

## Sincronismo e som
- Voz do Dom (d711, tomada 4): começa em 38,25 s, marcada pra 38,2 s.
- Explosão em 25,0 s; surto do Dom em 31,0 s; congelamento em 45,0 s.
- Todos os sons estão casados com os mesmos tempos do vídeo.

## Licenças (novas)
| Pacote | Licença |
|---|---|
| PVFX Foundry (nerijs) | **CC0** |
| Retro Furniture PSX (Swickster) | uso livre, comercial; crédito apreciado |
| PSX Office Chair (SillyShrimp) | "use for any purpose, no need to credit" |
| PSX Furniture Pack (Akneeee) | grátis (name your price); a página não traz licença explícita, **conferir antes de publicar** |
| Patrick Hand | SIL OFL |

**Créditos obrigatórios dos efeitos sonoros:** "9 Explosion Sounds" (CC BY-SA 3.0).
