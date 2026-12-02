// MULTIDÃO — civis (Quaternius Universal Base Characters + roupas de camponês, CC0) animados com a Universal Animation Library (CC0,
// o MESMO esqueleto). Cada pessoa tem corpo (pele clara/escura), roupa (cor sorteada), cabelo, uma animação de fuga (correr, trotar,
// andar carregando, agachado), velocidade, fase e trajeto próprios — ninguém repete o mesmo movimento ao mesmo tempo.
//   const POVO = await MU.carregar();  const p = MU.pessoa(cena, POVO, { sexo: 'F', anim: 'Sprint_Loop', vel: 5.2, de: [x,z], para: [x,z], t0, fase, semente });
//   S.update = t => p.atualizar(t);
// ANIMAIS (Quaternius Farm Animals, CC0, FBX com Run/Walk): const a = await MU.animal(cena, 'Cow', { de, para, vel, fase }).
import * as P from './ps1.js';
import * as M from './modelo.js';
const { THREE } = P;
const QB = 'material/modelos/itch/trailer3/quaternius__universal-base-characters/x/Universal Base Characters[Standard]/',
  QO = 'material/modelos/itch/trailer3/quaternius__modular-character-outfits-fantasy/x/Modular Character Outfits - Fantasy[Standard]/Exports/glTF (Godot-Unreal)/Outfits/',
  UAL1 = 'material/modelos/ual/Universal Animation Library[Standard]/Unreal-Godot/UAL1_Standard.glb', UAL2 = 'material/modelos/ual/ual2/UAL2_Standard.glb',
  AN = 'material/modelos/itch/trailer3/quaternius__lowpoly-animated-animals/x/FBX/';
