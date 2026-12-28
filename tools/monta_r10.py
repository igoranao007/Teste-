"""R10 · A LUZINHA: a cena 19 (280) com abertura, ordem nova das falas do Oliveira, Luan fraco e final. gera 312."""
import re
R='/home/user/Teste-/'; s=open(R+'videos/280-ep2p2-c19/index.html').read()
def t(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
s=re.sub(r'<!-- .*? -->','<!-- EP2 · PARTE 2 REFEITA · R10 · A LUZINHA. Gerado por tools/monta_r10.py a partir da 280: não editar aqui -->',s,count=1,flags=re.S)
t("CN.abrir('p19', SV.LUZ)","CN.abrir('q10', SV.LUZ)"); t("id = n => 'p19_'","id = n => 'q10_'")
t("const ACABA = 5.2, DESL = 8.0, MORDE1 = 10.3,","const ENT = 7.4, CAIU = 11.6, VOLTOU = 12.7, ACABA = f(0) + .2, DESL = ACABA + 3.7, MORDE1 = 9e9,")
t("MORDE2 = f(13) + .35, SAI = f(14) + 1.0, COR = f(14) + 6.4,","MORDE2 = 9e9, SAI = f(16) + 3.4, COR = SAI + 5.4,")
t("K.M = { ACABA,","K.M = { ENT, CAIU, VOLTOU, ACABA,")
# quem fala a mensagem é o rádio: o Dom não mexe
t("  const V = await SV.salaVidro(cena), TAM = V.TAM;","  { const F0 = K.J.D.falas; F0.q10_00.q = 'radio'; } const V = await SV.salaVidro(cena, { ruina: .88 }), TAM = V.TAM; { const R6 = E2.tela(.27, .27, 128, 128); R6.position.set(-2.2, 2.70, -6.80); cena.add(R6); R6.des((x, w, h) => { x.clearRect(0, 0, w, h); x.translate(64, 64); x.fillStyle = '#e8e2d2'; x.beginPath(); x.arc(0, 0, 62, 0, 7); x.fill(); x.fillStyle = '#1a1a1e'; for (let i = 0; i < 12; i++) { x.save(); x.rotate(i * PI / 6); x.fillRect(i % 3 ? -1.5 : -3, -57, i % 3 ? 3 : 6, i % 3 ? 8 : 13); x.restore(); } x.fillRect(-3.5, -4, 7, 36); x.fillRect(-2.2, -46, 4.4, 50); x.beginPath(); x.arc(0, 0, 5, 0, 7); x.fill(); x.setTransform(1, 0, 0, 1, 0, 0); }); }")
# o Oliveira entra sujo, com a mão fechada, e ninguém pergunta nada
t("rota: [[0, 2.95, -1.95, -.82], [e(3) - 1.6,","rota: [[0, 5.9, -2.45, -1.62], [ENT, 5.9, -2.45, -1.62], [ENT + 3.9, 2.95, -1.95, -1.25, 'chega'], [ENT + 4.9, 2.95, -1.95, -.82, 'suave', 1], [e(3) - 1.6,")
t("[3.0, () => RD.g.position.clone(), .8], [DESL + 1.2, cM('dom'), .7]","[ENT + 4.4, cM('luan'), .8], [VOLTOU + .3, () => RD.g.position.clone(), .8], [DESL + 1.2, cM('dom'), .7]")
t("const lig = t < DESL ? 1 : 0;","const lig = t > VOLTOU && t < DESL ? 1 : 0;")
t("t < ACABA ? .6 + .4 * Math.abs(sen(t * 9)) : .15)","t < f(0) && t > e(0) ? .35 + .65 * K.J.v('radio', t) : .15)")
t("[[0, JAN(0, -1.2)], [DESL - 1.7,","[[0, JAN(0, -1.2)], [VOLTOU + .5, () => RD.g.position.clone(), .6], [ACABA + .6, JAN(0, -2), .8], [DESL - 1.7,")
# Luan: barriga aberta há seis horas. Uma mordida só na maçã, largada na mão, e ele não come mais
t("const ini = [MORDE1, e(3) + .6, e(5) + 6.5, e(8) - 2.4, MORDE2];","const ini = [];")
t("Math.max(...[MORDE1, e(3) + .6, e(5) + 6.5, e(8) - 2.4, MORDE2].map(a => s(a - .95, a - .2, t) * (1 - s(a + .25, a + 1.0, t))))","0")
t("[-9, MORDE1, e(5) + 6.5][i]","[-9, 9e9, 9e9][i]")
t("curva: .18 - .05 * fl + .03 * mor, ar: 1.7,","curva: .30 - .03 * fl + .015 * sen(t * 1.25), ar: 2.6,")
t("para = s(PARAM, PARAM + .2, t) * (1 - s(e(13) - .4, e(13), t))","para = 1")
t("foco: [[0, () => v3(-1.5, .1, -1.2)], [2.6, cM('dom'), .6],","foco: [[0, () => v3(-1.5, .1, -1.2)], [ENT + 1.2, cM('oliveira'), .9], [CAIU + .3, () => v3(-2, 3.6, -3), .5], [VOLTOU + .4, () => RD.g.position.clone(), .6],")
t("  // sem a máscara de gás:","  { const vis = new Set(); Lu.A.malhas.forEach(m => { if (!/^head|^face/.test(m.name)) return; for (const q of [m.material].flat()) { const c = q?.uniforms?.uCor?.value; if (c && !vis.has(q)) { vis.add(q); c.multiply(new THREE.Color('#e4dcd8')); } } }); }   // pálido: perdeu sangue\n  // sem a máscara de gás:")
t("RL.hora(24 * 60 + 56, 41)","RL.hora(24 * 60 + 57, 12)")
# BRAÇOS (o diretor viu): a esquerda do Luan aperta o curativo da barriga, na frente do corpo; a direita descansa na coxa com a maçã
t("maoL: [[0, { w: () => MA.localToWorld(v3(.33, .69, .62)), d: [.35, -.25, .9], i: [-.9, .1, .2], f: .1, vivo: 0 }, .1]]","maoL: []")
t("pos: E => { const C = E.C, alvo = boc(C)","pos: E => { const C = E.C; PG.segura(C, 'L', C.W('spine.002').add(C.dir(.02, -.02 + .006 * sen(t * 1.25), .27)), { mundo: true, dedos: C.dir(-.92, -.12, .25).toArray(), indice: C.dir(.05, .95, .2).toArray(), polo: C.dir(1, -.55, .25).toArray(), fecha: .18 }, 1); const alvo = boc(C)")
t("C.dir(-.13, .12 + .01 * sen(t * 1.1) - .06 * para, .30)","C.dir(-.17, -.10, .38)")
t("curva: .30 - .03 * fl","curva: .22 - .03 * fl")
# Pedro: o braço nasce na FRENTE da barriga (não por dentro dela) e chega na lateral da câmera
t("pc = v3(0, .13 + .09 * mostra, .47)","pc = v3(0, .25 + .06 * mostra, .49)")
i=s.index("for (const [k, sg] of [['L', 1], ['R', -1]]) { const b = PO[k].b"); j=s.index("PE.obj.updateMatrixWorld(true); R.rosto(PE",i)
s=s[:i]+"""{ const yq = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, ry, 0)); for (const [k, sg] of [['L', 1], ['R', -1]]) { const b = PO[k].b, o = v3(sg * .33, .33 + .03 * mostra, .275).applyQuaternion(yq).add(PC); b.position.copy(b.parent.worldToLocal(o.clone())); b.updateMatrixWorld(true); const al = v3(sg * .06, .25 + .06 * mostra, .50).applyQuaternion(yq).add(PC), dir = al.sub(o).normalize(), pq = b.parent.getWorldQuaternion(new THREE.Quaternion()), wq = b.getWorldQuaternion(new THREE.Quaternion()), qq = new THREE.Quaternion().setFromUnitVectors(v3(0, 1, 0).applyQuaternion(wq), dir); b.quaternion.copy(pq.invert().multiply(qq.multiply(wq))); } } """+s[j:]
# a luz da base falha (a rede volta e solta a mensagem presa); falha de novo quando o Dom estoura
t("K.intLuz = .9;","K.intLuz = .9; const baseLuz = K.base; K.base = t => { const q = t > CAIU && t < VOLTOU ? (hsh(Math.floor(t * 15)) > .82 ? .5 : .10) : 1, z = t > e(6) - .1 && t < f(6) + .9 ? (hsh(Math.floor(t * 13) + 5) > .55 ? 1 : .25) : 1; return baseLuz(t).map(l => ({ ...l, int: l.int * Math.min(q, z) })); };")
# o segurança que falou na hora: a janela entra mais cedo (a fala agora é mais curta)
t("[e(10) + 2.3, (u, t) =>","[e(10) + 1.5, (u, t) =>"); t("[e(10) + 5.3, OL(","[e(10) + 2.9, OL(")
t("[f(10) + .15, LN({ x: .72, z: .68, fov: 33 })]","[f(10) + .5, LN({ x: .72, z: .68, fov: 33 })]"); t("[f(10) + 2.1, (u, t) =>","[f(10) + 2.0, (u, t) =>")
t("(1 - s(e(10) + 5.2, e(10) + 6.1, t))","(1 - s(e(10) + 3.4, e(10) + 4.3, t))"); t("[e(10) + 5.4, cM('dom'), .6]","[e(10) + 2.7, cM('dom'), .6]")
# abertura
t("    [0, (u, t) => fx([.98 - .02 * u, TAM + .17, -.32 + .015 * u], [.66, TAM + .13, .50], 42,","""    [0, (u, t) => fx([-1.9 + .10 * u, 2.05, -.75 + .04 * u], [-2.6, -3.2 + .35 * u, 30], 50, { some: ['dom', 'luan'] })],
    [5.2, (u, t) => fx([-3.35 + .05 * u, 1.75, -4.35], [-2.30, 2.45, -6.9], 40, { some: ['oliveira'], luz: [{ pos: [-2.2, 2.6, -5.9], cor: '#ffd8bc', raio: 2.2, int: .9 }] })],
    [ENT + .3, (u, t) => fx([.75 - .05 * u, 1.62, -6.3 + .08 * u], [.35, 1.25, 2], 56)],
    [VOLTOU - .35, (u, t) => fx([.98 - .02 * u, TAM + .17, -.32 + .015 * u], [.66, TAM + .13, .50], 42,""")
t("    [4.4, (u, t) => fx([.75 - .05 * u, 1.62, -6.2 + .10 * u], [-.10, 1.30, 2], 52)],\n","    [e(0) + 3.4, (u, t) => { const h = K.cabB.position; return fx([h.x + .95, h.y + .16, h.z - 1.55 + .02 * u], [h.x - .15, h.y + .10, h.z + .6], 46, { some: ['oliveira'] }); }], [f(0) - 2.0, (u, t) => fx([.75 - .03 * u, 1.62, -6.1 + .06 * u], [-.10, 1.30, 2], 52)],\n")
t("[MORDE1 - 1.0, LN({ x: .95, z: .62, fov: 38 })]","[DESL + 1.4, LN({ x: .95, z: .62, fov: 38 })]")
# "Então ninguém foi avisado."
t("[e(8) - .55, OL({ t0: e(8), x: -1.05, z: .80, fov: 36 })]","[e(15) - 1.0, OL({ t0: e(15), x: -.66, z: .80, y: -.06, fov: 33 })], [f(15) + 1.7, (u, t) => fx([-.95, 1.72, .55], [3.4, .95, -4.6], 40, { some: ['dom'] })], [e(8) - .55, OL({ t0: e(8), x: -1.05, z: .80, fov: 36 })]")
# "O último caiu numa farmácia, senhor." e a saída
t("    [f(14) + .45, (u, t) =>","    [e(16) - 1.6, OL({ x: -.58, z: .80, y: -.05, fov: 31 })], [f(16) + .7, PD({ x: -.7, z: 1.1, y: .98, fov: 34 })], [SAI - .55, (u, t) =>")
t("K.depois = t => { FX.vinheta(vx, .42, '10,6,14'); };","K.depois = t => { FX.vinheta(vx, .42, '10,6,14'); const k = Math.max(1 - s(.1, 1.4, t), s(dur - 3.2, dur - 2.0, t)); if (k > 0) K.preto(k); };")
i=s.index('[e(14) + 3.2, (u, t) =>'); j=s.index('    [e(16) - 1.6',i); s=s[:i]+"[e(14) + 3.2, OL({ t0: e(14) + 3.2, x: -.95, z: .9, fov: 36 })],\n"+s[j:]
import json; d=json.load(open(R+'material/ep2/q10.json'))['dur']; s=re.sub(r'dur:142\.59',f'dur:{d}',s)
import os; os.makedirs(R+'videos/312-ep2p2-r10',exist_ok=True); open(R+'videos/312-ep2p2-r10/index.html','w').write(s)
