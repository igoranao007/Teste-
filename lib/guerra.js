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
  const fogo = RU.chamas(cena, pontos.map(p => ({ pos: p.pos, tam: p.tam ?? 3, t0: p.t0 })), { porPonto: o.porPonto ?? (RU.FOGO.real ? 3 : 5) });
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
    if (h < (o.minAlt ?? 5)) continue;
    // o.pular: prédios que ficam de pé, mas consomem os MESMOS sorteios — assim os outros caem exatamente como antes (continuidade com a versão anterior)
    if (o.pular?.has(p)) { R(); R(); R(); R(); if (o.entulho !== false) R(); continue; }
    // corte inclinado: o topo de um lado caiu (o quanto, varia de prédio pra prédio)
    const frac = P.lerp(o.de ?? .35, o.ate ?? .8, R()), ycut = bb.min.y + h * frac, sx = R() < .5 ? -1 : 1, sz = R() < .5 ? -1 : 1, k = P.lerp(o.inclina?.[0] ?? .3, o.inclina?.[1] ?? .9, R());   // o.inclina: o quanto um canto fica mais alto que o outro
    const lx = Math.max(1, bb.max.x - bb.min.x), lz = Math.max(1, bb.max.z - bb.min.z);
    const filtro = c => c.y > ycut + ((c.x - cx) / lx * sx + (c.z - cz) / lz * sz) * h * k + h * (o.ruido ?? .09) * (Math.sin(c.x * .9 + c.z * .4) + Math.sin(c.z * 1.3 - c.x * .5));   // corte irregular, não uma rampa lisa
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
      const po = o.poeira === false ? [] : [poeiraDesabe(cena, { centro: [cx, 0, cz], lx, lz, ycut, topo: bb.max.y, dir, t0, semente: Math.floor(R() * 99), cor: o.corPoeira })];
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
const _fogo = [];
const fogoTex = v => _fogo[v] ?? (_fogo[v] = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d');
  for (let i = 0; i < 9; i++) { const a = _hash(v * 97 + i) * 6.28, d = i ? 6 + _hash(v * 13 + i * 7) * 14 : 0, cx = 32 + Math.cos(a) * d, cy = 32 + Math.sin(a) * d, r = i ? 9 + _hash(v * 5 + i * 3) * 9 : 18;
    const g = x.createRadialGradient(cx, cy, 0, cx, cy, r); g.addColorStop(0, 'rgba(255,255,255,.95)'); g.addColorStop(.6, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); }
  return new THREE.CanvasTexture(c); })());
