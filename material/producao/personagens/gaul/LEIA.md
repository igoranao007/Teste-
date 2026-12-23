# GAUL (24/12) — esperando aprovação do diretor
- Visual pedido: Rogério Ceni como técnico do Bahia, em PS1. No filme ele se chama **Gaul** (personagem de ficção).
- Corpo: mesma base do Gusta/Adryan (Simple PSX Character, JashiPSX — arquivos 3D e texturas FORA do git), textura 512 px.
- **Cabeça v2** (`tools/blender/gaul_cabeca.py`): modelada do zero e pintada à mão, sem foto na textura. A v1 foi reprovada ("não se parece"): deformava a cabeça pequena da base — rosto fino, quase careca, nariz em bico. O que dá a semelhança: cabelo ondulado em arco em volta da testa grande, rosto largo com papada, sobrancelha caída, bolsa nos olhos, nariz largo, orelha de abano.
- Polo azul-marinho com gola modelada, marca e escudo com 2 estrelas; calça bege; tênis cinza-azulado.
- Refazer: `python tools/blender/gaul.py` (venv com bpy) → `exports_v2/gaul_rosto_v1.glb` (boca, olhos e pálpebras).
- No filme: `E4.ator('gaul')` + `R.rosto(A, t, { boca })`. Altura 1,88 m; passada 1,41 m calculada pela do Gusta (mesmos clipes), não medida à parte.
- Folha: `videos/155-gaul-folha`. Falta: papel na história e voz (não clonar a voz da pessoa real; usar voz livre ou de alguém do grupo).
