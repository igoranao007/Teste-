// CONVERSA (EP2): atuação de quem fala e de quem escuta, por cima de lib/vivo.js. Nada de boneco parado mexendo só a boca:
// peso troca de perna · quem fala empurra a frase com o corpo e a cabeça · quem ouve reage, desvia o olho, volta · mãos com chaves e arco · olho chega antes da cabeça.
//   const J = await relogio('c02');  J.v('gaul', t) = volume da voz · J.vs = volume lento (corpo) · J.em(id) início · J.fim(id) · J.falando(quem, t)
//   const A = atua(C, rosto?); A(t, { x, z, ry, quem, foco: [[t, [x,y,z]|() => vetor], …], maoL: [[t, {p, d, i, f, polo}|null], …], maoR, peso, humor })
import * as MA from './mao.js'; import * as P from './ps1.js'; import * as VV from './vivo.js';
const { THREE } = P, s = P.suave, vento = VV.vento, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export async function relogio(cena) {
  const D = await fetch(new URL(`../material/ep2/${cena}.json`, import.meta.url)).then(r => r.json()), F = D.falas, ids = Object.keys(F);
  const J = { D, dur: D.dur, em: id => F[id].t, fim: id => F[id].t + F[id].d, atual: (q, t) => ids.find(i => F[i].q === q && t >= F[i].t - .02 && t < F[i].t + F[i].d + .05),
    v: (q, t) => { const id = J.atual(q, t); return id ? D.voz[id][Math.floor((t - F[id].t) * 30)] ?? 0 : 0; } };
  J.vs = (q, t, w = .28) => { let a = 0, n = 0; for (let k = -4; k <= 4; k++) { const p = 1 - Math.abs(k) / 5; a += p * J.v(q, t + k * w / 4); n += p; } return a / n; };
  J.falando = (q, t) => { let m = 0; for (const i of ids) if (F[i].q === q) m = Math.max(m, s(F[i].t - .25, F[i].t + .1, t) * (1 - s(F[i].t + F[i].d, F[i].t + F[i].d + .5, t))); return m; };
  return J; }
