# MANDÍBULA DO OLIVEIRA (30/11, diretor: "o Oliveira tem mandíbula e boca, ele deveria mexer a boca pra falar"). A cabeça de Godzilla era UMA peça
# presa no osso da cabeça (spine.005) — a boca não abria. Aqui entra um osso "jaw" (filho de spine.005) com a dobradiça no canto da boca, e a
# MANDÍBULA DE BAIXO (dentes de baixo, língua, queixo) passa a seguir esse osso. As medidas vieram da vista lateral da cabeça (cara pra −y):
#   dobradiça ≈ (y −0,19; z 1,935) · ponta do focinho y −0,40 · a fenda da boca separa os dentes de cima (z ≈ 1,96 na frente) dos de baixo (z ≈ 1,89)
# Os pesos caem suavemente perto da dobradiça (sem rasgar a bochecha). As ações não mudam (o osso novo fica parado nelas; a cena gira ele com a voz).
# uso: blender -b oliveira_anim_v3.blend -P tools/blender/mandibula_oliveira.py -- <saida.blend>
import bpy, sys, mathutils
out = sys.argv[sys.argv.index('--') + 1]
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); cab = bpy.data.objects['cabeca_godzilla']
M = arm.matrix_world; Mi = M.inverted(); V = mathutils.Vector
bpy.context.view_layer.objects.active = arm; arm.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
eb = arm.data.edit_bones; j = eb.get('jaw') or eb.new('jaw')
j.head = Mi @ V((0, -0.19, 1.935)); j.tail = Mi @ V((0, -0.36, 1.90)); j.parent = eb['spine.005']; j.use_connect = False; j.roll = 0
bpy.ops.object.mode_set(mode='OBJECT')
g = cab.vertex_groups.get('jaw') or cab.vertex_groups.new(name='jaw')
W = cab.matrix_world; n = 0
def corte(y):          # a fenda da boca: da ponta (y −0,40, z 1,925) até a dobradiça (y −0,19, z 1,94)
    k = max(0, min(1, (y + 0.40) / 0.21)); return 1.925 + 0.015 * k
for v in cab.data.vertices:
    p = W @ v.co
    if p.y > -0.17 or p.z > corte(p.y) or p.z < 1.80: continue
    w = max(0, min(1, (-0.17 - p.y) / 0.07)) * max(0, min(1, (p.z - 1.80) / 0.03))
    if w <= 0: continue
    for gg in v.groups:
        nome = cab.vertex_groups[gg.group].name
        if nome != 'jaw': cab.vertex_groups[gg.group].add([v.index], gg.weight * (1 - w), 'REPLACE')
    g.add([v.index], w, 'REPLACE'); n += 1
print('MANDIBULA', n, 'vértices na mandíbula')
bpy.ops.wm.save_as_mainfile(filepath=out)
