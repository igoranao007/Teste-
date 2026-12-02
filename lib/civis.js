// CIVIS em fuga (trailer v4, etapa F — Doc §9): Elbolilloduro Characters PSX (rig Mixamo; roupas comuns dos anos 90) animados com as
// capturas Motifect (run_panic, run_sprint, run_jog, walk_carrying_heavy, crouch_walk_forward, walk_cautious) retargetadas em
// tools/civis_v4.sh. Os clipes TÊM o deslocamento da captura (o pé não patina): cada pessoa é posta num ponto e num rumo, e o
// caminho que ela de fato percorre é amostrado ANTES de aceitar — se atravessar carro, poste, prédio, ou chegar perto de outra
// pessoa no mesmo instante, a posição é sorteada de novo (Doc §9: sem colisões, sem atravessar paredes/veículos).
//   const POVO = await CV.povoar(cena, { obstaculos: [Box3...], n: 14, area: { x0, x1, z0, z1 }, rumo: 0 (radianos; 0 = +z), dur: 10, semente })
//   S.update = t => POVO.atualizar(t)
import * as P from './ps1.js';
import * as M from './modelo.js';
const { THREE } = P;
const DIR = 'material/modelos/itch/trailer4/civis/';
export const ELENCO = ['Character_03', 'Character_05', 'Character_08', 'Character_11', 'Character_14', 'Character_Male_36',
  'Character_30_Female', 'Character_33_Female', 'Character_38_Female', 'Character_44_Female', 'Character_49_Female', 'Character_52_Female'];
// comportamentos (Doc §9: correndo, evacuando, carregando coisas, procurando abrigo) e o peso de cada um no sorteio
const CLIPES = [['run_sprint', 3], ['run_jog', 3], ['run_panic', 2], ['walk_carrying_heavy', 2], ['crouch_walk_forward', 1], ['walk_cautious', 1]];

export async function pessoa(cena, nome, o = {}) {
  const m = await M.carregar(DIR + nome + '.glb', { texMax: 64 });
  const g = new THREE.Group(); g.add(m.obj); cena.add(g); g.position.set(o.x ?? 0, 0, o.z ?? 0); g.rotation.y = o.rot ?? 0; if (o.esc) g.scale.setScalar(o.esc);
  const mixer = new THREE.AnimationMixer(m.obj), clip = m.clips.find(c => c.name === o.clip) ?? m.clips[0], acao = mixer.clipAction(clip);
  acao.setLoop(THREE.LoopOnce); acao.clampWhenFinished = true; acao.play();
  const quadril = m.osso('Hips'), v = new THREE.Vector3();
  const tempo = t => Math.min(clip.duration - .01, Math.max(0, (o.off ?? 0) + t * (o.ritmo ?? 1)));
  const em = t => { mixer.setTime(tempo(t)); g.updateMatrixWorld(true); quadril.getWorldPosition(v); return v.clone(); };
  return { g, clip, nome, em, atualizar: t => mixer.setTime(tempo(t)) };
}

export async function povoar(cena, o = {}) {
  const R = P.rng(o.semente ?? 1), A = o.area, dur = o.dur ?? 10, passos = Math.ceil(dur * 4), obst = o.obstaculos ?? [], povo = [], trilhas = [];
  const livre = p => !obst.some(b => p.x > b.min.x - .35 && p.x < b.max.x + .35 && p.z > b.min.z - .35 && p.z < b.max.z + .35);
  const sorteiaClipe = () => { const tot = CLIPES.reduce((a, c) => a + c[1], 0); let r = R() * tot; for (const [c, w] of CLIPES) { if ((r -= w) <= 0) return c; } return CLIPES[0][0]; };
  for (let i = 0; i < (o.n ?? 12); i++) {
    const nome = ELENCO[(i + Math.floor(R() * 3)) % ELENCO.length], clip = o.clipes?.[i] ?? sorteiaClipe();
    let ok = false;
    for (let tent = 0; tent < 60 && !ok; tent++) {
      const x = P.lerp(A.x0, A.x1, R()), z = P.lerp(A.z0, A.z1, R()), off = R() * 1.5, ritmo = .92 + R() * .16;
      const pe = await pessoa(cena, nome, { x, z, rot: 0, clip, off, ritmo });
      // rumo: mede pra onde o clipe anda e gira a pessoa pra seguir o rumo pedido (± variação), depois amostra o caminho real
      const a0 = pe.em(0), a1 = pe.em(Math.min(dur, pe.clip.duration)); const ang = Math.atan2(a1.x - a0.x, a1.z - a0.z);
      pe.g.rotation.y = (o.rumo ?? 0) - ang + (R() - .5) * (o.espalha ?? .5);
      const tr = []; for (let k = 0; k <= passos; k++) tr.push(pe.em(k * dur / passos));
      const bate = tr.some(p => !livre(p) || p.x < A.x0 - 8 || p.x > A.x1 + 8) || trilhas.some(t2 => t2.some((q, k) => q.distanceTo(tr[k]) < .9));
      if (bate) { cena.remove(pe.g); continue; }
      trilhas.push(tr); povo.push(pe); ok = true; }
  }
  return { povo, atualizar: t => povo.forEach(p => p.atualizar(t)), n: povo.length };
}
