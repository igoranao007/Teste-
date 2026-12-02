// GUERRA (trailer v4, etapa E): destruição, fogo com LUZ LOCAL e fumaça, por cima das cidades montadas com lib/cidade.js.
//   const F = G.focos(cena, [{ pos:[x,y,z], tam, alt, luz }], o)  → chamas + coluna de fumaça + luz de fogo tremendo (as 6 mais
//                                                                    perto da câmera acendem P.fogoLuz). F.atualizar(t, camera) a cada quadro.
//   const D = G.arrasar(C, cena, { filtro: peca => bool, ... })      → prédios com o topo/um canto DESABADO (cacos no chão em volta),
//                                                                    queimados, entulho no pé. Doc §6: destruição variada, nada igual.
import * as P from './ps1.js';
import * as RU from './ruina.js';
import { TessellateModifier } from 'three/addons/modifiers/TessellateModifier.js';
const { THREE } = P;

export function focos(cena, pontos, o = {}) {
  const fogo = RU.chamas(cena, pontos.map(p => ({ pos: p.pos, tam: p.tam ?? 3, t0: p.t0 })), { porPonto: o.porPonto ?? 5 });
  const fum = pontos.filter(p => p.alt !== 0).map((p, i) => RU.fumaca(cena, { base: p.pos, alt: p.alt ?? 45, larg: p.larg ?? (p.tam ?? 3) * 2.4, n: p.n ?? o.nFumaca ?? 55,
    vento: p.vento ?? [(o.vento ?? [2, .6])[0] * .35, (o.vento ?? [2, .6])[1] * .35], cor: p.corFumaca ?? o.corFumaca ?? '#2e2b28', opac: p.opac ?? o.opac ?? .5, embaixo: '#a0481a', semente: i * 7 + (o.semente ?? 0) }));
  const v = new THREE.Vector3();
  const atualizar = (t, cam) => { fogo.atualizar(t); fum.forEach(f => f.atualizar(t));
    // luz: as 6 fogueiras mais perto da câmera iluminam as fachadas, tremendo cada uma no seu ritmo
    const perto = cam ? pontos.map((p, i) => [p, i, v.set(...p.pos).distanceToSquared(cam.position)]).sort((a, b) => a[2] - b[2]).slice(0, 6) : pontos.slice(0, 6).map((p, i) => [p, i]);
    P.fogoLuz(perto.map(([p, i]) => { const tr = .72 + .18 * Math.sin(t * (11 + i) + i * 2.1) * Math.sin(t * (4.3 + i * .7)) + .1 * Math.sin(t * (29 + i * 3));
      return { pos: [p.pos[0], p.pos[1] + (p.tam ?? 3) * .6, p.pos[2]], cor: p.cor ?? '#ff6a1e', raio: p.raio ?? (p.tam ?? 3) * 6, int: (p.int ?? 1.4) * tr }; })); };
  return { atualizar };
}

export function arrasar(C, cena, o = {}) {
  const R = P.rng(o.semente ?? 13), sel = C.pecas.filter(p => o.filtro(p)), cacos = [];
  for (const p of sel) { const bb = new THREE.Box3().setFromObject(p.g), h = bb.max.y - bb.min.y, cx = (bb.min.x + bb.max.x) / 2, cz = (bb.min.z + bb.max.z) / 2;
    if (h < 5) continue;
    // corte inclinado: o topo de um lado caiu (o quanto, varia de prédio pra prédio)
    const frac = P.lerp(o.de ?? .35, o.ate ?? .8, R()), ycut = bb.min.y + h * frac, sx = R() < .5 ? -1 : 1, sz = R() < .5 ? -1 : 1, k = P.lerp(.3, .9, R());
    const lx = Math.max(1, bb.max.x - bb.min.x), lz = Math.max(1, bb.max.z - bb.min.z);
    const filtro = c => c.y > ycut + ((c.x - cx) / lx * sx + (c.z - cz) / lz * sz) * h * k + h * .09 * (Math.sin(c.x * .9 + c.z * .4) + Math.sin(c.z * 1.3 - c.x * .5));   // corte irregular, não uma rampa lisa
    // faces grandes (prédios Kenney, caixas) viram triângulos de até ~2,5 m antes de quebrar: senão os cacos saem como lascas de 30 m
    p.g.updateMatrixWorld(true); p.g.traverse(m => { if (!m.isMesh) return; const sc = new THREE.Vector3(); m.getWorldScale(sc); const lim = 2.5 / Math.max(sc.x, sc.y, sc.z);
      const g0 = m.geometry.index ? m.geometry.toNonIndexed() : m.geometry.clone();
      // atributos NORMALIZADOS (cor de vértice em 8/16 bits) viram float de verdade antes: o Tessellate copia o número cru (65535 → branco estourado)
      for (const [nome, a] of Object.entries(g0.attributes)) if (a.normalized) { const f = new Float32Array(a.count * a.itemSize); for (let i = 0; i < a.count; i++) for (let k = 0; k < a.itemSize; k++) f[i * a.itemSize + k] = a.getComponent(i, k); g0.setAttribute(nome, new THREE.BufferAttribute(f, a.itemSize)); }   // getComponent já devolve 0–1
      m.geometry = new TessellateModifier(lim, 8).modify(g0); });
    const ped = RU.fraturar(p.g, filtro, { cena, celula: o.celula ?? 2.8 });
    RU.desabar(ped, 12, { t0: 0, dir: [sx * .8, sz * .8], forca: 2.2, chao: 0, atrasoAlt: .01 });
    cacos.push(...ped);
    RU.queimar(p.g, o.queima ?? .45, '#221e1a'); ped.forEach(q => RU.queimar(q.malha, .5, '#221e1a'));
    if (o.entulho !== false) RU.entulho(cena, [cx + sx * lx * .55, 0, cz + sz * lz * .55], { raio: Math.min(9, Math.max(lx, lz) * .45), n: 90, esc: 1.6, alt: 1.2, semente: Math.floor(R() * 999) }); }
  return { cacos, n: sel.length };
}
