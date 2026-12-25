// EQUIPAMENTO DO EP2 · PARTE 2 (desenho próprio): asa mecânica do Corsa, katanas do Phantom amarelo, sumiço do Phantom.
//   const AS = asas(A);  AS.em(k, t, { gas, inc, bate })      k 0 = dobrada na mochila, 1 = aberta (dobra placa por placa); gas 0–1 = turbina
//   const KT = katanas(A);  KT.costas(q) / KT.mao(q, C, o) / KT.guarda(q, C, u)   u 0→1: por cima do ombro, encosta no trilho, clique em u = .72
//   const IN = invisivel(A, [objs]);  IN.em(alt, k, t)        alt = altura (m) até onde ele já está pintado; k = quanto o ar treme
// A = ator (E4.ator) já na cena, na pose neutra, em 0,0,0 olhando pra +z.
import * as P from './ps1.js'; import * as E2 from './ep2.js';
const { THREE } = P, { v3, hsh } = E2, s = P.suave, L = P.lerp, cl = P.clamp, PI = Math.PI, sen = Math.sin, DS = THREE.DoubleSide;
const W = (A, n) => A.osso(n).getWorldPosition(v3());
const chapa = (cor, sem = 0) => P.textura(32, 64, (x, w, h, r) => { const c = new THREE.Color(cor); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const k = .80 + .28 * r() - (i % 16 === 0 ? .28 : 0) - (j % 21 === 0 ? .28 : 0) + (i % 16 === 1 ? .16 : 0); x.fillStyle = `rgb(${c.r * 255 * k | 0},${c.g * 255 * k | 0},${c.b * 255 * k | 0})`; x.fillRect(i, j, 1, 1); } for (let i = 0; i < 10; i++) { x.fillStyle = '#c4c8c0'; x.fillRect(r() * 32, r() * 64, 1 + r() * 4, 1); } for (let i = 0; i < 5; i++) { x.fillStyle = '#2a241c'; x.fillRect(r() * 30, r() * 60, 2, 2); } }, { niveis: 0 });
const halo = () => P.textura(48, 48, (x, w) => { const k = x.createRadialGradient(24, 24, 0, 24, 24, 24); k.addColorStop(0, '#fff'); k.addColorStop(.25, '#8a8a8a'); k.addColorStop(1, '#000'); x.fillStyle = k; x.fillRect(0, 0, w, w); }, { niveis: 0 });
const brilho = (tx, cor, tam) => { const q = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, color: new THREE.Color(cor), blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, fog: false })); q.scale.setScalar(tam); return q; };
// prende um grupo num osso, posto em coordenadas do mundo com o ator na pose neutra
const cola = (A, osso, g) => { (A.obj.parent ?? A.obj).add(g); g.updateMatrixWorld(true); A.osso(osso).attach(g); return g; };

