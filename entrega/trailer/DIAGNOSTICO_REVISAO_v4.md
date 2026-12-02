# Revisão do Trailer V4 — Fase 1: diagnóstico
(Diretiva Mestra de Revisão do Trailer V4, §13 Fase 1. **Nenhuma correção feita ainda**: aqui só o que existe, o que falta e as dúvidas.)

## 1. Arquivos conferidos (existem de fato)
| item | onde | estado |
|---|---|---|
| Vídeo V4 | `entrega/trailer/TRAILER_OFICIAL_v4.mp4` (1080p) e `_720p.mp4`; 113,2 s | ok |
| Montagem e trilha | `tools/trailer_v4.py`, `tools/trilha_v4.py` | ok |
| Cenas | `videos/110` (Santa Clarissa), `111` (Cruz Formosa), `112` (Monte Calvário), `113` (Aulton), `116` (bandeiras provinciais), `117` (abertura = 110 de dia), `106-v3` (bandeira nacional de Barloth), `105-v3` (mapa) | ok |
| Igreja | `material/modelos/oga/trailer3/medieval-church/igreja_hreikin_tex.glb`: **um modelo só**, colocado sozinho na praça (escala 1,6) | fraco (ver §3 da diretiva) |
| Tanques | Bifary MBT (`armor_tank_mbt.glb`): **Turret, Gun, Track_L/R e 30 rodas são peças separadas** → dá pra avançar, girar a torre, recuar o canhão. EH98 tank_light (peça única). | ok para animar |
| Soldados | yugg0 Modern Rebel Soldier 1 e 2: **com esqueleto** (38 ossos). Ainda não usados. | a testar |
| NPCs civis | 12 personagens Elbolilloduro (rig Mixamo) + capturas Motifect. Existem `walk_forward`, `walk_confident`, `walk_tired`, `idle_neutral`, `idle_looking_around`, `idle_alert`, `turn_left/right_90`, `turn_180`, `stop_from_run`, `start_sprint` (ainda **não** retargetadas: só as 6 de fuga). | parcial |
| Bandeiras | arquivos oficiais em `material/producao/minisserie/trailer_v3_origem/` (A, B, C, D) + `bandeira_ilha_de_barloth.png` | ok |
| Mapa oficial | `trailer_v3_origem/mapa_politico_ilha_de_barloth.png` | ok |
| Áudio | 5 faixas musicais na v4 (Crowshade "Post-Dream", Svirls "Doom Approaches", "Deep", "Insanity", CAPTNPHANTOM "Hollow") + efeitos Freesound | **contraria a diretiva** (exige 2) |

## 2. Conferência geográfica (mapa oficial `mapa_politico_ilha_de_barloth.png`)
| cidade exibida | província no mapa | conferido no mapa? | letreiro no V4? |
|---|---|---|---|
| Santa Clarissa | Santa Barbara | **sim** (sul, abaixo de Nova Coimbra) | não |
| Cruz Formosa | St. Albans | **sim** (noroeste) | não |
| Monte Calvário | Aurum Port | **sim** (leste de Nouveau Magellan) | não |
| Aulton | Casmiron | **sim** (a leste da divisa com St. Albans, abaixo de Henryton) | não |
País/território: **Ilha de Barloth**. Nenhuma outra cidade aparece com destaque no trailer.

⚠ **Dúvida de terminologia:** a legenda do mapa diz "Capital **estadual**", mas o Documento Mestre e a diretiva dizem "**província**". Preciso da palavra oficial antes de pôr os letreiros (ver perguntas).

## 3. Problemas por cena (o que a diretiva aponta, confirmado no V4)
| trecho V4 | problema confirmado | o que preservar |
|---|---|---|
| 0–10 abertura | a cidade é mostrada **vazia** (sem pessoas nem carros andando) | o plano geral de dia e o clarão |
| 10–28 Santa Clarissa | **não há "antes"** com vida; igreja **sozinha** na praça (fachada boa, laterais/telhado sem leitura, entorno vazio); destruição já pronta — **sem causa** (nenhum projétil/impacto) | o travelling, a estátua da santa, o vitral |
| 28–47 Cruz Formosa | **tanques parados em fileira** (exposição); nenhum disparo, nenhum soldado; o choque do escudo funciona | o escudo partido, o estádio |
| 47–66 Monte Calvário | civis só **correm** (6 s cada, depois congelariam); sem antes/depois | a cidade rural, o posto, a fumaça |
| 66–81 Aulton | escuro; destruição sem causa visível | o ursinho, a silhueta |
| 81–92 bandeiras provinciais | fundos com pouca identidade (igreja, quartel, casas, ruínas genéricas) | os arquivos das bandeiras, a ideia de destruição diferente para cada uma |
| 92–113 Barloth, mapa, encerramento | — | **preservar** (aprovado) |
| texto | 3 frases, longo trecho sem texto entre 0:09 e 1:31 | — |
| música | 5 faixas trocando por cidade | voltar a 2 |

## 4. Dependências técnicas
- **Tanque em combate:** animar o grupo do Bifary (avanço com rotação das rodas, torre, canhão com recuo), clarão de boca + fumaça (já existem chamas/fumaça em `lib/guerra.js`), projétil traçante e explosão no alvo (falta: **explosão com clarão, bola de fogo, poeira e fragmentos** — fazer em `lib/guerra.js`).
- **Ataque aéreo / míssil** com trajetória visível → impacto → dano: falta (novo).
- **NPCs andando com rotina:** retargetar as caminhadas/idles/viradas (`tools/civis_v4.sh` + `ALINHAR=1`); **novo sistema de navegação por rotas** em `lib/civis.js` (hoje só "corre reto e confere colisão"): calçadas, travessias, parar, olhar, virar, reagir em tempos diferentes, depois fugir.
- **Carros circulando:** caminhos nas faixas com velocidade, frear/mudar de rota.
- **Antes/depois de Santa Clarissa:** a cena 110 já tem os dois estados (modo abertura = intacta); falta a **transição em cena** (impactos causando o dano).
- **Duração:** com antes/ameaça/caos em Santa Clarissa e a batalha em Cruz Formosa, o trailer deve passar de 1:53. A aprovação anterior foi de 1:30–2:00: **vou manter até 2:00** cortando tempo de Aulton/Monte Calvário se precisar.
- **Disco:** 6,6 GB livres (liberado o ambiente temporário de voz).

## 5. Dúvidas para o diretor (não invento)
1. **As 2 músicas:** qual era a "versão inicial com duas músicas"? Nenhuma versão no projeto teve exatamente duas: v1/v2 usaram a trilha do teaser de Backrooms (sem licença para publicar); v3, trilha sintetizada; v4, cinco faixas.
2. **Província ou estado?** O mapa diz "Capital estadual"; os documentos dizem "província".

## 6. Decisões do diretor (2/12)
- **Duas músicas:** escolher entre as licenciadas → Música 1 (abertura, cidades, vida antes): **"Post-Dream" (Crowshade, CC BY 4.0)**; Música 2 (guerra até o encerramento): **"Doom Approaches" (Svirls, CC BY)**. Efeitos sonoros continuam (não são música).
- **Letreiros:** "CIDADE / PROVÍNCIA DE ..." → SANTA CLARISSA / PROVÍNCIA DE SANTA BARBARA · CRUZ FORMOSA / PROVÍNCIA DE ST. ALBANS · MONTE CALVÁRIO / PROVÍNCIA DE AURUM PORT · AULTON / PROVÍNCIA DE CASMIRON.
