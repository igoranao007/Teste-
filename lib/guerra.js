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
    vento: p.vento ?? [(o.vento ?? [2, .6])[0] * .35, (o.vento ?? [2, .6])[1] * .35], cor: p.corFumaca ?? o.corFumaca ?? '#2e2b28', opac: p.opac ?? o.opac ?? .5, embaixo: '#a0481a', semente: i * 7 + (o.semente ?? 0), t0: p.t0, vel: p.velFumaca }));
  const v = new THREE.Vector3();
  const atualizar = (t, cam, extras = []) => { fogo.atualizar(t); fum.forEach(f => f.atualizar(t));
    // luz: as 6 fogueiras mais perto da câmera iluminam as fachadas, tremendo cada uma no seu ritmo
    const perto = cam ? pontos.map((p, i) => [p, i, v.set(...p.pos).distanceToSquared(cam.position)]).sort((a, b) => a[2] - b[2]).slice(0, 6) : pontos.slice(0, 6).map((p, i) => [p, i]);
    P.fogoLuz([...extras.slice(0, 6), ...perto.map(([p, i]) => { const tr = .72 + .18 * Math.sin(t * (11 + i) + i * 2.1) * Math.sin(t * (4.3 + i * .7)) + .1 * Math.sin(t * (29 + i * 3));
      return { pos: [p.pos[0], p.pos[1] + (p.tam ?? 3) * .6, p.pos[2]], cor: p.cor ?? '#ff6a1e', raio: p.raio ?? (p.tam ?? 3) * 6, int: (p.int ?? 1.4) * tr * (p.t0 != null ? Math.min(1, Math.max(0, (t - p.t0) * 1.5)) : 1) }; })].slice(0, 6)); };
  return { atualizar };
}

export function arrasar(C, cena, o = {}) {
  const R = P.rng(o.semente ?? 13), sel = C.pecas.filter(p => o.filtro(p)), cacos = [], anim = [];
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
    const dir = o.dir ?? [sx * .8, sz * .8], dsb = { dir, forca: o.forca ?? 2.2, chao: 0, atrasoAlt: .01 };
    cacos.push(...ped);
    let ent = null; if (o.entulho !== false) ent = RU.entulho(cena, [cx + dir[0] / .8 * lx * .55, 0, cz + dir[1] / .8 * lz * .55], { raio: Math.min(9, Math.max(lx, lz) * .45), n: 90, esc: 1.6, alt: 1.2, semente: Math.floor(R() * 999) });
    // com o.t0 o desabamento ACONTECE em cena (o prédio fica inteiro até t0; a queima e o entulho vêm depois do impacto)
    if (o.t0 != null) { const t0 = o.t0 + anim.length * (o.passo ?? 0), L = Math.max(lx, lz);
      // POEIRA do desabamento: uma nuvem clara que estoura onde o prédio quebrou e outra que rola no chão onde o entulho cai
      const po = o.poeira === false ? [] : [poeiraDesabe(cena, { centro: [cx, 0, cz], lx, lz, ycut, topo: bb.max.y, dir, t0, semente: Math.floor(R() * 99) })];
      anim.push({ ped, dsb, p, ent, t0, po }); }
    else { RU.desabar(ped, 12, { t0: 0, ...dsb }); RU.queimar(p.g, o.queima ?? .45, '#221e1a'); ped.forEach(q => RU.queimar(q.malha, .5, '#221e1a')); } }
  const atualizar = t => { for (const a of anim) { RU.desabar(a.ped, t, { t0: a.t0, ...a.dsb }); const k = Math.min(1, Math.max(0, (t - a.t0) / 3));
    if (a.k !== k) { RU.queimar(a.p.g, (o.queima ?? .45) * k, '#221e1a'); a.ped.forEach(q => RU.queimar(q.malha, .5 * k, '#221e1a')); a.k = k; }
    if (a.ent) a.ent.visible = t > a.t0 + 1.2; a.po?.forEach(f => f.atualizar(t)); } };
  return { cacos, n: sel.length, atualizar };
}

