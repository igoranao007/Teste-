# REGISTRO DE ASSETS — trailer v4 (Documento Mestre, etapa B) · 02/12
- **Onde estão:** `material/modelos/itch/trailer4/` (fora do git).
- **Como baixei:** `tools/itch.py`. Os preços e licenças foram lidos com `tools/itch_info.py` e conferidos no LICENSE/README de cada pacote.
- **Teste de importação:** carregados no motor do projeto (three.js + `lib/modelo.js`, visual PS1) e fotografados. Catálogo em `videos/96-catalogo-trailer3`, folhas 5 a 10 (`?f=5…10`).

## Baixados (gratuitos)
| Pacote · autor | URL | Licença / crédito | Formatos | Teste no motor | Uso previsto | Limitações |
|---|---|---|---|---|---|---|
| **Downtown City MegaKit** · Quaternius | quaternius.itch.io/downtown-city-megakit | CC0 | glTF | ✅ carrega; texturas pixeladas | **ruas** (2 e 4 faixas, cruzamento, faixa de pedestre), **calçadas com meio-fio**, prédios de tijolo e metal, vitrines, portas, cornijas, ar-condicionado, bueiro, frade | bordas avermelhadas em alguns prédios na redução de textura (testar `texMax` 256) |
| **PSX City Buildings** · veryitchyboi | veryitchyboi.itch.io/psx-assets-city-buildings | uso comercial livre; crédito apreciado; não revender | GLB | ✅ ótimo visual PS1 | fachadas de comércio: mercearia, lavanderia, casa de penhores, lanchonete, prédios de tijolo, cortiço, frigorífico | **modelado com ajuda de IA (Meshy)**, segundo o autor. **NÃO usar** os de letreiro impróprio ou de piada (Butthole…, Adult XXX, Smoke Shop, Dispensary) |
| **ULTIMATE PSX CITY PACK – amostra** · Zenthrall | zenthrall.itch.io/ultimate-psx-city-pack-free-sample | gratuito; **o LICENSE.txt não veio no download (falta conferir)** | glTF/GLB | ✅ | casa de madeira americana (siding), pizzaria, caçamba, hidrante, saco de lixo, parede de tijolo | licença a confirmar antes de usar |
| **PSX Style Urban Stacked** · valsekamerplant | valsekamerplant.itch.io/psx-style-urban-stacked-pack | CC0 | GLB/FBX | ✅ | **bloco de apartamentos de concreto**, galpão, pontos de ônibus (até pichados), barreiras de concreto (quebradas), caçambas, muros, cones, dutos, ônibus | — |
| **Streetwright Starter** · Stonefletcher | stonefletcher-productions.itch.io/streetwright-starter | CC0; não revender | GLB/FBX | ✅ | casas térreas (bangalô, chalé) com cerca: **Monte Calvário** | — |
| **Low-Poly Town (221 GLB)** · ShurikenStudio | shurikenstudio.itch.io/roleplay-town-3d-models | uso livre, sem crédito; não revender | GLB | ✅ | posto (ilha de bombas), viatura, ambulância, ponto de ônibus, cinema, lanchonete, ferragens, prefeitura, fórum, galeria de lojas | **cores de brinquedo (estilo Roblox)**: só com recolorização e sujeira |
| **Small Town Buildings (Free)** · Imersa Studios | imersastudios.itch.io/small-town-buildings-… | uso comercial; não redistribuir | .blend → GLB (convertido) | ⚠️ vem como cena única de 670 m; precisa separar peça por peça | cidadezinha PSX, móveis de loja | — |
| **Low Poly Brick Houses** · Broken Vector | brokenvector.itch.io/low-poly-brick-houses | CC0 (segundo a listagem) | .blend/.dae → GLB | ⚠️ cena única; separar | casas de tijolo | o .dae não abre no Blender 5 (usei o .blend) |
| **PSX Industrial Environment** · godgoldfear | godgoldfear.itch.io/psx-industrial-environment-asset-pack | **CC-BY 4.0 (crédito obrigatório)** | GLB/FBX | ✅ | área industrial (Cruz Formosa) | — |
| **Free Stylized Ruined City Sampler** · soresa-assets (§12 item 1) | soresa-assets.itch.io/free-stylized-ruined-city | uso comercial; não redistribuir | GLB/FBX | ⚠️ carrega sem cor (textura de paleta não veio aplicada) | parede com buraco de explosão, carro destruído, tambor com fogo | estilizado; corrigir o material |
| **Free 3D Low Poly City Pack** · StarsandShells (§12 item 4) | starsandshellsstudio.itch.io/free-3d-low-poly-city-asset-pack | uso comercial | GLB/FBX/OBJ | ✅ | poste, cone, lixo | simples |
| **Low Poly Street & City Props (30)** · GamePip (§12 item 6) | gamepip.itch.io/low-poly-street-city-props-pack-30-assets-free-cc0 | CC0 | GLB/FBX/OBJ | ✅ | **orelhão**, semáforo, banca de jornal, outdoor, poste, placa de rua, hidrante, barreira, parquímetro, ponto de ônibus, máquina de refrigerante, lixeira, caixa de correio | cores lisas (recolorir) |
| **PSX Streets Free Sampler** · the_Atr0city (§12 item 8) | the-atr0city.itch.io/psx-streets-free-sampler | gratuito, uso comercial (fotos CC0) | GLB/FBX/OBJ | ✅ | poste de rua, placas, barricada, ruas e calçadas PSX | modelado com ajuda de IA (declarado) |
| **PSX Vehicles Free Sampler** · the_Atr0city | the-atr0city.itch.io/psx-vehicles-free-sampler | gratuito, uso comercial | GLB/FBX/OBJ | ✅ **excelente** | **anos 80/90**: perua, hatch, picape enferrujada, sedã abandonado, guincho, moto, hatch QUEIMADO, carro prensado | modelado com ajuda de IA (declarado) |
| **PSX Apocalypse Vehicles – amostra** · Lothbrok Labs (§12 item 7) | lothbroklabs.itch.io/psx-apocalypse-vehicles-free-sample | uso comercial; não redistribuir | GLB/FBX | ✅ | o mesmo carro limpo, abandonado e destruído; tambores, galão | — |
| **PSX Vehicles – amostra** · SemaYT | semayt.itch.io/psx-vehicles-free-sample | uso comercial; crédito apreciado | GLB | ✅ | carro urbano, moto, bicicleta | — |
| **PSX Retro Vehicles – amostra** · G@mingAssets | gmingassets.itch.io/psx-retro-vehicles-free-sample | uso comercial; crédito apreciado | GLB/FBX | ✅ | sedã, sedã destruído, pneu solto | — |
| **Cars** · Elbolilloduro | elbolilloduro.itch.io/cars | CC0 | GLB/FBX | ✅ | Fusca, van, sedãs dos anos 90 | — |
| **PSX Style Cars** · GGBotNet | ggbot.itch.io/psx-style-cars | CC0 | OBJ/.blend | ⏳ falta converter | carros PS1 (com sons) | — |
| **Characters PSX** · Elbolilloduro | elbolilloduro.itch.io/characters-psx | CC0 | FBX (com e sem esqueleto) | ✅ esqueleto **Mixamo** (33 ossos) | **os civis** (~100 homens e mulheres comuns); animação com os clipes Motifect (corrida em pânico, sprint, trote, carregar peso, agachado, cauteloso) pela ferramenta de retarget do projeto | a parte "Extras" veio em .rar (sem ferramenta aqui) |
| **Low-Poly Animated Townsfolk (starter)** · Left It Running | leftitrunning.itch.io/animated-townsfolk | CC0 | GLB | ✅ | carteiro, padeiro, criança | só parado e andando |
| **Low Poly Military Base Pack** · Zsky | zsky2000.itch.io/military-base-pack | **CC-BY 4.0 (crédito obrigatório)** | FBX/OBJ/.blend | ⚠️ escalas em centímetros; cores vivas | guarita, contêineres, tanque de gás, torre de atirador, quartel, tenda médica, sacos de areia, muro | recolorir pra militar |
| **Low-poly military vehicles** · raymond3 | raymond3.itch.io/low-poly | **página sem licença** | FBX | — | — | **não usar** sem licença |
| **Jeep / Ambulance** · BePlay | beplay.itch.io/… | uso livre; crédito apreciado | .rar (RAR5) | ❌ | — | sem ferramenta pra abrir RAR5 aqui |

