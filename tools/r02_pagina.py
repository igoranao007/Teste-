"""Parte 2 refeita, cena R02 (o pai): mesma rua, mesmos corpos e mesma manta da cena 15G (266); a atuação, a ordem e a câmera são novas. uso: python3 tools/r02_pagina.py"""
import glob, re
s = open(glob.glob('videos/266*/index.html')[0]).read(); L = s.split('\n')
acha = lambda ini: next(i for i, l in enumerate(L) if l.startswith(ini))
corpo = '\n'.join(L[acha('  // ═══ o pai'):acha('  // gaze na canela')])          # pai, poça, adaga, vergalhão, manta
corpo = corpo.replace("const jaz = (t, ju = 0) =>", "const jaz0 = (t, ju = 0) =>").replace("jaz(0, 1); vara(1);", "jaz0(0, 1); vara(1);")
corpo = corpo.replace("relevo([PA.obj, FE]", "relevo([PA.obj, (() => { const m = new THREE.Mesh(new THREE.ConeGeometry(.10, .30, 10, 1), new THREE.MeshBasicMaterial()); m.position.copy(FE2.position); m.position.y = Math.max(.24, FE2.position.y) - .02; m.updateMatrixWorld(true); return m; })()]")   # o ferro curto faz volume debaixo do pano
rolo = corpo[corpo.index('const ROLO = new THREE.Group();'):corpo.index('cena.add(ROLO);')]
corpo = corpo.replace(rolo, "const ROLO = new THREE.Group(); for (let i = 0; i < 4; i++) { const w = .40 - .008 * (i % 2), h = .028, z = .125 - .006 * (i % 2), m = P.mat({ mapa: tx, cor: i % 2 ? '#d8d0c0' : '#f0e8d8' }); ROLO.add(P.caixa(w, h, z * 2, m, { pos: [.004 * (i % 2), -.045 + i * .030, 0], sx: 3, sy: 1, sz: 3 })); const c = P.cilindro(.016, .016, w, m, { pos: [.004 * (i % 2), -.045 + i * .030, (i % 2 ? -1 : 1) * z], seg: 7 }); c.rotation.z = Math.PI / 2; ROLO.add(c); } ")
faixa = L[acha('  const faixa = P.cilindro')]
o = open('videos/295-ep2p2-r02/cena.js').read().replace('/*PLANOS*/', open('videos/295-ep2p2-r02/planos.js').read()).replace('LY]', '.055]').replace('/*CORPO*/', corpo).replace('/*FAIXA*/', faixa)
imp = '\n'.join(l for l in L if l.startswith('import * as P from')); cons = '\n'.join(L[acha('const QE ='):acha('window.SETUP')])
html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<!-- EP2 · PARTE 2 REFEITA · R02 · O PAI. Gerada por tools/r02_pagina.py a partir de cena.js -->
<script>VIDEO={{w:1920,h:1080,fps:30,dur:94}}</script><script src="../../lib/boot.js"></script>
<style>#stage{{background:#000;overflow:hidden}}.layer{{position:absolute;inset:0;width:100%;height:100%}}</style></head><body><div id="stage"></div>
<script type="module">
{imp} import * as BNO from '../../lib/barloth_noite.js'; import * as GU from '../../lib/guerra.js';
{cons}
{o}
</script></body></html>
'''
html = html.replace("cor: '#b8b0a4', comp", "cor: '#ece4d4', comp"); open('videos/295-ep2p2-r02/index.html', 'w').write(html)
