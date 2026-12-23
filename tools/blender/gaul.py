# GAUL (24/12, diretor): visual de técnico do Bahia (polo azul-arroxeada, calça bege, tênis cinza-azulado), na MESMA BASE do Gusta/Adryan (Simple PSX Character, JashiPSX).
# Cabeça modelada e pintada à mão em gaul_cabeca.py (nenhuma foto na textura). Reaproveita as ferramentas do quazin.py.
#   python tools/blender/gaul.py      → exports/gaul_anim_v2.glb (sem clipes) e exports/gaul_rosto_v1.glb (boca, olhos, pálpebras). FORA do git: licença da base não deixa redistribuir
import sys, os
_n = __name__; __name__ = 'quazin_lib'; exec(open('tools/blender/quazin.py').read()); __name__ = _n
import bmesh
from PIL import ImageDraw, ImageFilter
DG = RAIZ + '/material/producao/personagens/gaul'; TEX = DG + '/texturas'; N = 512; rng = np.random.default_rng(14)
it = lambda t, v: float(np.interp(v, [a for a, _ in t], [b for _, b in t]))
POLO, CALCA, PELE = (np.array(c, float) for c in ((38, 39, 84), (190, 168, 130), (214, 158, 130)))
# ── forma
def base():
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=RIG)
    for o in list(bpy.data.objects):
        if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
    A = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); A.animation_data_clear(); [bpy.data.actions.remove(a) for a in list(bpy.data.actions)]
    O = {n: bpy.data.objects[n] for n in ('body', 'arms', 'head')}; bpy.context.view_layer.update()
    for n, o in O.items():
        o.data.transform(o.matrix_world); o.matrix_parent_inverse = A.matrix_world.inverted(); o.matrix_basis.identity(); bm = bmesh.new(); bm.from_mesh(o.data); uvl = bm.loops.layers.uv.active
        if n == 'body':
            for v in bm.verts:
                x, y, z = v.co; s = 1 if x > 0 else -1
                if z > .90:                                               # barriguinha e ombro caído
                    kf = it([(.94, 1.0), (1.0, 1.10), (1.15, 1.20), (1.31, 1.10), (1.45, 1.0)], z) if y < 0 else 1.03; kx = it([(.94, 1.04), (1.15, 1.09), (1.33, 1.05), (1.5, 1.0)], z); v.co = (x * kx, y * kf, z)
                elif z > .10:                                             # bermuda + canela → calça reta
                    rx = it([(.116, .078), (.30, .082), (.47, .088), (.52, .092), (.70, .100), (.86, .108), (.95, .112)], z); ry = it([(.116, .088), (.30, .092), (.47, .100), (.52, .103), (.70, .115), (.95, .13)], z)
                    cx0, rx0, cy0, ry0 = (.163, .047, .020, .045) if z < .2 else (.154, .069, .025, .083) if z < .44 else (.156, .069, -.031, .042) if z < .49 else (.155, .098, .003, .103) if z < .6 else (.139, .101, -.025, .118)
                    if z < .6: a = math.atan2((y - (.003 if z > .44 else cy0)) / ry0, (abs(x) - cx0) / rx0); v.co = (s * (.155 + math.cos(a) * rx), .002 + math.sin(a) * ry, z if z > .2 else .078)
                    elif z < .75: v.co = (s * (.146 + (abs(x) - .139) * 1.0) if abs(x) > .05 else x, .000 + (y + .025) * .93, z)
        bm.to_mesh(o.data); bm.free(); o.data.update(); normais(o) if n != 'arms' else None
    bpy.data.objects.remove(O.pop('head'))                                # a cabeça é modelada à parte (gaul_cabeca.py)
    return A, O
