# PHANTOM v4 (01/12, diretiva do diretor: "interação real com o porta-retrato, pontos de contato"): o rig do Phantom só tinha hand.L/R —
# a luva TEM dedos modelados (4 dedos + polegar, ~115 vértices por mão depois da redução), mas nenhum osso pra dobrá-los.
# Aqui entram ossos DE VERDADE nas duas mãos, medidos na própria luva (não em medidas genéricas):
#   dedos.01/.02.<s>  — os 4 dedos juntos (luva de PS1: dobram como um bloco), da junta dos nós até a ponta
#   polegar.01/.02.<s> — o polegar, a partir da base medida no aglomerado de vértices do lado da frente
# Pesos: só nos vértices que JÁ eram da mão (a geometria não muda); transição suave na junta (sem quebrar a malha).
# Rolagem: o eixo Z local de cada osso novo aponta pro DORSO da mão (align_roll) → no motor, dobrar = girar no X local.
# As 129 ações ficam intactas (ossos novos sem chave = seguem a mão).
# Pesquisa: Blender Python API (edit_bones.new, EditBone.align_roll, VertexGroup.add) — docs.blender.org/api/current;
#           o mesmo método já validado no projeto em tools/blender/zangao_dedos.py (Zangão v3).
# uso: blender -b <phantom_classica_anim_v3.blend> -P tools/blender/phantom_dedos.py -- <saida_v4.blend>
import bpy, sys, mathutils
V = mathutils.Vector
OUT = sys.argv[sys.argv.index('--') + 1]
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); me = bpy.data.objects['phantom']
def suave(a, b, x): u = max(0., min(1., (x - a) / (b - a))); return u * u * (3 - 2 * u)
medidas = {}
for s in ('R', 'L'):
    b = arm.data.bones['hand.' + s]; H = arm.matrix_world @ b.head_local; T = arm.matrix_world @ b.tail_local; d = (T - H).normalized()
    dorso = V((0, 0, 1)) - d * d.z; dorso.normalize()                       # T-pose: palma pra baixo → dorso = +z
    frente = V((0, -1, 0)); frente = (frente - d * frente.dot(d) - dorso * frente.dot(dorso)).normalized()   # o personagem olha pra −y: o polegar fica na frente
    gi = me.vertex_groups['hand.' + s].index; vs = []
    for v in me.data.vertices:
        w = next((g.weight for g in v.groups if g.group == gi), 0)
        if w > .05: p = me.matrix_world @ v.co - H; vs.append((v.index, p.dot(d), p.dot(frente), p.dot(dorso), w))
    tmax = max(x[1] for x in vs)
    pol = [x for x in vs if x[2] > .022 and -.01 < x[1] < .065]               # polegar: o aglomerado da frente, entre o pulso e os nós
    pc = sum((V((x[1], x[2], x[3])) for x in pol), V()) / max(1, len(pol))
    pt = max(pol, key=lambda x: x[1] + x[2]) if pol else None
    medidas[s] = dict(H=H, d=d, frente=frente, dorso=dorso, tmax=tmax, vs=vs, pol=pol, pc=pc, pt=pt)
    print(f'MEDIDA {s}: {len(vs)} verts, ponta dos dedos t={tmax*100:.1f} cm, polegar {len(pol)} verts centro t={pc.x*100:.1f} f={pc.y*100:.1f} d={pc.z*100:.1f} cm')
# ── ossos
bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); eb = arm.data.edit_bones; Mi = arm.matrix_world.inverted()
for s, m in medidas.items():
    H, d, fr, do, tmax, pc = m['H'], m['d'], m['frente'], m['dorso'], m['tmax'], m['pc']
    def novo(nome, a, b, pai, rolo):
        e = eb.get(nome) or eb.new(nome); e.head = Mi @ a; e.tail = Mi @ b; e.parent = pai; e.use_connect = False; e.align_roll(Mi.to_3x3() @ rolo); return e
    tk = .055                                                                  # a junta dos nós (medida: os dedos separados começam ~5,5 cm)
    k = H + d * tk - do * .004; mid = H + d * (tk + (tmax - tk) * .5) - do * .006; ponta = H + d * tmax - do * .008
    e1 = novo('dedos.01.' + s, k, mid, eb['hand.' + s], do); novo('dedos.02.' + s, mid, ponta, e1, do)
    base = H + d * max(0., pc.x - .025) + fr * (pc.y * .6) + do * pc.z         # base do polegar: atrás do centro do aglomerado, já pro lado da frente
    pt = m['pt']; tip = H + d * pt[1] + fr * pt[2] + do * pt[3] if pt else base + d * .04 + fr * .02
    meio = base.lerp(tip, .5)
    p1 = novo('polegar.01.' + s, base, meio, eb['hand.' + s], do); novo('polegar.02.' + s, meio, tip, p1, do)
    m.update(k=k, mid=mid, ponta=ponta, base=base, meio=meio, tip=tip, tk=tk)
bpy.ops.object.mode_set(mode='OBJECT')
# ── pesos (só nos vértices que eram da mão)
for s, m in medidas.items():
    grupos = {n: (me.vertex_groups.get(n) or me.vertex_groups.new(name=n)) for n in ('dedos.01.' + s, 'dedos.02.' + s, 'polegar.01.' + s, 'polegar.02.' + s)}
    gH = me.vertex_groups['hand.' + s]; pol = {x[0] for x in m['pol']}
    tk, tmid = m['tk'], m['tk'] + (m['tmax'] - m['tk']) * .5
    n = {k: 0 for k in grupos}
    for (i, t, f, dz, w) in m['vs']:
        if i in pol:                                                           # polegar: base → ponta pela distância à base, solto da mão aos poucos
            pb = (m['base'] - m['H']); q = V((t, f, dz)); L = (m['tip'] - m['base']).length or 1
            u = max(0., min(1., (V((t, f, dz)) - V((pb.dot(m['d']), pb.dot(m['frente']), pb.dot(m['dorso'])))).length / L))
            a1 = suave(.0, .35, u) * w; a2 = suave(.45, .8, u) * w
            grupos['polegar.01.' + s].add([i], a1 - a2, 'REPLACE'); grupos['polegar.02.' + s].add([i], a2, 'REPLACE'); gH.add([i], max(0., w - a1), 'REPLACE')
            n['polegar.01.' + s] += 1
        elif t > tk - .01:                                                     # dedos: a partir da junta, com rampa de 1 cm
            a1 = suave(tk - .01, tk + .008, t) * w; a2 = suave(tmid - .006, tmid + .008, t) * w
            grupos['dedos.01.' + s].add([i], a1 - a2, 'REPLACE'); grupos['dedos.02.' + s].add([i], a2, 'REPLACE'); gH.add([i], max(0., w - a1), 'REPLACE')
            n['dedos.01.' + s] += 1
    print('PESOS', s, n)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('SALVO', OUT)
