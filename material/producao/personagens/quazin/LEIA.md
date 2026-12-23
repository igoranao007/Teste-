# QUAZIN — o Galo do Treze

Fantasia do Galo do Treze (arte em `referencia/galo_do_treze.png`). A cabeça do galo é a MÁSCARA. Status: **v2 aguardando aprovação do diretor**.

| ator (`E4.ator`) | o que é |
|---|---|
| `quazin` | fantasia sem a cabeça do galo, rosto dele (v2, 1.627 triângulos) |
| `quazin_galo` | fantasia com a cabeça do galo (v2, 3.154 triângulos) |
| `quazin_v1`, `quazin_galo_v1` | primeira versão, malha própria (preservada) |
| `exports/galo_mascara.glb` | a cabeça solta, pra segurar na mão ou largar em cena |

- **Base da v2**: Simple Character PSX (JashiPSX), a mesma do Gusta, Adryan e Nicolas; textura 512 pintada sobre as dobras originais.
- **Clipes**: os do elenco (`gusta_anim_v2.glb`) + `q_bracos_cruzados` (pose da arte) e `q_segurando_mascara`.
- **Rosto**: pintado à mão a partir das fotos que ele mandou. As fotos NÃO estão no repositório nem na textura.
- **Inventado** (a arte só mostra da cintura pra cima, de frente): calção, pernas, pés de galo e costas.
- **Fora do git** (licença do pacote proíbe redistribuir): `exports_v2/` e `texturas/base_v2.png`. Refazer: `python tools/blender/quazin_jashi.py` (Python com `bpy numpy pillow scipy scikit-image`).
- Folha: `folha_quazin_v2.jpg` · vídeo e testes no motor: `videos/150-quazin-folha` (`?teste=1` grade de clipes, `?grupo=1` ao lado do elenco).
- A pose `q_bracos_cruzados` foi ajustada pra v2; refazer a v1 com `quazin.py` usa essa pose nova.
- **Fala** (era teste; o diretor aprovou em 23/12, ator `quazin_rosto`) (`tools/blender/quazin_fala_teste.py`, `videos/151-quazin-fala-teste`): mandíbula, íris e pálpebras com osso. Notas do diretor: sem dentes
  (assustam), boca discreta, e a cabeça do galo NÃO anima (é máscara). Nenhum humano do repositório tem mandíbula pronta. Voz do teste: Piper cadu, provisória.