def normais(o, lim=62):                                                   # luz recalculada na forma nova (a importação guarda a luz da bermuda e da franja antigas)
    me = o.data; ac = {}; [ac.setdefault(tuple(round(c, 4) for c in me.vertices[v].co), []).append((p.normal.copy(), p.area)) for p in me.polygons for v in p.vertices]; L = [None] * len(me.loops); c_ = math.cos(math.radians(lim))
    for p in me.polygons:
        p.use_smooth = True
        for li in p.loop_indices: n = sum((q * a for q, a in ac[tuple(round(c, 4) for c in me.vertices[me.loops[li].vertex_index].co)] if q.dot(p.normal) > c_), Vector()); L[li] = n.normalized() if n.length > 1e-9 else p.normal
    me.normals_split_custom_set(L)
def mapas_b(O):
    M = {}
    for n in ('body', 'arms'):
        o = O[n]; m = Malha(n); m.v = [tuple(v.co) for v in o.data.vertices]; ul = o.data.uv_layers.active.data
        o.data.calc_loop_triangles(); m.f = [tuple(t.vertices) for t in o.data.loop_triangles]; m.uv = [[(ul[l].uv[0] * N, (1 - ul[l].uv[1]) * N) for l in t.loops] for t in o.data.loop_triangles]; M[n] = m
    return M
# ── rosto: folha frontal (x, z) em 5000 px/m
K = 5000; X0F, Z1F = .11, 2.06; LF, HF = int(2 * X0F * K), int((2.06 - 1.66) * K)
exec(open('tools/blender/gaul_cabeca.py').read())