export function explosoes(cena, lista) {
  const itens = lista.map((e, k) => { const T = e.tam ?? 6, sp = [], frag = [];
    // bola de fogo e fumaça: 22 sprites IRREGULARES (textura de bolhas) que nascem do centro, sobem e escurecem — o miolo amarelo-branco,
    // a borda vermelho-laranja que vira fumaça preta antes (V5: antes era um disco laranja liso e uniforme)
    for (let i = 0; i < 22; i++) { const m = new THREE.SpriteMaterial({ map: fogoTex(i % 3), transparent: true, depthWrite: false, color: new THREE.Color('#ffd080'), rotation: _hash(i * 41 + k) * 6.28 }); const s = new THREE.Sprite(m); s.visible = false; cena.add(s);
      const h = i < 6 ? .75 + _hash(i * 3 + k) * .25 : _hash(i * 29 + k * 5) * .6;
      sp.push({ s, h, dir: new THREE.Vector3(_hash(k * 31 + i) - .5, .35 + _hash(k * 17 + i) * .9, _hash(k * 7 + i * 3) - .5).normalize(), v: (i < 6 ? .25 : .6) + _hash(i * 13 + k) * .9, r: _hash(i * 5 + k * 3) }); }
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
      for (const o of sp) { const d = T * (.25 + 1.1 * (1 - Math.exp(-u * 3)) * o.v), sobe = u * (1.2 + o.r);
        o.s.position.set(x0 + o.dir.x * d, y0 + o.dir.y * d + sobe, z0 + o.dir.z * d); const tam = T * (.35 + 1.1 * (1 - Math.exp(-u * 2.5))) * (.55 + o.r * .6) * (1 - o.h * .35); o.s.scale.set(tam, tam, 1);
        o.s.material.rotation += .004 * (o.r - .5);
        const fogo = Math.exp(-u * (1.4 + 2.6 * (1 - o.h)) / (e.arde ?? 1)), fr = [.95 + .05 * o.h, .38 + .55 * o.h, .1 + .5 * o.h * o.h], fm_ = e.corFumaca ?? [.16, .15, .14], fu = [fm_[0] + o.r * .05, fm_[1] + o.r * .04, fm_[2] + o.r * .03];
        o.s.material.color.setRGB(fu[0] + (fr[0] - fu[0]) * fogo, fu[1] + (fr[1] - fu[1]) * fogo, fu[2] + (fr[2] - fu[2]) * fogo);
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
  const itens = lista.map((m, k) => { const cab = new THREE.Sprite(new THREE.SpriteMaterial({ map: bolaTex(), color: new THREE.Color(m.cor ?? '#fff0c0'), transparent: true, depthWrite: false, blending: m.cabNormal ? THREE.NormalBlending : THREE.AdditiveBlending })); cena.add(cab);
    const N = m.rastro ?? 110, rastro = []; for (let i = 0; i < N; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: bolaTex(), color: new THREE.Color(m.corRastro ?? '#bcb6ae'), transparent: true, depthWrite: false })); cena.add(s); rastro.push(s); }
    const a = new THREE.Vector3(...m.de), b = new THREE.Vector3(...m.para), arco = m.arco ?? .15;
    const em = u => { const p = a.clone().lerp(b, u); p.y += Math.sin(u * Math.PI) * a.distanceTo(b) * arco; return p; };
    return { m, cab, rastro, em, N }; });
  const atualizar = t => { const luzes = [];
    for (const { m, cab, rastro, em, N } of itens) { const u = (t - m.t0) / (m.t1 - m.t0);
      cab.visible = u >= 0 && u <= 1; if (cab.visible) { cab.position.copy(em(u)); const tam = m.tamCab ?? 2.2; cab.scale.set(tam, tam, 1); luzes.push({ pos: cab.position.toArray(), cor: '#ffd8a0', raio: 25, int: 1.2 }); }
      rastro.forEach((s, i) => { const ui = i / N, nasce = m.t0 + ui * (m.t1 - m.t0), idade = t - nasce; s.visible = idade >= 0 && u >= ui;
        if (!s.visible) return; const p = em(ui); s.position.set(p.x + Math.sin(i * 1.7 + idade * .5) * idade * .25, p.y + idade * .35, p.z); const tam = (m.tamRastro ?? 3) + idade * (m.cresce ?? 2); s.scale.set(tam, tam, 1);
        s.material.opacity = Math.max(0, .55 - idade * (m.some ?? .045)); }); }   // some: quão rápido o rastro se desfaz (míssil antitanque: rápido)
    return luzes; };
  return { atualizar };
}

