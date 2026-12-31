// LUCAS, ERMAC, AFTON e MIFI (31/12): vídeo curto de apresentação, cada um no seu lugar. 0–3,8 s volta completa · 3,8–6,4 s de perto · 6,4–9 s vem andando
import * as P from './ps1.js'; import * as E4 from './elenco4.js'; import * as R from './rosto.js'; import * as ES from './estadio.js'; import * as FL from './floresta.js'; import * as RU from './rua.js'; import * as TL from './torcida_longe.js';
const { THREE } = P, li = (t, a, b) => { const k = Math.min(1, Math.max(0, (t - a) / (b - a))); return k * k * (3 - 2 * k); };
const DIA = { fundo: '#8fb4d6', nevoa: { cor: '#9dbcd6', perto: 60, longe: 190 }, luz: { keyDir: [-.45, .75, .55], keyCor: '#efe6d2', fillDir: [.8, .2, .3], fillCor: '#58667a', amb: '#6a6e74' } };
const NOITE = { fundo: '#141c2e', nevoa: { cor: '#182338', perto: 5, longe: 30 }, luz: { keyDir: [-.4, .8, .55], keyCor: '#a9b8dc', fillDir: [.8, .1, .3], fillCor: '#3a4468', amb: '#444c66' } };
const TARDE = { fundo: '#d89a6a', nevoa: { cor: '#d8a070', perto: 16, longe: 90 }, luz: { keyDir: [.4, .6, .65], keyCor: '#f0d2a8', fillDir: [-.8, .2, .3], fillCor: '#5c5a78', amb: '#6c625e' } };
// torcida na arquibancada do fundo: o povo da série congelado em duas poses, pulando cada um no seu tempo
async function torcida(cena, x0, z0) {
  const T = [], hs = i => { const s = Math.sin(i * 127.1 + 3.7) * 43758.5453; return s - Math.floor(s); }, MT = new THREE.Matrix4(), Q = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), V = new THREE.Vector3(), E = new THREE.Vector3(), tmp = new THREE.Group();
  for (const [n, clip] of [[1, 'm_block_high'], [2, 'm_idle_neutral'], [3, 'm_idle_relaxed_weight_shift'], [4, 'u_Idle_Talking_Loop'], [5, 'm_idle_neutral'], [6, 'm_block_high'], [8, 'm_idle_neutral'], [10, 'u_Idle_Talking_Loop']]) { const a = await E4.ator('povo' + String(n).padStart(2, '0')); tmp.add(a.obj); a.pose(clip, clip === 'm_block_high' ? .45 * a.dur(clip) : 1.1); const R = TL.congela(a); a.obj.removeFromParent(); T.push({ n: 0, I: R.map(([g, m]) => { const I = new THREE.InstancedMesh(g, TL.lisa(m), 60); I.frustumCulled = false; cena.add(I); return I; }) }); }
  const G = []; for (let k = 0; k < 13; k++) for (let i = 0; i < 46; i++) { const s = k * 61 + i; if (hs(s) < .42) continue; const t = T[Math.floor(hs(s + .3) * T.length)]; if (t.n >= 60) continue; G.push({ t, id: t.n++, x: x0 + (i - 22.5) * 1.05 + (hs(s + .6) - .5) * .5, y: .5 * (k + 1) + .02, z: z0 - (34 + 4 + k * .8 + .25), ry: (hs(s + .8) - .5) * .5, f: hs(s + .9) * 6, p: hs(s + .2) < .55 ? .20 : .02 }); }
  T.forEach(t => t.I.forEach(I => { I.count = t.n; }));
  return t => { G.forEach(p => { MT.compose(V.set(p.x, p.y + p.p * Math.abs(Math.sin(t * 5.2 + p.f)), p.z), Q.setFromAxisAngle(UP, p.ry), E.setScalar(1)); p.t.I.forEach(I => I.setMatrixAt(p.id, MT)); }); T.forEach(t => t.I.forEach(I => { I.instanceMatrix.needsUpdate = true; })); };
}
export const FICHA = {
  lucas: { H: 1.60, L: DIA, anda: 'walk', perto: 'm_idle_neutral' }, mifi: { H: 1.78, L: DIA, anda: 'run', perto: 'm_idle_neutral' },
  ermac: { H: 1.60, L: NOITE, anda: 'walk', perto: 'm_idle_neutral' }, afton: { H: 1.82, L: TARDE, anda: 'walk', perto: 'talk', perto2: 'm_idle_neutral', fala: true },
};
export async function apresenta(quem) {
  const F = FICHA[quem], h = F.H - .17, S = P.palco({ divisor: 2, tremor: 0, fov: 30, cam: [0, 1, 5], alvo: [0, .95, 0], ...F.L }); let em = () => {}, chao = 0, X0 = 0, Z0 = 0;
  if (quem === 'lucas' || quem === 'mifi') { await ES.estadio(S.scene, { degraus: 14, x: quem === 'mifi' ? -30 : 0, z: quem === 'mifi' ? 0 : -14, rede: true, ...(quem === 'lucas' ? { cadeira: ['#2a2a2e', '#141416', '#d8d8d4'], faixa: '#1a1a1c' } : {}) }); em = await torcida(S.scene, 0, quem === 'mifi' ? 0 : -14); chao = .05; }
  else if (quem === 'ermac') { const f = await FL.floresta(S.scene, { raio: 34, n: 170, moitas: 420, cx: 0, cz: 0, livre: (x, z) => Math.hypot(x, z) < 4.4 || (z > 0 && Math.abs(x) < 3 && z < 9), extras: [[-3.2, -3.8, .34, 17], [3.9, -4.2, .42, 18], [-5.6, -1.4, .30, 16], [5.4, -.8, .32, 17]] }); em = t => f.em?.(t); }
  else { const r = await RU.rua(S.scene, { hora: 'tarde' }); em = t => { r.em(t); r.AND.forEach(a => { a.c.visible = false; }); }; X0 = 9; Z0 = 6.2; chao = .02; }
  const a = await E4.ator(quem); S.scene.add(a.obj); const cam = (c, m) => { S.camera.position.set(...c); S.camera.lookAt(...m); };
  S.update = t => { em(t); let c, m, o = {}; a.obj.position.set(0, chao, 0); a.obj.rotation.y = 0;
    if (t < 3.8) { a.pose(F.perto, t); a.obj.rotation.y = li(t, .2, 3.7) * Math.PI * 2; c = [0, F.H * .66, 4.35 - .2 * t / 3.8]; m = [0, F.H * .5, 0]; }
    else if (t < 6.4) { const D = li(t, 3.7, 4.9); F.perto2 ? a.pose(F.perto, t, F.perto2, li(t, 3.8, 4.6)) : a.pose(F.perto, t); const k = li(t, 3.8, 6.4); c = [.55 - .75 * k, h - .02, 1.72 - .12 * k]; m = [0, h - .13, 0]; const c0 = [0, F.H * .66, 4.15], m0 = [0, F.H * .5, 0]; c = c.map((v, i) => c0[i] + (v - c0[i]) * D); m = m.map((v, i) => m0[i] + (v - m0[i]) * D); o = F.fala ? { boca: Math.max(0, Math.sin(t * 13) * .5 + Math.sin(t * 7.3) * .4) * .8 } : { boca: 0 }; o.pisca = Math.max(0, 1 - Math.abs(t - 5.1) / .1); }
    else { const k = t - 6.4, w = a.passada / a.dur(F.anda) * (F.anda === 'run' ? 1.9 : 1), z = (F.anda === 'run' ? -5.5 : -2.4) + w * k; a.pose(F.anda, k); a.obj.position.z = z; const zc = F.anda === 'run' ? Math.max(3.4, z + 2.6) : z + 3.5; c = [.8, F.H * .66, zc]; m = [0, F.H * .54, z]; }
    a.obj.position.x += X0; a.obj.position.z += Z0; for (const p of [c, m]) { p[0] += X0; p[1] += chao; p[2] += Z0; } cam(c, m); R.rosto(a, t, { semente: 6, ...o }); };
  return S;
}