// POEIRA DE DESABAMENTO: o que se vê num prédio caindo de verdade é a NUVEM, não os pedaços. Três partes:
//  1) estouro no ponto da quebra (nuvem densa que engole os cacos no ar), 2) cortina que desce junto com o topo,
//  3) onda de poeira que bate no chão e ROLA pela rua (rasteira, larga, rápida no começo e depois parada no ar).
export function poeiraDesabe(cena, o) {
  const L = Math.max(o.lx, o.lz), cx = o.centro[0] + (o.dir?.[0] ?? 0) / .8 * o.lx * .45, cz = o.centro[2] + (o.dir?.[1] ?? 0) / .8 * o.lz * .45, H = o.topo - o.ycut, dir = o.dir ?? [0, 0], t0 = o.t0, sem = o.semente ?? 0, sp = [];
  const cor = new THREE.Color(o.cor ?? '#9a9082');
  const novo = (tipo, i) => { const m = new THREE.SpriteMaterial({ map: bolaTex(), transparent: true, depthWrite: false, color: cor.clone() }); const s = new THREE.Sprite(m); s.visible = false; s.renderOrder = 3; cena.add(s);
    const h = k => _hash(sem * 97 + i * 13.7 + k * 3.1 + tipo * 51); sp.push({ s, tipo, a: h(1), b: h(2), c: h(3), d: h(4) }); };
  for (let i = 0; i < 26; i++) novo(0, i); for (let i = 0; i < 32; i++) novo(1, i); for (let i = 0; i < 34; i++) novo(2, i);
  const atualizar = t => { const u0 = t - t0;
    for (const p of sp) { const { s, tipo, a, b, c, d } = p;
      const nasce = tipo === 0 ? a * .35 : tipo === 1 ? .2 + a * .9 : .9 + a * 1.1, u = u0 - nasce;
      s.visible = u >= 0; if (!s.visible) continue;
      let x, y, z, tam, op;
      const e = 1 - Math.exp(-u * 1.6);
      if (tipo === 0) { // estouro na quebra
        x = cx + (b - .5) * o.lx * .9 + (b - .5) * L * .9 * e + dir[0] * L * .4 * e; z = cz + (c - .5) * o.lz * .9 + (c - .5) * L * .9 * e + dir[1] * L * .4 * e;
        y = o.ycut + d * H * .8 + u * .6; tam = L * (.35 + .9 * e) * (.8 + d * .5); op = .92 * Math.min(1, u * 6) * Math.max(0, 1 - Math.max(0, u - 5) * .12); }
      else if (tipo === 1) { // cortina descendo com o topo, da quebra ao chão
        const qu = Math.min(1, u / 2.2); x = cx + (b - .5) * o.lx + dir[0] * L * .5 * qu * (.5 + c); z = cz + (c - .5) * o.lz + dir[1] * L * .5 * qu * (.5 + b);
        y = Math.max(2, (o.ycut + H * .5) * (1 - qu * qu) * (.7 + d * .5)) + u * .3; tam = L * (.4 + .6 * e) * (.8 + d * .6); op = .85 * Math.min(1, u * 5) * Math.max(0, 1 - Math.max(0, u - 6) * .1); }
      else { // onda no chão: sai do pé do prédio pros lados e pra rua (mais pra onde o topo caiu)
        const ang = b * Math.PI * 2, R = L * (.4 + (1.1 + c * .9) * (1 - Math.exp(-u * .9))), viés = 1.8 * (1 - Math.exp(-u * .9));
        x = cx + Math.cos(ang) * R + dir[0] / .8 * L * viés * (.4 + c); z = cz + Math.sin(ang) * R + dir[1] / .8 * L * viés * (.4 + c);
        y = 1.2 + d * 3 + u * .5 * (.5 + c); tam = (5 + L * .35) * (.7 + 1.1 * e) * (.8 + d * .5); op = .8 * Math.min(1, u * 4) * Math.max(0, 1 - Math.max(0, u - 6) * .1); }
      s.position.set(x, y, z); s.scale.set(tam, tam * (tipo === 2 ? .75 : 1), 1); s.material.opacity = Math.max(0, op);
      const k = .8 + .3 * a; s.material.color.copy(cor).multiplyScalar(k); } };
  return { atualizar };
}
// ═══ ATAQUE (revisão V5, Diretiva §6): a cadeia AMEAÇA → PROJÉTIL → IMPACTO → EXPLOSÃO → DANO → CONSEQUÊNCIA, tudo em função de t.
// EXPLOSÕES: [{ pos:[x,y,z], t0, tam }] → clarão (luz forte e curta nas fachadas), bola de fogo que vira fumaça, anel de poeira no chão,
//   fragmentos voando em parábola, e a fumaça que FICA depois. atualizar(t) devolve as luzes ativas (pra somar às dos focos).
const _hash = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
let _bola = null;
const bolaTex = () => _bola ?? (_bola = (() => { const c = document.createElement('canvas'); c.width = c.height = 32; const x = c.getContext('2d'), g = x.createRadialGradient(16, 16, 0, 16, 16, 16);
  g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.5, 'rgba(255,255,255,.6)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 32, 32); const t = new THREE.CanvasTexture(c); return t; })());
export function explosoes(cena, lista) {
  const itens = lista.map((e, k) => { const T = e.tam ?? 6, sp = [], frag = [];
    // bola de fogo e fumaça: 14 sprites que nascem do centro, sobem e escurecem
    for (let i = 0; i < 14; i++) { const m = new THREE.SpriteMaterial({ map: bolaTex(), transparent: true, depthWrite: false, color: new THREE.Color('#ffd080') }); const s = new THREE.Sprite(m); s.visible = false; cena.add(s);
      sp.push({ s, dir: new THREE.Vector3(_hash(k * 31 + i) - .5, .35 + _hash(k * 17 + i) * .9, _hash(k * 7 + i * 3) - .5).normalize(), v: .6 + _hash(i * 13 + k) * .9, r: _hash(i * 5 + k * 3) }); }
    // fragmentos: caixinhas escuras em parábola, que param no chão
    const fm = P.mat({ cor: e.corFrag ?? '#4a443e' });
    for (let i = 0; i < (e.frag ?? 26); i++) { const b = P.caixa(.15 + _hash(i * 9 + k) * .35, .12 + _hash(i * 3) * .25, .15 + _hash(i * 7) * .3, fm); b.visible = false; cena.add(b);
      const a = _hash(i * 11 + k * 2) * Math.PI * 2, el = .3 + _hash(i * 19 + k) * .9, vel = T * (1.2 + _hash(i * 23) * 1.6);
      frag.push({ b, vx: Math.cos(a) * Math.cos(el) * vel, vy: Math.sin(el) * vel * 1.1, vz: Math.sin(a) * Math.cos(el) * vel, giro: _hash(i) * 9 }); }
    // anel de poeira no chão
    const poeira = []; for (let i = 0; i < 10; i++) { const m = new THREE.SpriteMaterial({ map: bolaTex(), transparent: true, depthWrite: false, color: new THREE.Color(e.corPoeira ?? '#8a7e6e') }); const s = new THREE.Sprite(m); s.visible = false; cena.add(s); poeira.push({ s, a: i / 10 * Math.PI * 2 + _hash(i + k) }); }
    return { e, T, sp, frag, poeira }; });
  const atualizar = t => { const luzes = [];
    for (const { e, T, sp, frag, poeira } of itens) { const u = t - e.t0, [x0, y0, z0] = e.pos;
      const vis = u >= 0; sp.forEach(o => o.s.visible = vis); frag.forEach(o => o.b.visible = vis); poeira.forEach(o => o.s.visible = vis && u < 6);
      if (!vis) continue;
      // CLARÃO: luz muito forte e laranja-branca que cai em ~0,5 s
      if (u < 1.2) luzes.push({ pos: [x0, y0 + T * .4, z0], cor: '#ffc070', raio: T * 9, int: 6 * Math.exp(-u * 5) + .8 * Math.exp(-u * 1.5) });
      for (const o of sp) { const k = Math.min(1, u / (2.2 + o.r)), d = T * (.25 + 1.1 * (1 - Math.exp(-u * 3)) * o.v), sobe = u * (1.2 + o.r);
        o.s.position.set(x0 + o.dir.x * d, y0 + o.dir.y * d + sobe, z0 + o.dir.z * d); const tam = T * (.5 + 1.2 * (1 - Math.exp(-u * 2.5))) * (.7 + o.r * .5); o.s.scale.set(tam, tam, 1);
        const fogo = Math.exp(-u * 2.2); o.s.material.color.setRGB(.18 + .9 * fogo, .16 + .55 * fogo * fogo, .14 + .25 * fogo * fogo * fogo);
        o.s.material.opacity = Math.min(1, u * 12) * (u < 4 ? .95 : Math.max(0, .95 - (u - 4) * .12)); }
      for (const o of frag) { const tc = (o.vy + Math.sqrt(o.vy * o.vy + 2 * 9.8 * Math.max(.05, y0))) / 9.8, uu = Math.min(u, tc);
        o.b.position.set(x0 + o.vx * uu * .6, Math.max(.08, y0 + o.vy * uu - 4.9 * uu * uu), z0 + o.vz * uu * .6); o.b.rotation.set(o.giro * uu, o.giro * uu * .7, 0); }
      for (const o of poeira) { const d = T * (.4 + 1.6 * (1 - Math.exp(-u * 1.8))); o.s.position.set(x0 + Math.cos(o.a) * d, .8 + u * .3, z0 + Math.sin(o.a) * d); const tam = T * (.8 + u * .5); o.s.scale.set(tam, tam * .6, 1);
        o.s.material.opacity = Math.max(0, .5 * Math.min(1, u * 4) - u * .09); } }
    return luzes; };
  return { atualizar };
}
// MÍSSEIS / PROJÉTEIS: [{ de:[x,y,z], para:[x,y,z], t0, t1, arco }] → cabeça brilhante + RASTRO de fumaça que fica no céu e se desfaz devagar.
// O impacto é o 'para' em t1 (a explosão vai em explosoes() com t0 = t1).
export function misseis(cena, lista) {
  const itens = lista.map((m, k) => { const cab = new THREE.Sprite(new THREE.SpriteMaterial({ map: bolaTex(), color: new THREE.Color(m.cor ?? '#fff0c0'), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); cena.add(cab);
    const N = m.rastro ?? 110, rastro = []; for (let i = 0; i < N; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: bolaTex(), color: new THREE.Color('#bcb6ae'), transparent: true, depthWrite: false })); cena.add(s); rastro.push(s); }
    const a = new THREE.Vector3(...m.de), b = new THREE.Vector3(...m.para), arco = m.arco ?? .15;
    const em = u => { const p = a.clone().lerp(b, u); p.y += Math.sin(u * Math.PI) * a.distanceTo(b) * arco; return p; };
    return { m, cab, rastro, em, N }; });
  const atualizar = t => { const luzes = [];
    for (const { m, cab, rastro, em, N } of itens) { const u = (t - m.t0) / (m.t1 - m.t0);
      cab.visible = u >= 0 && u <= 1; if (cab.visible) { cab.position.copy(em(u)); const tam = m.tamCab ?? 2.2; cab.scale.set(tam, tam, 1); luzes.push({ pos: cab.position.toArray(), cor: '#ffd8a0', raio: 25, int: 1.2 }); }
      rastro.forEach((s, i) => { const ui = i / N, nasce = m.t0 + ui * (m.t1 - m.t0), idade = t - nasce; s.visible = idade >= 0 && u >= ui;
        if (!s.visible) return; const p = em(ui); s.position.set(p.x + Math.sin(i * 1.7 + idade * .5) * idade * .25, p.y + idade * .35, p.z); const tam = (m.tamRastro ?? 3) + idade * 2; s.scale.set(tam, tam, 1);
        s.material.opacity = Math.max(0, .55 - idade * .045); }); }
    return luzes; };
  return { atualizar };
}