// ═══════════ ASA MECÂNICA ═══════════
const AMB = '#ffb030';
export function asas(A, o = {}) {
  A.obj.updateMatrixWorld(true); const HL = halo(), aco = P.mat({ mapa: chapa('#7c8478'), lados: DS }), oliva = P.mat({ mapa: chapa('#4c5438'), lados: DS }), esc = P.mat({ cor: '#1e2220', lados: DS }), cobre = P.mat({ cor: '#8a6a3c', lados: DS }), lz = P.mat({ cor: AMB, semLuz: true, lados: DS });
  const c3 = W(A, 'spine.003'), g = new THREE.Group(); g.position.set(c3.x, c3.y - .06, c3.z - (o.costas ?? .165));
  // mochila: casco, coluna, duas turbinas, alças
  g.add(P.caixa(.25, .36, .085, oliva, { pos: [0, 0, -.01] }), P.caixa(.10, .40, .05, esc, { pos: [0, 0, -.065] }), P.caixa(.20, .05, .10, aco, { pos: [0, .165, -.02] }), P.caixa(.012, .22, .012, lz, { pos: [0, .02, -.094] }));
  const TB = [], JT = []; for (const a of [-1, 1]) { const t = new THREE.Group(); t.position.set(a * .115, -.13, -.075); t.add(P.cilindro(.050, .043, .20, esc, { seg: 8 }), P.cilindro(.054, .054, .022, aco, { pos: [0, .07, 0], seg: 8 }), P.cilindro(.048, .056, .05, aco, { pos: [0, -.115, 0], seg: 8 }), P.cilindro(.036, .036, .012, lz, { pos: [0, -.137, 0], seg: 8 })); g.add(t); TB.push(t); for (let i = 0; i < 4; i++) { const q = brilho(HL, ['#fff4d0', '#ffc050', '#ff8a24', '#b84010'][i], .1); t.add(q); JT.push({ q, i, a }); } }
  // asa: 3 tramos por lado; cada tramo é uma longarina que estica e um leque de placas
  const TR = [{ n: 4, l0: .15, l1: .46, p: [.40, .52] }, { n: 5, l0: .17, l1: .56, p: [.52, .60] }, { n: 6, l0: .15, l1: .50, p: [.58, .34] }];
  const placa = (len, larg, m, luz) => { const q = new THREE.Group(), f = new THREE.Shape(); [[-larg * .46, .02], [larg * .5, .02], [larg * .5, -len * .80], [larg * .10, -len], [-larg * .46, -len * .90]].forEach(([x, y], i) => i ? f.lineTo(x, y) : f.moveTo(x, y)); const e = new THREE.ExtrudeGeometry(f, { depth: .007, bevelEnabled: false }), uv = e.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 3.4, uv.getY(i) * 1.9); q.add(P.malha(e, m), P.caixa(.010, len * .82, .013, esc, { pos: [-larg * .30, -len * .42, .004] })); if (luz) q.add(P.caixa(.010, len * .20, .012, lz, { pos: [larg * .30, -len * .64, .004] })); return q; };
  const LD = [1, -1].map(sg => { const raiz = new THREE.Group(); raiz.position.set(sg * .115, .10, -.055); raiz.scale.x = sg; g.add(raiz); let pai = raiz; const T = TR.map((d, i) => { const j = new THREE.Group(); pai.add(j); const lon = P.caixa(1, .052 - .009 * i, .038 - .006 * i, i % 2 ? aco : esc, { pos: [.5, 0, 0] }), cx = new THREE.Group(); cx.add(lon); j.add(cx); const pis = P.cilindro(.010, .010, 1, cobre, { pos: [.5, -.034, 0], rot: [0, 0, PI / 2], seg: 6 }); cx.add(pis); const dob = P.cilindro(.040 - .006 * i, .040 - .006 * i, .066, aco, { rot: [PI / 2, 0, 0], seg: 8 }); j.add(dob, P.cilindro(.018, .018, .074, lz, { rot: [PI / 2, 0, 0], seg: 8 })); const PL = Array.from({ length: d.n }, (_, k) => { const u = k / (d.n - 1), q = placa(L(d.p[0], d.p[1], u), .148 - .012 * i, k % 2 ? aco : oliva, k % 2 === i % 2); j.add(q); return { q, u, k }; }); const pon = new THREE.Group(); j.add(pon); pai = pon; return { j, cx, PL, pon, d, i }; }); return { raiz, T, sg }; });
  cola(A, o.osso ?? 'spine.003', g);
  // traje: visor num olho, luz fraca nas juntas
  const LUZ = [], tira = (osso, p, w, h, d, r = [0, 0, 0]) => { const q = new THREE.Group(); q.position.copy(p); q.rotation.set(...r); q.add(P.caixa(w * 1.5, h * 1.35, d * .8, esc, {}), P.caixa(w, h, d, lz, {})); cola(A, osso, q); LUZ.push(q); return q; };
  const E = { g, LD, TB, lz, tira, k: 0,
    em(k, t, q = {}) { E.k = k; const tr = (q.gas ?? 0) * .012 * sen(t * 43), inc = q.inc ?? 0;
      for (const { T, sg } of LD) { const w = (a, b) => { const u = cl((k - a) / (b - a)), v = 1 - (1 - u) ** 2.2; return v + (u > 0 && u < 1 ? .05 * sen(u * PI) : 0); };      // abre com um passinho de sobra no fim
        const est = [w(.10, .46), w(.26, .66), w(.44, .84)], gir = [w(0, .42), w(.16, .62), w(.34, .82)], A0 = [-1.42, 2.86, -2.80], A1 = [.42 + (q.sobe ?? 0), -.20, -.34], bt = q.bate ? .10 * q.bate * sen(t * 7.4 - .5 * sg * (q.assim ?? 0)) : 0;
        T.forEach((d, i) => { const len = L(d.d.l0, d.d.l1, est[i]); d.j.rotation.z = L(A0[i], A1[i], gir[i]) + bt * (1 + i * .8) * gir[i] + tr * i + sg * inc * .12 * (i + 1) * gir[i]; d.j.rotation.y = L(0, i ? .10 : .22, gir[i]); d.j.position.z = i ? -.018 : 0; d.cx.scale.x = len; d.pon.position.x = len;
          d.PL.forEach(({ q: m, u, k: n }) => { const ab = w(.40 + .13 * i + .035 * n, .70 + .10 * i + .025 * n); m.position.set(L(-.02, len * (.06 + .94 * u), est[i]), L(.0, -.012, ab), .016 + .0085 * n); m.rotation.z = L(PI / 2, L([-.10, .02, .16][i], [.10, .26, 1.02][i], u) + .03 * sen(t * 5 + n + i * 2) * (q.gas ?? 0), ab); const e = L(.40, 1, ab); m.scale.set(L(.55, 1, ab), e, 1); }); }); }
      const gas = q.gas ?? 0; TB.forEach((b, i) => { b.rotation.x = q.bico ?? .42; }); for (const j of JT) { const f = 1 + .22 * sen(t * 47 + j.i * 2 + j.a) + .12 * sen(t * 71 + j.i); j.q.visible = gas > .02; j.q.position.set(0, -.16 - j.i * .10 * gas * f, 0); j.q.scale.setScalar(Math.max(.001, (.20 - .03 * j.i) * (.4 + .8 * gas) * f)); }
      const p = .55 + .10 * sen(t * 2.1) + .45 * Math.max(gas, q.luz ?? 0); lz.uniforms.uCor.value.set(AMB).multiplyScalar(p); g.updateMatrixWorld(true); return E; } };
  return E;
}
// traje do Corsa: visor e filetes de luz (mede o corpo dele)
export function trajeCorsa(A, AS, o = {}) { const p = n => W(A, n), h = p('spine.005'); const R = {};
  for (const [q, sg] of [['L', 1], ['R', -1]]) { const e = p('forearm.' + q), m = p('hand.' + q), c = p('shin.' + q), y = m.clone().sub(e).normalize(); const g = new THREE.Group(); g.position.copy(e).lerp(m, .52); g.quaternion.setFromUnitVectors(v3(0, 1, 0), y); const fo = P.mat({ mapa: chapa('#4c5438'), lados: DS }), ac = P.mat({ cor: '#7c8478' }); g.add(P.cilindro(.062, .054, .15, fo, { seg: 9 }), P.cilindro(.064, .064, .016, ac, { pos: [0, -.07, 0], seg: 9 }), P.cilindro(.057, .057, .016, ac, { pos: [0, .07, 0], seg: 9 }), P.caixa(.012, .09, .012, AS.lz, { pos: [sg * .058, 0, .012] })); cola(A, 'forearm.' + q, g); R['br' + q] = g;
    const u = p('upper_arm.' + q); AS.tira('upper_arm.' + q, u.clone().add(v3(sg * .075, -.02, .02)), .014, .075, .014, [0, 0, sg * .2]); AS.tira('shin.' + q, c.clone().add(v3(sg * .01, -.02, .085)), .05, .012, .012); }
  if (o.visor !== false) { const g = new THREE.Group(), [vx, vy, vz] = o.visor ?? [.058, .098, .075]; g.position.copy(h).add(v3(vx, vy, vz)); const ac = P.mat({ cor: '#3a4038' }), lente = P.mat({ cor: '#ff9a20', semLuz: true }); g.add(P.cilindro(.022, .026, .026, ac, { rot: [PI / 2, 0, 0], seg: 8 }), P.cilindro(.016, .016, .030, lente, { rot: [PI / 2, 0, 0], seg: 8 }), P.caixa(.012, .014, .13, ac, { pos: [.030, .004, -.065] }), P.caixa(.020, .040, .034, ac, { pos: [.032, .002, -.12] })); g.rotation.y = o.visorRy ?? .75; const b = brilho(halo(), '#c86a10', .10); b.position.z = .03; g.add(b); cola(A, 'spine.005', g); R.visor = g; R.brilho = b; R.lente = lente; }
  return R; }

