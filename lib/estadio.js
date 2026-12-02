// ESTÁDIO de Cruz Formosa (trailer v4) e a ESTRUTURA DO ESCUDO do Cruz Formosa F.C. — feitos aqui, no estilo PSX
// (não há estádio PSX gratuito para baixar sem conta: ver entrega/trailer/REGISTRO_ASSETS_v4.md).
//   const E = await ES.estadio(cena, { x, z, rot });        → arquibancadas em degraus com cadeiras vermelhas (cores do escudo),
//                                                              cobertura da tribuna, 4 torres de iluminação, gramado com as linhas, muro externo com portões
//   const S = await ES.escudo(cena, { x, z, rot, alt: 7, destruido: true })
//      → o escudo (imagem do diretor, CFFC 1931 — sem acrescentar nada) recortado pelo contorno, numa estrutura de metal.
//        destruido: partido em cacos — metade de cima ainda presa e torta na estrutura, o resto caído no chão, chamuscado.
import * as P from './ps1.js';
import * as M from './modelo.js';
const { THREE } = P;
const SBS = 'material/modelos/itch/trailer4/screamingbrainstudios__photorealistic-texture-pack/x/SBS - Photorealistic Texture Pack 1 - 128x128/128x128/';
const ESCUDO = 'material/producao/minisserie/trailer_v4_origem/escudo_cruz_formosa_fc_1931.png';
const texCache = new Map();
// textura de arquivo, reduzida a `max` px, pixel duro e repetível
export async function tex(caminho, max = 64) {
  if (!texCache.has(caminho)) texCache.set(caminho, (async () => { const img = await M.imagem(caminho); const t = new THREE.Texture(img); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.needsUpdate = true;
    const r = M.texPS1(t, max); r.wrapS = r.wrapT = THREE.RepeatWrapping; return r; })());
  return texCache.get(caminho);
}
export const sbs = (nome, max = 64) => tex(`${SBS}${nome.split("_")[1]}/${nome}-128x128.png`, max);   // pastas por tipo: Concrete/, Metal/…
// UV por projeção de caixa em METROS (cada face pega os 2 eixos que ela cobre): textura contínua em qualquer geometria, sem esticar
export function uvCaixa(geo, metro = 2) {
  const g = geo.index ? geo.toNonIndexed() : geo; g.computeVertexNormals();
  const p = g.attributes.position, n = g.attributes.normal, uv = new Float32Array(p.count * 2);
  for (let i = 0; i < p.count; i++) { const ax = Math.abs(n.getX(i)), ay = Math.abs(n.getY(i)), az = Math.abs(n.getZ(i));
    const [u, v] = ax >= ay && ax >= az ? [p.getZ(i), p.getY(i)] : ay >= az ? [p.getX(i), p.getZ(i)] : [p.getX(i), p.getY(i)];
    uv[i * 2] = u / metro; uv[i * 2 + 1] = v / metro; }
  g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); return g;
}
const caixaT = (w, h, d, mat, pos, metro = 2) => { const m = new THREE.Mesh(uvCaixa(new THREE.BoxGeometry(w, h, d), metro), mat); m.position.set(...pos); return m; };