const val = p => typeof p === 'function' ? p() : p.isVector3 ? p.clone() : v3(...p);
// ponto de atenção com transição (d = tempo de virada); olho = mesma conta adiantada
export function foco(t, K, d = .5) { let i = 0; while (i < K.length - 1 && t >= K[i + 1][0]) i++; const b = val(K[i][1]); if (!i) return b; const u = P.clamp((t - K[i][0]) / (K[i][2] ?? d)); if (u >= 1) return b; return val(K[i - 1][1]).lerp(b, u * u * (3 - 2 * u)); }
// o mesmo foco, mas girando em ÂNGULO a partir da cabeça: misturar os pontos faz o alvo passar colado (ou por trás) da cabeça e ela vira num quadro só.
// a virada dura o que o tamanho do giro pede (até ~200°/s) e uma chave que chega antes da outra acabar parte de onde a cabeça estava
export function focoGiro(t, K, h, ry) { const ang = p => { const x = p.x - h.x, z = p.z - h.z, r = Math.hypot(x, z); let y = Math.atan2(x, z) - ry; y = ((y + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI; return [P.clamp(y, -1.5, 1.5), P.clamp(Math.atan2(p.y - h.y, r), -1.1, 1.1), Math.max(.6, r)]; };
  let a = ang(val(K[0][1])); for (let i = 1; i < K.length && t >= K[i][0]; i++) { const b = ang(val(K[i][1])), D = Math.max(K[i][2] ?? .5, 1.5 * Math.hypot(b[0] - a[0], b[1] - a[1]) / 3.5), u = P.clamp((t - K[i][0]) / D), e = u * u * (3 - 2 * u); a = a.map((v, j) => v + (b[j] - v) * e); }
  const y = a[0] + ry, c = Math.cos(a[1]); return v3(h.x + Math.sin(y) * c * a[2], h.y + Math.sin(a[1]) * a[2], h.z + Math.cos(y) * c * a[2]); }
// mão por chaves: null = braço solto. p no espaço do corpo, a partir do ombro (a) ou absoluto no mundo (w: () => vetor)
export function mao(C, q, t, K, vs) { if (!K?.length) return; let i = 0; if (t < K[0][0]) return; while (i < K.length - 1 && t >= K[i + 1][0]) i++; let [t0, b, d = .5] = K[i], a = i ? K[i - 1][1] : null; const u = P.clamp((t - t0) / d), e = u * u * (3 - 2 * u); if (!a && !b) return;
  // saída e entrada pelo braço pendurado: a palma vira junto com o braço em vez de rodar 180° parada no ar (C.maoSuave, ligado pela lib/cena.js)
  let wS = null; if (C.maoSuave && (!a || !b)) { const sb = q === 'L' ? 1 : -1, BX = { p: [.07, -.5, .1], d: [-sb * .05, -1, .18], i: [-sb * .1, .18, 1], f: .2, vivo: .2 }; if (!a) { a = BX; wS = s(0, .3, u); } else { b = BX; if (u >= 1) return; wS = 1 - s(.7, 1, u); } }
  const sg = q === 'L' ? 1 : -1, pos = m => m.w ? val(m.w) : C.W('upper_arm.' + q).add(C.dir(sg * m.p[0], m.p[1], m.p[2])), A = a ?? b, B = b ?? a, w = wS ?? (!a ? e : !b ? 1 - e : 1), k = a && b ? e : 1, vz = (B.vivo ?? 1) * vs, p = pos(A).lerp(pos(B), !b ? 0 : k);
  p.add(C.dir(sg * .025 * vento(t * 1.9, sg) * (B.vivo ?? 1), .05 * Math.sin(Math.PI * u) * (a && b ? 1 : 0) + .045 * vz * Math.sin(t * 5.1 + sg) + .008 * vento(t, 3), .03 * vz * Math.sin(t * 3.7)));
  const OS = ['upper_arm.', 'forearm.', 'hand.'].map(n => C.A?.osso(n + q)).filter(Boolean), g0 = OS.map(b => b.quaternion.clone());
  const mx = (x, y) => x.map((n, j) => P.lerp(n, y[j], !b ? 0 : k)), D0 = [sg * -.25, .25, 1], I0 = [sg * -.2, 1, 0], dd = mx(A.d ?? D0, B.d ?? D0), ii = mx(A.i ?? I0, B.i ?? I0); if (C.maoSuave) { const da = A.d ?? D0, db = B.d ?? D0, dot = da[0] * db[0] + da[1] * db[1] + da[2] * db[2], u2 = !b ? 0 : k, inc = Math.max(0, .35 - dot) * Math.sin(Math.PI * u2); dd[2] += .9 * inc; dd[0] += sg * .12 * inc; } C.mao(q, p, { dedos: dd, indice: ii, polo: B.polo ?? [sg * .75, -1, -.35], fecha: C.A?.maoNova ? { a: A.f ?? .25, b: B.f ?? .25, k: !b ? 0 : k } : P.lerp(A.f ?? .2, B.f ?? .2, !b ? 0 : k) }, w);
  // pinca: o alvo é a ponta do polegar+indicador, não a palma (acha o ponto com o braço inteiro no alvo e só depois mistura com a pose do corpo)
  const pk = (A.pinca ? 1 - k : 0) + (B.pinca ? (a && b ? k : 1) : 0); if (pk > 0 && C.A?.maoNova) { const Q0 = { dedos: dd, indice: ii, polo: B.polo ?? [sg * .75, -1, -.35], fecha: { a: A.f ?? .25, b: B.f ?? .25, k: !b ? 0 : k } }, volta = () => { OS.forEach((b, j) => b.quaternion.copy(g0[j])); C.A.obj.updateMatrixWorld(true); };
    const al = pos(A.pinca ? A : B).lerp(pos(B.pinca ? B : A), k); for (let n = 0; n < 3; n++) { volta(); C.mao(q, p, Q0, 1); p.addScaledVector(al.clone().sub(MA.pincaEm(C.A, q)), pk); } volta(); C.mao(q, p, Q0, w); } }
export function atua(C, J) { return (t, o) => {
  const q = o.quem, fl = J.falando(q, t), vs = J.vs(q, t), ab = o.abre ?? .105, ps = VV.chaves(t, o.peso ?? [[0, .6], [7, -.7], [15, .5], [24, -.5], [34, .7], [47, -.6], [60, .4], [75, -.7], [90, .6], [110, -.5], [140, .5], [170, -.5]]), ri = o.ry + (o.giro ?? 0);
  C.em(o.x, o.z, ri, o.y ?? 0); const mv = o.mv ?? 0, pr = 1 - mv; if (mv >= 1 && o.mistura) C.base(o.clipe, o.fase, { b: o.mistura.c, pb: o.mistura.p, tb: o.mistura.t }); else if (mv > 0) C.base(o.clipe, o.fase, { b: 'm_idle_neutral', pb: pr, tb: t * .8 }); else { const pf = .42 * fl * (o.gesto ?? 1), BR = C.maoSuave && pf > 0 ? ['shoulder.', 'upper_arm.', 'forearm.', 'hand.'].flatMap(n => [C.A?.osso(n + 'L'), C.A?.osso(n + 'R')]).filter(Boolean) : []; let q0 = null; if (BR.length) { C.base('m_idle_neutral', t * .8); q0 = BR.map(b => b.quaternion.clone()); }
    C.base('m_idle_neutral', t * .8, { b: 'u_Idle_Talking_Loop', pb: pf, tb: t * .9 }); if (q0) { BR.forEach((b, i) => b.quaternion.copy(q0[i])); C.A.obj.updateMatrixWorld(true); } }   // braço fica fora da mistura com a fala: os dois clipes ficam a ~180° e o braço pulava de lado
  C.quadril([.032 * ps * pr, (-.012 - .01 * Math.abs(ps) - (o.baixo ?? 0)) * pr, (o.frente ?? 0)], [.02 + (o.curva ?? 0) * .35, .03 * ps * pr, -.03 * ps * pr]); C.viva(t, .5 + .6 * pr, o.sem ?? 0);
  C.tronco([(o.curva ?? 0) * .65 + .035 * fl + .055 * vs, .03 * ps + .035 * fl * vento(t * 1.3, 4), .035 * ps]);
  const p = o.foco ? (C.maoSuave ? focoGiro(t, o.foco, C.W('spine.005'), ri) : foco(t, o.foco)) : null; if (p) { let kO = 1; if (C.maoSuave) { const yw = Math.atan2(p.x - o.x, p.z - o.z) - ri, y2 = Math.abs(((yw + Math.PI * 3) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2) - Math.PI); kO = 1 - s(1.7, 2.7, y2); } C.olhar(p, kO * (o.olha ?? 1), .22); }
  C.cabeca([(o.queixo ?? 0) - .085 * vs * Math.sin(t * 5.3) - .03 * fl, .045 * fl * Math.sin(t * 2.7 + 1), .05 * fl * Math.sin(t * 1.9) + (o.tomba ?? 0)]);
  if (o.sim) for (const a of o.sim) { const u = t - a; if (u > 0 && u < 1.1) C.cabeca([.13 * Math.sin(u * 11) * Math.exp(-u * 2.6), 0, 0]); }          // aceno de quem está escutando
  C.respira(t, { forca: o.ar ?? 1.4, f: o.arF ?? .27, fase: (o.sem ?? 0) * .3 }); if (o.ombros) { C.ombro('L', [0, 0, o.ombros]); C.ombro('R', [0, 0, -o.ombros]); }
  if (o.pes !== false) C.pes(ab, s(.55, 1, pr), { zL: .03, zR: -.03, abre: .16 });
  if (C.A?.maoNova && !C.A.maoTrailer) for (const l of ['L', 'R']) MA.posar(C.A, l, { a: 'solta', b: 'concha', k: .5 + .5 * vento(t * .6, l === 'L' ? 3 : 8) }, .85);
  C.pende('L', t, .3 * (1 - fl) * pr); C.pende('R', t, .3 * (1 - fl) * pr); mao(C, 'L', t, o.maoL, vs); mao(C, 'R', t, o.maoR, vs); return { vs, fl, p }; }; }
// olhar dos OLHOS (lib/rosto.js) a partir do mesmo foco, adiantado: chega antes da cabeça e sobra um pouco na direção
export function olhos(C, t, K) { const a = foco(t, K, .3), b = foco(t - .16, K, .5), h = C.W('spine.005'), f = p => { const d = p.sub(h); return [Math.atan2(d.x, d.z), Math.atan2(d.y, Math.hypot(d.x, d.z))]; }, [x1, y1] = f(a), [x0, y0] = f(b); return [P.clamp((x1 - x0) * 1.6 + .12 * vento(t * 1.7, 2), -1, 1), P.clamp((y1 - y0) * 1.6 + .08 * vento(t * 1.1, 5), -1, 1)]; }