// ═══ TANQUE (revisão V5, Diretiva §6.2: batalha REAL — o tanque avança, a torre gira, dispara com clarão e recuo, o alvo é atingido).
// g: o glb do Bifary (MBT, frente = +z local; nós Chassis, Turret, Gun, Wheel_*). o:
//   rota: [[x,z], ...]  ·  mov: [{ t0, t1, s0, s1 }] trechos de deslocamento (fora deles parado; acelera e freia suave)
//   mira: [{ t, alvo:[x,y,z] }] a torre gira (25°/s no máximo) até apontar pro alvo a partir de t
//   tiros: [{ t, alvo:[x,y,z], vel }] disparo: clarão na boca, fumaça, recuo do cano, o casco balança, poeira no chão em volta e o
//   TRAÇANTE que voa até o alvo; o impacto é em t + distância/vel (a cena põe a explosão e o dano nesse instante: impacto(i)).
export function tanque(cena, g, o) {
  const no = n => g.getObjectByName(n), torre = no('Turret'), cano = no('Gun'), chassi = no('Chassis');
  const rodas = []; g.traverse(n => { if (/^Wheel_/.test(n.name)) rodas.push({ n, r: /^Wheel_W/.test(n.name) ? .47 : .8 }); });
  const cano0 = cano.position.clone(), chassi0 = chassi.position.clone();
  // ponta do cano: o fim da malha do canhão em +z (espaço do nó Gun)
  const bbG = new THREE.Box3(); cano.updateMatrixWorld(true); const inv = cano.matrixWorld.clone().invert();
  cano.traverse(m => { if (m.isMesh) { m.geometry.computeBoundingBox(); bbG.union(m.geometry.boundingBox.clone().applyMatrix4(inv.clone().multiply(m.matrixWorld))); } });
  const boca = new THREE.Vector3(0, (bbG.min.y + bbG.max.y) / 2, bbG.max.z + .1);
  // trilho da rota (comprimento de arco)
  const pts = o.rota.map(([x, z]) => new THREE.Vector2(x, z)), acum = [0]; for (let i = 1; i < pts.length; i++) acum.push(acum[i - 1] + pts[i].distanceTo(pts[i - 1]));
  const em = s => { s = Math.max(0, Math.min(acum.at(-1), s)); let i = 1; while (i < pts.length - 1 && acum[i] < s) i++; const a = pts[i - 1], b = pts[i], u = (s - acum[i - 1]) / Math.max(1e-6, acum[i] - acum[i - 1]);
    return { x: a.x + (b.x - a.x) * u, z: a.y + (b.y - a.y) * u, ang: Math.atan2(b.x - a.x, b.y - a.y) }; };
  const sDe = t => { let s = o.mov[0].s0; for (const m of o.mov) { if (t <= m.t0) break; const u = Math.min(1, (t - m.t0) / (m.t1 - m.t0)); s = m.s0 + (m.s1 - m.s0) * (u * u * (3 - 2 * u)); } return s; };
  // efeitos do disparo
  const spr = (cor, add) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: bolaTex(), color: new THREE.Color(cor), transparent: true, depthWrite: false, blending: add ? THREE.AdditiveBlending : THREE.NormalBlending })); s.visible = false; cena.add(s); return s; };
  const T = (o.tiros ?? []).map((tr, k) => { const flash = spr('#fff4c8', false), fum = Array.from({ length: 12 }, () => spr('#8a8680')), po = Array.from({ length: 10 }, () => spr('#9a907e'));
    const tra = new THREE.Mesh(new THREE.CylinderGeometry(.35, .2, 1, 5).rotateX(Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#ffe8b0', fog: false })); tra.visible = false; cena.add(tra);   // sprites/malhas ADITIVAS somem no pipeline PS1 (teste 3/12): opaco e claro
    const cabT = spr('#fff0c0', false); return { ...tr, k, flash, fum, po, tra, cabT, de: null, t1: null }; });
  const yawAlvo = (t, x, z, ang) => { let alvo = null; for (const m of o.mira ?? []) if (t >= m.t) alvo = m.alvo; if (!alvo) return 0; let y = Math.atan2(alvo[0] - x, alvo[2] - z) - ang; return Math.atan2(Math.sin(y), Math.cos(y)); };
  // a torre gira com velocidade limitada: integra de 0 até t em passos (determinístico: o quadro t não depende dos anteriores)
  const yawEm = t => { let y = 0; const dt = 1 / 30; for (let u = 0; u <= t; u += dt) { const p = em(sDe(u)), alvo = yawAlvo(u, p.x, p.z, p.ang); let d = alvo - y; d = Math.atan2(Math.sin(d), Math.cos(d)); y += Math.max(-dt * (o.giroTorre ?? .45), Math.min(dt * (o.giroTorre ?? .45), d)); } return y; };
  const tmp = new THREE.Vector3();
  // V5: POEIRA DAS ESTEIRAS — enquanto anda, solta um bolo de poeira atrás de cada esteira a cada 0,1 s (proporcional à velocidade);
  // cada bolo cresce, sobe devagar e some em ~2,4 s. Determinístico: o bolo i do quadro t foi solto no instante te = (⌊t/0,1⌋ − i)·0,1.
  const DT_P = .1, NP = 24, poe = Array.from({ length: NP * 2 }, () => spr(o.corPoeira ?? '#8a8070'));
  const esteiras = t => { for (let i = 0; i < NP; i++) for (const lado of [-1, 1]) { const f = poe[i * 2 + (lado > 0 ? 1 : 0)], te = (Math.floor(t / DT_P) - i) * DT_P, u = t - te;
      const v = (sDe(te + .05) - sDe(te - .05)) / .1; f.visible = te >= 0 && v > .6 && u < NP * DT_P; if (!f.visible) continue;
      const pp = em(sDe(te)), ca = Math.cos(pp.ang), sa = Math.sin(pp.ang), h = _hash(i * 3.7 + lado + Math.floor(t / DT_P) * 0), j = _hash(te * 13.1 + lado);
      f.position.set(pp.x - sa * 3.6 + ca * lado * 1.6 + (j - .5) * .8, .5 + u * .35, pp.z - ca * 3.6 - sa * lado * 1.6 + (_hash(te * 7.7) - .5) * .8);
      const sc = (1.2 + u * 1.6) * (.8 + j * .4); f.scale.set(sc, sc * .7, 1); f.material.opacity = Math.min(.5, v * .08) * Math.min(1, u * 6) * Math.max(0, 1 - u / (NP * DT_P)); } };
  const atualizar = t => { const s = sDe(t), p = em(s); g.position.set(p.x, o.y ?? 0, p.z); g.rotation.y = p.ang; esteiras(t);
    for (const r of rodas) r.n.rotation.x = s / r.r;
    torre.rotation.y = yawEm(t); const luzes = [];
    // recuo e balanço: o último tiro disparado
    let rec = 0, bal = 0; for (const tr of T) { const u = t - tr.t; if (u >= 0 && u < 1.2) { rec = Math.max(rec, u < .06 ? u / .06 : Math.exp(-(u - .06) * 5)); bal = Math.sin(u * 14) * Math.exp(-u * 4) * .02; } }
    cano.position.copy(cano0).add(new THREE.Vector3(0, 0, -.55 * rec)); chassi.position.copy(chassi0); chassi.rotation.x = -bal;
    g.updateMatrixWorld(true);
    for (const tr of T) { const u = t - tr.t, vis = u >= 0;
      // a boca e a direção NO INSTANTE do tiro (o projétil não acompanha a torre depois)
      if (vis && !tr.de) { /* calculado na 1ª vez que t passa do tiro, mas pra ser determinístico calcula com o estado em tr.t */ }
      const st = (() => { const keep = [g.position.clone(), g.rotation.y, torre.rotation.y, cano.position.clone()];
        const pp = em(sDe(tr.t)); g.position.set(pp.x, o.y ?? 0, pp.z); g.rotation.y = pp.ang; torre.rotation.y = yawEm(tr.t); cano.position.copy(cano0); g.updateMatrixWorld(true);
        const b = cano.localToWorld(boca.clone()); g.position.copy(keep[0]); g.rotation.y = keep[1]; torre.rotation.y = keep[2]; cano.position.copy(keep[3]); g.updateMatrixWorld(true); return b; });
      if (!tr.de) { tr.de = st(); const d = tr.de.distanceTo(new THREE.Vector3(...tr.alvo)); tr.t1 = tr.t + d / (tr.vel ?? 600); }
      const de = tr.de, alvo = new THREE.Vector3(...tr.alvo), dir = alvo.clone().sub(de).normalize();
      // clarão na boca
      tr.flash.visible = vis && u < .18; if (tr.flash.visible) { const k = 1 - u / .18; tr.flash.position.copy(de).addScaledVector(dir, 1.2); tr.flash.scale.setScalar(7 * (.6 + k)); tr.flash.material.opacity = k; luzes.push({ pos: de.toArray(), cor: '#ffd080', raio: 30, int: 5 * k }); }
      // fumaça na boca (sai pra frente e abre) e poeira no chão em volta do tanque (o sopro do disparo)
      tr.fum.forEach((f, i) => { const h = _hash(i * 7.3 + tr.k), e = 1 - Math.exp(-u * 3); f.visible = vis && u < 7; if (!f.visible) return;
        f.position.copy(de).addScaledVector(dir, (1 + 5 * h) * e).add(tmp.set((_hash(i * 3.1) - .5) * 3 * e, u * .4 + (_hash(i * 5.7) - .2) * 1.5 * e, (_hash(i * 9.9) - .5) * 3 * e));
        const sc = 1.5 + 4 * e * (.6 + h); f.scale.set(sc, sc, 1); f.material.opacity = Math.max(0, .75 * Math.min(1, Math.max(0, (u - .1) * 8)) - u * .11); });   // a fumaça só depois do clarão (senão tapa o fogo da boca)
      tr.po.forEach((f, i) => { const a = i / 10 * Math.PI * 2, e = 1 - Math.exp(-u * 2.5); f.visible = vis && u < 6; if (!f.visible) return;
        f.position.set(g.position.x + Math.cos(a) * (2.5 + 6 * e), .9 + u * .2, g.position.z + Math.sin(a) * (2.5 + 6 * e)); const sc = 2.5 + 4 * e; f.scale.set(sc, sc * .6, 1); f.material.opacity = Math.max(0, .55 * Math.min(1, u * 10) - u * .1); });
      // traçante: um risco brilhante de 6 m voando até o alvo
      tr.tra.visible = vis && t < tr.t1; if (tr.tra.visible) { const k = (t - tr.t) / (tr.t1 - tr.t), L = Math.min(tr.risco ?? 10, de.distanceTo(alvo) * k); tr.tra.position.copy(de).lerp(alvo, k).addScaledVector(dir, -L / 2); tr.tra.scale.set(1, 1, Math.max(.1, L)); tr.tra.lookAt(alvo); luzes.push({ pos: tr.tra.position.toArray(), cor: '#ffc070', raio: 12, int: 1 }); }
      tr.cabT.visible = tr.tra.visible; if (tr.cabT.visible) { tr.cabT.position.copy(de).lerp(alvo, (t - tr.t) / (tr.t1 - tr.t)); tr.cabT.scale.setScalar(2.4); } }   // a cabeça do projétil: um ponto de luz que se vê de longe
    return luzes; };
  atualizar(0);
  return { atualizar, impacto: i => T[i].t1, T, g, torre, cano, boca: () => cano.localToWorld(boca.clone()) };
}

// ═══ FUZILARIA (V5, batalha de Cruz Formosa): rajadas de fuzil com TRAÇANTE. lista: [{ de: t → [x,y,z] (a boca da arma, pode mudar),
//   para: [x,y,z], t0, t1, cad (tiros/s), vel (m/s), disp (espalhamento no alvo, m), semente }]. Cada tiro: clarão de 2 quadros na boca
//   e um risco claro que voa até o alvo. Tudo função de t (o quadro não depende dos anteriores).
export function fuzilaria(cena, lista) {
  const geo = new THREE.CylinderGeometry(.09, .06, 1, 4).rotateX(Math.PI / 2), mat = new THREE.MeshBasicMaterial({ color: '#fff0b8', fog: false });
  const armas = lista.map((a, k) => { const vel = a.vel ?? 380, n = Math.ceil((a.cad ?? 4) * 1.2) + 3, tr = [], fl = [];
    for (let i = 0; i < n; i++) { const m = new THREE.Mesh(geo, mat); m.visible = false; cena.add(m); tr.push(m);
      const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: bolaTex(), color: new THREE.Color('#ffe8a0'), transparent: true, depthWrite: false })); s.visible = false; cena.add(s); fl.push(s); }
    // os instantes dos tiros: cadência com rajadas (3–6 tiros, pausa) e um pouco de irregularidade
    const tiros = []; let t = a.t0, i = 0; while (t < a.t1) { const raj = 3 + Math.floor(_hash(k * 13 + i) * 4); for (let j = 0; j < raj && t < a.t1; j++) { tiros.push(t); t += 1 / (a.cad ?? 4) * (.8 + .4 * _hash(k * 7 + i * 3 + j)); } t += .35 + _hash(k + i * 5) * .7; i++; }
    return { a, vel, tr, fl, tiros, k }; });
  const p0 = new THREE.Vector3(), p1 = new THREE.Vector3(), d = new THREE.Vector3();
  const atualizar = t => { for (const { a, vel, tr, fl, tiros, k } of armas) { let u = 0;
    tr.forEach(m => m.visible = false); fl.forEach(s => s.visible = false);
    for (let j = 0; j < tiros.length; j++) { const ts = tiros[j]; if (ts > t) break; const de = typeof a.de === 'function' ? a.de(ts) : a.de; if (!de) continue; p0.set(...de);
      const D = a.disp ?? 2.5; p1.set(a.para[0] + (_hash(k * 31 + j) - .5) * D, a.para[1] + (_hash(k * 17 + j * 3) - .5) * D * .4, a.para[2] + (_hash(k * 5 + j * 7) - .5) * D);
      const L = p0.distanceTo(p1), dt = t - ts, voo = L / vel; if (dt > voo) continue;
      const m = tr[u], s = fl[u]; u++; if (!m) break;
      if (dt < 1 / 30 * 1.5) { s.visible = true; s.position.copy(p0); s.scale.setScalar(.9); s.material.opacity = .95; }
      const k2 = dt / voo, comp = Math.min(3, L * k2); if (L * k2 < (a.apos ?? 9)) continue;   // o traçante só acende a uns metros da boca (como o de verdade): sem 'tábua' perto da câmera
      d.copy(p1).sub(p0).normalize(); m.visible = true; m.position.copy(p0).addScaledVector(d, L * k2 - comp / 2); m.scale.set(1, 1, Math.max(.2, comp)); m.lookAt(p1); } } };
  return { atualizar };
}