// ═══════════ KATANAS ═══════════ +y = ponta, +x = lado do fio; origem no meio do cabo
const curva = u => .050 * u * u;
export function katana(cor = '#f2c21a') { const g = new THREE.Group(), N = 10, LB = .70, Y0 = .135, lam = P.mat({ cor: '#dfe6ec' }), dor = P.mat({ cor: '#14161a' }), luz = P.mat({ cor, semLuz: true }), pr = P.mat({ cor: '#101114' }), am = P.mat({ cor }), ac = P.mat({ cor: '#8a929a' });
  const faz = (a, b, d, m, z = 0) => { const p = [], q = []; for (let i = 0; i <= N; i++) { const u = i / N, x = -curva(u), t = u > .90 ? (1 - u) / .10 : 1; p.push([x + b * t - (1 - t) * .012, Y0 + u * LB]); q.push([x + a, Y0 + u * LB - (1 - t) * .010]); } const f = new THREE.Shape([...p, ...q.reverse()].map(([x, y]) => new THREE.Vector2(x, y))), e = P.malha(new THREE.ExtrudeGeometry(f, { depth: d, bevelEnabled: false }), m); e.position.z = z - d / 2; g.add(e); return e; };
  faz(.001, .0165, .0045, lam); faz(-.0125, .002, .0085, dor); for (let i = 0; i < N - 1; i++) { const u = (i + .5) / N; g.add(P.caixa(.0028, LB / N * .72, .0095, luz, { pos: [-curva(u) - .0045, Y0 + u * LB, 0], rot: [0, 0, Math.atan(2 * .05 * u / LB)] })); }
  // guarda sextavada, habaki, cabo trançado, pomo
  g.add(P.cilindro(.040, .040, .010, ac, { pos: [0, .122, 0], seg: 6 }), P.cilindro(.030, .030, .013, pr, { pos: [0, .122, 0], seg: 6 }), P.caixa(.031, .026, .013, am, { pos: [.002, .140, 0] }), P.cilindro(.0145, .0155, .235, pr, { pos: [0, 0, 0], seg: 7 }), P.cilindro(.0175, .0165, .020, ac, { pos: [0, -.122, 0], seg: 6 }));
  for (let i = 0; i < 7; i++) g.add(P.caixa(.034, .0075, .034, am, { pos: [0, -.092 + i * .031, 0], rot: [0, i * .4, i % 2 ? .42 : -.42] })); return Object.assign(g, { luz, LB, Y0, ponta: (u = 1) => g.localToWorld(v3(-curva(u), Y0 + u * LB, 0)) }); }
