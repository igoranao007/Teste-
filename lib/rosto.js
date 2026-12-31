// ROSTO VIVO do elenco: boca pela voz, piscada e olhar. Só mexe em quem tem os ossos (jaw, eye.L/R, lid.L/R): atores *_rosto do elenco4.js.
//   import * as R from '../../lib/rosto.js';
//   A.pose('m_idle_neutral', t); R.rosto(A, t, { boca: fala('68', t, 'gusta'), semente: 1 });      // sempre DEPOIS do pose() do quadro
// boca 0…1 (volume da fala) · olhar [lado, cima] em −1…1 (sem ele: mexidinhas automáticas) · pisca 0…1 (sem ele: automática) · forca = tamanho das mexidinhas
// Tudo é função do tempo (nada de Math.random): o mesmo quadro sai sempre igual.
import * as P from './ps1.js';
const { THREE } = P;
const v = new THREE.Vector3(), q = new THREE.Quaternion(), X = new THREE.Vector3(1, 0, 0), BASE = new WeakMap();
const sorte = (n, s) => { const x = Math.sin(n * 127.1 + s * 311.7) * 43758.5453; return x - Math.floor(x); };
export function piscada(t, s = 0) {                                     // uma a cada ~3,4 s, com atraso sorteado; às vezes dupla
  const C = 3.4; let m = 0;
  for (const n of [Math.floor(t / C) - 1, Math.floor(t / C)]) { const c = n * C + .4 + 2.4 * sorte(n, s); for (const k of sorte(n, s + 9) > .8 ? [c, c + .26] : [c]) m = Math.max(m, 1 - Math.abs(t - k) / .09); }
  return Math.max(0, m);
}
export function olhada(t, s = 0) {                                      // o olho salta (0,07 s) e fica parado 0,9–1,7 s; na maioria das vezes volta pro centro
  const C = 1.3, alvo = n => { const r = sorte(n, s + 3); return r < .5 ? [0, 0] : [(sorte(n, s + 5) - .5) * 2, (sorte(n, s + 7) - .5) * 1.1]; };
  const n = Math.floor(t / C), ini = n * C + .4 * sorte(n, s + 1), k = Math.min(1, Math.max(0, (t - ini) / .07)), a = alvo(n - 1), b = alvo(n); return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k];
}
export function rosto(A, t, o = {}) {
  let B = BASE.get(A);
  if (!B) { B = {}; for (const n of ['jaw', 'eye.L', 'eye.R', 'lid.L', 'lid.R']) { const b = A.osso(n); if (b) B[n] = { b, p: b.position.clone(), q: A.bind(b).clone() }; } BASE.set(A, B); }
  const E = { abre: 5, olho: [.0022, .0010], repouso: 0, ...(A.rosto || {}), ...o }, s = o.semente ?? 0, f = o.forca ?? 1;
  if (A.face) {                                                         // rosto por troca de textura (Pedro): sem `boca` = a boca em "o" do modelo; com fala: fechada / "o" / aberta
    const [lx] = o.olhar ?? olhada(t, s).map(k => k * f), p = o.pisca ?? piscada(t, s), b = o.boca;
    A.face((p > .45 ? 'f' : lx > .45 ? 'e' : lx < -.45 ? 'd' : 'a') + (b == null ? 1 : b < .18 ? 0 : b < .62 ? 1 : 2)); return;
  }
  if (B.jaw) B.jaw.b.quaternion.copy(B.jaw.q).multiply(q.setFromAxisAngle(X, ((E.bocaBase || 0) * (1 - Math.min(1, Math.max(0, o.boca ?? 0) * 2)) + Math.min(1, Math.max(0, o.boca ?? 0)) * E.abre) * Math.PI / 180));
  const [ox, oy] = o.olhar ?? olhada(t, s).map(k => k * f), p = Math.max(E.repouso, o.pisca ?? piscada(t, s));
  for (const L of ['L', 'R']) {
    const e = B['eye.' + L], l = B['lid.' + L];
    if (e) e.b.position.copy(e.p).add(v.set(ox * E.olho[0], oy * E.olho[1], 0).multiplyScalar(1 / .1225).applyQuaternion(e.q));
    if (l && E.palpebra) l.b.position.copy(l.p).add(v.set(0, -p * E.palpebra[0], (E.palpebra[2] ? Math.min(1, p * E.palpebra[2]) : p) * E.palpebra[1]).multiplyScalar(1 / .1225).applyQuaternion(l.q));   // pálpebra do próprio modelo: desce por cima do olho (3º número: o avanço pra frente chega antes da descida)
    else if (l) l.b.scale.set(1, Math.max(.02, p), 1);
  }
}