// ═══ CARCAÇA (V5, pedido do diretor 3/12: "os carros precisam estar destruídos, bem destruídos"): o carro vira sucata de guerra —
//   lataria AMASSADA (o teto afunda, as laterais entortam, ruído por vértice), pneus arriados (afunda e entorta), queimado até o
//   preto-ferrugem, empurrado/girado pelo sopro; alguns TOMBADOS de lado ou DE CAPOTA. o: { semente, amassa (m), tomba: 0|'lado'|'capota', empurra }
// ═══ DESTROÇO (V5, pedido do diretor 3/12: "os carros parecem feitos em código — quando for destruição, troca pelo modelo todo destruído e
//   pegando fogo"): em vez de amassar a malha por código (carcaca), o carro some e no lugar entra um MODELO de carro destruído de verdade
//   (pacotes PSX do itch.io), no mesmo lugar, alinhado com o comprimento do original e do mesmo tamanho, chamuscado. Devolve { p, fogo }:
//   fogo é um ponto pronto pra GU.focos (chamas reais saindo do interior).
export const DESTROCOS = { hatch: 'atr:Psx_Junkyard_Burnt_Out_Hatchback/psx_junkyard_burnt_out_hatchback.glb', tincan: 'loth2:Vehicles/TinCan/TinCan_Destroyed.glb',
  // (o ggbot-car6, carro queimado sem teto, visto de cima parecia uma caixa: fica de fora)
  sedan: ['mat:material/modelos/itch/trailer4/gmingassets__psx-retro-vehicles-free-sample/x/PSXRetroVehicles_FreeSample/Models/GLB/Wrecks/sedan_wreck.glb', 'atr:Psx_Junkyard_Burnt_Out_Hatchback/psx_junkyard_burnt_out_hatchback.glb'] };   // (o TinCan destruído, de perto da câmera, virava um bloco escuro)
