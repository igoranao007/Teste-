// EFEITOS VISUAIS em sprite (PVFX Foundry — nerijs, CC0): folhas de quadros pixel-art tocadas como PLACAS no espaço 3D, sempre viradas pra câmera.
// Explosão, onda de choque, fumaça, raios, aura… O tempo é o do vídeo (determinístico: o mesmo t dá sempre o mesmo quadro).
//   const fx = await VFX.efeito('explosions/big-explosion', { rampa: ['#000', '#600', '#f40', '#ffd'] });
//   const p = VFX.placa(fx, { tam: 2.4, aditivo: true }); cena.add(p.obj);   ...   p.em(t - t0, camera, pos)   (u < 0 ou acabou: some)
import * as P from './ps1.js';
import * as M from './modelo.js';
const { THREE } = P;
const BASE = 'material/modelos/itch/minisserie/nerijs__pvfx-foundry/x/effects/';
const cache = {};
// rampa: recolore pela LUMINÂNCIA numa rampa de cores (escuro → claro), mantendo o alfa — a energia do Dom fica vermelha, sem roxo
function recolorir(im, rampa) {
  const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0);
  if (!rampa) return c;
  const cs = rampa.map(h => new THREE.Color(h)), d = x.getImageData(0, 0, c.width, c.height);
  for (let i = 0; i < d.data.length; i += 4) { if (!d.data[i + 3]) continue;
    const l = Math.min(1, (Math.max(d.data[i], d.data[i + 1], d.data[i + 2]) * .6 + (d.data[i] + d.data[i + 1] + d.data[i + 2]) / 3 * .4) / 255) * (cs.length - 1);
    const k = Math.min(cs.length - 2, Math.floor(l)), f = l - k, a = cs[k], b = cs[k + 1];
    d.data[i] = 255 * (a.r + (b.r - a.r) * f); d.data[i + 1] = 255 * (a.g + (b.g - a.g) * f); d.data[i + 2] = 255 * (a.b + (b.b - a.b) * f); }
  x.putImageData(d, 0, 0); return c;
}
export async function efeito(nome, o = {}) {
  const chave = nome + '|' + (o.tier || 'lit') + '|' + (o.rampa || []).join(',');
  if (!cache[chave]) cache[chave] = (async () => {
    const dir = BASE + nome + '/' + (o.tier || 'lit') + '/grid/';
    const man = await fetch(M.RAIZ + dir + 'manifest.json').then(r => r.json()), im = await M.imagem(dir + 'sprite-sheet.png');
    const tx = new THREE.CanvasTexture(recolorir(im, o.rampa)); tx.magFilter = tx.minFilter = THREE.NearestFilter; tx.generateMipmaps = false; tx.colorSpace = THREE.NoColorSpace;   // a saída do palco é linear: a cor da folha passa crua (igual às texturas do ps1.js)
    let acc = 0; const quadros = man.frames.map(f => { const q = { t0: acc / 1000, s: f.sheet }; acc += f.duration.numerator_ms / f.duration.denominator; return q; });
    return { nome, tx, W: im.width, H: im.height, quadros, dur: acc / 1000, loop: man.loop_mode === 'loop', tam: man.source_size, pivo: man.pivot };
  })();
  return cache[chave];
}
// uma PLACA tocando o efeito. tam = altura em metros; aditivo = brilho (fogo, energia), senão normal (fumaça); vel = velocidade; cor = multiplica
export function placa(fx, o = {}) {
  const tx = fx.tx.clone(); tx.needsUpdate = true;
  const mat = new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: false,
    blending: o.aditivo ? THREE.AdditiveBlending : THREE.NormalBlending, color: new THREE.Color(o.cor ?? '#ffffff'), opacity: o.opac ?? 1 });
  const asp = fx.tam[0] / fx.tam[1], g = new THREE.PlaneGeometry(1, 1), obj = new THREE.Mesh(g, mat);
  obj.renderOrder = o.ordem ?? 10; obj.frustumCulled = false; obj.visible = false;
  const tam = o.tam ?? 1, vel = o.vel ?? 1, base = o.base ?? false;       // base: o pivô fica no CHÃO (aura, fumaça que sobe) em vez do centro
  return { obj, mat, fx,
    // u = segundos desde o começo do efeito; pos = Vector3 no mundo; cam = câmera (a placa olha pra ela, só girando no eixo vertical se 'eixoY')
    em(u, cam, pos, extra = {}) {
      u *= vel; const fim = fx.loop ? Infinity : fx.dur;
      if (u < 0 || u >= fim || (extra.ate != null && u / vel > extra.ate)) { obj.visible = false; return; }
      const uu = fx.loop ? u % fx.dur : u; let q = fx.quadros[0]; for (const f of fx.quadros) if (f.t0 <= uu) q = f;
      tx.repeat.set(q.s.width / fx.W, q.s.height / fx.H); tx.offset.set(q.s.x / fx.W, 1 - (q.s.y + q.s.height) / fx.H);
      const s = (extra.tam ?? tam); obj.scale.set(s * asp * (extra.estica ?? 1), s, 1); obj.position.copy(pos); if (base) obj.position.y += s / 2;
      if (o.eixoY) { obj.rotation.set(0, Math.atan2(cam.position.x - pos.x, cam.position.z - pos.z), 0); } else obj.quaternion.copy(cam.quaternion);
      if (extra.rot) obj.rotateZ(extra.rot);
      mat.opacity = (o.opac ?? 1) * (extra.opac ?? 1); obj.visible = mat.opacity > .01;
    } };
}