export async function estadio(cena, o = {}) {
  const g = new THREE.Group(); g.position.set(o.x ?? 0, 0, o.z ?? 0); g.rotation.y = o.rot ?? 0; cena.add(g);
  const CX = 52, CZ = 34, DEG = o.degraus ?? 20, PD = .8, AD = .5, RECUO = 4;     // gramado 104×68; 20 degraus de 0,8 × 0,5 m (arquibancada de 10 m)
  const conc = P.mat({ mapa: await sbs('Photoreal_Concrete_02'), cor: '#9a968c' }), conc2 = P.mat({ mapa: await sbs('Photoreal_Concrete_05'), cor: '#7e7a72' });
  const metal = P.mat({ mapa: await sbs('Photoreal_Metal_03'), cor: '#8a8c8e' }), grama = P.mat({ mapa: await sbs('Photoreal_Grass_03'), cor: '#7a9a5a', rep: [26, 17] });
  // cadeiras: faixa vermelha (cor do escudo) com o encosto mais escuro, desenhada à mão em 16×8 px
  const tc = P.textura(16, 8, (x, w, h, r) => { x.fillStyle = '#7a1c14'; x.fillRect(0, 0, w, h); x.fillStyle = '#5a120c'; x.fillRect(0, 0, w, 3); for (let i = 0; i < 16; i += 2) { x.fillStyle = r() < .12 ? '#3a3632' : '#8e2418'; x.fillRect(i, 3, 1, 3); } x.fillStyle = '#6a6660'; x.fillRect(0, 6, w, 2); }, { seed: 3 });
  // gramado + linhas brancas (laterais, meio, círculo, áreas)
  const gr = new THREE.Mesh(new THREE.PlaneGeometry(CX * 2 + 8, CZ * 2 + 8), grama); gr.rotation.x = -Math.PI / 2; gr.position.y = .03; g.add(gr);
  const cal = P.mat({ cor: '#d8d6cc' }), linha = (w, d, x, z) => { const l = P.caixa(w, .02, d, cal, { pos: [x, .05, z] }); g.add(l); };
  linha(CX * 2, .14, 0, CZ); linha(CX * 2, .14, 0, -CZ); linha(.14, CZ * 2, CX, 0); linha(.14, CZ * 2, -CX, 0); linha(.14, CZ * 2, 0, 0);
  for (const s of [-1, 1]) { linha(.14, 40.3, s * (CX - 16.5), 0); linha(16.5, .14, s * (CX - 8.25), 20.15); linha(16.5, .14, s * (CX - 8.25), -20.15); }
  { const c = new THREE.Mesh(new THREE.RingGeometry(9, 9.15, 24), cal); c.rotation.x = -Math.PI / 2; c.position.y = .05; g.add(c); }
  for (const s of [-1, 1]) { const tr = new THREE.Group(); tr.position.set(s * CX, 0, 0); g.add(tr);          // traves
    tr.add(P.caixa(.12, 2.44, .12, cal, { pos: [0, 1.22, -3.66] }), P.caixa(.12, 2.44, .12, cal, { pos: [0, 1.22, 3.66] }), P.caixa(.12, .12, 7.44, cal, { pos: [0, 2.44, 0] })); }
  // ARQUIBANCADAS nos 4 lados: degraus de concreto com as cadeiras por cima, muro de trás
  const arq = [];
  const lado = (comp, dist, rotY) => { const L = new THREE.Group(); L.rotation.y = rotY; g.add(L); arq.push(L);
    for (let k = 0; k < DEG; k++) { const z = dist + RECUO + k * PD, y = AD * (k + 1);
      L.add(caixaT(comp + k * PD * 2, y, PD, k % 2 ? conc : conc2, [0, y / 2, z + PD / 2]));
      const cad = P.caixa(comp + k * PD * 2 - .4, .32, .42, P.mat({ mapa: tc, rep: [(comp + k * PD * 2) / 1.2, 1] }), { pos: [0, y + .16, z + PD * .55] }); L.add(cad); }
    const topo = AD * DEG, zf = dist + RECUO + DEG * PD;
    L.add(caixaT(comp + DEG * PD * 2 + 2, topo + 3.2, .6, conc, [0, (topo + 3.2) / 2, zf + .3]));                   // muro de trás
    L.add(P.caixa(comp + DEG * PD * 2 + 2.1, 1.6, .1, P.mat({ cor: '#7a1c14' }), { pos: [0, topo + 1.4, zf + .65] }), P.caixa(comp + DEG * PD * 2 + 2.1, .25, .12, P.mat({ cor: '#b08a3a' }), { pos: [0, topo + 2.35, zf + .66] }));   // faixa vermelha e dourada do clube
    L.add(caixaT(comp, 1.1, .3, conc2, [0, .55, dist + RECUO - .15]));                                               // mureta do alambrado
    return L; };
  lado(CX * 2, CZ, 0); lado(CX * 2, CZ, Math.PI); lado(CZ * 2, CX, Math.PI / 2); lado(CZ * 2, CX, -Math.PI / 2);
  // cantos fechados (blocos de concreto entre os lados)
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const w = RECUO + DEG * PD + .6; g.add(caixaT(w, AD * DEG + 3.2, w, conc2, [sx * (CX + w / 2), (AD * DEG + 3.2) / 2, sz * (CZ + w / 2)])); }
  // COBERTURA da tribuna principal (lado +z): laje fina em balanço sobre pilares
  const H = AD * DEG + 7, zt = CZ + RECUO + DEG * PD;
  const tribuna = new THREE.Group(); g.add(tribuna);
  tribuna.add(caixaT(CX * 2 + 10, .5, DEG * PD + 5, metal, [0, H, zt - (DEG * PD + 5) / 2 + .6], 4));
  for (let x = -CX; x <= CX; x += 13) tribuna.add(caixaT(.6, H, .6, metal, [x, H / 2, zt + .5], 2));
  // TORRES DE ILUMINAÇÃO nos 4 cantos: mastro alto + painel de refletores
  const torres = [];
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const T = new THREE.Group(); T.position.set(sx * (CX + 14), 0, sz * (CZ + 14)); g.add(T); torres.push(T);
    T.add(caixaT(1.2, 34, 1.2, metal, [0, 17, 0], 3)); T.add(caixaT(6, 3.6, .5, metal, [0, 35, 0], 2));
    const ref = P.mat({ cor: '#d8d8c8' }); for (let i = 0; i < 4; i++) for (let j = 0; j < 2; j++) T.add(P.caixa(1.1, 1.1, .1, ref, { pos: [-2.1 + i * 1.4, 34.2 + j * 1.6, -.3 * sz] }));
    T.lookAt(new THREE.Vector3(g.position.x, 0, g.position.z)); T.rotation.x = 0; T.rotation.z = 0; }
  // PORTÕES no muro externo (lado −x, de frente pra praça do escudo): vãos escuros com grade
  const port = P.mat({ cor: '#1a1816' }), grade = P.mat({ mapa: await sbs('Photoreal_Metal_06'), cor: '#5a5c5e' });
  const xm = -(CX + RECUO + DEG * PD + .7);
  for (const z of [-14, 0, 14]) { g.add(P.caixa(.2, 4, 5, port, { pos: [xm - .05, 2, z] })); for (let k = -2; k <= 2; k++) g.add(P.caixa(.12, 4, .12, grade, { pos: [xm - .3, 2, z + k] })); }
  return { grupo: g, arquibancadas: arq, torres, tribuna, ext: { x: CX + RECUO + DEG * PD + 1, z: CZ + RECUO + DEG * PD + 1 } };
}

