// A SANTA de Santa Barbara (a MESMA figura da bandeira A, recortada do arquivo original, sem redesenhar) — trailer v4.
// Código trazido da cena v3 (videos/100-v3-santa-clarissa), sem mudar o desenho:
//   const st = await SA.estatua(cena, { x, z, rot, quebrada: true })  → estátua de pedra em relevo sobre pedestal; quebrada = cabeça
//                                                                         (coroa e auréola) caída no chão, rachaduras e fuligem
//   const v = await SA.vitral({ raio })                                → rosácea com a santa no centro, vidros roxo e branco, rachada;
//                                                                         v.malha (semLuz) — iluminar com v.brilho(k)
import * as P from './ps1.js';
import * as M from './modelo.js';
import * as RU from './ruina.js';
const { THREE } = P;
export async function estatua(cena, o = {}) {
  const santa = await M.imagem('material/producao/minisserie/trailer_v3_origem/santa_recorte_da_bandeira_A.png');
  const pedra = (tom, rach) => { const c = document.createElement('canvas'); c.width = santa.width; c.height = santa.height; const x = c.getContext('2d'); x.drawImage(santa, 0, 0);
    const d = x.getImageData(0, 0, c.width, c.height), R = P.rng(31);
    for (let i = 0; i < d.data.length; i += 4) { const l = (d.data[i] * .3 + d.data[i + 1] * .59 + d.data[i + 2] * .11) / 255, n = .9 + .2 * R(), v = (.42 + .5 * Math.pow(l, .8)) * n * tom;
      d.data[i] = 255 * Math.min(1, v * 1.0); d.data[i + 1] = 255 * Math.min(1, v * .97); d.data[i + 2] = 255 * Math.min(1, v * .9); d.data[i + 3] = d.data[i + 3] > 120 ? 255 : 0; }
    x.putImageData(d, 0, 0);
    if (rach) { x.strokeStyle = 'rgba(30,26,22,.9)'; x.lineWidth = 1.2; const R2 = P.rng(9); for (let k = 0; k < 7; k++) { let px = R2() * c.width, py = c.height * (.25 + .7 * R2()); x.beginPath(); x.moveTo(px, py); for (let s2 = 0; s2 < 6; s2++) { px += (R2() - .5) * 22; py += (R2() - .3) * 18; x.lineTo(px, py); } x.stroke(); }
      x.globalCompositeOperation = 'source-atop'; const g = x.createLinearGradient(0, c.height, 0, 0); g.addColorStop(0, 'rgba(20,14,10,.55)'); g.addColorStop(.5, 'rgba(20,14,10,.15)'); g.addColorStop(1, 'rgba(20,14,10,.4)'); x.fillStyle = g; x.fillRect(0, 0, c.width, c.height); }
    const t2 = new THREE.CanvasTexture(c); t2.magFilter = t2.minFilter = THREE.NearestFilter; t2.generateMipmaps = false; t2.colorSpace = THREE.NoColorSpace; return t2; };
  const txFace = pedra(1, true), txLado = pedra(.55, false), CORTE = .79, ALT = 4.4, LARG = ALT * santa.width / santa.height;
  const relevo = (v0, v1, camadas = 7, esp = .3) => { const g = new THREE.Group();
    for (let k = 0; k < camadas; k++) { const geo = new THREE.PlaneGeometry(LARG, ALT * (v1 - v0)), uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setY(i, v0 + uv.getY(i) * (v1 - v0));
      const m = P.malha(geo, P.mat({ mapa: k === camadas - 1 || k === 0 ? txFace : txLado, lados: THREE.DoubleSide }), { pos: [0, 0, -esp / 2 + esp * k / (camadas - 1)] }); g.add(m); } return g; };
  const ST = new THREE.Group(); ST.position.set(o.x ?? 0, 0, o.z ?? 0); ST.rotation.y = o.rot ?? 0; cena.add(ST);
  const pedEsc = P.mat({ cor: '#6e6a62', corVertice: true }), ped = P.mat({ cor: '#9a968c', corVertice: true });
  ST.add(P.caixa(2.4, .5, 2.4, pedEsc, { pos: [0, .25, 0] }), P.caixa(1.6, 1.5, 1.6, ped, { pos: [0, 1.25, 0] }), P.caixa(1.9, .25, 1.9, pedEsc, { pos: [0, 2.1, 0] }));
  if (!o.quebrada) { const inteira = relevo(0, 1); inteira.position.set(0, 2.22 + ALT / 2, 0); ST.add(inteira); return { grupo: ST }; }
  const corpoS = relevo(0, CORTE); corpoS.position.set(0, 2.22 + ALT * CORTE / 2, 0); ST.add(corpoS);
  const cabS = relevo(CORTE, 1, 5, .26); cabS.position.set(1.5, .2, 2.0); cabS.rotation.set(-Math.PI / 2 + .12, 0, .5); ST.add(cabS);
  ST.updateMatrixWorld(true); const w = ST.localToWorld(new THREE.Vector3(.7, 0, 1.4)); RU.entulho(cena, [w.x, 0, w.z], { raio: 1.8, n: 46, semente: 8, alt: .15, esc: .45, cores: ['#a8a49a', '#8a867c', '#6a665e'] });
  RU.queimar(ST, .25, '#3a3430');
  return { grupo: ST, cabeca: cabS };
}
export async function vitral(o = {}) {
  const santa = await M.imagem('material/producao/minisserie/trailer_v3_origem/santa_recorte_da_bandeira_A.png');
  // ── o VITRAL da rosácea: a santa da bandeira no centro, vidros roxo e branco (as cores de Santa Barbara), chumbo preto, iluminado por
  //    trás pelo FOGO de dentro da igreja; rachado, com cacos faltando
  const vc = document.createElement('canvas'); vc.width = vc.height = 160; const vx = vc.getContext('2d'), VR = P.rng(4);
  for (let k = 0; k < 16; k++) { vx.fillStyle = ['#6a2e8a', '#e8e2d4', '#8a3aa8', '#d8c890'][k % 4]; vx.beginPath(); vx.moveTo(80, 80); vx.arc(80, 80, 78, k / 16 * 6.283, (k + 1) / 16 * 6.283); vx.fill(); }
  vx.fillStyle = '#efe6d0'; vx.beginPath(); vx.arc(80, 80, 44, 0, 6.283); vx.fill(); vx.drawImage(santa, 80 - 22, 80 - 40, 44, 80);
  vx.strokeStyle = '#111'; vx.lineWidth = 3; vx.beginPath(); vx.arc(80, 80, 44, 0, 6.283); vx.stroke(); for (let k = 0; k < 16; k++) { vx.beginPath(); vx.moveTo(80 + 44 * Math.cos(k / 16 * 6.283), 80 + 44 * Math.sin(k / 16 * 6.283)); vx.lineTo(80 + 78 * Math.cos(k / 16 * 6.283), 80 + 78 * Math.sin(k / 16 * 6.283)); vx.stroke(); }
  vx.globalCompositeOperation = 'destination-out'; for (let k = 0; k < 7; k++) { const a = VR() * 6.28, d = 50 + VR() * 26, px = 80 + Math.cos(a) * d, py = 80 + Math.sin(a) * d; vx.beginPath(); vx.moveTo(px, py); for (let q = 0; q < 4; q++) vx.lineTo(px + (VR() - .5) * 26, py + (VR() - .5) * 26); vx.fill(); }
  vx.globalCompositeOperation = 'source-over'; vx.strokeStyle = 'rgba(10,8,6,.9)'; vx.lineWidth = 1; for (let k = 0; k < 9; k++) { let px = 80 + (VR() - .5) * 90, py = 80 + (VR() - .5) * 90; vx.beginPath(); vx.moveTo(px, py); for (let q = 0; q < 5; q++) { px += (VR() - .5) * 30; py += (VR() - .5) * 30; vx.lineTo(px, py); } vx.stroke(); }
  const vtx = new THREE.CanvasTexture(vc); vtx.magFilter = vtx.minFilter = THREE.NearestFilter; vtx.generateMipmaps = false; vtx.colorSpace = THREE.NoColorSpace;
  const malha = P.malha(new THREE.CircleGeometry(o.raio ?? .78, 20), P.mat({ mapa: vtx, semLuz: true }));
  return { malha, brilho: k => malha.material.uniforms.uCor.value.setRGB(1.25 * k, .95 * k, .75 * k) };
}