export function katanas(A, o = {}) {
  A.obj.updateMatrixWorld(true); const c3 = W(A, 'spine.003'), cena = A.obj.parent, B = new THREE.Group(); B.position.copy(c3); const pr = P.mat({ cor: '#15171b' }), ac = P.mat({ cor: '#6c747c' }), R = {}, ZB = o.costas ?? .150;
  B.add(P.caixa(.17, .15, .034, pr, { pos: [0, -.02, -ZB + .012] }), P.caixa(.075, .075, .018, ac, { pos: [0, -.02, -ZB - .012], rot: [0, 0, PI / 4] }));
  // sg do ombro onde fica o cabo: L = esquerdo. O trilho cruza pra baixo pro outro lado; um passa 3 cm atrás do outro
  for (const [q, sg] of [['L', 1], ['R', -1]]) { const t = new THREE.Group(), z = -ZB - (q === 'L' ? .030 : .066); t.position.set(sg * .205, .235, z); const d = v3(-sg * .52, -.85, 0).normalize(); t.quaternion.setFromUnitVectors(v3(0, 1, 0), d); if (sg < 0) t.rotateY(PI); const lz = P.mat({ cor: '#f2c21a', semLuz: true });
    t.add(P.caixa(.022, .62, .010, pr, { pos: [-.010, .43, .014] })); for (const y of [.17, .42, .66]) { const x = -curva((y - .135) / .70); t.add(P.caixa(.050, .030, .012, ac, { pos: [x, y, .014] })); for (const a of [-1, 1]) t.add(P.caixa(.008, .026, .022, ac, { pos: [x + a * .025, y, .002] })); t.add(P.caixa(.010, .010, .015, lz, { pos: [x + .012, y, .014] })); }
    B.add(t); const k = katana(); cena.add(k); R[q] = { t, k, lz, sg }; }
  // tiras do arreio na frente
  cola(A, 'spine.003', B); const Q1 = new THREE.Quaternion(), v = v3();
  const T = { B, R, casa(q) { const { t } = R[q]; t.updateWorldMatrix(true, false); return { p: t.getWorldPosition(v3()), r: t.getWorldQuaternion(new THREE.Quaternion()) }; },
    costas(q) { const { k, lz } = R[q], c = T.casa(q); k.position.copy(c.p); k.quaternion.copy(c.r); lz.uniforms.uCor.value.set('#f2c21a').multiplyScalar(1); k.luz.uniforms.uCor.value.set('#f2c21a').multiplyScalar(.45); k.updateMatrixWorld(true); },
    // na mão: dir = pra onde a ponta aponta, fio = pra onde o fio olha (mundo)
    solta(q, p, dir, fio, forca = 1) { const { k, lz } = R[q], y = dir.clone().normalize(), x = fio.clone().addScaledVector(y, -fio.dot(y)).normalize(), z = v3().crossVectors(x, y); k.position.copy(p); k.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, z)); lz.uniforms.uCor.value.set('#f2c21a').multiplyScalar(.12); k.luz.uniforms.uCor.value.set('#f2c21a').multiplyScalar(forca); k.updateMatrixWorld(true); },
    // guardando: de = { p, r } da lâmina solta. A ponta desce por trás do ombro, a lâmina fica paralela ao trilho a um palmo dele, escorrega e CLICA (u = .72). Devolve o ponto do cabo pra mão segurar
    guarda(q, u, de) { const { k, lz } = R[q], c = T.casa(q), qB = B.getWorldQuaternion(new THREE.Quaternion()), eixo = v3(0, 1, 0).applyQuaternion(c.r), tras = v3(0, 0, -1).applyQuaternion(qB), fora = v3(R[q].sg, 0, 0).applyQuaternion(qB), cima = v3(0, 1, 0).applyQuaternion(qB);
      const alto = c.p.clone().addScaledVector(cima, .20).addScaledVector(fora, .16).addScaledVector(tras, -.02), rA = c.r.clone(), antes = c.p.clone().addScaledVector(eixo, -.13).addScaledVector(tras, .10), a = s(0, .34, u), b = s(.28, .56, u), d = s(.56, .72, u);
      const p = de.p.clone().lerp(alto, a); if (a < 1) p.addScaledVector(fora, .10 * sen(PI * a)); p.lerp(antes, b).lerp(c.p, d * d); const r = de.r.clone().slerp(Q1.copy(rA).multiply(new THREE.Quaternion().setFromAxisAngle(v3(0, 0, 1), R[q].sg * .30)), s(.02, .42, u)).slerp(rA, s(.40, .60, u)); k.position.copy(p); k.quaternion.copy(r); const cq = u >= .72 ? Math.exp(-(u - .72) * 14) : 0; lz.uniforms.uCor.value.set('#f2c21a').multiplyScalar(u < .72 ? .12 : 1 + 1.5 * cq); k.luz.uniforms.uCor.value.set('#f2c21a').multiplyScalar(L(1, .45, s(.72, 1, u)) + cq); k.updateMatrixWorld(true); return k.position.clone(); } };
  T.costas('L'); T.costas('R'); return T;
}