def pintar(O):
    M = mapas_b(O); im = np.zeros((N, N, 3)); ok = np.zeros((N, N), bool); P_ = {}
    for n, m in M.items(): p, no = mapas(m, (N, N)); s = ~np.isnan(p[..., 0]) & ~ok; ok |= s; P_[n] = (np.nan_to_num(p), no, s)
    src = np.array(Image.open(RAIZ + '/material/modelos/personagem-simples.png').convert('RGB').resize((N, N), Image.NEAREST)).astype(float) / 255; r, g, b = src[..., 0], src[..., 1], src[..., 2]; lum = .3 * r + .59 * g + .11 * b
    pele = (r > g * 1.1) & (g > b) & (r > .42); jeans = b > r + .05; esc_ = (lum < .28) & ~jeans; claro = ~(pele | jeans | esc_); D = np.ones((N, N))              # dobras originais da base
    for m in (pele, jeans, esc_, claro): D[m] = lum[m] / np.median(lum[m])
    gr2 = lambda k: ndi.zoom(rng.random((N // k + 1, N // k + 1)), k, order=1)[:N, :N]
    def risco(sel, a, b_, pts, w, cor, f=1.):
        c = bez(pts, 8); d = np.min([np.hypot(a - p, b_ - q) for p, q in c], 0); k = (np.clip((w / 2 - d) / .0016 + .5, 0, 1) * sel * f)[..., None]; im[:] = im * (1 - k) + np.array(cor, float) * k
    # ── polo
    p, no, s = P_['body']; x, y, z = p[..., 0], p[..., 1], p[..., 2]; ax = np.abs(x); fr = y < .0; cam = s & (z > .952); im[cam] = POLO; D[cam & (((x > .02) & (z > 1.36) & fr) | (~fr & (z > 1.15)) | (ax > .19))] = 1
    vol = 1 + .10 * np.clip(1 - np.hypot((ax - .10) / .12, (z - 1.47) / .10), 0, 1) - .20 * ss(.16, .25, ax) - .16 * ss(1.08, .96, z) + .06 * np.clip(1 - np.hypot(x / .15, (z - 1.16) / .12), 0, 1); vol = np.where(fr, vol, 1 - .12 * ss(.12, .24, ax) - .14 * ss(1.08, .96, z) - .10 * np.exp(-(x / .012) ** 2) * (z < 1.55)); im[cam] *= vol[cam][:, None]
    for sx in (1, -1): risco(cam & fr, x * sx, z, [(.200, 1.55), (.168, 1.40), (.172, 1.20), (.186, .98)], .005, (84, 78, 160)); risco(cam & fr, x * sx, z, [(.19, 1.06), (.12, 1.03), (.07, 1.045)], .010, (36, 30, 88), .6); risco(cam & fr, x * sx, z, [(.205, 1.40), (.15, 1.355), (.09, 1.36)], .010, (38, 32, 92), .55)
    risco(cam & fr, x, z, [(.0, 1.70), (.0, 1.545)], .032, (35, 36, 78)); [risco(cam & fr, x, z, [(v, 1.70), (v, 1.545)], .0045, (31, 32, 70)) for v in (.016, -.016)]; risco(cam & fr, x, z, [(-.016, 1.545), (.016, 1.545)], .0045, (31, 32, 70))
    for zb in (1.632, 1.580): bt = cam & fr & (np.hypot(x, z - zb) < .0062); im[bt] = (150, 146, 196)
    im[cam & (z < .968)] *= .72; vd = s & fr & (z > 1.652) & (ax < (z - 1.652) * .62); im[vd] = PELE * .76; im[s & (z > 1.655) & (np.hypot(x, y - .025) < .066)] = PELE * .50
    # ── calça bege com vinco, bolso e barra; tênis cinza-azulado
    cal = s & (z <= .952) & (z > .070); im[cal] = CALCA; lx = ax - .155; v2 = 1 - .16 * ss(.05, .10, np.abs(lx)) + .07 * np.exp(-(lx / .014) ** 2) - .10 * ss(.93, .88, z) * ss(.07, .03, ax); im[cal] *= v2[cal][:, None]; D[cal] = 1 + .10 * (gr2(3)[cal] - .5)
    for sx in (1, -1):
        L = cal & (x * sx > 0)
        for zc, a, f in ((.585, .06, .4), (.50, .07, .5), (.30, .06, .30), (.17, .07, .65), (.125, .06, .6)): risco(L & fr, ax, z, [(.155 - a, zc + .012), (.155, zc - .006), (.155 + a, zc + .016)], .012, (156, 134, 100), f); risco(L & ~fr, ax, z, [(.155 - a, zc + .015), (.155, zc), (.155 + a, zc + .012)], .012, (150, 128, 96), f)
        risco(L & fr, ax, z, [(.13, .945), (.185, .905), (.215, .85)], .006, (132, 110, 82)); risco(L & ~fr, ax, z, [(.09, .82), (.15, .815), (.21, .82)], .006, (132, 110, 82))
    risco(cal & fr, x, z, [(0, .95), (0, .80)], .007, (138, 116, 86)); im[cal & (z < .088)] *= .80
    pe = s & (z <= .070); q = np.clip(D, .6, 1.8); im[pe] = np.array([96, 108, 138.]); D[pe] = 1 + (q[pe] - 1) * .30; im[pe & (z < .020)] = (226, 226, 230); im[pe & (z >= .020) & (z < .026)] = (60, 68, 92)
    for sx in (1, -1): [risco(pe & (y < -.03) & (z > .036), x * sx, y, [(.130, yy), (.182, yy)], .007, (220, 222, 230)) for yy in (-.125, -.105, -.085, -.065)]
    # ── braços: manga com punho, antebraço claro, mão
    p, no, s = P_['arms']; x, y, z = p[..., 0], p[..., 1], p[..., 2]; ax = np.abs(x); man = s & (ax < .437); im[man] = POLO; im[man & (ax > .415)] = POLO * .82; im[man & (ax > .411) & (ax < .416)] = POLO * .55; im[man & (no[..., 2] < -.3)] *= .78
    pb = s & ~man; im[pb] = PELE * 1.02; im[pb & (no[..., 2] < -.35)] *= .84; dp = D[pb & (ax < .83)]; D[pb & (ax < .83)] = 1 + (np.clip(dp, .86, 1.12) - 1) * .6; D[s & (ax > .74) & (ax < .83)] = 1; pelo = pb & (ax > .52) & (ax < .78) & (no[..., 2] > -.2) ; im[pelo] *= (.95 + .08 * gr2(3))[pelo][:, None]
    im = im * np.clip(1 + (D - 1) * .75, .55, 1.25)[..., None]; im = np.round(np.clip(im, 0, 255) / 255 * 31) / 31 * 255                                             # cor de 15 bits
    return salvar(espalhar(im, ok, 5), 'gaul_corpo'), M
# ── peças: gola dobrada, escudo do Bahia e marca (textura própria 128 px)
def extras(M):
    X = Malha('extras'); bv = M['body'].bvh(); t = np.zeros((128, 128, 3)); t[:] = POLO; W = (128, 128)
    def cola(arq, cx, cy, lw, lh, crop=None):
        i = Image.open(arq).convert('RGBA'); i = i.crop(crop) if crop else i; i = i.resize((lw, lh), Image.LANCZOS); a = np.array(i).astype(float); al = a[..., 3:] / 255; y0, x0 = cy, cx; t[y0:y0 + lh, x0:x0 + lw] = t[y0:y0 + lh, x0:x0 + lw] * (1 - al) + a[..., :3] * al
    cola(DG + '/ref/escudo_bahia.png', 3, 2, 62, 75)
    pu = np.array(Image.open(DG + '/ref/puma.png').convert('RGBA')).astype(float); lin = np.nonzero(pu[..., 3].max(1) > 40)[0]; print('puma', pu.shape, lin.min(), lin.max())
    gato = GATO(pu); g_ = Image.fromarray((gato * 255).astype(np.uint8)).resize((52, 34), Image.LANCZOS); al = np.array(g_)[..., None] / 255.; t[4:38, 72:124] = t[4:38, 72:124] * (1 - al) + 240 * al
    t[84:128, :] = POLO * 1.04; t[84:87, :] = POLO * .62; t[121:124, :] = POLO * 1.28; t[124:, :] = POLO * .75
    wt = lambda p: {'spine.003': 1.} if p[2] < 1.66 else (lambda k: {'spine.003': 1 - k, 'spine.004': k})(float(ss(1.66, 1.75, p[2])) * .5)
    def adesivo(cx, cz, lw, lh, uv, n=4):
        v, f, u = [], [], []
        for j in range(n + 1):
            for i in range(n + 1): a, b = cx - lw / 2 + lw * i / n, cz + lh / 2 - lh * j / n; h = bv.ray_cast(Vector((a, -1, b)), Vector((0, 1, 0)))[0]; v.append((a, h.y - .0022, b))
        P = lambda i, j: (uv[0] + uv[2] * i / n, uv[1] + uv[3] * j / n)
        for j in range(n):
            for i in range(n): k = j * (n + 1) + i; f.append((k, k + n + 1, k + n + 2, k + 1)); u.append([P(i, j), P(i, j + 1), P(i + 1, j + 1), P(i + 1, j)])
        X.junta(v, f, u, wt)
    adesivo(.098, 1.505, .082, .098, (2, 1, 64, 77)); adesivo(-.098, 1.520, .070, .046, (71, 3, 54, 36), 3)
    n = 18; g0 = math.radians(17); v, f, u = [], [], []                    # gola: 0 = frente
    for i in range(n + 1):
        a = g0 + (2 * math.pi - 2 * g0) * i / n; c = (1 + math.cos(a)) / 2; ponta = max(0, 1 - min(i, n - i) / 2.2); dx, dy = math.sin(a), -math.cos(a)
        for rx, ry, z_ in ((.066, .070, 1.744 - .032 * c), (.080, .084, 1.754 - .034 * c), (.103 + .010 * c, .096 + .016 * c + .010 * ponta, 1.712 - .038 * c - .030 * ponta)):
            q = np.array([dx * rx, .020 + dy * ry, z_]); h = bv.ray_cast(Vector((q[0], q[1], 2.2)), Vector((0, 0, -1)))[0]
            if h and rx > .1: q[2] = max(q[2], h.z + .005)
            if rx > .1 and c > .55: h2 = bv.ray_cast(Vector((q[0], -1, q[2])), Vector((0, 1, 0)))[0]; q[1] = min(q[1], h2.y - .006) if h2 else q[1]
            v.append(q)
    for i in range(n):
        for j in range(2): k = i * 3 + j; U = lambda a, b: (2 + 124 * a / n, (86, 90, 126)[b]); f.append((k, k + 3, k + 4, k + 1)); u.append([U(i, j), U(i + 1, j), U(i + 1, j + 1), U(i, j + 1)])
    X.junta(v, f, u, wt); X.junta(v, [tuple(reversed(q)) for q in f], [list(reversed(q)) for q in u], wt)      # os dois lados, com vértices próprios (o motor não desenha o avesso)
    return X, salvar(np.round(np.clip(t, 0, 255) / 255 * 31) / 31 * 255, 'gaul_extras'), W
def GATO(pu):                                                             # só o felino da marca (a mancha mais alta), em branco
    al = pu[..., 3] / 255; lab, n = ndi.label(al > .5); k = 1 + int(np.argmin([(lab == i).nonzero()[0].min() for i in range(1, n + 1)])); ys, xs = np.nonzero(lab == k); return (al * (ndi.binary_dilation(lab == k, iterations=2)))[ys.min():ys.max() + 1, xs.min():xs.max() + 1]

if __name__ == '__main__':
    A, O = base(); tx, M = pintar(O); X, tx2, W2 = extras(M); mb = material('gaul_corpo', tx)
    for o in O.values(): o.data.materials.clear(); o.data.materials.append(mb); [setattr(p, 'material_index', 0) for p in o.data.polygons]
    montar_cabeca(A); ob = X.objeto(A, material('gaul_extras', tx2), W2); ob.matrix_parent_inverse = A.matrix_world.inverted(); T_ = 0
    for o in bpy.data.objects:
        if o.type == 'MESH': o.data.calc_loop_triangles(); T_ += len(o.data.loop_triangles)
    bpy.ops.wm.save_as_mainfile(filepath=DG + '/exports_v2/gaul.blend'); bpy.ops.export_scene.gltf(filepath=DG + '/exports_v2/gaul_anim_v2.glb', export_format='GLB', export_animations=False); print('OK', T_, 'tri')
    # boca, olhos e pálpebras: o mesmo gerador do resto do elenco (tools/blender/rostos_elenco.py), com as medidas do rosto pintado acima
    fonte = open('tools/blender/rostos_elenco.py').read().replace('(-.95, -.5, 0, .5, .95)', '(-1.08, -.5, 0, .5, 1.08)').replace('+ .006, zl(x)', '+ .003, zl(x)').replace('for r in range(3) for i in range(4)]);', 'for r in range(3) for i in range(4)] + [(0, 5, 10, 15), (15, 10, 5, 0), (4, 9, 14, 19), (19, 14, 9, 4)]);');       # rosto curvo: o escuro da boca vai até os cantos
    ns = {}; exec(fonte[:fonte.rindex('fazer(sys.argv[-1])')], ns); PX = ns['PX']; px = lambda x: 336.6 + x / PX; pz = lambda z: (2.0 - z) / PX; e, b = OLHO, BOCA
    ns['EL']['gaul'] = (DG + '/exports_v2/gaul_anim_v2.glb', 'head', 2.05, 0, {L: (px(k * e['x'] - e['rx']), px(k * e['x'] + e['rx']), pz(e['z'] + e['rz']), pz(e['z'] - e['rz'])) for L, k in (('R', -1), ('L', 1))}, ((px(-b['hw'] + .001), pz(b['z'])), (px(b['hw'] - .001), pz(b['z']))))
    ler_ = ns['arvore']; pronto = []
    def arvore(o):                                                        # primeira coisa que o gerador faz com a cabeça ainda inteira
        if not pronto: pronto.append(1); guardar_luz(ns)
        return ler_(o)
    ns['arvore'] = arvore; ns['fazer']('gaul')
