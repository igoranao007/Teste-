// Elenco da versão 4 (GLB feitos no Blender, com as 10 animações: idle walk run talk wave sit cower attack hit death).
//   const A = await E4.ator('adryan'); cena.add(A.obj); A.pose('walk', t); A.osso('hand.R')
import * as P from './ps1.js';
import * as M from './modelo.js'; import * as BR from './braco.js';
const { THREE } = P;
const J = 'material/producao/modelos-pagos/simple_character_psx/';
export const ELENCO = {
  // _anim_v2.glb = as 10 animações antigas + 49 novas (u_* Quaternius UAL, m_* Motifect), aterradas e verificadas (tools/blender/qa_animacoes.py).
  // Os _anim.glb antigos continuam no disco.
  // passada = metros por ciclo do clipe 'walk', MEDIDA no próprio clipe (videos/_pes → material/qa/pes.json): sem pé deslizando
  adryan: { arq: J + 'vegetti_vasco_final_anim_v2.glb', alt: 1.76, passada: 1.339 },
  gusta: { arq: J + 'gusta_anim_v2.glb', alt: 1.80, passada: 1.35 },
  nicolas: { arq: J + 'nicolas_anim_v2.glb', alt: 1.62, passada: 1.205 },
  frentista: { arq: J + 'frentista_anim_v2.glb', alt: 1.74, passada: 1.323 },
  dom: { arq: J + 'dom_anim_v2.glb', alt: 1.78, passada: 1.34 },                       // fora do filme (folha em videos/98-dom)
  // v3 (30/11): + 70 GESTOS da Motifect (g_* Emotes & Social, d_* Daily Life) — tools/animar_gestos_v3.sh · Oliveira v3 também com MANDÍBULA (osso 'jaw')
  dom_v3: { arq: J + 'dom_anim_v3.glb', alt: 1.78, passada: 1.34 },
  luan_v3: { arq: J + 'luan_anim_v3.glb', alt: 1.70, passada: 1.28 },
  oliveira_v3: { arq: J + 'oliveira_anim_v3.glb', alt: 2.02, passada: 1.46 },
  luan: { arq: J + 'luan_anim_v2.glb', alt: 1.70, passada: 1.28 },
  oliveira: { arq: J + 'oliveira_anim_v2.glb', alt: 2.02, passada: 1.46 },                  // Oliveira (cabeça de Godzilla, armadura do DOM) — folha em videos/91-luan?p=oliveira                      // Luan Gordo (aliado do Dom) — folha em videos/91-luan
  phantom: { arq: 'material/producao/personagens/phantom/phantom_classica_anim_v2.glb', alt: 1.88, passada: 1.36 },          // Phantom (Deadpool em PSX) — clássico
  phantom_v3: { arq: 'material/producao/personagens/phantom/phantom_classica_anim_v3.glb', alt: 1.88, passada: 1.36 },   // v3 (01/12): + gestos Motifect (g_*, d_*)
  phantom_v4: { arq: 'material/producao/personagens/phantom/phantom_classica_anim_v4.glb', alt: 1.88, passada: 1.36 },   // v4 (01/12): + ossos de DEDOS e POLEGAR medidos na luva (tools/blender/phantom_dedos.py) — pra segurar o porta-retrato de verdade
  phantom_v5: { arq: 'material/producao/personagens/phantom/phantom_classica_anim_v5.glb', alt: 1.88, passada: 1.36 },   // v5 (01/12): pesos dos dedos refeitos (tools/blender/phantom_dedos_v5.py) — a luva não tem polegar separado; dobra limpa até −0,9 rad
  phantom_amarelo: { arq: 'material/producao/personagens/phantom/phantom_amarela_anim_v2.glb', alt: 1.88, passada: 1.36 },   // Phantom aliado do Dom (amarelo forte)
  metalis: { passada: .566, maosNeutras: false, pescoco: ['Head'], cabeca: .35, arq: 'material/producao/personagens/metalis/metalis_final_anim_v2.glb', alt: 1.38,   /* 1,10 não alcançava a janela do carro (ombro a 67 cm, braço de 21 cm) */ fora: ['papelao_cena'],
    recorte: ['trapo_poncho', 'trapo_bermuda', 'cobertor'], cores: { pelo_sujo: '#3f4f8c', pele_suja: '#c2a186', luva_suja: '#cbc3b4', tenis_sujo: '#827c95', preto: '#272727', iris: '#006127', corda: '#9a7c54' } },
  // QUAZIN (23/12): fantasia do Galo do Treze — tools/blender/quazin.py. Os clipes vêm do arquivo indicado em clipsDe (mesmo esqueleto); poses próprias: q_bracos_cruzados, q_segurando_mascara
  // v2 = base JashiPSX, a mesma do Gusta (tools/blender/quazin_jashi.py; GLB fora do git) · v1 = malha própria com contorno de nanquim (tools/blender/quazin.py)
  quazin: { arq: 'material/producao/personagens/quazin/exports_v2/quazin_sem_cabeca_v2.glb', clipsDe: J + 'gusta_anim_v2.glb', alt: 1.78, texMax: 512, abrir: 10, passada: 1.35 },          // rosto dele
  quazin_galo: { arq: 'material/producao/personagens/quazin/exports_v2/quazin_com_cabeca_v2.glb', clipsDe: J + 'gusta_anim_v2.glb', esc: .8654, texMax: 512, abrir: 10, passada: 1.35 },    // com a cabeça do galo (mesma escala do corpo)
  quazin_v1: { arq: 'material/producao/personagens/quazin/exports/quazin_sem_cabeca.glb', clipsDe: 'material/producao/personagens/igor/igor_corpo_anim_v2.glb', esc: .85, texMax: 512, abrir: 17, passada: 1.3 },
  quazin_galo_v1: { arq: 'material/producao/personagens/quazin/exports/quazin_com_cabeca.glb', clipsDe: 'material/producao/personagens/igor/igor_corpo_anim_v2.glb', esc: .85, texMax: 512, abrir: 17, passada: 1.3 },
  // *_rosto (23/12): os MESMOS personagens com ossos de mandíbula, olhos e pálpebras (tools/blender/rostos_elenco.py); parados são iguais aos de cima.
  // Mexer com lib/rosto.js. Fora: Igor (já tem), Dom (diretor não quer), Phantom e Quazin de galo (máscara). Luan: máscara de gás, só olhos.
  gusta_rosto: { arq: J + 'gusta_rosto_v1.glb', clipsDe: J + 'gusta_anim_v2.glb', alt: 1.80, passada: 1.35 },
  adryan_rosto: { arq: J + 'vegetti_vasco_final_rosto_v1.glb', clipsDe: J + 'vegetti_vasco_final_anim_v2.glb', alt: 1.76, passada: 1.339 },
  nicolas_rosto: { arq: J + 'nicolas_rosto_v1.glb', clipsDe: J + 'nicolas_anim_v2.glb', alt: 1.62, passada: 1.205 },
  frentista_rosto: { arq: J + 'frentista_rosto_v1.glb', clipsDe: J + 'frentista_anim_v2.glb', alt: 1.74, passada: 1.323 },
  luan_rosto: { arq: J + 'luan_rosto_v1.glb', clipsDe: J + 'luan_anim_v2.glb', alt: 1.70, passada: 1.28 },
  entrada_rosto: { arq: 'material/producao/personagens/entrada/entrada_militar_rosto_v1.glb', clipsDe: 'material/producao/personagens/entrada/entrada_militar_anim_v3.glb', esc: .85, fora: ['Icosphere'], passada: 1.3 },
  // GAUL (24/12): técnico (polo do Bahia, calça bege) — tools/blender/gaul.py. Mesma base e mesmos clipes do Gusta; rosto com boca/olhos/pálpebras
  gaul: { arq: 'material/producao/personagens/gaul/exports_v2/gaul_rosto_v1.glb', clipsDe: J + 'gusta_anim_v2.glb', alt: 1.88, texMax: 512, passada: 1.41 },
  // ITTU (24/12): cientista — tools/blender/ittu.py. Rosto e cabelo do modelo enviado pelo diretor (CC BY, Expert_bean28), corpo de homem na base do Gusta com jaleco
  ittu: { arq: 'material/producao/personagens/ittu/exports/ittu_rosto_v1.glb', clipsDe: J + 'gusta_anim_v2.glb', alt: 1.74, texMax: 1024, abrir: 12, passada: 1.305 },
  // DIABO SUN (30/12): tools/blender/diabo_sun.py (modelo do diretor: Scarlet the Demoness, SAB64, CC BY 4.0). soGiro: os clipes do Gusta entram só com os giros (as juntas dela são outras)
  // LUCAS, ERMAC, MIFI e AFTON (31/12): tools/blender/{lucas,ermac,mifi,afton}.py com a psx_lib.py
  lucas: { arq: 'material/producao/personagens/lucas/exports/lucas_v1.glb', clipsDe: J + 'gusta_anim_v2.glb', soGiro: true, esc: 1, texMax: 1024, bracos: { lado: 9 }, abrir: 23, passada: 1.15, rosto: { olho: [0, 0] } },
  ermac: { arq: 'material/producao/personagens/ermac/exports/ermac_v1.glb', clipsDe: J + 'gusta_anim_v2.glb', soGiro: true, esc: 1, texMax: 1024, bracos: { lado: 9 }, abrir: 22, passada: 1.15, rosto: { olho: [0, 0] } },
  mifi: { arq: 'material/producao/personagens/mifi/exports/mifi_v1.glb', clipsDe: J + 'gusta_anim_v2.glb', soGiro: true, esc: 1, texMax: 1024, bracos: true, abrir: 11, passada: 1.15, rosto: { olho: [0, 0] } },
  afton: { arq: 'material/producao/personagens/afton/exports/afton_rosto_v1.glb', clipsDe: J + 'gusta_anim_v2.glb', alt: 1.82, texMax: 1024, bracos: { luva: true }, abrir: 12, passada: 1.365 },   // base do Gusta: tools/blender/elenco_ep2.py afton
  // RORAIMA (30/12): tools/blender/roraima.py, modelado do zero (ficha do EP1). Facão = malha 'facao' presa na mão direita (lib/roraima.js)
  roraima: { arq: 'material/producao/personagens/roraima/exports/roraima_v1.glb', clipsDe: J + 'gusta_anim_v2.glb', esc: .84, texMax: 1024, bracos: true, abrir: 13, passada: 1.36, rosto: { palpebra: [.134, .022, 7], olho: [.007, .006], repouso: 0 } },
  diabo_sun: { arq: 'material/producao/personagens/diabo_sun/exports/diabo_sun_v1.glb', clipsDe: J + 'gusta_anim_v2.glb', soGiro: true, esc: 1, texMax: 1024, bracos: { lado: 5 }, abrir: 19, passada: 1.43, rosto: { palpebra: [.029, .004], repouso: .14, bocaBase: -5 } },
  // MOBOS, DONA CÉLIA, MENINO e REPÓRTER (24/12): elenco de apoio do EP2 — tools/blender/elenco_ep2.py <nome>, mesma base do Gusta
  mobos: { arq: 'material/producao/personagens/mobos/exports/mobos_rosto_v1.glb', clipsDe: J + 'gusta_anim_v2.glb', alt: 1.83, texMax: 1024, abrir: 12, passada: 1.373 },
  celia: { arq: 'material/producao/personagens/celia/exports/celia_rosto_v1.glb', clipsDe: J + 'gusta_anim_v2.glb', alt: 1.56, texMax: 1024, abrir: 12, passada: 1.17 },
  menino: { arq: 'material/producao/personagens/menino/exports/menino_rosto_v2.glb', clipsDe: J + 'gusta_anim_v2.glb', alt: 1.32, texMax: 1024, abrir: 10, passada: 0.99 },
  reporter: { arq: 'material/producao/personagens/reporter/exports/reporter_rosto_v1.glb', clipsDe: J + 'gusta_anim_v2.glb', alt: 1.68, texMax: 1024, abrir: 10, passada: 1.26 },
  // POVO (24/12): os dez moradores do comício (material/producao/comicio), agora com as animações do corpo do Igor (mesmo esqueleto): andam, param e pegam coisa
  ...Object.fromEntries(Array.from({ length: 10 }, (_, i) => ['povo' + String(i + 1).padStart(2, '0'), { arq: `material/producao/comicio/povo${String(i + 1).padStart(2, '0')}${i === 2 || i === 6 ? '_v2' : ''}.glb`, clipsDe: 'material/producao/personagens/igor/igor_corpo_anim_v2.glb', esc: .9, texMax: 512, fora: ['Icosphere'], passada: 1.38 }])),
  // PEDRO (23/12): modelo enviado pelo diretor, em 1.184 tri (tools/blender/pedro.py). Rosto por TROCA DE TEXTURA (faces): olhos a/e/d/f × boca 0/1/2. passada medida na sola; alt PROVISÓRIA
  pedro: { arq: 'material/producao/personagens/pedro/pedro_v1.glb', alt: 1.0, passada: .712, corre: 1.339, maosNeutras: false, faces: 'material/producao/personagens/pedro/texturas/pedro_' },
  quazin_rosto: { arq: 'material/producao/personagens/quazin/exports_v2/teste_fala/quazin_fala.glb', clipsDe: J + 'gusta_anim_v2.glb', alt: 1.78, texMax: 512, abrir: 10, passada: 1.35, rosto: { olho: [.0034, .0016], repouso: .2 } },
  // corpo "personagem-simples" (Entrada, Corsa, Zangão, Igor, Dod) com as 49 animações novas (tools/animar_elenco_v2.sh, 24/11).
  // Sem 'alt': ficam na escala natural (esc .85, a mesma da folha videos/93-elenco-novo) e com os pés no chão. Os arquivos antigos continuam no disco.
  entrada: { arq: 'material/producao/personagens/entrada/entrada_militar_anim_v2.glb', esc: .85, fora: ['Icosphere'], passada: 1.3, tingir: { luva_1: [92, 100, 60] } },   // 30/11: a luva veio quase PRETA no arquivo animado; a ficha aprovada diz "luvas oliva com palma de couro"
  corsa: { arq: 'material/producao/personagens/corsa/corsa_militar_anim_v2.glb', esc: .85, fora: ['Icosphere'], passada: 1.3 },
  zangao: { arq: 'material/producao/personagens/zangao/zangao_original_anim_v2.glb', esc: .85, fora: ['Icosphere'], passada: 1.1 },
  zangao_militar: { arq: 'material/producao/personagens/zangao/zangao_militar_anim_v2.glb', esc: .85, fora: ['Icosphere'], passada: 1.1 },
  entrada_v3: { arq: 'material/producao/personagens/entrada/entrada_militar_anim_v3.glb', esc: .85, fora: ['Icosphere'], passada: 1.3 },   // v3 (30/11): LUVAS MODELADAS (palma, 4 dedos, polegar, punho; oliva com palma de couro) — tools/blender/luvas_novas.py
  zangao_militar_v4: { arq: 'material/producao/personagens/zangao/zangao_militar_anim_v4.glb', esc: .85, fora: ['Icosphere'], passada: 1.1 },   // v4 (30/11): MITENE com polegar e punho (a luva antiga era uma bolota de 13 triângulos)
  zangao_militar_v3: { arq: 'material/producao/personagens/zangao/zangao_militar_anim_v3.glb', esc: .85, fora: ['Icosphere'], passada: 1.1 },   // v3 (30/11): esqueleto das mãos refeito com DEDOS (tools/blender/zangao_dedos.py)
  igor_corpo: { arq: 'material/producao/personagens/igor/igor_corpo_anim_v2.glb', esc: .85, fora: ['Icosphere', 'head'], passada: 1.3 },        // só o corpo: a cabeça de caracal vem de T.igor
  dod_corpo: { arq: 'material/producao/personagens/dod/modelo/dod_farda_v4_anim_v2.glb', esc: .85, fora: ['Icosphere', 'head'], passada: 1.3 },  // só o corpo: a cabeça de gato vem de T.dod
};
export async function ator(nome, o = {}) {
  const E = ELENCO[nome];
  const m = await M.carregar(o.arq ?? E.arq, { texMax: o.texMax ?? E.texMax ?? 256, fora: E.fora, mat: o.mat, esc: E.esc });
  if (E.clipsDe) m.clips = [...m.clips, ...(await M.carregar(E.clipsDe, {})).clips];
  if (E.soGiro) m.clips = m.clips.map(c => { const n = c.clone(); n.tracks = c.tracks.filter(t => /\.quaternion$/.test(t.name) || /^spine\.position$/.test(t.name)); return n; });
  const raiz = new THREE.Group(); raiz.name = 'ator:' + nome; raiz.add(m.obj);
  // tingir: recolore a textura de uma malha mantendo o desenho (luminância) — ex.: a luva do Entrada de volta pro oliva da ficha
  if (E.tingir) for (const ml of m.malhas) { const cor = E.tingir[ml.name], u = ml.material?.uniforms?.uMapa; if (!cor || !u?.value?.image) continue;
    const im = u.value.image, c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0);
    const d = x.getImageData(0, 0, c.width, c.height); for (let i = 0; i < d.data.length; i += 4) { const k = .55 + 1.3 * (d.data[i] + d.data[i + 1] + d.data[i + 2]) / 765; for (let j = 0; j < 3; j++) d.data[i + j] = Math.min(255, cor[j] * k); }
    x.putImageData(d, 0, 0); const tx = u.value.clone(); tx.image = c; tx.needsUpdate = true; u.value = tx; }   // só a textura (o material compartilha os uniformes de luz por referência: não clonar)
  // trapos: o exportador grava a transparência errada; refaz o recorte pela cor (preto da folha = buraco)
  if (E.recorte) for (const ml of m.malhas) for (const mt of (Array.isArray(ml.material) ? ml.material : [ml.material])) {
    const nm = mt.name.replace(/\.\d+$/, ''), tx = mt.uniforms?.uMapa?.value;
    if (!E.recorte.includes(nm) || !tx?.image) continue;
    const im = tx.image, c = document.createElement('canvas'); c.width = im.width; c.height = im.height;
    const x = c.getContext('2d'); x.drawImage(im, 0, 0); const d = x.getImageData(0, 0, c.width, c.height), q = d.data;
    for (let i = 0; i < q.length; i += 4) q[i + 3] = (q[i] * .3 + q[i + 1] * .59 + q[i + 2] * .11) > 8 ? 255 : 0;
    x.putImageData(d, 0, 0); const n = new THREE.CanvasTexture(c); n.flipY = tx.flipY; n.wrapS = tx.wrapS; n.wrapT = tx.wrapT;
    n.magFilter = n.minFilter = THREE.NearestFilter; n.generateMipmaps = false; n.colorSpace = THREE.NoColorSpace; mt.uniforms.uMapa.value = n;
  }
  if (E.cores) for (const ml of m.malhas) for (const mt of (Array.isArray(ml.material) ? ml.material : [ml.material])) { const c = E.cores[mt.name.replace(/\.\d+$/, '')]; if (c && mt.uniforms?.uCor) mt.uniforms.uCor.value.set(c); }
  // o olho do Oliveira é SEMPRE amarelo aceso (pedido do diretor, 28/12): não escurece com a luz da cena nem quando a página apaga a armadura
  if (nome.startsWith('oliveira')) for (const ml of m.malhas) for (const mt of [ml.material].flat()) if (/olho/.test(mt.name) && mt.uniforms?.uCor) { const c = mt.uniforms.uCor.value; c.set('#ffc81e'); mt.uniforms.uSemLuz.value = 1; for (const q of ['set', 'copy', 'multiply', 'multiplyScalar', 'lerp', 'setRGB', 'setHSL', 'offsetHSL']) c[q] = () => c; }
  // faces: rosto por troca de textura (PS1): carrega olhos × bocas; quem escolhe é o lib/rosto.js
  let face = null;
  if (E.faces) { const u = m.malhas[0].material.uniforms.uMapa, T = {}, L = new THREE.TextureLoader(), raizArq = new URL('../', import.meta.url).href;
    for (const o1 of 'aedf') for (const b1 of '012') { const x = T[o1 + b1] = await L.loadAsync(raizArq + E.faces + o1 + b1 + '.png'), b = u.value; x.flipY = b.flipY; x.wrapS = b.wrapS; x.wrapT = b.wrapT; x.magFilter = x.minFilter = THREE.NearestFilter; x.generateMipmaps = false; x.colorSpace = b.colorSpace; }
    face = k => { u.value = T[k]; }; face('a1'); }
  // altura real → escala
  const mixer = new THREE.AnimationMixer(m.obj), acoes = {};
  for (const c of m.clips) acoes[c.name] = mixer.clipAction(c);
  let atual = null;
  // pescoço/cabeça: o retarget copiou a rotação da cabeça pro pescoço E pra cabeça (dobrada) → nos loops idle/sit/talk
  // a cabeça ficava rodando em círculo sem parar. Guarda a pose de descanso e amortece (o resto do corpo fica igual).
  const BIND = new Map(), BASE = []; m.obj.traverse(b => { if (b.isBone) { BIND.set(b, b.quaternion.clone()); BASE.push([b, b.quaternion.clone(), b.position.clone()]); } });   // pose neutra (bind) por osso
  const PESC = (E.pescoco ?? ['spine.004', 'spine.005']).map(n => m.osso(n)).filter(Boolean);
  const REPOUSO = PESC.map(b => b.quaternion.clone()), CAB = o.cabeca ?? E.cabeca ?? .2;
  const amortecer = () => PESC.forEach((b, i) => b.quaternion.slerpQuaternions(REPOUSO[i], b.quaternion.clone(), CAB));
  // MÃOS: o retarget gravou a rotação do osso da mão CONSTANTE e errada (dobrada ~90° pra dentro em todos os clipes);
  // andando, essa mão torta balançava com o braço e parecia girar. A cada pose o pulso volta pro neutro do rig
  // (mão na linha do antebraço) e os dedos ficam levemente relaxados. Interações (V.pegar, IK) sobrescrevem depois.
  const MAOS = (E.maosNeutras === false ? [] : ['hand.L', 'hand.R']).map(n => m.osso(n)).filter(Boolean);
  const DEDOS = []; for (const s of ['L', 'R']) for (const d of ['f_index', 'f_middle', 'f_ring', 'f_pinky']) for (const k of ['.01.', '.02.', '.03.']) { const b = m.osso(d + k + s); if (b) DEDOS.push(b); }
  const ANTE = { L: m.osso('forearm.L'), R: m.osso('forearm.R') }, TOR = (typeof location !== 'undefined' && new URLSearchParams(location.search).get('tor')?.split(',').map(Number)) || E.torcao || [82, -82];   // pronação: palmas viradas pro corpo (o retarget deixou as palmas pra frente)
  const neutralizar = () => { if (MAOS.length) { if (ANTE.L) ANTE.L.rotateY(TOR[0] * Math.PI / 180); if (ANTE.R) ANTE.R.rotateY(TOR[1] * Math.PI / 180); }
    for (const b of MAOS) b.quaternion.copy(BIND.get(b)); for (const b of DEDOS) { b.quaternion.copy(BIND.get(b)); b.rotateX(.22); } };
  // pose determinística: ação `nome` no tempo t (loop); mistura opcional com outra ação (b, peso)
  // AVALIADOR PRÓPRIO (sem o cache do AnimationMixer): o mixer do Three.js só reescreve um osso quando o valor muda; numa
  // pose parada (sentado no carro, 1º quadro de um gesto) ele não escrevia nada e tudo que o filme aplica por cima
  // (pronação, dedos, olhares, torção) SOMAVA no quadro anterior → cabeças/mãos/braços girando e tremendo.
  // Aqui cada quadro: todos os ossos voltam à base → cada trilha do clipe é avaliada no tempo t e ESCRITA → mistura.
  const AV = {};
  for (const c of m.clips) AV[c.name] = { dur: c.duration, trilhas: c.tracks.map(tr => { const pr = THREE.PropertyBinding.parseTrackName(tr.name), no = THREE.PropertyBinding.findNode(m.obj, pr.nodeName);
    return no && /^(quaternion|position|scale)$/.test(pr.propertyName) ? { no, prop: pr.propertyName, it: tr.createInterpolant() } : null; }).filter(Boolean) };
  const _q = new THREE.Quaternion(), _v = new THREE.Vector3();
  const aplicar = (av, t, peso) => { const tt = ((t % av.dur) + av.dur) % av.dur;
    for (const { no, prop, it } of av.trilhas) { const r = it.evaluate(tt);
      if (prop === 'quaternion') { _q.fromArray(r).normalize(); peso >= 1 ? no.quaternion.copy(_q) : no.quaternion.slerp(_q, peso); }
      else { _v.fromArray(r); peso >= 1 ? no[prop].copy(_v) : no[prop].lerp(_v, peso); } } };
  // abrir: afasta os braços do tronco (corpo largo) girando o úmero em volta do eixo frente–trás do personagem
  const _qa = new THREE.Quaternion(), _qb = new THREE.Quaternion(), _qr = new THREE.Quaternion(), _ez = new THREE.Vector3();
  const abrir = g => { for (const [n, s] of [['upper_arm.L', 1], ['upper_arm.R', -1]]) { const b = m.osso(n); if (!b) continue; b.updateWorldMatrix(true, false);
    raiz.getWorldQuaternion(_qr); _ez.set(0, 0, 1).applyQuaternion(_qr); _qa.setFromAxisAngle(_ez, s * g * Math.PI / 180); b.getWorldQuaternion(_qb); _qa.multiply(_qb); b.parent.getWorldQuaternion(_qb); b.quaternion.copy(_qb.invert().multiply(_qa)); } };
  const base0 = () => { for (const [o2, q, p2] of BASE) { o2.quaternion.copy(q); o2.position.copy(p2); } }, BC = o.bracos ?? E.bracos, braco = BC ? BR.ligar({ raiz, osso: m.osso, bind: b => BIND.get(b), cfg: BC }) : null;   // braço de gente (lib/braco.js), só em quem tem 'bracos'
  function pose(nomeA, t, b = null, pb = 0, tb = t) {
    const A1 = AV[nomeA]; base0(); if (!A1) return;
    const clipes = () => { base0(); aplicar(A1, t, 1); if (b && AV[b] && pb > 0) aplicar(AV[b], tb, pb); }; clipes();
    if (braco && !nomeA.startsWith('q_')) { amortecer(); const k = b && AV[b] ? Math.min(1, Math.max(0, pb)) : 0; braco([[nomeA, t, A1.dur, 1 - k], [b, tb, AV[b]?.dur, k]], t, (n, tt) => { base0(); aplicar(AV[n], tt, 1); }, () => { clipes(); amortecer(); }); atual = nomeA; return; }
    if (!nomeA.startsWith('q_')) { amortecer(); neutralizar(); if (E.abrir) abrir(E.abrir); } atual = nomeA;   // q_*: pose autoral completa, sem as correções dos clipes importados
  }
  // pose congelada no fim/instante (sem loop)
  function quadro(nomeA, t) { const A1 = acoes[nomeA]; if (!A1) return; pose(nomeA, Math.min(t, A1.getClip().duration - 1e-3)); }
  pose('idle', 0);
  m.obj.updateMatrixWorld(true);
  const bb = new THREE.Box3().setFromObject(m.obj, true);
  const alt = o.alt ?? E.alt, h = bb.max.y - bb.min.y || 1, k = alt ? alt / h : 1;     // sem 'alt' (entradas com esc): escala natural, mas SEMPRE com o pé no chão
  m.obj.scale.multiplyScalar(k); m.obj.position.y -= bb.min.y * k;
  return { rosto: E.rosto, face, corre: E.corre, passada: o.passada ?? E.passada, bind: b => BIND.get(b), obj: raiz, alt: alt ?? h, modelo: m, pose, quadro, acoes, osso: m.osso, malhas: m.malhas, dur: n => acoes[n]?.getClip().duration ?? 0 };
}
