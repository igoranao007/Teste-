// VIDA URBANA (revisão V5, Diretiva §5 e §8): pedestres com ROTINA e REAÇÃO, e carros circulando.
// Personagens: Elbolilloduro Characters PSX (rig Mixamo) com 15 capturas Motifect NO LUGAR (tools/civis_v5.sh). O personagem anda pela
// ROTA na velocidade MEDIDA da captura (velocidades_bvh.json) — o pé não desliza. Cada animação de andar/correr usa um CICLO recortado
// automaticamente (os dois quadros de pose mais parecida), que emenda sem salto. Tudo é função do tempo t (determinístico: dá pra
// renderizar qualquer quadro em qualquer ordem): o estado de cada pessoa num instante sai da sua linha do tempo.
//   pessoa: { nome, rota: [[x,z],…], s0, andar: 'walk_forward', parado: 'idle_neutral'|null (fica parado/conversando),
//             olhar: [x,z] (de onde vem o perigo), tOuve, tFoge, fuga: [[x,z],…], correr: 'run_sprint', agachar }
//   const V = await VI.vida(cena, pessoas, { obstaculos: [Box3], dur })  → V.atualizar(t); V.rejeitadas (as que bateriam em algo)
//   const K = await VI.transito(cena, carros)  → carros: { chave, faixa: [[x,z],[x,z]], s0, vel, freia: [t0, dur], foge: [t0, vel] }
import * as P from './ps1.js';
import * as M from './modelo.js';
const { THREE } = P;
const DIR = 'material/modelos/itch/trailer4/civis_v5/';
// velocidades reais das capturas (m/s), do deslocamento do quadril no BVH a 30 qps (material/.../civis/velocidades_bvh.json)
export const VEL = { walk_forward: 1.38, walk_confident: 1.33, walk_tired: .54, walk_cautious: .81, walk_carrying_heavy: .80, run_jog: 1.50, run_sprint: 1.87,
  run_panic: 1.43, crouch_walk_forward: .85, idle_neutral: 0, idle_looking_around: 0, idle_alert: 0 };
const OSSOS = ['Hips', 'Spine', 'LeftUpLeg', 'RightUpLeg', 'LeftLeg', 'RightLeg', 'LeftArm', 'RightArm', 'LeftForeArm', 'RightForeArm'];
const cicloCache = new Map();
// recorta o melhor CICLO do clipe: dois quadros (i, j) com poses quase iguais, 0,8–2,6 s de distância → subclip que repete sem salto
function ciclo(nome, clip, obj, mixer) {
  const k = nome + '|' + clip.name; if (cicloCache.has(k)) return cicloCache.get(k);
  const fps = 30, n = Math.floor(clip.duration * fps), act = mixer.clipAction(clip), ossos = OSSOS.map(o => obj.getObjectByName(o)).filter(Boolean), poses = [];
  act.reset().play(); act.setEffectiveWeight(1);
  for (let f = 0; f < n; f++) { act.time = f / fps; mixer.update(0); poses.push(ossos.flatMap(b => b.quaternion.toArray())); }
  act.stop();
  const d = (a, b) => { let s = 0; for (let q = 0; q < a.length; q += 4) { const dot = Math.abs(a[q] * b[q] + a[q + 1] * b[q + 1] + a[q + 2] * b[q + 2] + a[q + 3] * b[q + 3]); s += 1 - Math.min(1, dot); } return s; };
  let best = [Math.floor(n * .2), n - 2, 1e9];
  for (let i = Math.floor(fps * .5); i < n - fps * .9; i += 2) for (let j = i + Math.floor(fps * .8); j < Math.min(n - 1, i + fps * 2.6); j++) {
    const e = d(poses[i], poses[j]) + d(poses[i + 1], poses[j + 1]); if (e < best[2]) best = [i, j, e]; }
  const sub = THREE.AnimationUtils.subclip(clip, clip.name + '_ciclo', best[0], best[1], fps); sub.userData = { de: best[0], ate: best[1], erro: best[2], n };
  cicloCache.set(k, sub); return sub;
}
// rota → função comprimento s ↦ {x, z, ang}
function trilho(pts) {
  const seg = []; let tot = 0; for (let i = 0; i + 1 < pts.length; i++) { const L = Math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]); seg.push([tot, L, pts[i], pts[i + 1]]); tot += L; }
  const em = s => { s = Math.max(0, Math.min(tot - 1e-4, s)); const g = seg.find(([a, L]) => s >= a && s <= a + L) ?? seg[seg.length - 1]; const u = (s - g[0]) / Math.max(1e-6, g[1]);
    return { x: g[2][0] + (g[3][0] - g[2][0]) * u, z: g[2][1] + (g[3][1] - g[2][1]) * u, ang: Math.atan2(g[3][0] - g[2][0], g[3][1] - g[2][1]) }; };
  return { em, tot };
}
const angLerp = (a, b, u) => { let d = ((b - a + Math.PI) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2) - Math.PI; return a + d * u; };
const suave = u => u <= 0 ? 0 : u >= 1 ? 1 : u * u * (3 - 2 * u);

