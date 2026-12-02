// VILA — casas montadas com as peças MODULARES do Medieval Village MegaKit (Quaternius, CC0): paredes de 2 m × 3,12 m, cantos, telhados
// de telha redonda do tamanho da planta. Estilos: 'reboco' (cidade velha), 'pedra' (igreja/praça), 'madeira' (roça) e 'tijolo'.
//   const c = await V.casa(cena, { x, z, rot, w: 2, d: 3, andares: 2, estilo: 'reboco', dano: 1, semente: 4 });
// w, d = módulos de 2 m (casa de 4 × 6 m com w=2, d=3). dano: 0 intacta · 1 queimando (fuligem, fogo nas janelas) · 2 sem telhado
// (vigas queimadas, fogo dentro) · 3 ruína (paredes quebradas na altura, entulho). Devolve { grupo, fogo:[pontos], topo }.
import * as P from './ps1.js';
import * as M from './modelo.js';
import * as RU from './ruina.js';
const { THREE } = P;
export const MV = 'material/modelos/itch/trailer3/quaternius__medieval-village-megakit/x/Medieval Village MegaKit[Standard]/glTF/';
const ESTILOS = {
  reboco: { liso: ['Wall_Plaster_Straight', 'Wall_Plaster_WoodGrid'], janela: ['Wall_Plaster_Window_Wide_Round', 'Wall_Plaster_Window_Wide_Flat', 'Wall_Plaster_Window_Thin_Round'], porta: ['Wall_Plaster_Door_Round', 'Wall_Plaster_Door_Flat'], base: 'Wall_Plaster_Straight_Base' },
  pedra: { liso: ['Wall_UnevenBrick_Straight'], janela: ['Wall_UnevenBrick_Window_Wide_Round', 'Wall_UnevenBrick_Window_Thin_Round'], porta: ['Wall_UnevenBrick_Door_Round'] },
  madeira: { liso: ['Wall_Plaster_WoodGrid', 'Wall_Plaster_Straight'], janela: ['Wall_Plaster_Window_Wide_Flat', 'Wall_Plaster_Window_Wide_Flat2'], porta: ['Wall_Plaster_Door_Flat'] },
};
const TELHADOS = ['4x4', '4x6', '4x8', '6x4', '6x6', '6x8', '6x10', '6x12', '6x14', '8x8', '8x10', '8x12', '8x14'];
const existe = new Map();
async function peca(nome) { try { return await M.carregar(MV + nome + '.gltf'); } catch (e) { return null; } }
// coloca a peça: a parede tem 2 m centrada em x, base em y = 0; a face de fora fica pra +z (o lado de dentro tem o rodapé em −z)
function por(g, m, x, y, z, rotY) { const o = m.obj; o.position.set(x, y, z); o.rotation.y = rotY; g.add(o); return o; }
export async function casa(cena, op = {}) {
  const R = P.rng(op.semente ?? 1), w = op.w ?? 2, d = op.d ?? 3, nA = op.andares ?? 1, E = ESTILOS[op.estilo ?? 'reboco'], dano = op.dano ?? 0, H = 3.12;
  const g = new THREE.Group(); g.position.set(op.x ?? 0, op.y ?? 0, op.z ?? 0); g.rotation.y = op.rot ?? 0; cena.add(g);
  const fogo = [], janelas = [];
  const lados = [ // [x0, z, rot, n módulos, eixo] — frente (+z), fundo (−z), direita (+x), esquerda (−x)
    { n: w, pos: i => [-w + 1 + 2 * i, d], rot: 0, frente: true }, { n: w, pos: i => [w - 1 - 2 * i, -d], rot: Math.PI },
    { n: d, pos: i => [w, d - 1 - 2 * i], rot: Math.PI / 2 }, { n: d, pos: i => [-w, -d + 1 + 2 * i], rot: -Math.PI / 2 }];
  // ruína: cada parede quebra numa altura própria (as peças acima somem; a peça do corte vira "dente")
  const corte = dano >= 3 ? (lado, i) => H * (nA - 1) + H * (.15 + .7 * R()) * (R() < .4 ? 0 : 1) : () => 99;
  for (let a = 0; a < nA; a++) for (const [li, L] of lados.entries()) for (let i = 0; i < L.n; i++) {
    const yb = a * H, alt = corte(li, i); if (yb > alt) continue;
    const ehPorta = a === 0 && L.frente && i === Math.floor(L.n / 2), ehJanela = !ehPorta && R() < (a === 0 ? .45 : .6);
    const lista = ehPorta ? E.porta : ehJanela ? E.janela : E.liso, nome = lista[Math.floor(R() * lista.length)];
    const m = await peca(nome); if (!m) continue; const [px, pz] = L.pos(i), o = por(g, m, px, yb, pz, L.rot);
    if (ehJanela || ehPorta) janelas.push(new THREE.Vector3(px, yb + (ehPorta ? 1.1 : 1.7), pz).applyAxisAngle(new THREE.Vector3(0, 1, 0), 0));
    if (alt < yb + H) { // a peça do corte: quebra o que passa da altura e joga fora (os pedaços viram entulho no chão)
      g.updateMatrixWorld(true); const yc = g.localToWorld(new THREE.Vector3(0, alt, 0)).y;
      const ped = RU.fraturar(o, c => c.y > yc + (Math.sin(c.x * 3.1 + c.z * 2.3) * .35), { celula: .7, cena });
      for (const p of ped) p.malha.removeFromParent(); }
  }
  // cantos
  const canto = await peca(op.estilo === 'pedra' ? 'Corner_Exterior_Brick' : 'Corner_Exterior_Wood');
  if (canto) for (let a = 0; a < nA; a++) for (const [cx, cz, r] of [[w, d, 0], [-w, d, -Math.PI / 2], [-w, -d, Math.PI], [w, -d, Math.PI / 2]]) { if (dano >= 3 && a === nA - 1 && R() < .5) continue;
    const m = a === 0 ? canto : await peca(op.estilo === 'pedra' ? 'Corner_Exterior_Brick' : 'Corner_Exterior_Wood'); if (m) por(g, a === 0 ? m : m, cx, a * H, cz, r); }
  // telhado (dano < 2) ou vigas queimadas (dano 2)
  const topo = nA * H;
  if (dano < 2) { let nm = `${2 * w}x${2 * d}`, rot = 0; if (!TELHADOS.includes(nm)) { nm = `${2 * d}x${2 * w}`; rot = Math.PI / 2; }
    const t = TELHADOS.includes(nm) ? await peca('Roof_RoundTiles_' + nm) : null;
    if (t) { por(g, t, 0, topo + .52, 0, rot); }
    if (R() < .7) { const ch = await peca('Prop_Chimney'); if (ch) por(g, ch, w * .45, topo + .6, -d * .3, 0); } }
  else if (dano === 2) { const viga = P.mat({ cor: '#1a120c', corVertice: true });
    for (let k = -d + 1; k < d; k += 1.4) { const b = P.caixa(2 * w + .6, .18, .18, viga, { pos: [0, topo + .3 + 1.3 * (1 - Math.abs(k) / d) * (R() < .3 ? .4 : 1), k] }); b.rotation.z = (R() - .5) * .5; g.add(b); }
    const cume = P.caixa(.2, .2, 2 * d, viga, { pos: [0, topo + 1.6, 0] }); cume.rotation.x = (R() - .5) * .3; g.add(cume); }
  // fuligem e fogo
  if (dano >= 1) RU.queimar(g, Math.min(1, .35 + .3 * dano));
  g.updateMatrixWorld(true);
  if (dano === 1) for (const j of janelas) if (R() < .5) fogo.push({ pos: g.localToWorld(j.clone()).toArray(), tam: 1.6 + R() });
  if (dano >= 2) { fogo.push({ pos: g.localToWorld(new THREE.Vector3(0, topo - .5, 0)).toArray(), tam: 3.5 + 2 * R(), nome: 'fire/fire-pillar' });
    for (const j of janelas) if (R() < .4) fogo.push({ pos: g.localToWorld(j.clone()).toArray(), tam: 1.4 + R() }); }
  if (dano >= 3) RU.entulho(cena, g.localToWorld(new THREE.Vector3(0, 0, 0)).toArray(), { raio: Math.max(w, d) * 1.6, n: 60, semente: op.semente, alt: .9, esc: 1.3 });
  return { grupo: g, fogo, topo, janelas };
}
