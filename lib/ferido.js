// O ESTADO DO CORPO entre uma cena e outra (EP2 parte 2). Uma fonte só: sangue nas mãos e no peito do Quazin, o relógio do pai no pulso esquerdo dele, o corte no braço direito do Luan.
//   const FE = await ferido(K, { quazin: true, luan: true, relogio: true, ombro: false })  →  no K.cada, DEPOIS da pose: FE.em(t)
import * as P from './ps1.js'; import * as E2 from './ep2.js'; import * as RELO from './relogio_pulso.js'; const { v3 } = E2;
const reto = (E, fn) => { const p = E.obj.position.clone(), r = E.obj.rotation.clone(); E.A.pose('m_idle_neutral', 0); E.obj.position.set(0, 0, 0); E.obj.rotation.set(0, 0, 0); E.obj.updateMatrixWorld(true); fn(E.C); E.obj.position.copy(p); E.obj.rotation.copy(r); E.obj.updateMatrixWorld(true); };
export function ferido(K, o = {}) { const Q = o.quazin === false ? null : K.el.quazin, LU = o.luan === false ? null : K.el.luan, D = { q: [], l: [], ombro: null };
  if (Q) reto(Q, C => { for (const l of ['L', 'R']) { const h = C.W('f_middle.01.' + l); D.q.push(E2.decalque(Q.A, 'arms', [h.x, h.y], .15, .17, E2.TX_SANGUE('respingo', l === 'L' ? 3 : 7), -.6)); } if (o.ombro) { const h = C.W('upper_arm.R'); D.ombro = E2.decalque(Q.A, 'body', [h.x + .05, h.y - .02], .24, .34, E2.TX_SANGUE('escorrido', 5), -.1); } });
  if (LU) reto(LU, C => { const n = LU.A.malhas.map(m => m.name).find(n => /arm|body001|jaq|body/i.test(n)), h = C.W('forearm.R'); D.l.push(E2.decalque(LU.A, n, [h.x, h.y], .16, .20, E2.TX_SANGUE('escorrido', 5), -.5)); });
  const RL = Q && o.relogio !== false ? RELO.relogio(K.cena) : null; if (RL) { RL.racha(1); RL.hora(24 * 60 + 57, 12); }
  return { D, RL, em() { if (!RL) return; RL.g.visible = Q.obj.visible; if (RL.g.visible) { Q.obj.updateMatrixWorld(true); RELO.noPulso(RL, Q.C, 'L', { desce: .040 }); } } }; }