// ═══════════ SUMIÇO ═══════════ o que está atrás dobra dentro do contorno dele; aparece de baixo pra cima, feito desenho sendo pintado
export function invisivel(A, extras = [], S = window.__S) {
  const sz = v3(); S.renderer.getSize(sz); const tx = new THREE.FramebufferTexture(S.W, S.H); tx.minFilter = tx.magFilter = THREE.NearestFilter; tx.generateMipmaps = false; const U = { tFundo: { value: tx }, uAlt: { value: 9 }, uK: { value: 1 }, uT: { value: 0 }, uPx: { value: new THREE.Vector2(S.W, S.H) }, uBorda: { value: new THREE.Color('#dff0ff') }, uTinta: { value: new THREE.Color('#ffd21e') } }; let quadro = -1;
  const M = []; const pega = m => { if (!m.isMesh || M.some(q => q.m === m)) return; const L0 = Array.isArray(m.material) ? m.material : [m.material], novo = L0.map(a => { if (!a.isShaderMaterial) return a; const b = new THREE.ShaderMaterial({ uniforms: { ...a.uniforms, ...U }, vertexColors: a.vertexColors, side: a.side, transparent: true, depthWrite: true,
      vertexShader: 'varying vec3 vNo; varying vec3 vOl; varying float vAl;\n' + a.vertexShader.replace(/\}\s*$/, '  vNo = normalize(mat3(viewMatrix) * N); vOl = normalize(-mv.xyz); vAl = wp.y; }'),
      fragmentShader: 'varying vec3 vNo; varying vec3 vOl; varying float vAl; uniform sampler2D tFundo; uniform float uAlt, uK, uT; uniform vec2 uPx; uniform vec3 uBorda, uTinta;\n' + a.fragmentShader.replace(/\}\s*$/, `
  float dente = 0.045 * sin(gl_FragCoord.x * 0.55 + uT * 9.0) + 0.03 * sin(gl_FragCoord.x * 1.7 - uT * 5.0);
  float d = vAl - (uAlt + dente);
  if (d > 0.0) { vec3 n = normalize(vNo); if (!gl_FrontFacing) n = -n; float r = pow(1.0 - clamp(dot(n, normalize(vOl)), 0.0, 1.0), 2.2);
    vec2 o = n.xy * (0.030 + 0.030 * r) * uK + 0.0035 * uK * vec2(sin(uT * 5.0 + vAl * 23.0), cos(uT * 4.1 + vAl * 17.0));
    vec3 f = texture2D(tFundo, clamp(gl_FragCoord.xy / uPx - o, 0.002, 0.998)).rgb; gl_FragColor = vec4(f * (1.0 + 0.10 * uK) + uBorda * r * 0.20 * uK, 1.0);
    if (d < 0.075) gl_FragColor.rgb = mix(uTinta * 1.25, gl_FragColor.rgb, smoothstep(0.0, 0.075, d)); }
}`) }); b.name = a.name; return b; }); const a0 = m.onBeforeRender; M.push({ m, velho: m.material, novo: Array.isArray(m.material) ? novo : novo[0], a0, ro: m.renderOrder }); };
  A.obj.traverse(pega); extras.forEach(e => e.traverse(pega));
  const copia = r => { const f = r.info.render.frame + ':' + U.uT.value; if (quadro === f) return; quadro = f; r.copyFramebufferToTexture(tx); };
  return { U, em(alt, k, t) { U.uAlt.value = alt; U.uK.value = k; U.uT.value = t; const lig = alt < 2.6; for (const q of M) { q.m.material = lig ? q.novo : q.velho; q.m.renderOrder = lig ? 4 : q.ro; q.m.onBeforeRender = lig ? copia : q.a0; } } };
}
