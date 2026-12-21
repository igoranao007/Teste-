// COMÍCIO — biblioteca da animação do comício (bonecos e ações feitos no Blender: tools/blender/comicio_*.py).
//   const CLIPS = await CO.clipes();  const A = await CO.boneco('dom', CLIPS);  A.pose('c_joga', t)
//   const M = await CO.massa(cena, CLIPS, { nomes, clipes, lugares:[{x,z,rot,esc,nome,clip,fase}] });  M.atualizar(t)
import * as P from './ps1.js';
import * as M from './modelo.js';
const { THREE } = P;
const DIR = 'material/producao/comicio/', PERS = 'material/producao/personagens/';
export async function clipes() { const m = await M.carregar(DIR + 'comicio_anim.glb'); return Object.fromEntries(m.clips.map(c => [c.name, c])); }

// ANIMADOR: a cada pose todos os ossos voltam ao descanso e as trilhas do clipe são ESCRITAS (nada acumula); mistura opcional com outro clipe
const lim = x => x.replace(/[._ ]/g, '');
export function animador(obj, CL) {
  const ossos = {}, BASE = []; obj.traverse(n => { if (n.isBone) { ossos[lim(n.name)] = n; BASE.push([n, n.quaternion.clone(), n.position.clone()]); } });
  const av = {}, q = new THREE.Quaternion(), v = new THREE.Vector3();
  const prep = n => av[n] ??= CL[n].tracks.map(tr => { const i = tr.name.lastIndexOf('.'), no = ossos[lim(tr.name.slice(0, i))], prop = tr.name.slice(i + 1); return no && (prop === 'quaternion' || (prop === 'position' && lim(tr.name.slice(0, i)) === 'spine')) ? { no, prop, it: tr.createInterpolant() } : null; }).filter(Boolean);
  const poe = (n, t, k, ciclo) => { const d = CL[n].duration, tt = ciclo ? ((t % d) + d) % d : Math.max(0, Math.min(d - 1e-4, t));
    for (const { no, prop, it } of prep(n)) { const r = it.evaluate(tt); if (prop === 'quaternion') { q.fromArray(r).normalize(); k >= 1 ? no.quaternion.copy(q) : no.quaternion.slerp(q, k); } else { v.fromArray(r); k >= 1 ? no.position.copy(v) : no.position.lerp(v, k); } } };
  return { ossos, osso: n => ossos[lim(n)], pose(n, t, ciclo = false, b = null, tb = 0, kb = 0, cicloB = false) { for (const [o, a, p] of BASE) { o.quaternion.copy(a); o.position.copy(p); } if (CL[n]) poe(n, t, 1, ciclo); if (b && kb > 0) poe(b, tb, kb, cicloB); } };
}
export async function boneco(nome, CL, o = {}) {
  const m = await M.carregar(DIR + nome + '.glb', { texMax: 512, fora: ['Icosphere'], esc: o.esc ?? .9, mat: o.mat });
  const g = new THREE.Group(); g.add(m.obj); return { obj: g, modelo: m, ...animador(m.obj, CL) };
}

// ── MASSA: cada modelo é "assado" em quadros (como as animações por vértice do PS1) e desenhado por instância
const instanciar = mt => { mt.vertexShader = mt.vertexShader.replace('void main() {', 'attribute float aTom;\nvoid main() {')
  .replace('vec4 mv = modelViewMatrix * vec4(transformed, 1.0);', 'vec4 mv = modelViewMatrix * instanceMatrix * vec4(transformed, 1.0);')
  .replace('vec3 N = normalize(mat3(modelMatrix) * objectNormal);', 'vec3 N = normalize(mat3(modelMatrix) * mat3(instanceMatrix) * objectNormal);')
  .replace('vec3 wp = (modelMatrix * vec4(transformed, 1.0)).xyz;', 'vec3 wp = (modelMatrix * instanceMatrix * vec4(transformed, 1.0)).xyz;').replace('vCorV = vec3(1.0);', 'vCorV = vec3(aTom);'); return mt; };
