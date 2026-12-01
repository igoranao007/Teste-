# PHANTOM v5 (01/12, diretor: "os dedos estão deformados"). Diagnóstico (mapa de pesos em entrega/ep1/auditoria71v6/):
#  - a luva reduzida (353 mil → 7 mil faces) tem os 4 DEDOS separados (componentes de 7–10 vértices a partir de 5,5 cm do pulso),
#    mas NÃO tem polegar separado (fundiu na redução). O "polegar" do v4 (vértices com frente > 2,2 cm) era o lado do INDICADOR e
#    parte do DORSO → torcer o "polegar" rasgava a luva.
#  - a rampa de peso na junta era de ~1,8 cm sobre arestas de 1–2 cm → a dobra virava um degrau.
# v5: polegar SEM peso (o osso fica, sem efeito); os 4 dedos dobram juntos por dedos.01/.02 com rampas LARGAS e suaves pelo comprimento
# da mão (a junta dos nós de 3,5 a 6 cm, a do meio de 6,5 a 8,8 cm); a mistura com o antebraço (perto do pulso) continua igual.
# Geometria e as 129 ações não mudam. uso:
#   blender -b <phantom_classica_anim_v4.blend> -P tools/blender/phantom_dedos_v5.py -- <saida_v5.blend>
import bpy, sys, mathutils
V = mathutils.Vector
OUT = sys.argv[sys.argv.index('--') + 1]
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); me = bpy.data.objects['phantom']; M = me.matrix_world
def suave(a, b, x): u = max(0., min(1., (x - a) / (b - a))); return u * u * (3 - 2 * u)
for s in ('R', 'L'):
    b = arm.data.bones['hand.' + s]; H = arm.matrix_world @ b.head_local; T = arm.matrix_world @ b.tail_local; d = (T - H).normalized()
    nomes = ['hand.' + s, 'dedos.01.' + s, 'dedos.02.' + s, 'polegar.01.' + s, 'polegar.02.' + s]
    G = {n: me.vertex_groups[n] for n in nomes}; idx = {G[n].index: n for n in nomes}; n_ = 0
    for v in me.data.vertices:
        W0 = sum(g.weight for g in v.groups if g.group in idx)
        if W0 <= 1e-4: continue
        t = (M @ v.co - H).dot(d)
        a1 = suave(.035, .06, t); a2 = suave(.065, .088, t)
        w = {'hand.' + s: W0 * (1 - a1), 'dedos.01.' + s: W0 * (a1 - a2), 'dedos.02.' + s: W0 * a2, 'polegar.01.' + s: 0, 'polegar.02.' + s: 0}
        for n, x in w.items():
            if x > 1e-4: G[n].add([v.index], x, 'REPLACE')
            else: G[n].remove([v.index])
        n_ += 1
    print('PESOS', s, n_, 'vertices')
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('SALVO', OUT)