// a LINHA DO TEMPO de uma pessoa (pura, sem modelo): onde está e pra onde olha no instante t
export function lugarDe(p) {
  const R = trilho(p.rota), vA = p.parado ? 0 : VEL[p.andar ?? 'walk_forward'], vC = p.fuga ? VEL[p.correr ?? 'run_sprint'] : 0;
  const tO = p.tOuve ?? 1e9, tF = p.tFoge ?? 1e9, X = .4;                           // X: tempo de troca de animação / de frear (s)
  const andou = t => { let s = (p.s0 ?? 0) + vA * Math.min(t, tO); if (t > tO) { const u = Math.min(1, (t - tO) / X); s += vA * X * (u - u * u / 2); } return s; };
  // a FUGA começa exatamente onde a pessoa parou (sem pulo) e segue pelos pontos dados
  const P0 = R.em(andou(tF)), F = p.fuga ? trilho([[P0.x, P0.z], ...p.fuga]) : null;
  return t => {
    const r = R.em(andou(t)); let x = r.x, z = r.z, ang = r.ang + (p.ladoRot ?? 0);
    if (t > tO && p.olhar) { const alvo = Math.atan2(p.olhar[0] - x, p.olhar[1] - z); ang = angLerp(ang, alvo, suave((t - tO - .2) / .8)); }
    if (F && t > tF) { const dt = t - tF, sF = dt < X ? vC * dt * dt / (2 * X) : vC * (dt - X / 2); const f = F.em(sF); x = f.x; z = f.z;
      ang = angLerp(ang, f.ang, suave(dt / .5)); }
    return { x, z, ang };
  };
}
export async function pessoa(cena, p) {
  const m = await M.carregar((p.dir ?? DIR) + p.nome + '.glb', { texMax: 64 }); const g = new THREE.Group(); g.add(m.obj); cena.add(g);
  const mixer = new THREE.AnimationMixer(m.obj), clip = n => m.clips.find(c => c.name === n);
  const andarC = p.parado ? clip(p.parado) : ciclo(p.nome, clip(p.andar ?? 'walk_forward'), m.obj, mixer), olharC = clip(p.olharClip ?? 'idle_looking_around'),
    correrC = p.fuga ? ciclo(p.nome, clip(p.correr ?? 'run_sprint'), m.obj, mixer) : null;
  const A = { andar: mixer.clipAction(andarC), olhar: mixer.clipAction(olharC), correr: correrC ? mixer.clipAction(correrC) : null };
  for (const a of Object.values(A)) if (a) { a.play(); a.setEffectiveWeight(0); }
  const tO = p.tOuve ?? 1e9, tF = p.tFoge ?? 1e9, X = .4, lugar = lugarDe(p);
  // PRA ONDE O CORPO OLHA em cada clipe: os clipes saem do retarget olhando pra um eixo qualquer (os Motifect, pra +X). Mede a frente
  // pelo quadril (coxa esquerda − coxa direita = a esquerda do corpo; frente = esquerda × cima) na média do clipe, e corrige o giro.
  const frente = acao => { const L = m.obj.getObjectByName('LeftUpLeg'), Rr = m.obj.getObjectByName('RightUpLeg'), a = new THREE.Vector3(), b = new THREE.Vector3(), f = new THREE.Vector3();
    for (const x of Object.values(A)) if (x) x.setEffectiveWeight(x === acao ? 1 : 0);
    const D = acao.getClip().duration; for (let i = 0; i < 8; i++) { acao.time = D * i / 8; mixer.update(0); m.obj.updateMatrixWorld(true);
      L.getWorldPosition(a); Rr.getWorldPosition(b); a.sub(b); f.add(new THREE.Vector3(-a.z, 0, a.x)); }   // (esquerda) × (0,1,0) = (−z, 0, x)
    acao.setEffectiveWeight(0); return -Math.atan2(f.x, f.z); };
  g.rotation.set(0, 0, 0); g.position.set(0, 0, 0); g.updateMatrixWorld(true);
  const giro = { andar: frente(A.andar), olhar: frente(A.olhar), correr: A.correr ? frente(A.correr) : 0 };
  const atualizar = t => {
    const l = lugar(t), wO = t < tO ? 0 : suave((t - tO) / X), wC = (A.correr && t > tF) ? suave((t - tF) / X) : 0, wA = (1 - wO) * (1 - wC), wL = wO * (1 - wC);
    g.position.set(l.x, 0, l.z); g.rotation.y = l.ang + giro.andar * wA + giro.olhar * wL + giro.correr * wC;
    A.andar.time = (Math.max(0, t) + (p.fase ?? 0)) % A.andar.getClip().duration; A.andar.setEffectiveWeight(wA);
    A.olhar.time = Math.max(0, t - tO) % A.olhar.getClip().duration; A.olhar.setEffectiveWeight(wL);
    if (A.correr) { A.correr.time = (Math.max(0, t - tF) + (p.fase ?? 0)) % A.correr.getClip().duration; A.correr.setEffectiveWeight(wC); }
    mixer.update(0);
  };
  return { g, lugar, atualizar, p, giro, A };
}

