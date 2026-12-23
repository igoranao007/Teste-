# GAUL (24/12) — esperando aprovação do diretor
- Visual pedido: Rogério Ceni como técnico do Bahia, em PS1. No filme ele se chama **Gaul** (personagem de ficção).
- Mesma base do Gusta/Adryan (Simple PSX Character, JashiPSX — arquivos 3D e texturas FORA do git). 830 triângulos antes da boca/olhos, textura 512 px.
- **Rosto pintado à mão** em `tools/blender/gaul.py` (nenhuma foto na textura). Polo azul-arroxeada com gola modelada, marca e escudo com 2 estrelas; calça bege; tênis cinza-azulado.
- Refazer: `python tools/blender/gaul.py` (venv com bpy) → `exports/gaul_rosto_v1.glb` (boca, olhos e pálpebras).
- No filme: `E4.ator('gaul')` + `R.rosto(A, t, { boca })`. Altura 1,88 m; passada 1,41 m calculada pela do Gusta (mesmos clipes), não medida à parte.
- Folha: `videos/155-gaul-folha`. Falta: papel na história e voz (não clonar a voz da pessoa real; usar voz livre ou de alguém do grupo).