// contorno do escudo tirado da própria imagem: para cada linha, o primeiro e o último pixel que não é fundo preto → polígono (0..1)
async function contornoDoEscudo(img) {
  const c = document.createElement('canvas'); c.width = 256; c.height = 256; const x = c.getContext('2d'); x.drawImage(img, 0, 0, 256, 256);
  const d = x.getImageData(0, 0, 256, 256).data, esq = [], dir = [];
  for (let j = 0; j < 256; j += 4) { let a = -1, b = -1;
    for (let i = 0; i < 256; i++) { const k = (j * 256 + i) * 4; if (d[k] + d[k + 1] + d[k + 2] > 90) { if (a < 0) a = i; b = i; } }
    if (a >= 0 && b - a > 2) { esq.push([a / 256, 1 - j / 256]); dir.push([(b + 1) / 256, 1 - j / 256]); } }
  return [...esq, ...dir.reverse()];
}
// corta um polígono por uma reta (ponto p, normal n): devolve os dois lados (Sutherland–Hodgman)
function cortar(poly, p, n) {
  const lado = q => (q[0] - p[0]) * n[0] + (q[1] - p[1]) * n[1], A = [], B = [];
  for (let i = 0; i < poly.length; i++) { const a = poly[i], b = poly[(i + 1) % poly.length], sa = lado(a), sb = lado(b);
    (sa >= 0 ? A : B).push(a);
    if ((sa >= 0) !== (sb >= 0)) { const t = sa / (sa - sb), q = [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]; A.push(q); B.push(q); } }
  return [A, B].filter(x => x.length >= 3);
}
export async function escudo(cena, o = {}) {
  const ALT = o.alt ?? 7, ESP = .35 / ALT, g = new THREE.Group(); g.position.set(o.x ?? 0, 0, o.z ?? 0); g.rotation.y = o.rot ?? 0; cena.add(g);
  const img = await M.imagem(ESCUDO); const t = new THREE.Texture(img); t.needsUpdate = true; const tx = M.texPS1(t, 128);
  const frente = P.mat({ mapa: tx, cor: '#ffffff', lados: THREE.DoubleSide }), borda = P.mat({ mapa: await sbs('Photoreal_Metal_02'), cor: '#8a6a3a' });
  const metal = P.mat({ mapa: await sbs('Photoreal_Metal_01'), cor: '#6a6866' });
  const contorno = await contornoDoEscudo(img);
  const x0 = Math.min(...contorno.map(p => p[0])), x1 = Math.max(...contorno.map(p => p[0])), y0 = Math.min(...contorno.map(p => p[1])), y1 = Math.max(...contorno.map(p => p[1]));
  const K = ALT / (y1 - y0), BASE = 3.2;                                   // o escudo fica 3,2 m acima do chão, preso em 2 pilares
  // um caco (polígono no espaço da imagem) → placa extrudada, com a imagem na frente e metal na borda
  const caco = poly => { const s = new THREE.Shape(poly.map(([u, v]) => new THREE.Vector2(u, v)));
    const geo = new THREE.ExtrudeGeometry(s, { depth: ESP, bevelEnabled: false });
    const m = new THREE.Mesh(geo, [frente, borda]); m.scale.set(K, K, K);
    const cx = poly.reduce((a, p) => a + p[0], 0) / poly.length, cy = poly.reduce((a, p) => a + p[1], 0) / poly.length;
    const piv = new THREE.Group(); piv.add(m); m.position.set(-cx * K, -cy * K, 0); piv.userData.c = [(cx - (x0 + x1) / 2) * K, BASE + (cy - y0) * K]; return piv; };
  // estrutura: 2 pilares de aço, travessas
  const est = new THREE.Group(); g.add(est); const W = (x1 - x0) * K;
  for (const s of [-1, 1]) est.add(caixaT(.35, BASE + ALT * .8, .35, metal, [s * W * .32, (BASE + ALT * .8) / 2, -.4], 1));
  est.add(caixaT(W * .7, .3, .3, metal, [0, BASE + .3, -.4], 1), caixaT(W * .7, .3, .3, metal, [0, BASE + ALT * .7, -.4], 1));
  est.add(caixaT(W * .9, .6, 2.2, P.mat({ mapa: await sbs('Photoreal_Concrete_03'), cor: '#8a8680' }), [0, .3, 0], 1));   // base de concreto
  const pecas = [];
  if (!o.destruido) { const p = caco(contorno); p.position.set(p.userData.c[0], p.userData.c[1], 0); g.add(p); pecas.push(p); return { grupo: g, pecas, estrutura: est }; }
  // DESTRUÍDO: 4 cortes tortos partem o escudo em cacos; os de cima continuam presos (tortos), os de baixo caíram e estão no chão
  let partes = [contorno]; const R = P.rng(o.semente ?? 1931);
  const cortes = [[[.5, .62], [.25, 1]], [[.46, .44], [1, .35]], [[.52, .3], [-.8, .6]], [[.4, .78], [.9, -.4]]];
  for (const [p, n] of cortes) partes = partes.flatMap(q => cortar(q, p, n));
  for (const q of partes) { const p = caco(q), [cx, cy] = p.userData.c; g.add(p); pecas.push(p);
    const alto = cy > BASE + ALT * .42;
    if (alto) { p.position.set(cx, cy - .2, .02); p.rotation.set((R() - .5) * .12, (R() - .5) * .2, (R() - .5) * .35 + .12); }          // ainda pendurado, torto
    else { p.position.set(cx * 1.4 + (R() - .5) * 2.5, .25 + R() * .25, 1.2 + R() * 3); p.rotation.set(-Math.PI / 2 + (R() - .5) * .5, (R() - .5) * 1.2, (R() - .5) * .8); } }  // caído de frente no chão
  est.children[0].rotation.z = .16; est.children[0].position.x -= .4;   // um pilar entortou
  return { grupo: g, pecas, estrutura: est };
}
