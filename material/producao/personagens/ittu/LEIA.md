# ITTU (24/12) — esperando aprovação do diretor
- Pedido: a partir do modelo enviado, personagem **homem**, sem peitos, com roupa de "quase um cientista". Correção do diretor: **rosto e cabelo têm que ser IGUAIS ao modelo** ("pra representar"). A primeira versão, com rosto e cabelo remodelados, foi recusada.
- Cabeça: forma tirada por raios da malha original; olhos, sobrancelhas, nariz e bochecha são a própria textura do modelo vista de frente; mechas do cabelo iguais, com menos triângulos. A linha da boca é desenhada (no original é só relevo). Pescoço um pouco mais grosso.
- Corpo: base do Gusta/Gaul (Simple PSX Character, JashiPSX — GLB e texturas FORA do git). O corpo do modelo original não é usado.
- Roupa: jaleco aberto, camisa azul, gravata vermelha, crachá "ITTU", canetas, calça escura, sapato marrom. **O jaleco é a própria malha do corpo** (a tentativa com cascas soltas se atravessava); peças à parte só a saia, as golas, os punhos e os bolsos de baixo. Crachá e bolso do peito são pintados na textura de 1024 px (como peça solta afundavam no pano).
- Refazer: `python tools/blender/ittu.py <modelo_original.glb>` (venv com bpy) → `exports/ittu_rosto_v1.glb` (boca, olhos e pálpebras). 7,1 mil triângulos.
- No filme: `E4.ator('ittu')` + `R.rosto(A, t, { boca })`. Altura 1,74 m (diretor: "um pouco baixo que o Gusta", que tem 1,80); passada 1,305 m, proporcional à do Gusta (não medida à parte).
- Folha: `videos/195-ittu-folha`. Decidido pelo diretor (24/12): é cientista, **sem lado por enquanto**; voz masculina da internet (escolher uma de licença livre).
- Crédito obrigatório (CC BY 4.0): ver `material/CREDITOS.md`.