// CONTORNAR: a rota reta vira uma rota que DESVIA do mobiliário (como gente de verdade na calçada): amostra a cada 0,5 m; onde o ponto
// cai num obstáculo, procura o menor desvio lateral livre (até 1,6 m, pro lado com mais espaço); os desvios são espalhados e suavizados
// (a pessoa começa a desviar uns metros antes e volta devagar). lim: [xmin, xmax] (ou zmin/zmax) da calçada, pra não descer pro asfalto.
export function contorna(pts, livre, o = {}) {
  const out = [];
  for (let i = 0; i + 1 < pts.length; i++) { const [ax, az] = pts[i], [bx, bz] = pts[i + 1], L = Math.hypot(bx - ax, bz - az), n = Math.max(1, Math.ceil(L / .5));
    const nx = -(bz - az) / L, nz = (bx - ax) / L, d = [];
    for (let k = 0; k <= n; k++) { const u = k / n, x = ax + (bx - ax) * u, z = az + (bz - az) * u; let off = 0;
      if (!livre(x, z)) { off = null; for (let m = .1; m <= 1.6 && off == null; m += .1) for (const sg of [1, -1]) { const q = [x + nx * m * sg, z + nz * m * sg];
        if ((!o.lim || (q[0] >= o.lim[0] && q[0] <= o.lim[1])) && livre(...q)) { off = m * sg; break; } } off ??= 0; }
      d.push([x, z, off]); }
    // espalha (o maior desvio da vizinhança de ±2,5 m) e suaviza (±1,5 m)
    const W1 = 5, W2 = 3, e = d.map((_, k) => { let b = 0; for (let j = Math.max(0, k - W1); j <= Math.min(n, k + W1); j++) if (Math.abs(d[j][2]) > Math.abs(b)) b = d[j][2]; return b; });
    const s = e.map((_, k) => { let sum = 0, w = 0; for (let j = Math.max(0, k - W2); j <= Math.min(n, k + W2); j++) { const q = W2 + 1 - Math.abs(j - k); sum += e[j] * q; w += q; } return sum / w; });
    d.forEach(([x, z], k) => { if (k === 0 && i > 0) return; out.push([x + nx * s[k], z + nz * s[k]]); }); }
  return out;
}
// vida: cada pessoa é conferida ANTES de entrar (amostra a cada 0,25 s): não pode encostar em obstáculo (margem 0,3 m), chegar a
// menos de 0,8 m de outra pessoa nem entrar na frente de um carro andando (o.carros: [t ↦ {x, z, ang}], um retângulo de carro com folga). Se bater, tenta variações pequenas
// (mais à frente/atrás na rota, fugir um pouco depois); se nenhuma servir, a pessoa NÃO entra — e o motivo fica anotado.
export async function vida(cena, pessoas, o = {}) {
  const dur = o.dur ?? 12, obst = o.obstaculos ?? [], carros = o.carros ?? [], aceitas = [], rejeitadas = [], ajustes = [];
  const ob = obst.map((b, i) => b.isBox3 ? { bb: b, nome: '#' + i } : b);
  const bateEm = q => ob.find(({ bb: b }) => q.x > b.min.x - .3 && q.x < b.max.x + .3 && q.z > b.min.z - .3 && q.z < b.max.z + .3);
  const T = []; for (let t = 0; t <= dur + 1e-6; t += .25) T.push(t);
  const CA = carros.map(f => T.map(f));
  const livre = (x, z) => !bateEm({ x, z });
  // as rotas (e os caminhos de fuga) desviam do mobiliário antes de conferir
  if (o.contornar !== false) pessoas = pessoas.map(p => ({ ...p, rota: p.parado ? p.rota : contorna(p.rota, livre, { lim: p.lim }), fuga: p.fuga && p.fuga.length > 1 ? [p.fuga[0], ...contorna(p.fuga, livre, { lim: p.lim }).slice(1)] : p.fuga }));
  const confere = p => { const L = lugarDe(p), am = T.map(L);
    for (let k = 0; k < am.length; k++) { const q = am[k], b = bateEm(q); if (b) return [am, `t=${T[k].toFixed(2)} (${q.x.toFixed(1)},${q.z.toFixed(1)}) em ${b.nome}`];
      // carro: retângulo 5,2 × 2,4 m (meio carro + folga) no sentido em que anda
      for (const c of CA) { const dx = q.x - c[k].x, dz = q.z - c[k].z, sa = Math.sin(c[k].ang), ca = Math.cos(c[k].ang);
        if (Math.abs(dx * sa + dz * ca) < 2.6 && Math.abs(dx * ca - dz * sa) < 1.2) return [am, `t=${T[k].toFixed(2)} (${q.x.toFixed(1)},${q.z.toFixed(1)}) carro`]; }
      for (const a of aceitas) if (Math.hypot(q.x - a.am[k].x, q.z - a.am[k].z) < .8) return [am, `t=${T[k].toFixed(2)} perto de ${a.p.nome} ${JSON.stringify(a.p.rota[0])}`]; }
    return [am, null]; };
  for (const p0 of pessoas) {
    const vars = [p0]; if (o.ajusta !== false) for (const ds of [1.5, -1.5, 3, -3, 4.5]) for (const df of [0, .5, 1]) vars.push({ ...p0, s0: (p0.s0 ?? 0) + (p0.parado ? 0 : ds), tFoge: p0.tFoge != null ? p0.tFoge + df : undefined });
    let ok = null, motivo0 = null; for (const v of vars) { const [am, m] = confere(v); if (!m) { ok = { p: v, am }; break; } motivo0 ??= m; }
    if (!ok) { rejeitadas.push(p0.nome + ' ' + JSON.stringify(p0.rota[0]) + ' ' + motivo0); continue; }
    if (ok.p !== p0) ajustes.push(p0.nome + ' ' + JSON.stringify(p0.rota[0]) + ` s0 ${p0.s0 ?? 0}→${ok.p.s0}, tFoge ${p0.tFoge}→${ok.p.tFoge}`);
    aceitas.push({ ...ok, pe: await pessoa(cena, ok.p) }); }
  return { atualizar: t => aceitas.forEach(a => a.pe.atualizar(t)), n: aceitas.length, rejeitadas, ajustes, pessoas: aceitas.map(a => a.pe), amostras: aceitas.map(a => ({ nome: a.p.nome, am: a.am })) };
}