Já no projeto (conferidos de novo): a igreja histórica CC0 (Daniel74), o Bunker Pack (CC0), o PVFX (CC0), a Universal Animation Library (CC0) e as animações Motifect (uso em projeto).

## Pagos que melhorariam muito (não comprei: decisão do diretor)
| Pacote | Preço | Licença | Por quê |
|---|---|---|---|
| **Crosstown: 14 Animated PSX City Civilians** · CSAF | US$ 4,89 | uso livre, sem crédito | civis PS1 já animados (Quaternius UAL) |
| **Soviet PSX City Pack (panelka)** · Capitan_Pixel | US$ 3,99 | **CC0** | blocos de apartamentos dos anos 90, adereços |
| **PSX Military Vehicles** · SlimeSquared | US$ 4,79 | — | veículos militares PS1 (a maior lacuna) |
| **PSX Apocalypse Vehicles Vol. 2 (militares)** · Lothbrok | (ver página) | comercial | militares, caminhões |
| **Low-Poly Military Base & Village** · RidgelineDigital | US$ 3,00 | comercial | base militar com vila |
| **PSX Town Pack** · romegd | US$ 14,95 | comercial | cidadezinha PS1 modular com comércio |
| **PSX City Pack** · Static Screen Games | US$ 1,00 | **CC0** | cidade PS1 |
| **Combat VFX** · soresa (§12 item 2) | US$ 7,79 | comercial | explosão, fogo e fumaça (feito pra Godot/Unity) |
| **Explosion FX** · heyheythere | US$ 2,99 | comercial | folhas de explosão, fogo e fumaça |

## Fogo e fumaça
Os pacotes gratuitos de efeito encontrados (§12 itens 2 e 3 e as buscas) são **shaders e partículas de Godot ou Unity**, que não rodam no motor deste projeto (three.js). O caminho compatível é este:
- os **shaders próprios** de fogo e fumaça, melhorados conforme o diagnóstico (camadas, luz local, brasas, fumaça saindo do foco);
- as **folhas de sprite CC0** que já temos (PVFX);
- **luz falsa** por vértice e mancha de luz.

O documento prevê exatamente isso no §6, "Limite técnico".
