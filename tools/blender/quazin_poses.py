# QUAZIN — poses próprias (ações q_*): braços cruzados como na arte e de pé segurando a cabeça do galo pela crista.
from mathutils import Matrix, Quaternion
def poses(arm):
    vl = bpy.context.view_layer; pb = arm.pose.bones
    for b in pb: b.rotation_mode = 'QUATERNION'
    MW = lambda: arm.matrix_world
    def zerar():
        for b in pb: b.rotation_quaternion = (1, 0, 0, 0); b.location = (0, 0, 0); b.scale = (1, 1, 1)
        vl.update()
    def girar(n, q):                            # gira o osso no espaço do mundo, em volta da própria cabeça
        b = pb[n]; h = MW() @ b.head; b.matrix = MW().inverted() @ (Matrix.Translation(h) @ q.to_matrix().to_4x4() @ Matrix.Translation(-h) @ MW() @ b.matrix); vl.update()
        b.location = (0, 0, 0); b.scale = (1, 1, 1); vl.update()
    def apontar(n, filho, alvo, rolar=0):
        d = ((MW() @ pb[filho].head) - (MW() @ pb[n].head)).normalized(); a = Vector(alvo).normalized(); girar(n, d.rotation_difference(a))
        if rolar: girar(n, Quaternion(a, math.radians(rolar)))
    eixo = lambda n, e, g: girar(n, Quaternion(Vector(e), math.radians(g)))
    def dobrar(L, g, polegar=0):                # fecha os dedos em volta do eixo transversal da mão
        for d in ORDEM:
            for i, k in enumerate(('.01.', '.02.', '.03.')):
                a, b = MW() @ pb['f_index.01.' + L].head, MW() @ pb['f_pinky.01.' + L].head; girar(d + k + L, Quaternion((b - a).normalized(), math.radians(g[i])))
    def polegar(L, alvo):
        apontar('thumb.01.' + L, 'thumb.02.' + L, alvo); apontar('thumb.02.' + L, 'thumb.03.' + L, alvo)
    def gravar(nome, pose):
        ac = bpy.data.actions.new(nome); ac.use_fake_user = True; arm.animation_data_create(); arm.animation_data.action = ac
        for fr, r in ((1, 0), (23, .55), (45, 1), (68, .45), (90, 0)):
            zerar(); pose(r)
            for b in pb: b.keyframe_insert('rotation_quaternion', frame=fr)
        zerar()
    def base(r):                                # peso no chão, peito aberto; r = respiração
        eixo('spine.002', (1, 0, 0), 1.5 - 1.1 * r); eixo('spine.003', (1, 0, 0), 1.0 - .9 * r); eixo('spine.005', (1, 0, 0), 4 + 1.2 * r)
        for s, L in ((1, 'L'), (-1, 'R')): apontar('thigh.' + L, 'shin.' + L, (s * .10, -.02, -1)); apontar('shin.' + L, 'foot.' + L, (s * .02, .03, -1)); girar('foot.' + L, Quaternion(Vector((0, 0, 1)), math.radians(s * 12)))
    def cruzados(r):
        base(r); u = .012 * r
        apontar('upper_arm.R', 'forearm.R', (-.24, -.46, -.86 + u)); apontar('forearm.R', 'hand.R', (.33, -.195, -.085 + u), 60); apontar('hand.R', 'f_middle.01.R', (.86, .46, .10))
        apontar('upper_arm.L', 'forearm.L', (.26, -.22, -.94 + u)); apontar('forearm.L', 'hand.L', (-.33, -.150, -.035 + u), -60); apontar('hand.L', 'f_middle.01.L', (-.93, -.10, .22)); dobrar('L', (10, 14, 10)); dobrar('R', (12, 16, 10)); polegar('R', (.90, .30, .34)); polegar('L', (-.90, -.10, .42))
    def segurando(r):
        base(r); u = .010 * r
        apontar('upper_arm.R', 'forearm.R', (-.52, .02, -.85 + u)); apontar('forearm.R', 'hand.R', (-.20, -.22, -.95 + u), 70); apontar('hand.R', 'f_middle.01.R', (-.05, -.18, -1)); dobrar('R', (22, 26, 18))
        apontar('upper_arm.L', 'forearm.L', (.60, .02, -.80 + u)); apontar('forearm.L', 'hand.L', (.34, -.16, -.93 + u), -70); apontar('hand.L', 'f_middle.01.L', (.12, -.10, -1)); dobrar('L', (48, 56, 34)); polegar('L', (-.25, -.45, -.85)); polegar('R', (.10, -.35, -.93))
    gravar('q_bracos_cruzados', cruzados); gravar('q_segurando_mascara', segurando)
    arm.animation_data.action = None; zerar()