export const destrocoDe = (chave, i = 0) => /TinCan/.test(chave) ? DESTROCOS.tincan : /hatchback|Car_01/i.test(chave) ? DESTROCOS.hatch : DESTROCOS.sedan[i % 2];
export async function destroco(C, q, o = {}) {
  const g = q.g, r = g.rotation.y; g.rotation.y = 0; g.updateMatrixWorld(true); const b = new THREE.Box3().setFromObject(g); g.rotation.y = r; g.updateMatrixWorld(true);
  const s = b.getSize(new THREE.Vector3()), c = b.getCenter(new THREE.Vector3()).sub(g.position).applyAxisAngle(new THREE.Vector3(0, 1, 0), r).add(g.position);
  const p = await C.poe(o.chave ?? destrocoDe(q.chave, o.i ?? 0), { x: 0, z: 0, centro: true }); const w = p.bb.getSize(new THREE.Vector3());
  const R = P.rng(o.semente ?? 1), L = Math.max(s.x, s.z), e = L / Math.max(w.x, w.z) * (o.esc ?? 1);
  p.g.scale.setScalar(e); p.g.rotation.y = r + ((s.x > s.z) === (w.x > w.z) ? 0 : Math.PI / 2) + (R() < .5 ? Math.PI : 0) + (R() - .5) * (o.empurra ?? .3);
  p.g.position.set(c.x + (R() - .5) * (o.empurra ?? .3), 0, c.z + (R() - .5) * (o.empurra ?? .3) * 1.5);
  if (o.tomba === 'capota') { p.g.rotation.z = Math.PI; p.g.position.y = w.y * e * .95; }
  g.visible = false; const k = C.pecas.findIndex(x => x.g === g); if (k >= 0) C.pecas.splice(k, 1);
  RU.queimar(p.g, o.queima ?? .9, '#2a1a10'); p.g.updateMatrixWorld(true); p.bb.setFromObject(p.g);   // tinta queimada: some o vermelho vivo
  const fogo = { pos: [p.g.position.x, o.tomba === 'capota' ? .2 : w.y * e * .35, p.g.position.z], tam: o.tamFogo ?? 1.3 + R() * .9, alt: o.altFumaca ?? 18 + R() * 20, larg: 2.4, n: 22, opac: .4, int: 1.2, raio: 12 };
  return { p, fogo };
}