const hash = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
// velocidade natural de cada animação (m/s), pra o pé não "patinar"
export const VEL = { Sprint_Loop: 5.6, Jog_Fwd_Loop: 3.2, Walk_Loop: 1.4, Walk_Carry_Loop: 1.25, Crouch_Fwd_Loop: 1.1, Walk_Formal_Loop: 1.3, Zombie_Walk_Fwd_Loop: .8 };
const CORES_ROUPA = ['#8a6a4a', '#5a4a3a', '#6a6a62', '#4a5a6a', '#7a3a2a', '#3a4a3a', '#9a8a6a', '#5a3a4a', '#2e3440', '#a08060'];
export async function carregar() {
  const [u1, u2] = await Promise.all([M.carregar(UAL1), M.carregar(UAL2)]);
  const clips = {}; for (const c of [...u1.clips, ...u2.clips]) clips[c.name] = c;
  return { clips };
}
export async function pessoa(cena, POVO, o = {}) {
  const sx = o.sexo ?? 'M', R = P.rng(o.semente ?? 1);
  const corpo = await M.carregar(QB + `Base Characters/Godot - UE/Superhero_${sx === 'F' ? 'Female' : 'Male'}_FullBody.gltf`);
  const roupa = await M.carregar(QO + (sx === 'F' ? 'Female_Peasant.gltf' : 'Male_Peasant.gltf'), { mat: { inflar: .02 } });   // a roupa um pouco inflada: o corpo não atravessa
  const g = new THREE.Group(); cena.add(g); g.add(corpo.obj); g.add(roupa.obj);
  // cor da roupa e tom de pele (multiplica a textura); cabelo (estático, preso no osso da cabeça)
  const tintaR = new THREE.Color(o.roupa ?? CORES_ROUPA[Math.floor(R() * CORES_ROUPA.length)]).lerp(new THREE.Color('#ffffff'), .35);
  roupa.obj.traverse(n => { if (n.isMesh) for (const m of [].concat(n.material)) m.uniforms?.uCor?.value.copy(tintaR); });
  const pele = new THREE.Color(o.pele ?? ['#ffffff', '#e8c8a8', '#b08060', '#7a5038'][Math.floor(R() * 4)]);
  corpo.obj.traverse(n => { if (n.isMesh) for (const m of [].concat(n.material)) m.uniforms?.uCor?.value.copy(/eye/i.test(n.name) ? new THREE.Color('#3a3430') : pele); });
  const cabelos = sx === 'F' ? ['Hair_Long', 'Hair_Buns', 'Hair_SimpleParted'] : ['Hair_SimpleParted', 'Hair_Buzzed', 'Hair_Beard', 'Hair_Buzzed'];
  try { const h = await M.carregar(QB + 'Hairstyles/Origin at 0/glTF (Godot)/' + cabelos[Math.floor(R() * cabelos.length)] + '.gltf'); const cab = corpo.osso('Head');
    h.obj.traverse(n => { if (n.isMesh) for (const m of [].concat(n.material)) m.uniforms?.uCor?.value.set(['#2a1a10', '#4a3020', '#1a1410', '#6a5030', '#8a8a80'][Math.floor(R() * 5)]); });
    g.add(h.obj); g.updateMatrixWorld(true); if (cab) cab.attach(h.obj); } catch (e) { }
  // quem anda CARREGANDO leva uma trouxa de pano / caixa nos braços (presa no peito)
  if (/Carry/.test(o.anim ?? '')) { const peito = corpo.osso('spine_03'); if (peito) { const tr = P.caixa(.42, .28, .26, P.mat({ cor: ['#8a7a5a', '#6a4a3a', '#9a9080', '#4a3a2a'][Math.floor(R() * 4)], corVertice: true }));
    g.add(tr); g.updateMatrixWorld(true); const w = new THREE.Vector3(); peito.getWorldPosition(w); tr.position.copy(g.worldToLocal(w.clone())).add(new THREE.Vector3(0, -.12, .2)); peito.attach(tr); } }
  // as duas malhas (corpo e roupa) tocam o MESMO clipe, no mesmo tempo
  const clip = POVO.clips[o.anim ?? 'Sprint_Loop'], mix = [new THREE.AnimationMixer(corpo.obj), new THREE.AnimationMixer(roupa.obj)];
  const acoes = mix.map(m => { const a = m.clipAction(clip); a.play(); return a; });
  const de = new THREE.Vector3(o.de[0], 0, o.de[1]), para = new THREE.Vector3(o.para[0], 0, o.para[1]), dir = para.clone().sub(de), L = dir.length(); dir.normalize();
  const vel = o.vel ?? VEL[o.anim ?? 'Sprint_Loop'] ?? 3, escAnim = vel / (VEL[o.anim ?? 'Sprint_Loop'] ?? vel), fase = o.fase ?? R() * 3, desvio = (R() - .5) * (o.serpente ?? .8), esc = o.esc ?? (sx === 'F' ? .95 + .08 * R() : 1 + .08 * R());
  g.scale.setScalar(esc);
  const cabeca = corpo.osso('Head'), olhaTras = o.olhaTras;      // [t, duração]: vira a cabeça pra trás no meio da corrida
  const atualizar = t => {
    const u = t - (o.t0 ?? 0), d = Math.max(0, Math.min(L, u * vel));
    const p = de.clone().addScaledVector(dir, d), lat = new THREE.Vector3(-dir.z, 0, dir.x).multiplyScalar(desvio * Math.sin(d * .35 + fase));
    g.position.copy(p).add(lat); g.position.y = o.y ?? 0; g.rotation.y = Math.atan2(dir.x, dir.z) + .15 * Math.cos(d * .35 + fase) * desvio;
    for (let k = 0; k < 2; k++) { acoes[k].time = ((u + fase) * escAnim) % clip.duration; mix[k].update(0); }
    // olhar pra trás (só o pescoço/cabeça, por cima da animação)
    if (olhaTras && cabeca) { const k = P.suave(olhaTras[0], olhaTras[0] + .3, t) * (1 - P.suave(olhaTras[0] + olhaTras[1], olhaTras[0] + olhaTras[1] + .3, t)); cabeca.rotation.y += 1.1 * k; }
    g.visible = u > -1e9 && (o.some ? t < o.some : true);
  };
  return { grupo: g, atualizar };
}
// ANIMAIS (FBX em centímetros, com animações próprias: Run, Walk, Idle…)
export async function animal(cena, nome, o = {}) {
  const m = await M.carregar(AN + nome + '.fbx'); const g = new THREE.Group(); g.add(m.obj); cena.add(g); m.obj.scale.setScalar(o.esc ?? .0027);
  const clip = m.clips.find(c => /run/i.test(c.name)) ?? m.clips.find(c => /walk/i.test(c.name)) ?? m.clips[0];
  const mix = new THREE.AnimationMixer(m.obj), ac = clip ? mix.clipAction(clip) : null; if (ac) ac.play();
  const de = new THREE.Vector3(o.de[0], 0, o.de[1]), para = new THREE.Vector3(o.para[0], 0, o.para[1]), dir = para.clone().sub(de), L = dir.length(); dir.normalize();
  const vel = o.vel ?? 6, fase = o.fase ?? 0;
  const atualizar = t => { const u = t - (o.t0 ?? 0), d = Math.max(0, Math.min(L, u * vel)); g.position.copy(de).addScaledVector(dir, d); g.rotation.y = Math.atan2(dir.x, dir.z) + (o.rotExtra ?? 0);
    if (ac) { ac.time = ((u + fase) * (o.ritmo ?? 1.2)) % clip.duration; mix.update(0); } };
  return { grupo: g, atualizar, clips: m.clips.map(c => c.name) };
}
