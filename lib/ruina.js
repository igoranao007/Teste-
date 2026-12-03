// RUÍNA — ferramentas pra DESTRUIR cenários normais (diretiva do trailer v3: "adquirir ambientes normais e transformá-los em destruídos").
//   fraturar(obj, filtro, celula)  → quebra os triângulos de um modelo (onde filtro(centro) = true) em PEDAÇOS (uma grade de células),
//                                     que viram malhas soltas no mundo; o que sobra do modelo fica com o buraco.
//   desabar(pedacos, t, o)         → os pedaços caem (balística determinística: só depende do tempo), giram e param no chão.
//   entulho(cena, centro, o)       → monte de pedras/tijolos/tábuas no chão (instanciado).
//   queimar(obj, k)                → escurece os materiais (fuligem): k = 0 normal … 1 carvão.
//   fumaca(cena, o) / cinza(cena, o) / fogos(…) → colunas de fumaça, cinza caindo, fogo em pixel-art (PVFX, CC0) preso em pontos.
// Tudo no tempo do vídeo (o mesmo t dá o mesmo quadro).
import * as P from './ps1.js';
import * as VFX from './vfx.js';
const { THREE } = P;
const hash = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
export const bolinha = (() => { let t; return () => t ??= (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 0, 32, 32, 32);
  g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.5, 'rgba(255,255,255,.5)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })(); })();
// fumaça "fofa": várias bolinhas irregulares numa textura só (parece nuvem, não ponto)
export const nuvemTex = (() => { let t; return () => t ??= (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), R = P.rng(77);
  for (let k = 0; k < 60; k++) { const a = R() * 6.28, d = Math.pow(R(), .7) * 34, px = 64 + Math.cos(a) * d, py = 64 + Math.sin(a) * d, r = 10 + R() * 22, g = x.createRadialGradient(px, py, 0, px, py, r);
    g.addColorStop(0, `rgba(255,255,255,${.10 + .1 * R()})`); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); }
  const m = x.createRadialGradient(64, 64, 20, 64, 64, 64); x.globalCompositeOperation = 'destination-in'; m.addColorStop(0, 'rgba(0,0,0,1)'); m.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = m; x.fillRect(0, 0, 128, 128);
  return new THREE.CanvasTexture(c); })(); })();

