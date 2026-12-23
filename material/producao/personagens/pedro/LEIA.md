# PEDRO (23/12) — esperando aprovação do diretor
- Base: `kirby-model-rigged.zip` enviado pelo diretor (`KirbyForSketchfab.blend`). **Autor e licença NÃO identificados** (o zip não diz): pedir o link do Sketchfab pro crédito. Personagem de terceiros (Nintendo/HAL), uso fan-made.
- Fiel ao modelo enviado (forma, cores e rosto não mudaram). 75.776 → **1.184 triângulos**, textura 2048 → 256 px, 9 ossos.
- Refazer (venv com bpy): `python tools/blender/pedro_texturas.py <KirbyTexture.png> <esta pasta>/texturas` e depois `python tools/blender/pedro.py <blend> <texturas/pedro_a1.png> <pedro_v1.glb>`.
- Clipes: idle walk run talk wave sit p_pulo p_voar p_susto p_olhar. Passada (altura 1 m): walk 0,712 m · run 1,339 m por ciclo.
- Rosto por troca de textura (PS1): olhos aberto/esquerda/direita/fechado × boca fechada/"o"/aberta. No filme: `E4.ator('pedro')` + `R.rosto(A, t, { boca })`.
- Altura 1,00 m é PROVISÓRIA. Sem definição ainda: papel na história, voz, roupa/acessório.
- Folha: `videos/154-pedro-folha`.