export function carcaca(g, o = {}) {
  const R = P.rng(o.semente ?? 1), amp = o.amassa ?? .38, tmp = new THREE.Vector3();
  g.updateMatrixWorld(true); const bbW = new THREE.Box3().setFromObject(g), H = bbW.max.y - bbW.min.y;
  g.traverse(m => { if (!m.isMesh) return; const sc = new THREE.Vector3(); m.getWorldScale(sc); const k = 1 / Math.max(1e-6, Math.abs(sc.y));
    const geo = m.geometry.clone(); const pos = geo.attributes.position; geo.computeBoundingBox(); const bb = geo.boundingBox, c = bb.getCenter(new THREE.Vector3()), hh = Math.max(1e-6, bb.max.y - bb.min.y);
    const s1 = R() * 9, s2 = R() * 9;
    for (let i = 0; i < pos.count; i++) { tmp.fromBufferAttribute(pos, i); const wy = tmp.clone(); m.localToWorld(wy);
      const alto = Math.max(0, (wy.y - bbW.min.y) / H - .45) / .55;                         // 0 embaixo → 1 no teto
      const n = .5 + .5 * Math.sin(wy.x * 2.3 + s1) * Math.sin(wy.z * 1.9 + s2) + .25 * Math.sin(wy.x * 7.1 + wy.z * 5.3 + s1);
      const afunda = amp * (alto * (1.2 + n) + .35 * n) * k, lado = amp * .35 * (n - .5) * k;
      tmp.y -= afunda; tmp.x += (tmp.x - c.x) * -.06 * alto + lado; tmp.z += (tmp.z - c.z) * -.04 * alto - lado * .6;
      pos.setXYZ(i, tmp.x, tmp.y, tmp.z); }
    geo.computeVertexNormals(); m.geometry = geo; });
  // cor de carro QUEIMADO de verdade: ferrugem alaranjada, cinza de cinza e preto de fuligem, por peça (a textura continua por baixo)
  const CORES = ['#6a4630', '#5a3a26', '#4a4440', '#2a2420', '#7a5236', '#3a3430'];
  let ip = 0; g.traverse(m => { if (!m.isMesh) return; for (const mt of [].concat(m.material)) { const u = mt.uniforms?.uCor; if (!u) continue; mt.userData.cor0 ??= u.value.clone(); u.value.set(CORES[Math.floor(R() * CORES.length)]); } ip++; });
  const e = o.empurra ?? .5; g.rotation.y += (R() - .5) * e; g.position.x += (R() - .5) * e * .8; g.position.z += (R() - .5) * e * 1.4;
  if (o.tomba === 'lado') { g.rotation.z += (R() < .5 ? 1 : -1) * Math.PI / 2 * .96; g.position.y += .55; }
  else if (o.tomba === 'capota') { g.rotation.z += Math.PI; g.position.y += H * .92; }
  else { g.position.y -= .14; g.rotation.z += (R() - .5) * .1; g.rotation.x += (R() - .5) * .06; }   // pneus arriados, torto
  g.updateMatrixWorld(true);
  return g;
}