// ── FRATURA
export function fraturar(obj, filtro, o = {}) {
  const cel = o.celula ?? 1.2, cena = o.cena ?? obj.parent, pedacos = new Map(), v = new THREE.Vector3(), nm = new THREE.Matrix3();
  obj.updateMatrixWorld(true);
  const malhas = []; obj.traverse(m => { if (m.isMesh && !m.isSkinnedMesh) malhas.push(m); });
  for (const m of malhas) {
    const g0 = m.geometry.index ? m.geometry.toNonIndexed() : m.geometry, pa = g0.attributes.position, nT = pa.count / 3, W = m.matrixWorld; nm.getNormalMatrix(W);
    const nomes = Object.keys(g0.attributes), fica = [], mat = m.material;
    for (let t = 0; t < nT; t++) {
      const c = new THREE.Vector3(); for (let q = 0; q < 3; q++) c.add(v.fromBufferAttribute(pa, t * 3 + q).applyMatrix4(W)); c.multiplyScalar(1 / 3);
      if (!filtro(c)) { fica.push(t); continue; }
      const jit = o.irregular ?? .35, ch = [Math.floor(c.x / cel + jit * Math.sin(c.y * 1.3 + c.z)), Math.floor(c.y / cel + jit * Math.sin(c.x * 1.7)), Math.floor(c.z / cel + jit * Math.sin(c.y * 2.1 + c.x))].join(',') + '|' + (Array.isArray(mat) ? 0 : mat.uuid);
      if (!pedacos.has(ch)) pedacos.set(ch, { mat, attrs: Object.fromEntries(nomes.map(n => [n, []])), itens: Object.fromEntries(nomes.map(n => [n, g0.attributes[n].itemSize])),
        tipos: Object.fromEntries(nomes.map(n => [n, [g0.attributes[n].array.constructor, g0.attributes[n].normalized]])) });
      const P0 = pedacos.get(ch);
      for (let q = 0; q < 3; q++) { const i = t * 3 + q;
        for (const n of nomes) { const a = g0.attributes[n];
          if (n === 'position') { v.fromBufferAttribute(a, i).applyMatrix4(W); P0.attrs[n].push(v.x, v.y, v.z); }
          else if (n === 'normal') { v.fromBufferAttribute(a, i).applyMatrix3(nm).normalize(); P0.attrs[n].push(v.x, v.y, v.z); }
          else for (let k = 0; k < a.itemSize; k++) P0.attrs[n].push(a.array[i * a.itemSize + k]); } } }
    // o modelo fica só com os triângulos que não quebraram
    if (fica.length < nT) { const g1 = new THREE.BufferGeometry();
      for (const n of nomes) { const a = g0.attributes[n], arr = new a.array.constructor(fica.length * 3 * a.itemSize); let w = 0;
        for (const t of fica) for (let q = 0; q < 3; q++) for (let k = 0; k < a.itemSize; k++) arr[w++] = a.array[(t * 3 + q) * a.itemSize + k];
        g1.setAttribute(n, new THREE.BufferAttribute(arr, a.itemSize, a.normalized)); }
      m.geometry = g1; }
  }
  const lista = [];
  for (const [, p0] of pedacos) { const pos = p0.attrs.position, n = pos.length / 3; if (n < 3) continue;
    const c = new THREE.Vector3(); for (let i = 0; i < n; i++) c.x += pos[i * 3], c.y += pos[i * 3 + 1], c.z += pos[i * 3 + 2]; c.multiplyScalar(1 / n);
    for (let i = 0; i < n; i++) { pos[i * 3] -= c.x; pos[i * 3 + 1] -= c.y; pos[i * 3 + 2] -= c.z; }
    const g = new THREE.BufferGeometry(); for (const k in p0.attrs) { const [T, nrm] = k === 'position' || k === 'normal' ? [Float32Array, false] : p0.tipos[k]; g.setAttribute(k, new THREE.BufferAttribute(new T(p0.attrs[k]), p0.itens[k], nrm)); }
    const malha = new THREE.Mesh(g, Array.isArray(p0.mat) ? p0.mat[0] : p0.mat); malha.position.copy(c); cena.add(malha);
    lista.push({ malha, c0: c.clone(), r: hash(lista.length * 7.13 + c.x + c.z * 3.1) }); }
  return lista;
}
// ── DESABAR: cada pedaço solta em t0 + atraso (de baixo pra cima, ou o contrário), ganha um empurrão na direção `dir`, cai com gravidade,
//    gira e PARA ao bater no chão (com um quique pequeno). o: { t0, atrasoAlt (s por metro), dir:[x,z], forca, chao, gira }
export function desabar(pedacos, t, o = {}) {
  const t0 = o.t0 ?? 0, g = o.g ?? -9.8, chao = o.chao ?? 0, dir = o.dir ?? [0, 0], F = o.forca ?? 2.0, base = o.base ?? 0;
  for (const p of pedacos) { const { malha: m, c0, r } = p;
    const ts = t0 + Math.max(0, (o.deCima ? (o.topo ?? 20) - c0.y : c0.y - base)) * (o.atrasoAlt ?? .04) + r * (o.espalha ?? .25), u = t - ts;
    if (u <= 0) { m.position.copy(c0); m.rotation.set(0, 0, 0); continue; }
    const vx = dir[0] * F * (.6 + .8 * r) + (hash(r * 91) - .5) * F * .8, vz = dir[1] * F * (.6 + .8 * r) + (hash(r * 37) - .5) * F * .8, vy = (hash(r * 53) - .3) * F * .6;
    // instante do impacto: resolve c0.y + vy u + g u²/2 = chao + raio
    const alvo = chao + .15 + .2 * r, a = g / 2, b = vy, c = c0.y - alvo, disc = b * b - 4 * a * c, tImp = disc > 0 ? (-b - Math.sqrt(disc)) / (2 * a) : 0;
    const ue = Math.min(u, Math.max(0, tImp)), qu = Math.max(0, u - ue);
    m.position.set(c0.x + vx * ue + vx * .15 * (1 - Math.exp(-qu * 4)), c0.y + vy * ue + a * ue * ue + (qu > 0 ? Math.abs(Math.sin(qu * 9)) * Math.exp(-qu * 6) * .15 : 0), c0.z + vz * ue + vz * .15 * (1 - Math.exp(-qu * 4)));
    const w = (o.gira ?? 2.5) * (.5 + r), ang = w * ue + w * .1 * (1 - Math.exp(-qu * 4)); m.rotation.set(ang * (hash(r * 11) - .5) * 2, ang * (hash(r * 13) - .5), ang * (hash(r * 17) - .5) * 2); }
}
// ── ENTULHO: pedras e tábuas espalhadas num disco (instanciado; materiais do PS1)
export function entulho(cena, centro, o = {}) {
  const R = P.rng(o.semente ?? 5), n = o.n ?? 120, raio = o.raio ?? 3, g = new THREE.Group(); cena.add(g);
  const cores = o.cores ?? ['#6a645c', '#5a554e', '#7a7064', '#4a443e', '#3a2a20'];
  for (let k = 0; k < n; k++) { const a = R() * Math.PI * 2, d = Math.sqrt(R()) * raio, h = (1 - d / raio) * (o.alt ?? .6), s = (.12 + R() * .35) * (o.esc ?? 1);
    const tabua = R() < (o.tabuas ?? .15), b = P.caixa(tabua ? s * 3 : s, tabua ? s * .25 : s * (.5 + R() * .6), tabua ? s * .5 : s * (.6 + R() * .6), P.mat({ cor: tabua ? '#3a2818' : cores[k % cores.length], corVertice: true }),
      { pos: [centro[0] + Math.cos(a) * d, (centro[1] ?? 0) + h * R() + s * .25, centro[2] + Math.sin(a) * d] });
    b.rotation.set(R() * 3, R() * 6.3, R() * 3); g.add(b); }
  return g;
}
// ── QUEIMAR: escurece os materiais (P.mat: uCor), guardando a cor original
export function queimar(obj, k, tinta = '#2a2420') {
  const alvo = new THREE.Color(tinta);
  obj.traverse(m => { if (!m.isMesh) return; for (const mt of [].concat(m.material)) { const u = mt.uniforms?.uCor; if (!u) continue; mt.userData.cor0 ??= u.value.clone(); u.value.copy(mt.userData.cor0).lerp(alvo.clone().multiply(mt.userData.cor0).multiplyScalar(1.6), k); } });
}
// ── FUMAÇA: uma coluna de SPRITES (cada um com tamanho, giro e transparência próprios) que sobe, cresce e deita com o vento.
//    o: { base:[x,y,z], alt, larg, n, vento:[x,z], cor, opac, vel, tam0, tam1, embaixo (cor de fogo no pé) }
export function fumaca(cena, o = {}) {
  const n = o.n ?? 70, B = o.base ?? [0, 0, 0], H = o.alt ?? 40, L = o.larg ?? 4, V = o.vento ?? [3, 0], cor = new THREE.Color(o.cor ?? '#3a3634'), fogo = new THREE.Color(o.embaixo ?? '#a04a18'), vel = o.vel ?? .08;
  const t0 = o.tam0 ?? L * 1.5, t1 = o.tam1 ?? L * 6, grupo = new THREE.Group(); cena.add(grupo); const sp = [];
  for (let i = 0; i < n; i++) { const m = new THREE.SpriteMaterial({ map: nuvemTex(), transparent: true, depthWrite: false, fog: o.nevoa ?? true, color: cor.clone() }); const s = new THREE.Sprite(m); s.renderOrder = o.ordem ?? 2; grupo.add(s); sp.push(s); }
  const mat = { opacity: o.opac ?? .55 };
  const atualizar = t => { for (let i = 0; i < n; i++) { const s = sp[i], r1 = hash(i * 1.31 + (o.semente ?? 0)), r2 = hash(i * 2.77 + 1), r3 = hash(i * 4.11 + 2), tot = (o.t0 != null ? t - o.t0 : t) * vel * (.75 + .5 * r3) + r1, u = tot % 1, e = Math.pow(u, .75);
      // com t0: a coluna NASCE em t0 (só aparecem as partículas que já saíram do chão depois de t0) e cresce
      s.visible = o.t0 == null || tot >= 1; if (!s.visible) continue;
      s.position.set(B[0] + V[0] * H * u * u * .5 + (r2 - .5) * L * (1 + 2 * e) + Math.sin(t * .3 + i) * .4, B[1] + H * e, B[2] + V[1] * H * u * u * .5 + (r3 - .5) * L * (1 + 2 * e));
      const tam = t0 + (t1 - t0) * e; s.scale.set(tam, tam, 1); s.material.rotation = r1 * 6.28 + t * .05 * (r2 - .5);
      const f = Math.max(0, 1 - u * 8) * (o.embaixo ? 1 : 0), k = (.65 + .35 * r2); s.material.color.copy(cor).lerp(fogo, f).multiplyScalar(k);
      s.material.opacity = mat.opacity * Math.min(1, u * 12) * (1 - Math.pow(u, 2.5)); } };
  return { pts: grupo, atualizar, mat };
}
// ── CHAMAS procedurais (o mesmo fogo da bandeira: billboards com ruído subindo), várias por ponto. pontos: [{ pos:[x,y,z], tam, t0 }]
// V5: FOGO REAL (filmado) — flipbook 8×8 de 'Ground Fire 03 – Side' (CGHEVEN, CC0), fogo sobre preto, somado (aditivo).
// As cenas v4 continuam com o fogo procedural; as v5 ligam com RU.FOGO.real = true antes de criar os focos.
export const FOGO = { real: false, url: new URL('../material/vfx/cgheven/fogo_chao_8x8.jpg', import.meta.url).href };
let _fogoTex = null;
const fogoAtlas = () => _fogoTex ??= (() => { const t = new THREE.TextureLoader().load(FOGO.url); t.colorSpace = THREE.SRGBColorSpace; t.minFilter = THREE.LinearFilter; t.generateMipmaps = false; return t; })();
// liga o fogo real e ESPERA a textura carregar (o render não pode pegar o 1º quadro sem ela)
export async function fogoReal() { FOGO.real = true; if (_fogoTex) return; const t = await new THREE.TextureLoader().loadAsync(FOGO.url); t.colorSpace = THREE.SRGBColorSpace; t.minFilter = THREE.LinearFilter; t.generateMipmaps = false; _fogoTex = t; }
function chamasReais(cena, pontos, o = {}) {
  const POR = o.porPonto ?? 3, NQ = pontos.length * POR, geo = new THREE.BufferGeometry(), pos = new Float32Array(NQ * 4 * 3), uv = new Float32Array(NQ * 4 * 2), dado = new Float32Array(NQ * 4 * 4), ind = [];
  for (let c = 0; c < NQ; c++) { for (let q = 0; q < 4; q++) { uv[(c * 4 + q) * 2] = q % 2; uv[(c * 4 + q) * 2 + 1] = q < 2 ? 0 : 1; } ind.push(c * 4, c * 4 + 1, c * 4 + 3, c * 4, c * 4 + 3, c * 4 + 2); }
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); geo.setAttribute('dado', new THREE.BufferAttribute(dado, 4)); geo.setIndex(ind);
  const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uT: { value: 0 }, uMapa: { value: fogoAtlas() }, uBrilho: { value: o.brilho ?? .95 } },
    // quadro: largura 1,28 × altura 1 (o recorte do fogo é largo); a base do fogo fica na borda de baixo (pousa no chão/no telhado)
    vertexShader: `attribute vec4 dado; varying vec2 vUv; varying float vS; varying float vK;
      void main(){ vUv = uv; vS = dado.w; vK = position.y; vec4 mv = modelViewMatrix * vec4(dado.xyz, 1.0); mv.xy += (uv - vec2(0.5, 0.04)) * vec2(1.28, 1.0) * position.z; gl_Position = projectionMatrix * mv; }`,
    fragmentShader: `uniform float uT; uniform sampler2D uMapa; uniform float uBrilho; varying vec2 vUv; varying float vS; varying float vK;
      vec3 quadro(float n, vec2 p){ float k = mod(n, 64.0), c = mod(k, 8.0), r = floor(k / 8.0); return texture2D(uMapa, vec2((c + p.x) / 8.0, 1.0 - (r + 1.0 - p.y) / 8.0)).rgb; }
      void main(){ vec2 p = vUv; if (fract(vS * 13.7) > 0.5) p.x = 1.0 - p.x;   // metade espelhada: nenhum par igual
        p = clamp(p, vec2(0.004), vec2(0.996));
        float f = uT * 15.0 * (0.85 + 0.3 * fract(vS * 7.3)) + vS * 64.0, n = floor(f), w = fract(f);   // 15 quadros/s, cada chama numa fase
        vec3 c = mix(quadro(n, p), quadro(n + 1.0, p), w) * uBrilho * vK;
        if (max(c.r, max(c.g, c.b)) < 0.02) discard; gl_FragColor = vec4(c, 1.0); }` });
  const malha = new THREE.Mesh(geo, mat); malha.frustumCulled = false; malha.renderOrder = 5; cena.add(malha);
  const atualizar = t => { mat.uniforms.uT.value = t;
    for (let k = 0; k < pontos.length; k++) { const pt = pontos[k], on = t >= (pt.t0 ?? -99) ? Math.min(1, (t - (pt.t0 ?? -99)) * 2) : 0, T = pt.tam ?? 2;
      for (let j = 0; j < POR; j++) { const c = k * POR + j, r = hash(c * 1.7 + 3), r2 = hash(c * 2.3), tam = T * (j === 0 ? 1.05 : .55 + .45 * r) * on;
        for (let q = 0; q < 4; q++) { const b = (c * 4 + q); pos[b * 3 + 2] = tam * 1.25; pos[b * 3 + 1] = on; dado[b * 4] = pt.pos[0] + (j ? (r2 - .5) * T * .9 : 0); dado[b * 4 + 1] = pt.pos[1] - T * .04 * r; dado[b * 4 + 2] = pt.pos[2] + (j ? (r - .5) * T * .6 : 0); dado[b * 4 + 3] = r * 7.0 + r2; } } }
    geo.attributes.position.needsUpdate = true; geo.attributes.dado.needsUpdate = true; };
  return { malha, atualizar };
}
export function chamas(cena, pontos, o = {}) {
  if (o.real ?? FOGO.real) return chamasReais(cena, pontos, o);
  const POR = o.porPonto ?? 5, NQ = pontos.length * POR, geo = new THREE.BufferGeometry(), pos = new Float32Array(NQ * 4 * 3), uv = new Float32Array(NQ * 4 * 2), dado = new Float32Array(NQ * 4 * 4), ind = [];
  for (let c = 0; c < NQ; c++) { for (let q = 0; q < 4; q++) { uv[(c * 4 + q) * 2] = q % 2; uv[(c * 4 + q) * 2 + 1] = q < 2 ? 0 : 1; } ind.push(c * 4, c * 4 + 1, c * 4 + 3, c * 4, c * 4 + 3, c * 4 + 2); }
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); geo.setAttribute('dado', new THREE.BufferAttribute(dado, 4)); geo.setIndex(ind);
  const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uT: { value: 0 } },
    vertexShader: `attribute vec4 dado; varying vec2 vUv; varying vec4 vD;
      void main(){ vUv = uv; vD = dado; vec4 mv = modelViewMatrix * vec4(dado.xyz, 1.0); mv.xy += (uv - vec2(0.5, 0.1)) * vec2(0.55, 1.0) * position.z; gl_Position = projectionMatrix * mv; }`,
    fragmentShader: `uniform float uT; varying vec2 vUv; varying vec4 vD;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float rn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f); return mix(mix(h(i), h(i+vec2(1,0)), f.x), mix(h(i+vec2(0,1)), h(i+vec2(1,1)), f.x), f.y); }
      void main(){ vec2 p = vUv; float s = vD.w;
        float n = rn(vec2(p.x * 4.0 + s * 17.0, p.y * 3.0 - uT * 3.2 + s * 9.0)) * 0.6 + rn(vec2(p.x * 9.0, p.y * 7.0 - uT * 6.0 + s)) * 0.4;
        float forma = (1.0 - abs(p.x - 0.5) * 2.0 * (1.0 + p.y * 0.8)) * (1.0 - p.y) * 1.7;
        float f = smoothstep(0.35, 0.95, forma * (0.35 + n * 0.95)); if (f < 0.02) discard;
        vec3 c = mix(vec3(0.8, 0.12, 0.02), vec3(1.0, 0.58, 0.14), smoothstep(0.2, 0.7, f)); c = mix(c, vec3(1.0, 0.9, 0.6), smoothstep(0.78, 1.0, f));
        gl_FragColor = vec4(c * f * 0.8, f * 0.7); }` });
  const malha = new THREE.Mesh(geo, mat); malha.frustumCulled = false; malha.renderOrder = 5; cena.add(malha);
  const atualizar = t => { mat.uniforms.uT.value = t;
    for (let k = 0; k < pontos.length; k++) { const pt = pontos[k], on = t >= (pt.t0 ?? -99) ? Math.min(1, (t - (pt.t0 ?? -99)) * 2) : 0;
      for (let j = 0; j < POR; j++) { const c = k * POR + j, r = hash(c * 1.7 + 3), r2 = hash(c * 2.3), tam = (pt.tam ?? 2) * (.55 + .6 * r) * (.85 + .15 * Math.sin(t * (3 + 4 * r2) + c)) * on;
        for (let q = 0; q < 4; q++) { const b = (c * 4 + q); pos[b * 3 + 2] = tam; dado[b * 4] = pt.pos[0] + (r2 - .5) * (pt.tam ?? 2) * .45; dado[b * 4 + 1] = pt.pos[1] - (pt.tam ?? 2) * .05 * r; dado[b * 4 + 2] = pt.pos[2] + (r - .5) * (pt.tam ?? 2) * .3; dado[b * 4 + 3] = r * 7.0; } } }
    geo.attributes.position.needsUpdate = true; geo.attributes.dado.needsUpdate = true; };
  return { malha, atualizar };
}
// ── CINZA caindo numa caixa em volta de um ponto (flocos claros, devagar, balançando)
export function cinza(cena, o = {}) {
  const n = o.n ?? 600, g = new THREE.BufferGeometry(), p = new Float32Array(n * 3); g.setAttribute('position', new THREE.BufferAttribute(p, 3));
  const pts = new THREE.Points(g, new THREE.PointsMaterial({ size: o.tam ?? .04, map: bolinha(), color: new THREE.Color(o.cor ?? '#9a948c'), transparent: true, depthWrite: false, opacity: o.opac ?? .8 }));
  pts.frustumCulled = false; cena.add(pts); const C = o.centro ?? [0, 0, 0], T = o.caixa ?? [20, 10, 20];
  const atualizar = t => { for (let i = 0; i < n; i++) { const r1 = hash(i * 1.7), r2 = hash(i * 3.1), r3 = hash(i * 5.3), u = (t * (o.vel ?? .06) * (.6 + .8 * r3) + r1) % 1;
      p[i * 3] = C[0] + (r2 - .5) * T[0] + .4 * Math.sin(t * .7 + i * 1.3) + (o.vento ?? 0) * u * 4; p[i * 3 + 1] = C[1] + T[1] * (1 - u); p[i * 3 + 2] = C[2] + (r3 - .5) * T[2] + .4 * Math.cos(t * .6 + i); }
    g.attributes.position.needsUpdate = true; };
  return { pts, atualizar };
}
// ── FOGO em pixel-art (PVFX, CC0) em vários pontos; cada um com fase própria. pontos: [{ pos:[x,y,z], tam, t0, nome }]
export async function fogos(cena, pontos, o = {}) {
  const lista = [];
  for (const [k, pt] of pontos.entries()) { const fx = await VFX.efeito(pt.nome ?? o.nome ?? 'fire/campfire'); const pl = VFX.placa(fx, { tam: pt.tam ?? 2, aditivo: true, base: true, eixoY: o.eixoY ?? true, cor: o.cor });
    cena.add(pl.obj); lista.push({ pl, pt, fase: hash(k * 3.3) * 5, v: new THREE.Vector3(...pt.pos) }); }
  const atualizar = (t, cam) => { for (const f of lista) { const u = t - (f.pt.t0 ?? -10); f.pl.em(u < 0 ? -1 : u + f.fase, cam, f.v, { opac: Math.min(1, u * 1.5) * (f.pt.opac ?? 1) }); } };
  return { lista, atualizar };
}
// ── CÉU em degradê (uma esfera grande sem névoa): cores de baixo pra cima
export function ceu(cena, cores = ['#5a3a2a', '#3a3034', '#1c1c22'], raio = 400) {
  const c = document.createElement('canvas'); c.width = 4; c.height = 128; const x = c.getContext('2d'), g = x.createLinearGradient(0, 128, 0, 0);
  cores.forEach((k, i) => g.addColorStop(i / (cores.length - 1), k)); x.fillStyle = g; x.fillRect(0, 0, 4, 128);
  const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.NoColorSpace;
  const geo = new THREE.SphereGeometry(raio, 24, 16, 0, Math.PI * 2, 0, Math.PI / 2 + .25), uv = geo.attributes.uv, pos = geo.attributes.position;
  for (let i = 0; i < uv.count; i++) uv.setXY(i, .5, Math.max(0, Math.min(1, pos.getY(i) / raio * 1.4 + .15)));
  const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tx, side: THREE.BackSide, fog: false, depthWrite: false })); m.renderOrder = -10; cena.add(m); return m;
}
