// BANDEIRA EM TECIDO — a física e o fogo da bandeira aprovada (cena 85) viraram biblioteca, com outros jeitos de destruir:
//   FOGO (focos que avançam: carvão → brasa → buraco, pedaços soltos caem), RASGO pelo vento (linhas que abrem da ponta solta pro mastro),
//   DESFIAR (a borda solta se desfaz em tiras), CAIR do mastro (as amarras soltam de cima pra baixo e o pano despenca no chão),
//   CINZA (cai cinza, o pano perde a cor e escurece). Tudo calculado do tempo (determinístico: volta no tempo = refaz a simulação).
//   const B = await BD.bandeira(cena, { img: '…png', pos: [x, y, z], rotY: 0, focos: [[u, v, t0], …], rasgos: [{ v: .5, t0: 2, dur: 3 }], cair: { t0: 3, dur: 1.2 }, cinza: { t0: 1, dur: 6 } });
//   S.update = t => B.atualizar(t, S.camera);
// Coordenadas do pano: u (0 = mastro → 1 = ponta solta), v (0 = baixo → 1 = cima). Tamanho padrão 3,0 × 2,0 m (imagem 3:2).
import * as P from './ps1.js';
const { THREE } = P;
const hash = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const bolinhaTex = () => { const c = document.createElement('canvas'); c.width = c.height = 32; const x = c.getContext('2d'), g = x.createRadialGradient(16, 16, 0, 16, 16, 16);
  g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.45, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 32, 32); return new THREE.CanvasTexture(c); };