const cacheAssado = new Map();
export async function assar(nome, CL, clip, fps = 30) {
  const ch = nome + '|' + clip; if (cacheAssado.has(ch)) return cacheAssado.get(ch);
  const B = await boneco(nome, CL), N = Math.max(1, Math.round(CL[clip].duration * fps)), quadros = [], v = new THREE.Vector3(), nn = new THREE.Vector3(), mats = [];
  const malhas = B.modelo.malhas.filter(m => m.isSkinnedMesh), a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
  for (let f = 0; f < N; f++) { B.pose(clip, f / N * CL[clip].duration, true); B.obj.updateMatrixWorld(true);
    const q = []; for (const ml of malhas) { ml.skeleton.update(); const g = new THREE.BufferGeometry(), src = ml.geometry, n = src.attributes.position.count, pos = new Float32Array(n * 3);
      for (let i = 0; i < n; i++) { v.fromBufferAttribute(src.attributes.position, i); ml.applyBoneTransform(i, v); v.applyMatrix4(ml.matrixWorld); pos.set([v.x, v.y, v.z], i * 3); }
      g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('uv', src.attributes.uv); g.setIndex(src.index); g.computeVertexNormals(); q.push(g); }
    quadros.push(q); }
  const r = { N, dur: CL[clip].duration, quadros, mats: malhas.map(m => Array.isArray(m.material) ? m.material[0] : m.material) }; cacheAssado.set(ch, r); return r;
}
export async function massa(cena, CL, lugares, { umaVez = false } = {}) {   // umaVez: o clipe toca uma vez a partir de t = 0 (fase = atraso em s) em vez de repetir
  const grupos = new Map();
  for (const L of lugares) { const A = await assar(L.nome, CL, L.clip), fq = umaVez ? Math.round((L.fase ?? 0) * 30) : Math.floor((L.fase ?? 0) * A.N) % A.N, ch = L.nome + '|' + L.clip + '|' + fq; if (!grupos.has(ch)) grupos.set(ch, { A, fq, L: [] }); grupos.get(ch).L.push(L); }
  const Gs = [], d = new THREE.Object3D(), raiz = new THREE.Group(); cena.add(raiz);
  for (const { A, fq, L } of grupos.values()) { const ms = A.mats.map((mt, k) => { const m2 = instanciar(mt.clone()); for (const u in mt.uniforms) m2.uniforms[u] = mt.uniforms[u]; const im = new THREE.InstancedMesh(A.quadros[0][k], m2, L.length); im.frustumCulled = false;
      L.forEach((l, i) => { d.position.set(l.x, l.y ?? 0, l.z); d.rotation.set(0, l.rot ?? 0, 0); d.scale.setScalar(l.esc ?? 1); d.updateMatrix(); im.setMatrixAt(i, d.matrix); });
      const tom = new THREE.InstancedBufferAttribute(new Float32Array(L.map(l => l.tom ?? 1)), 1); im.userData.tom = tom;
      im.userData.q = A.quadros.map(q => { const g = new THREE.BufferGeometry(), o = q[k]; for (const a in o.attributes) g.setAttribute(a, o.attributes[a]); g.setIndex(o.index); g.setAttribute('aTom', tom); return g; }); im.geometry = im.userData.q[0]; raiz.add(im); return im; });
    Gs.push({ A, fq, ms }); }
  return { n: lugares.length, raiz, atualizar(t) { for (const { A, fq, ms } of Gs) { const f = umaVez ? Math.max(0, Math.min(A.N - 1, Math.floor(t * 30) - fq)) : (Math.floor(((t / A.dur) % 1 + 1) % 1 * A.N) + fq) % A.N; for (const m of ms) m.geometry = m.userData.q[f]; } } };
}

// ── CABEÇAS montadas no motor (Igor = caracal, Dod = gato do meme) presas no corpo do Blender: seguem o osso da cabeça; gola/microfone seguem o peito
import * as T from './tgp.js';
export async function igor(CL, o = {}) {                                   // o Igor ORIGINAL (T.igor): só a pose vem do Blender; a cabeça segue o osso da cabeça, microfone e emblema seguem o peito
  const I = await T.igor(o), g = new THREE.Group(); g.add(I.obj); const B = { obj: g, modelo: I.corpo, ...animador(I.corpo.obj, CL) }, p0 = B.pose, w = new THREE.Vector3(); I.assentar();
  const gt = new THREE.Group(); gt.scale.copy(I.pescoco.scale); I.obj.add(gt); for (const c of [...I.pescoco.children]) if (c !== I.cabeca && c.geometry?.type !== 'CylinderGeometry') gt.add(c);
  const rel = n => { const b = B.osso(n), a = new THREE.Quaternion(), c = new THREE.Quaternion(), f = () => { g.updateMatrixWorld(true); return g.getWorldQuaternion(a).invert().multiply(b.getWorldQuaternion(c)).clone(); }, inv = f().invert(); return () => f().multiply(inv); };
  const rc = rel('spine.005'), rt = rel('spine.003'); I.corpo.giroCabeca = rc;
  B.pose = (...a) => { p0(...a); I.assentar(); I.obj.worldToLocal(B.osso('spine.004').getWorldPosition(w)); gt.position.copy(w); gt.quaternion.copy(rt()); };
  B.animar = (t, f) => I.animar(t, f); B.cabeca = I.cabeca; B.pose('', 0); return B;
}
export async function dod(CL) {                                    // Dod original (farda V4 + cabeça de gato do T.dod)
  const D = await T.dod({ anim: true }), g = new THREE.Group(); g.add(D.obj); D.corpo.clip('', 0); const B = { obj: g, modelo: D.corpo, ...animador(D.corpo.obj, CL) }, p0 = B.pose;
  B.pose = (...a) => { p0(...a); D.assentar(); }; B.animar = (t, f) => D.animar(t, f); B.pose('', 0); return B;
}
// demais personagens do Green Path: E4.ator (modelos originais, iguais aos do episódio 1); o Phantom usa as ações resolvidas no esqueleto dele
import * as E4 from './elenco4.js';
let CLP = null;
export async function ator(nome, CL, o = {}) {
  if (nome === 'igor') return igor(CL, o); if (nome === 'dod') return dod(CL);
  let C = CL; if (/^phantom/.test(nome)) { if (!CLP) { const m = await M.carregar(PERS + 'phantom/phantom_comicio_anim.glb'); CLP = Object.fromEntries(m.clips.map(c => [c.name, c])); } C = CLP; }
  const A = await E4.ator(nome); A.pose('', 0); const D = nome === 'dom' ? await (async () => { const h = new THREE.Group(); h.add(A.obj); const d = await T.acessoriosDom(A, { bastao: false }); return d; })() : null;
  const g = new THREE.Group(); g.add(A.obj); const B = { obj: g, modelo: A.modelo, ...animador(A.modelo.obj, C) }; B.animar = (t, f = {}) => D?.atualizar?.(t, f); return B;
}