// ═══ CRATERAS NA RUA (V5, pedido do diretor 3/12: "rua também, buracos e tal"): o buraco de granada no asfalto — miolo escuro com terra
//   no fundo, BORDA de placas de asfalto levantadas e tortas pra fora, marca de queimado em volta, RACHADURAS saindo do buraco e pedaços
//   espalhados. lista: [{ pos:[x,z], raio, semente }]
export function crateras(cena, lista, o = {}) {
  const asf = ['#2c2c2a', '#3a3936', '#24231f', '#46423c'], g = new THREE.Group(); cena.add(g);
  const disco = (r, cor, y, R, opac, jit = .25, n = 14) => { const geo = new THREE.CircleGeometry(r, n), p = geo.attributes.position;
    for (let i = 1; i < p.count; i++) { const k = 1 + (R() - .5) * 2 * jit; p.setXY(i, p.getX(i) * k, p.getY(i) * k); }
    const m = new THREE.Mesh(geo, P.mat({ cor, ...(opac ? { opac } : {}) })); m.rotation.x = -Math.PI / 2; m.position.y = y; return m; };
  for (const c of lista) { const R = P.rng(c.semente ?? 1), r = c.raio ?? 2, [x, z] = c.pos, G = new THREE.Group(); G.position.set(x, 0, z); G.rotation.y = R() * 6.28; g.add(G);
    G.add(disco(r * 2.3, '#141210', .03, R, .35, .3), disco(r * 1.6, '#100e0c', .036, R, .5, .3));          // queimado em volta (duas camadas)
    G.add(disco(r * 1.02, '#0c0a09', .044, R, null, .2), disco(r * .62, '#3e3226', .05, R, null, .3, 10), disco(r * .3, '#2a2018', .056, R, null, .3, 8));   // o buraco: borda preta, terra no fundo
    // borda: placas de asfalto arrancadas, levantadas e inclinadas pra fora
    const nb = Math.round(9 + r * 4); for (let i = 0; i < nb; i++) { const a = i / nb * 6.28 + (R() - .5) * .4, d = r * (.95 + R() * .25), w = r * (.25 + R() * .3), l = r * (.18 + R() * .25);
      const b = P.caixa(w, .1 + R() * .1, l, P.mat({ cor: asf[Math.floor(R() * asf.length)] })); b.position.set(Math.cos(a) * d, .06 + R() * .12, Math.sin(a) * d);
      b.rotation.set(0, -a + Math.PI / 2, 0); b.rotateX(-(.25 + R() * .55)); G.add(b); }
    // rachaduras saindo do buraco
    const nr = 5 + Math.floor(R() * 4); for (let i = 0; i < nr; i++) { let a = R() * 6.28, px = Math.cos(a) * r, pz = Math.sin(a) * r; const L = r * (1 + R() * 1.6);
      for (let s = 0; s < 3; s++) { a += (R() - .5) * .7; const ls = L / 3, nx = px + Math.cos(a) * ls, nz = pz + Math.sin(a) * ls;
        const f = P.caixa(.07 + R() * .05, .01, ls, P.mat({ cor: '#0a0908' })); f.position.set((px + nx) / 2, .04, (pz + nz) / 2); f.rotation.y = Math.atan2(nx - px, nz - pz); G.add(f); px = nx; pz = nz; } }
    RU.entulho(cena, [x, 0, z], { raio: r * 2.4, n: Math.round(14 + r * 10), esc: .7, alt: .1, semente: (c.semente ?? 1) * 7 + 3, cores: ['#2c2c2a', '#3a3936', '#4a443c', '#5a4a3a', '#24231f'], tabuas: 0 }); }
  return g;
}