export async function bandeira(cena, o = {}) {
  const NX = o.NX ?? 46, NY = o.NY ?? 31, LX = o.LX ?? 3.0, LY = o.LY ?? 2.0, X0 = 0, Y0 = 0, dx = LX / (NX - 1), dy = LY / (NY - 1);
  const N = NX * NY, pos = new Float32Array(N * 3), prv = new Float32Array(N * 3), fixo = new Uint8Array(N), id = (i, j) => j * NX + i;
  const grupo = new THREE.Group(); grupo.position.set(...(o.pos ?? [0, 0, 0])); grupo.rotation.y = o.rotY ?? 0; cena.add(grupo);
  const tex = await new THREE.TextureLoader().loadAsync(new URL('../' + o.img, import.meta.url).href);
  tex.magFilter = THREE.NearestFilter; tex.minFilter = THREE.LinearFilter; tex.generateMipmaps = false; tex.colorSpace = THREE.NoColorSpace;
  // ── FOGO: o instante em que o fogo chega em cada ponto (sem focos = nunca queima)
  const FOCOS = o.focos ?? [], VEL = o.vel ?? .105, queima = new Float32Array(N);
  const ruido = (u, v) => .5 * Math.sin(u * 13.1 + v * 7.3) * Math.sin(v * 11.7 - u * 5.2) + .35 * Math.sin(u * 29.3 - v * 23.1) + .2 * (hash(Math.floor(u * 40) + Math.floor(v * 40) * 57) - .5);
  for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++) { const u = i / (NX - 1), v = j / (NY - 1); let b = 999;
    for (const [fu, fv, ft] of FOCOS) b = Math.min(b, ft + Math.hypot((u - fu) * 1.5, v - fv) / VEL);
    queima[id(i, j)] = b + (FOCOS.length ? 1.1 * ruido(u, v) : 0); }
  // ── CAIR: cada amarra (i = 0) solta num instante; a de cima primeiro
  const soltaEm = j => o.cair ? o.cair.t0 + (1 - j / (NY - 1)) * (o.cair.dur ?? 1) : 1e9;
  const CHAO = o.chao ?? -2.6;
  // ARRANCA: a que faixa cada ponto pertence (-1 = nenhuma); a faixa solta ganha empuxo (sobe) e vento extra (leva) pra ir embora
  const arr = new Int8Array(N).fill(-1); (o.arranca ?? []).forEach((A, q) => { for (let j = 0; j < NY; j++) { const v = j / (NY - 1); if (v >= A.vMin && v <= A.vMax) for (let i = 0; i < NX; i++) arr[id(i, j)] = q; } });
  const reset = () => { for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++) { const k = id(i, j) * 3; pos[k] = X0 + i * dx; pos[k + 1] = Y0 + j * dy; pos[k + 2] = 0; prv[k] = pos[k]; prv[k + 1] = pos[k + 1]; prv[k + 2] = 0; fixo[id(i, j)] = i === 0 ? 1 : 0; } };
  reset();
  const restr = [];
  const liga = (a, b, k) => restr.push([a, b, Math.hypot(pos[a * 3] - pos[b * 3], pos[a * 3 + 1] - pos[b * 3 + 1], pos[a * 3 + 2] - pos[b * 3 + 2]), k]);
  for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++) {
    if (i < NX - 1) liga(id(i, j), id(i + 1, j), 1); if (j < NY - 1) liga(id(i, j), id(i, j + 1), 1);
    if (i < NX - 1 && j < NY - 1) { liga(id(i, j), id(i + 1, j + 1), .6); liga(id(i + 1, j), id(i, j + 1), .6); }
    if (i < NX - 2) liga(id(i, j), id(i + 2, j), .15); if (j < NY - 2) liga(id(i, j), id(i, j + 2), .15); }
  // ── RASGOS: cada linha (v ≈ linha.v, ondulada) abre da ponta solta até u = linha.ate, entre t0 e t0+dur; DESFIAR: a ponta solta se desfaz em tiras
  const rasgaEm = restr.map(([a, b]) => {
    // rompe TODA ligação que CRUZA a linha do rasgo (estrutural, cisalhamento e dobra), senão as de dobra seguram o pano
    const ia = a % NX, ja = Math.floor(a / NX), ib = b % NX, jb = Math.floor(b / NX), va = ja / (NY - 1), vb = jb / (NY - 1), um = (ia + ib) / 2 / (NX - 1); let tr = 1e9;
    if (ja === jb) return tr;
    const lo = Math.min(va, vb), hi = Math.max(va, vb);
    for (const L of o.rasgos ?? []) { const vl = L.v + (L.ond ?? .05) * Math.sin(um * 9 + L.v * 20), ate = L.ate ?? 0;
      if (!(lo < vl && vl <= hi) || um < ate) continue; tr = Math.min(tr, L.t0 + (1 - um) / (1 - ate) * L.dur); }
    if (o.desfiar) { const { t0, dur, fundo, tiras } = o.desfiar, nt = tiras ?? 7;
      for (let q = 1; q < nt; q++) { const vl = q / nt + .015 * Math.sin(q * 7.1); if (!(lo < vl && vl <= hi)) continue;
        const prof = (1 - um) / (fundo ?? .3) * (.7 + .6 * hash(q * 3.3)); if (prof < 1) tr = Math.min(tr, t0 + prof * dur + .3 * hash(q * 1.7)); } }
    return tr; });
  // ── simulação (Verlet), passo fixo
  const G = o.g ?? -2.4, DT = 1 / 120, ITER = 6, AMORT = .988, PRE = o.pre ?? 3.0, VF = o.vento ?? 5.8;
  let tSim = -PRE;
  const vento = (t, x, y) => { const raj = .55 + .45 * Math.sin(t * .9) * Math.sin(t * .37 + 1) + .25 * Math.sin(t * 2.3 + y * 1.7), f = typeof VF === 'function' ? VF(t) : VF;
    return [f * (.75 + .4 * raj) + .8 * Math.sin(t * 3.1 + y * 2 + x), .5 * Math.sin(t * 1.7 + x * 1.3), f / 5.8 * 2.4 * Math.sin(t * 2.6 + x * 2.3 + y * .7) * (.6 + .5 * raj)]; };
  const ativo = (k, t) => t < queima[k] + .22;
  const passo = t => {
    for (let j = 0; j < NY; j++) if (fixo[id(0, j)] && t > soltaEm(j)) fixo[id(0, j)] = 0;
    // ARRANCA (V5.1): depois do rasgo, a faixa [vMin, vMax] solta do mastro e o vento leva embora
    for (const A of o.arranca ?? []) if (t > A.t0) for (let j = 0; j < NY; j++) { const v = j / (NY - 1); if (v >= A.vMin && v <= A.vMax) fixo[id(0, j)] = 0; }
    for (let n = 0; n < N; n++) { if (fixo[n]) continue; const k = n * 3, x = pos[k], y = pos[k + 1], z = pos[k + 2];
      const noChao = y <= CHAO + .01, w = ativo(n, t) ? vento(t, x, y) : [vento(t, x, y)[0] * .3, 0, 0], kw = noChao ? .05 : 1;
      const am = noChao ? .6 : AMORT, vx = (x - prv[k]) * am, vy = (y - prv[k + 1]) * AMORT, vz = (z - prv[k + 2]) * am;
      prv[k] = x; prv[k + 1] = y; prv[k + 2] = z;
      const Ar = arr[n] >= 0 && t > o.arranca[arr[n]].t0 ? o.arranca[arr[n]] : null, ex = Ar ? (Ar.leva ?? 0) : 0, ey = Ar ? (Ar.sobe ?? 0) : 0;
      pos[k] = x + vx + (w[0] * kw + ex) * DT * DT; pos[k + 1] = y + vy + (G + w[1] * kw + ey) * DT * DT + (t > queima[n] - .4 && ativo(n, t) ? .8 * DT * DT : 0); pos[k + 2] = z + vz + w[2] * kw * DT * DT; }
    for (let it = 0; it < ITER; it++) for (let r = 0; r < restr.length; r++) { const [a, b, L, kk] = restr[r];
      if (!ativo(a, t) || !ativo(b, t) || t > rasgaEm[r]) continue;
      const ka = a * 3, kb = b * 3, ex = pos[kb] - pos[ka], ey = pos[kb + 1] - pos[ka + 1], ez = pos[kb + 2] - pos[ka + 2], d = Math.hypot(ex, ey, ez) || 1e-6, f = (d - L) / d * .5 * kk;
      const wa = fixo[a] ? 0 : 1, wb = fixo[b] ? 0 : 1, sw = wa + wb || 1;
      pos[ka] += ex * f * wa * 2 / sw; pos[ka + 1] += ey * f * wa * 2 / sw; pos[ka + 2] += ez * f * wa * 2 / sw;
      pos[kb] -= ex * f * wb * 2 / sw; pos[kb + 1] -= ey * f * wb * 2 / sw; pos[kb + 2] -= ez * f * wb * 2 / sw; }
    for (let n = 0; n < N; n++) if (pos[n * 3 + 1] < CHAO) { pos[n * 3 + 1] = CHAO; prv[n * 3 + 1] = CHAO; } };
  const simularAte = t => { if (t < tSim - 1e-6) { reset(); tSim = -PRE; } while (tSim < t) { passo(tSim); tSim += DT; } };
  // ── a malha
  const geo = new THREE.BufferGeometry(), uvs = new Float32Array(N * 2), ind = [];
  for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++) { uvs[id(i, j) * 2] = i / (NX - 1); uvs[id(i, j) * 2 + 1] = j / (NY - 1); }
  for (let j = 0; j < NY - 1; j++) for (let i = 0; i < NX - 1; i++) { const a = id(i, j), b = id(i + 1, j), c = id(i, j + 1), d = id(i + 1, j + 1); ind.push(a, b, d, a, d, c); }
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.BufferAttribute(uvs, 2)); geo.setAttribute('queima', new THREE.BufferAttribute(queima, 1)); const BASE = Uint32Array.from(ind), IDX = new Uint32Array(ind.length); IDX.set(BASE); geo.setIndex(new THREE.BufferAttribute(IDX, 1));
  // um "rasgado" = triângulo cujas ligações já romperam: some (o pano abre de verdade em vez de esticar)
  const rasgo = new Float32Array(N); geo.setAttribute('rasgo', new THREE.BufferAttribute(rasgo, 1));
  const U = { uTex: { value: tex }, uT: { value: 0 }, uFogo: { value: new THREE.Vector3(1, .5, .6) }, uFogoI: { value: o.focos?.length ? 1 : 0 }, uOlho: { value: new THREE.Vector3() },
    uCinza: { value: 0 }, uAmb: { value: new THREE.Color(o.amb ?? '#1a1c24') }, uKey: { value: new THREE.Color(o.key ?? '#8a8478') }, uKeyDir: { value: new THREE.Vector3(...(o.keyDir ?? [.3, .6, .8])).normalize() },
    uSujo: { value: o.sujo ?? .25 } };
  const mat = new THREE.ShaderMaterial({ uniforms: U, side: THREE.DoubleSide,
    vertexShader: `attribute float queima; attribute float rasgo; varying vec2 vUv; varying float vQ; varying float vR; varying vec3 vP; varying vec3 vN;
      void main(){ vUv = uv; vQ = queima; vR = rasgo; vP = (modelMatrix * vec4(position, 1.0)).xyz; vN = mat3(modelMatrix) * normal; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: `uniform sampler2D uTex; uniform float uT, uFogoI, uCinza, uSujo; uniform vec3 uFogo, uOlho, uAmb, uKey, uKeyDir; varying vec2 vUv; varying float vQ; varying float vR; varying vec3 vP; varying vec3 vN;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float rn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f); return mix(mix(h(i), h(i+vec2(1,0)), f.x), mix(h(i+vec2(0,1)), h(i+vec2(1,1)), f.x), f.y); }
      void main(){
        if (vR > 0.5) discard;
        float q = vQ + 0.55 * (rn(vUv * 38.0) - 0.5) + 0.25 * (rn(vUv * 110.0) - 0.5);
        float d = uT - q; if (d > 0.18) discard;
        vec3 c = texture2D(uTex, vUv).rgb;
        c *= 0.86 + 0.14 * rn(vUv * vec2(420.0, 280.0));                                             // a trama
        c = mix(c, c * vec3(0.78, 0.72, 0.62), uSujo * smoothstep(0.3, 0.9, rn(vUv * 6.0)));            // pano velho, manchado
        // CINZA: a cor some (dessatura), escurece e uma camada cinzenta irregular cobre o pano
        float lum = dot(c, vec3(0.3, 0.59, 0.11)); float cob = smoothstep(0.0, 1.0, uCinza * 1.4 - 0.4 * rn(vUv * 9.0));
        c = mix(c, vec3(lum) * 0.55, uCinza * 0.85); c = mix(c, vec3(0.32, 0.31, 0.3) * (0.7 + 0.5 * rn(vUv * 70.0)), cob * 0.75);
        float carvao = smoothstep(-1.1, -0.05, d); c = mix(c, vec3(0.06, 0.035, 0.025), carvao * 0.92);
        vec3 N = normalize(vN); vec3 V = normalize(uOlho - vP); if (dot(N, V) < 0.0) N = -N;
        vec3 Lf = normalize(uFogo - vP); float df = max(dot(N, Lf), 0.0) * 0.8 + 0.2; float dist = length(uFogo - vP);
        vec3 luz = vec3(1.0, 0.55, 0.22) * uFogoI * df * (1.6 / (1.0 + 0.35 * dist * dist)) + uAmb + uKey * (max(dot(N, uKeyDir), 0.0) * 0.75 + 0.25);
        vec3 col = c * min(luz, vec3(1.3, 1.05, 0.9));
        float brasa = smoothstep(-0.12, 0.0, d) * (1.0 - smoothstep(0.08, 0.18, d));
        col += vec3(1.6, 0.55, 0.12) * brasa * (0.75 + 0.25 * sin(uT * 23.0 + vUv.x * 40.0));
        gl_FragColor = vec4(col, 1.0); }` });
  const pano = new THREE.Mesh(geo, mat); pano.frustumCulled = false; grupo.add(pano);
  // o MASTRO
  const altMastro = o.mastro ?? 6.2;
  if (altMastro) { grupo.add(P.cilindro(.045, .055, altMastro, P.mat({ cor: o.corMastro ?? '#2a1d14', corVertice: true }), { seg: 8, pos: [-.05, LY + .1 - altMastro / 2, 0] }));
    grupo.add(P.caixa(.09, .06, .09, P.mat({ cor: '#3a3a36' }), { pos: [-.05, LY + .1, 0] })); }
  // ── CHAMAS (billboards), FUMAÇA, BRASAS, CINZA caindo
  const chamaMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uT: { value: 0 } },
    vertexShader: `attribute vec4 dado; varying vec2 vUv; varying vec4 vD; uniform float uT;
      void main(){ vUv = uv; vD = dado; vec4 mv = modelViewMatrix * vec4(dado.xyz, 1.0); mv.xy += (uv - vec2(0.5, 0.15)) * vec2(0.34, 0.62) * position.z; gl_Position = projectionMatrix * mv; }`,
    fragmentShader: `uniform float uT; varying vec2 vUv; varying vec4 vD;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float rn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f); return mix(mix(h(i), h(i+vec2(1,0)), f.x), mix(h(i+vec2(0,1)), h(i+vec2(1,1)), f.x), f.y); }
      void main(){ vec2 p = vUv; float s = vD.w;
        float n = rn(vec2(p.x * 5.0 + s * 17.0, p.y * 4.0 - uT * 6.0 + s * 9.0)) * 0.6 + rn(vec2(p.x * 11.0, p.y * 9.0 - uT * 11.0 + s)) * 0.4;
        float forma = (1.0 - abs(p.x - 0.5) * 2.0 * (1.0 + p.y)) * (1.0 - p.y) * 1.6;
        float f = smoothstep(0.35, 0.95, forma * (0.35 + n * 0.95)); if (f < 0.02) discard;
        vec3 c = mix(vec3(0.85, 0.12, 0.02), vec3(1.0, 0.62, 0.15), smoothstep(0.2, 0.7, f)); c = mix(c, vec3(1.0, 0.92, 0.6), smoothstep(0.75, 1.0, f));
        gl_FragColor = vec4(c * f * 0.75, f * 0.7); }` });
  const NCH = FOCOS.length ? 48 : 0, chGeo = new THREE.BufferGeometry(), chPos = new Float32Array(NCH * 4 * 3), chUv = new Float32Array(NCH * 4 * 2), chDado = new Float32Array(NCH * 4 * 4), chInd = [];
  for (let c = 0; c < NCH; c++) { for (let q = 0; q < 4; q++) { chUv[(c * 4 + q) * 2] = q % 2; chUv[(c * 4 + q) * 2 + 1] = q < 2 ? 0 : 1; } chInd.push(c * 4, c * 4 + 1, c * 4 + 3, c * 4, c * 4 + 3, c * 4 + 2); }
  chGeo.setAttribute('position', new THREE.BufferAttribute(chPos, 3)); chGeo.setAttribute('uv', new THREE.BufferAttribute(chUv, 2)); chGeo.setAttribute('dado', new THREE.BufferAttribute(chDado, 4)); chGeo.setIndex(chInd);
  const chamas = new THREE.Mesh(chGeo, chamaMat); chamas.frustumCulled = false; chamas.renderOrder = 3; grupo.add(chamas);
  const bol = bolinhaTex();
  const sistema = (n, op) => { const g = new THREE.BufferGeometry(), p = new Float32Array(n * 3), c = new Float32Array(n * 3); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('color', new THREE.BufferAttribute(c, 3));
    const m = new THREE.Points(g, new THREE.PointsMaterial({ size: op.tam, map: bol, alphaTest: .01, vertexColors: true, transparent: true, depthWrite: false, opacity: op.opac ?? 1, blending: op.aditivo ? THREE.AdditiveBlending : THREE.NormalBlending })); m.frustumCulled = false; grupo.add(m); return { g, p, c, n }; };
  const FUMO = sistema(FOCOS.length ? 260 : 1, { tam: 1.1, opac: .5 }), BRASA = sistema(FOCOS.length ? 420 : 1, { tam: .05, aditivo: true }), CINZA = sistema(o.cinza ? 500 : 1, { tam: .035, opac: .85 });
  const frente = t => { const f = []; if (!FOCOS.length) return f; for (let n = 0; n < N; n++) { const d = t - queima[n]; if (d > -.15 && d < .2) f.push(n); } return f; };
  const fogoLuz = new THREE.Vector3();
  const atualizar = (t, camera) => {
    simularAte(t);
    // triângulos rasgados: um triângulo com alguma aresta esticada além de 1,7× o tamanho em repouso SOME (o pano abre de verdade, sem fio esticado)
    const d2 = (a, b) => { const ex = pos[a * 3] - pos[b * 3], ey = pos[a * 3 + 1] - pos[b * 3 + 1], ez = pos[a * 3 + 2] - pos[b * 3 + 2]; return ex * ex + ey * ey + ez * ez; };
    const lim = 1.7 * 1.7 * (dx * dx + dy * dy); let ni = 0;
    for (let t3 = 0; t3 < BASE.length; t3 += 3) { const a = BASE[t3], b = BASE[t3 + 1], c = BASE[t3 + 2];
      if (d2(a, b) > lim || d2(b, c) > lim || d2(a, c) > lim) continue; IDX[ni++] = a; IDX[ni++] = b; IDX[ni++] = c; }
    geo.index.needsUpdate = true; geo.setDrawRange(0, ni);
    geo.attributes.position.needsUpdate = true; geo.computeVertexNormals();
    // a cinza: a cor some aos poucos
    if (o.cinza) U.uCinza.value = Math.min(1, Math.max(0, (t - o.cinza.t0) / o.cinza.dur));
    let nsel = 0;
    if (NCH) { const fr = frente(t); const sel = fr.length ? fr.filter(n => hash(n * 3.7) < Math.min(1, NCH / fr.length * 1.4)).slice(0, NCH) : []; nsel = sel.length;
      fogoLuz.set(0, 0, 0); for (let c = 0; c < NCH; c++) { const n = sel[c]; const b = c * 4;
        for (let q = 0; q < 4; q++) { const k = (b + q) * 3; if (n === undefined) { chPos[k + 2] = 0; chDado[(b + q) * 4 + 1] = -99; continue; }
          const d = t - queima[n], tam = (.45 + .7 * Math.sin(Math.min(1, (d + .15) / .35) * Math.PI) * (.6 + .6 * hash(n))) * (o.escFogo ?? 1);
          chPos[k] = 0; chPos[k + 1] = 0; chPos[k + 2] = tam; chDado[(b + q) * 4] = pos[n * 3]; chDado[(b + q) * 4 + 1] = pos[n * 3 + 1]; chDado[(b + q) * 4 + 2] = pos[n * 3 + 2] + .02; chDado[(b + q) * 4 + 3] = hash(n * 1.3); }
        if (n !== undefined) fogoLuz.add(new THREE.Vector3(pos[n * 3], pos[n * 3 + 1], pos[n * 3 + 2])); }
      chGeo.attributes.position.needsUpdate = true; chGeo.attributes.dado.needsUpdate = true; chamaMat.uniforms.uT.value = t;
      fogoLuz.multiplyScalar(1 / Math.max(1, nsel)).add(new THREE.Vector3(0, .25, .45)); grupo.localToWorld(fogoLuz); }
    const fogoI = Math.min(1.4, nsel / 18) * (.85 + .15 * Math.sin(t * 17) * Math.sin(t * 7.3));
    U.uT.value = t; U.uFogo.value.copy(nsel ? fogoLuz : grupo.localToWorld(new THREE.Vector3(1, .6, .8))); U.uFogoI.value = FOCOS.length ? .25 + fogoI : 0; U.uOlho.value.copy(camera.position);
    let kf = 0, kb = 0;
    if (FOCOS.length) for (let e = 0; e < 60; e++) { const t0 = Math.floor(t * 8 - e) / 8; if (t0 < 0) continue; const fr0 = frente(t0); if (!fr0.length) continue;
      for (let s = 0; s < 3; s++) { const n = fr0[Math.floor(hash(e * 13 + s * 7 + t0 * 3) * fr0.length)], u = t - t0, bx = X0 + (n % NX) * dx, by = Y0 + Math.floor(n / NX) * dy;
        if (kf < FUMO.n && s === 0 && u < 6.5) { FUMO.p[kf * 3] = bx + 2.0 * u * .45 + .3 * Math.sin(u + e); FUMO.p[kf * 3 + 1] = by + .55 * u; FUMO.p[kf * 3 + 2] = .1 + .2 * Math.sin(e);
          const a = .55 * (1 - u / 6.5) * Math.min(1, u * 2); FUMO.c[kf * 3] = a * .42; FUMO.c[kf * 3 + 1] = a * .32; FUMO.c[kf * 3 + 2] = a * .28; kf++; }
        if (kb < BRASA.n && u < 2.5) { const r1 = hash(e * 3 + s), r2 = hash(e * 5 + s * 11); BRASA.p[kb * 3] = bx + (1.3 + r1) * u * .7; BRASA.p[kb * 3 + 1] = by + (.35 + r2) * u - .15 * u * u * (s === 2 ? 3 : 0);
          BRASA.p[kb * 3 + 2] = (r1 - .5) * .6 * u; const a = 1 - u / 2.5; BRASA.c[kb * 3] = a * 1.3; BRASA.c[kb * 3 + 1] = a * (.45 + .3 * r2); BRASA.c[kb * 3 + 2] = a * .08; kb++; } } }
    for (let i = kf; i < FUMO.n; i++) FUMO.p[i * 3 + 1] = -99; for (let i = kb; i < BRASA.n; i++) BRASA.p[i * 3 + 1] = -99;
    FUMO.g.attributes.position.needsUpdate = FUMO.g.attributes.color.needsUpdate = true; BRASA.g.attributes.position.needsUpdate = BRASA.g.attributes.color.needsUpdate = true;
    if (o.cinza) for (let i = 0; i < CINZA.n; i++) { const r1 = hash(i * 1.7), r2 = hash(i * 3.1), r3 = hash(i * 5.3), per = 5 + 4 * r3, u = ((t * (.18 + .1 * r2) + r1) % 1);
      CINZA.p[i * 3] = -1 + r2 * (LX + 3) + .25 * Math.sin(t * .8 + i); CINZA.p[i * 3 + 1] = LY + 1.5 - u * (LY + 4); CINZA.p[i * 3 + 2] = (r3 - .5) * 3;
      const a = .5 + .5 * r1; CINZA.c[i * 3] = a * .55; CINZA.c[i * 3 + 1] = a * .53; CINZA.c[i * 3 + 2] = a * .5; }
    if (o.cinza) CINZA.g.attributes.position.needsUpdate = CINZA.g.attributes.color.needsUpdate = true;
    return { fogoI, nsel };
  };
  return { grupo, pano, atualizar, simularAte, pos, NX, NY, LX, LY, uniforms: U, fogoLuz };
}