// TRÂNSITO: carros andando pela faixa (velocidade constante), que FREIAM (até parar) e depois, alguns, ARRANCAM fugindo
export async function transito(cena, carros, poe) {
  const lista = [];
  for (const c of carros) { const p = await poe(c.chave, { x: 0, z: 0, centro: true }); const R = trilho(c.faixa);
    const pos = t => { let s = c.s0 ?? 0, v = c.vel ?? 7; const [tf, df] = c.freia ?? [1e9, 1], [tg, vg] = c.foge ?? [1e9, 0];
      if (t <= tf) s += v * t; else { const u = Math.min(1, (t - tf) / df); s += v * tf + v * df * (u - u * u / 2); if (t > tg) { const a = vg / 2.5, dt = t - tg; s += dt < 2.5 ? a * dt * dt / 2 : a * 2.5 * 2.5 / 2 + vg * (dt - 2.5); } }
      return R.em(s); };
    lista.push({ g: p.g, pos, giro: c.giro ?? 0 }); }
  // (pos(t) de cada carro fica exposto: a vida usa pra ninguém atravessar na frente de carro andando)
  return { atualizar: t => lista.forEach(c => { const r = c.pos(t); c.g.position.set(r.x, 0, r.z); c.g.rotation.y = r.ang + c.giro; c.g.updateMatrixWorld(true); }), lista };
}
