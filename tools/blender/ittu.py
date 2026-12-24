# ITTU (24/12, diretor): cientista. ROSTO E CABELO IGUAIS ao modelo que o diretor mandou ("Rei Ayanami School uniform", Expert_bean28, CC BY 4.0), só passados pra PS1;
# corpo de homem na MESMA BASE do Gusta/Gaul (Simple PSX Character, JashiPSX), com jaleco modelado, camisa, gravata, crachá e canetas. O corpo do modelo original não é usado.
#   python tools/blender/ittu.py <modelo_original.glb>   → exports/ittu_anim_v2.glb e exports/ittu_rosto_v1.glb (boca, olhos, pálpebras). GLB FORA do git (licença da base do corpo)
import sys, os
ORIG = os.path.abspath(sys.argv[1]); SO_CORPO = '--sem-rosto' in sys.argv
_ni = __name__; __name__ = 'gaul_lib'; exec(open('tools/blender/gaul.py').read()); __name__ = _ni
DI = RAIZ + '/material/producao/personagens/ittu'; TEX = DI + '/texturas'; EXP = DI + '/exports'; rng = np.random.default_rng(23); N = 1024
PELE = np.array((232, 223, 220.)); PELE_S = np.array((176, 128, 118.)); JAL = np.array((206, 210, 218.)); JAL_S = np.array((150, 160, 182.)); CAM = np.array((58, 104, 140.)); GRAV = np.array((178, 38, 40.)); CAL = np.array((50, 53, 64.)); SAP = np.array((58, 42, 34.)); CAB = np.array((164, 166, 220.))
gr = lambda k, n: ndi.zoom(rng.random((n // k + 2, n // k + 2)), k, order=1)[:n, :n]
q15 = lambda im: np.round(np.clip(im, 0, 255) / 255 * 31) / 31 * 255
# ══ modelo original → coordenadas da base (frente −Y, queixo em 1.768). DIRETOR: rosto e cabelo têm que ser IGUAIS ao modelo → nada é remodelado:
#    a forma sai por raios da malha original, o rosto é a própria cara fotografada de frente e as mechas são "assadas" da malha densa pra leve
FX = [0, 6, 12, 19, 27, 36, 46, 57, 72, 90]; TR = [22, 50, 76]; CC = np.array([0, .012, 1.925]); YC = .012; PC = (0, 0, 400, 300); PHC = (0, 304, 512, 208); PO = (410, 0, 96, 130)
OLHO = dict(x=.0455, z=1.8800, rx=.0190, rz=.0125); BOCA = dict(z=1.8085, hw=.0165); PELE_O = np.array((232, 223, 220.)); FI = 150.
def original():
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=ORIG); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); a = math.radians(140.2); ca, sa = math.cos(a), math.sin(a); R = {}; foto_ = []
    imgs = {im.name: im for im in bpy.data.images}; src = open(ORIG, 'rb').read(); import json, struct, tempfile; n = struct.unpack('<I', src[12:16])[0]; J_ = json.loads(src[20:20 + n]); B_ = src[28 + n:]; tmp = tempfile.mkdtemp(); arq = []
    for k, im in enumerate(J_['images']): v = J_['bufferViews'][im['bufferView']]; q = f'{tmp}/t{k}.png'; open(q, 'wb').write(B_[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']]); arq.append(q)
    def plano(m):                                                         # cor pura da textura, sem luz
        e = next(x for x in J_['materials'] if x['name'] == m.name)['extensions']['KHR_materials_pbrSpecularGlossiness']; m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission'); nt.links.new(em.outputs[0], o.inputs[0])
        if 'diffuseTexture' in e: ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(arq[J_['textures'][e['diffuseTexture']['index']]['source']]); nt.links.new(ti.outputs[0], em.inputs[0])
        else: em.inputs[0].default_value = e['diffuseFactor']
    [plano(m) for m in bpy.data.materials if any(x['name'] == m.name for x in J_['materials'])]
    for o in list(bpy.data.objects):
        if o.type != 'MESH' or o.name.startswith('Icosphere'): continue
        e = o.evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles(); v = np.array([o.matrix_world @ q.co for q in me.vertices]); x, y = v[:, 0] + .015, v[:, 1] - .018; v = np.stack([(x * ca - y * sa) * 1.2, (x * sa + y * ca) * 1.2 - .018, 1.765 + (v[:, 2] - 1.661) * 1.2], 1); f = np.array([t.vertices for t in me.loop_triangles])
        for chave, nome in (('Object_31', 'pele'), ('Object_27', 'globo'), ('Bangs_Anime', 'Bangs'), ('Hair_top_Anime', 'Hair_top'), ('hair_base', 'hair_base')):
            if chave in o.name: gi = {g.index for g in o.vertex_groups if 'ear.' in g.name}; R[nome] = (v, f[(v[f][:, :, 2] > 1.70).all(1)], np.array([sum(g.weight for g in q.groups if g.group in gi) > .5 for q in me.vertices]))
        if any(k in o.name for k in ('Object_31', 'Object_27', 'Object_32', 'Object_34', 'Object_29', 'Object_21', 'lashes', 'eyeshine')):
            q = bpy.data.meshes.new('f'); q.from_pydata([tuple(p) for p in v], [], [tuple(map(int, t_)) for t_ in f]); u0 = me.uv_layers[0].data; u1 = q.uv_layers.new(name='u').data; k = 0
            for t_ in me.loop_triangles:
                for l in t_.loops: u1[k].uv = u0[l].uv; k += 1
            q.materials.append(o.data.materials[0]); foto_.append(bpy.data.objects.new('f', q))
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o not in foto_]
    sc = bpy.context.scene; [sc.collection.objects.link(o) for o in foto_]; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 8; sc.cycles.use_denoising = False; sc.cycles.transparent_max_bounces = 8; sc.render.resolution_x, sc.render.resolution_y = LF, HF; sc.view_settings.view_transform = 'Standard'
    c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera = c; c.data.type = 'ORTHO'; c.data.ortho_scale = .40; c.location = (0, -2, 1.86); c.rotation_euler = (math.pi / 2, 0, 0); sc.render.filepath = tmp + '/rosto.png'; bpy.ops.render.render(write_still=True); fo = Image.open(tmp + '/rosto.png').convert('RGB'); m = Image.new('L', fo.size, 0); d = ImageDraw.Draw(m); q_ = lambda x, z: ((x + X0F) * K, (Z1F - z) * K); b_, h_ = BOCA['z'], BOCA['hw']
    d.line([q_(-h_, b_ - .0012), q_(-.008, b_ + .0004), q_(0, b_), q_(.008, b_ + .0004), q_(h_, b_ - .0012)], fill=255, width=11); fo.paste((128, 84, 88), mask=m.filter(ImageFilter.GaussianBlur(2))); m = Image.new('L', fo.size, 0); ImageDraw.Draw(m).ellipse((*q_(-.010, b_ - .0055), *q_(.010, b_ - .0095)), fill=110); fo.paste((186, 160, 160), mask=m.filter(ImageFilter.GaussianBlur(8))); fo = np.array(fo).astype(float); ZZ, XX = np.mgrid[0:HF, 0:LF]; lim = (np.abs(XX / K - X0F) > .072) | (Z1F - ZZ / K < 1.792); fo[lim] = PELE_O; R['foto'] = fo; Image.fromarray(R['foto'].astype(np.uint8)).save(TEX + '/ittu_rosto_original.png'); return R
ZS = [1.662, 1.715, 1.745, 1.760, 1.7685, 1.776, 1.786, 1.797, 1.808, 1.820, 1.832, 1.840, 1.850, 1.862, 1.873, 1.886, 1.899, 1.915, 1.940, 1.970, 1.998, 2.018]
def cabeca_grade(R):
    v, f, ore = R['pele']; f = f[~ore[f].any(1)]; g_, gf, _ = R['globo']; bv = BVHTree.FromPolygons([Vector(p) for p in v] + [Vector(p) for p in g_], [tuple(map(int, t)) for t in f] + [tuple(int(i) + len(v) for i in t) for t in gf]); G = np.zeros((len(ZS), len(FX) + len(TR), 3)); an = [math.radians(a) for a in FX + [90 + k for k in TR] ]
    for i, zz in enumerate(ZS):
        z = zz + (.0045 if zz == 1.7685 else 0)                          # ponta do queixo: mede um pouco acima, senão sobra um bico
        for j, a in enumerate(an):
            rs = []
            for s in (1, -1): d = Vector((s * math.sin(a), -math.cos(a), 0)); h = bv.ray_cast(Vector((0, YC, z)) + d * .6, -d)[0]; h and rs.append((h - Vector((0, YC, z))).length)
            rs = [q for q in rs if not (1.82 < z < 1.93 and a > .9 and q < .074)]; r = np.mean(rs) if rs else np.nan; pesc = 1 / math.sqrt((math.sin(a) / .051) ** 2 + (math.cos(a) / (.046 if a < math.pi / 2 else .064)) ** 2); r = pesc if z < 1.765 else np.fmax(r, pesc) if z < 1.85 and a > 1.0 else r; G[i, j] = (math.sin(a) * r, YC - math.cos(a) * r, zz)
    r = np.hypot(G[..., 0], G[..., 1] - YC)
    for i in range(len(ZS)): k = np.isnan(r[i]); r[i, k] = np.interp(np.array(an)[k], np.array(an)[~k], r[i, ~k])                       # buraco da orelha fechado
    A2 = np.array(an); pe_ = 1 / np.sqrt((np.sin(A2) / .051) ** 2 + (np.cos(A2) / .046) ** 2); ref = r[ZS.index(1.786)]                  # queixo arredondado, fundindo no pescoço
    for zq, a0, f_ in ((1.7685, 44, .80), (1.776, 66, .95)): w_ = f_ * np.clip(1 - (np.degrees(A2) / a0) ** 2, 0, 1); i = ZS.index(zq); r[i] = np.where(A2 < 1.3, pe_ + np.maximum(ref - pe_, 0) * w_, r[i])
    G[..., 0], G[..., 1] = np.sin(an) * r, YC - np.cos(an) * r; lis = ndi.gaussian_filter(r, (.7, .6), mode='nearest'); m_ = (G[..., 2] > 1.772) & (np.arange(r.shape[1])[None] > 2); r = np.where(m_, lis, r); ol = (G[..., 2] > 1.865) & (G[..., 2] < 1.905) & (np.abs(G[..., 0] - .045) < .025); viz = ndi.uniform_filter(r, (3, 3), mode='nearest'); r2 = np.where(ol, .5 * r + .5 * viz, r)                      # órbita sem degrau
    for j, a in enumerate(an): G[:, j, 0], G[:, j, 1] = math.sin(a) * r2[:, j], YC - math.cos(a) * r2[:, j]
    return [[p for p in q] + [p * (-1, 1, 1) for p in q[-2:0:-1]] for q in G]
def malha_dec(v, f, alvo):                                                # malha densa → poucos triângulos, mesma forma
    me = bpy.data.meshes.new('t'); us = np.unique(f); mp = -np.ones(len(v), int); mp[us] = range(len(us)); me.from_pydata([tuple(p) for p in v[us]], [], [tuple(map(int, t)) for t in mp[f]]); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=2e-5); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('t', me); bpy.context.collection.objects.link(o); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = alvo / max(1, len(me.polygons)); bpy.context.view_layer.update(); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); e.calc_loop_triangles(); V = np.array([q.co[:] for q in e.vertices]); F_ = [tuple(t.vertices) for t in e.loop_triangles]; bpy.data.objects.remove(o); return V, F_
def montar_cabeca_ittu(A, R):
    global TC
    wt = lambda p: (lambda k: {'spine.005': k, 'spine.004': 1 - k})(float(ss(1.695, 1.755, p[2]))); M = Malha('head'); casca(M, cabeca_grade(R), PC, wt, tampa=np.array([0, YC, 2.032])); H = Malha('cabelo')
    for parte, alvo in (('Hair_top', 1050), ('Bangs', 900), ('hair_base', 160)):
        v, f, _ = R[parte]; V, F_ = malha_dec(v, f, alvo); uv = []
        for t in F_:
            p = V[list(t)] - CC; a = np.arctan2(p[:, 0], -p[:, 1]); a = np.where(a - a[0] > math.pi, a - 2 * math.pi, np.where(a - a[0] < -math.pi, a + 2 * math.pi, a)); fi = np.degrees(np.arccos(np.clip(p[:, 2] / np.linalg.norm(p, axis=1), -1, 1))); uv.append(list(zip(256 + a / math.pi * 256, PHC[1] + 2 + fi / FI * (PHC[3] - 4))))
        H.junta(V, F_, uv, lambda p: {'spine.005': 1.}); H.junta(V, [t[::-1] for t in F_], [q[::-1] for q in uv], lambda p: {'spine.005': 1.})
    Q = Malha('orelhas'); v, f, ore = R['pele']; f = f[ore[f].all(1)]
    for s in (1, -1):
        V, F_ = malha_dec(v, f[(v[f][:, :, 0].mean(1) * s) > 0], 60); uv = [[(PO[0] + 6 + np.clip((V[i, 1] + .035) / .075, 0, 1) * (PO[2] - 12), PO[1] + 6 + np.clip((1.93 - V[i, 2]) / .10, 0, 1) * (PO[3] - 12)) for i in t] for t in F_]; Q.junta(V, F_, uv, lambda p: {'spine.005': 1.})
    mt = material('ittu_cabeca', pintar_cabeca_ittu(M, Q, R))
    for m in (M, H, Q): o = m.objeto(A, mt, (TC, TC)); o.matrix_parent_inverse = A.matrix_world.inverted(); normais(o, 66 if m is M else 50)
def assar_cabelo(R):                                                      # cor lilás do modelo + sombra e sulco de cada mecha, vistos de fora
    W_, A_ = PHC[2], PHC[3]; V, F_ = [], []; b = 0
    for k in ('Hair_top', 'Bangs', 'hair_base'): v, f, _ = R[k]; V += [Vector(p) for p in v]; F_ += [tuple(int(i) + b for i in t) for t in f]; b += len(v)
    bv = BVHTree.FromPolygons(V, F_); L_ = Vector((-.35, -.55, .76)).normalized(); r = np.full((A_, W_), np.nan); lz = np.ones((A_, W_)); C_ = Vector(CC)
    for y in range(A_):
        fi = math.radians((y - 1.5) / (A_ - 4) * FI)
        for x in range(W_):
            a = (x + .5 - 256) / 256 * math.pi; d = Vector((math.sin(a) * math.sin(fi), -math.cos(a) * math.sin(fi), math.cos(fi))); h, n, _, _ = bv.ray_cast(C_ + d * .5, -d)
            if h: n = n if n.dot(d) > 0 else -n; r[y, x] = (h - C_).length; lz[y, x] = n.dot(d) * .55 + n.dot(L_) * .20
    ok = ~np.isnan(r); q = np.where(ok, r, np.nanmedian(r)); q = np.pad(q, ((0, 0), (40, 40)), mode='wrap'); cav = (q - ndi.gaussian_filter(q, 3.5))[:, 40:-40]; cor = np.array([183, 179, 230.]) * (.62 + .60 * np.clip(lz, 0, 1) + np.clip(cav / .004, -1, .5) * .16)[..., None]; bur = cav < -.0045; cor[bur] *= .80; cor[~ok] = 0; return espalhar(cor, ok.copy(), 60)
def pintar_cabeca_ittu(M, Q, R):
    n = TC; im = np.zeros((n, n, 3)); p, no = mapas(M, (n, n)); s = ~np.isnan(p[..., 0]); p = np.nan_to_num(p); ok = s.copy(); x, y, z = p[..., 0], p[..., 1], p[..., 2]; g = [ndi.gaussian_filter(R['foto'][..., c], .9) for c in range(3)]; f3 = np.stack([ndi.map_coordinates(c, [np.clip((Z1F - z) * K, 0, HF - 1), np.clip((x + X0F) * K, 0, LF - 1)], order=1) for c in g], -1)
    q = (ss(.0, -.020, y) * ss(1.768, 1.772, z) * ss(1.99, 1.97, z))[..., None]; lat = PELE_O; im[s] = (f3 * q + lat * (1 - q))[s]; pes = s & (z < 1.768); im[pes] = PELE_O * .84; im[pes] *= (1 - .24 * ss(1.735, 1.765, z) * ss(.05, .0, y))[pes][:, None]
    X, Y, W_, A_ = PHC; im[Y:Y + A_, X:X + W_] = assar_cabelo(R); ok[Y:Y + A_, X:X + W_] = True
    p, no = mapas(Q, (n, n)); o = ~np.isnan(p[..., 0]); p = np.nan_to_num(p); ok |= o; im[o] = PELE_O; d = np.hypot(p[..., 1] / .016, (p[..., 2] - 1.878) / .024); im[o & (d < 1)] = PELE_O * .84; im[o & (d < .5)] = PELE_O * .68; return salvar(espalhar(q15(im), ok, 4), 'ittu_cabeca')
# ══ corpo: o JALECO É A PRÓPRIA MALHA DO CORPO (ombro e manga inteiros, como o terno do Gusta); peças à parte só a saia, as golas, o punho, o bolso e o crachá
abre = lambda z: np.interp(z, [.50, .95, 1.10, 1.30, 1.50, 1.62, 1.70], [.110, .078, .066, .062, .058, .052, .046])                    # meia-abertura da frente
RAIO = lambda x: np.interp(x, [.38, .42, .46, .50, .565, .70, .80], [.073, .069, .066, .064, .061, .056, .052])
def img_cracha():
    from PIL import ImageFont; W_, H_ = 168, 224; pil = Image.new('RGB', (W_, H_), (246, 246, 248)); d = ImageDraw.Draw(pil); d.rectangle((0, 0, W_, 40), fill=(40, 96, 72)); d.rectangle((W_ / 2 - 22, 10, W_ / 2 + 22, 22), fill=(212, 216, 222)); d.rectangle((40, 50, 128, 144), fill=(110, 132, 166)); d.ellipse((58, 66, 110, 130), fill=(232, 223, 220)); d.pieslice((50, 56, 118, 126), 180, 360, fill=(183, 179, 230)); d.rectangle((48, 128, 120, 144), fill=(224, 227, 232))
    fp = next((p for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf') if os.path.exists(p)), None); fo = ImageFont.truetype(fp, 52) if fp else ImageFont.load_default(52); d.text((W_ / 2, 182), 'ITTU', font=fo, fill=(24, 26, 34), anchor='mm'); d.rectangle((0, 0, W_ - 1, H_ - 1), outline=(84, 88, 98), width=7); return np.dstack([np.array(pil), np.full((H_, W_), 255)])
def img_bolso():
    W_, H_ = 180, 250; pil = Image.new('RGBA', (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(pil); J = tuple(int(c) for c in JAL); L = tuple(int(c * .5) for c in JAL)
    for x, c in ((34, (34, 48, 140)), (76, (186, 34, 38)), (118, (34, 34, 40))): d.rectangle((x, 6, x + 26, 80), fill=c); d.rectangle((x + 16, 14, x + 24, 60), fill=(206, 210, 216)); d.rectangle((x, 6, x + 26, 14), fill=tuple(min(255, int(v * 1.6)) for v in c))
    d.polygon([(4, 72), (176, 72), (176, 226), (150, 246), (30, 246), (4, 226)], fill=J, outline=L, width=8); d.rectangle((8, 98, 172, 104), fill=tuple(int(c * .78) for c in JAL)); return np.array(pil)
def base_ittu():
    A, O = base(); me = O['body'].data
    for v in me.vertices:
        x, y, z = v.co
        if z > .90: kf = it([(.94, 1.0), (1.0, 1.10), (1.15, 1.20), (1.31, 1.10), (1.45, 1.0)], z) if y < 0 else 1.03; kx = it([(.94, 1.04), (1.15, 1.09), (1.33, 1.05), (1.5, 1.0)], z); y /= kf; x /= kx; cin = 1 - .05 * math.exp(-((z - 1.10) / .13) ** 2); v.co = (x * cin, y * (1 - .05 * math.exp(-((z - 1.12) / .14) ** 2)), z)      # tira a barriga do Gaul
    me.update(); normais(O['body']); me = O['arms'].data; cent = {}
    for v in me.vertices:
        if .38 < abs(v.co.x) < .60: cent.setdefault((v.co.x > 0, round(abs(v.co.x), 1)), []).append(v.co[:])
    for v in me.vertices:                                                 # manga curta larga + antebraço nu → manga comprida que afina até o punho
        x, y, z = v.co; ax = abs(x)
        if .38 < ax < .60: c = np.array(cent[(x > 0, round(ax, 1))]); cy, cz = (c.max(0) + c.min(0))[1:] / 2; k = math.hypot(y - cy, z - cz); R_ = float(RAIO(ax)) * (.985 if k < .058 else 1); cy, cz = .030, 1.560; a = math.atan2(z - cz, y - cy); v.co = (x, cy + math.cos(a) * R_, cz + math.sin(a) * R_)
    me.update(); normais(O['arms'], 80); o = O['arms']; G_ = {g.name: g for g in o.vertex_groups}
    for v in me.vertices:                                                 # cotovelo: peso só úmero → antebraço (a boca da manga curta tinha peso de ombro e abria)
        ax = abs(v.co.x)
        if .38 < ax < .60: L = 'L' if v.co.x > 0 else 'R'; k = float(ss(.40, .53, ax)); [o.vertex_groups[i].remove([v.index]) for i in [g.group for g in v.groups]]; G_['forearm.' + L].add([v.index], k, 'REPLACE'); G_['upper_arm.' + L].add([v.index], 1 - k, 'REPLACE')
    return A, O
def pintar_corpo(O):
    M = mapas_b(O); im = np.zeros((N, N, 3)); ok = np.zeros((N, N), bool); P_ = {}
    for n, m in M.items(): p, no = mapas(m, (N, N)); s = ~np.isnan(p[..., 0]) & ~ok; ok |= s; P_[n] = (np.nan_to_num(p), no, s)
    src = np.array(Image.open(RAIZ + '/material/modelos/personagem-simples.png').convert('RGB').resize((N, N), Image.NEAREST)).astype(float) / 255; r, g, b = src[..., 0], src[..., 1], src[..., 2]; lum = .3 * r + .59 * g + .11 * b
    pele = (r > g * 1.1) & (g > b) & (r > .42); jeans = b > r + .05; esc_ = (lum < .28) & ~jeans; claro = ~(pele | jeans | esc_); D = np.ones((N, N))                  # dobras originais da base
    for m in (jeans, esc_, claro): D[m] = lum[m] / np.median(lum[m])
    D = np.clip(D, .75, 1.2)
    def risco(sel, a, b_, pts, w, cor, f=1.): c = bez(pts, 8) if len(pts) > 2 else np.linspace(pts[0], pts[1], 40); d = np.min([np.hypot(a - p, b_ - q) for p, q in c], 0); k = (np.clip((w / 2 - d) / .0016 + .5, 0, 1) * sel * f)[..., None]; im[:] = im * (1 - k) + np.array(cor, float) * k
    p, no, s = P_['body']; x, y, z = p[..., 0], p[..., 1], p[..., 2]; ax = np.abs(x); fr = (y < .0); tor = s & (z > .944); D[tor] = 1; LN = JAL * .50
    im[tor] = JAL; vol = 1 - .16 * ss(.15, .24, ax) - .08 * ss(1.15, 1.0, z) + .05 * np.clip(1 - np.hypot((ax - .11) / .09, (z - 1.46) / .11), 0, 1); im[tor] *= vol[tor][:, None]
    A_ = abre(z); cam = tor & fr & (ax < A_); im[cam] = CAM; im[cam] *= (1 - .38 * ss(-.022, .0, ax - A_) - .05 * ss(1.3, 1.0, z))[cam][:, None]                          # camisa na sombra do jaleco
    risco(cam, x, z, [(0, 1.70), (0, .98)], .005, CAM * .60)
    for zc in (1.40, 1.22, 1.08): risco(cam, ax, z, [(.02, zc), (.045, zc - .012), (.075, zc + .004)], .009, CAM * .70, .55)
    cin = cam & (z < .992); im[cin] = (34, 28, 28); im[cin & (ax < .020)] = (182, 176, 156); im[cin & (ax < .012) & (z > .962) & (z < .982)] = (60, 54, 50)
    lg = np.interp(z, [.992, 1.03, 1.10, 1.30, 1.50, 1.635, 1.642, 1.69, 1.695], [0, .036, .033, .028, .021, .014, .016, .025, .025]); gv = tor & fr & (z > .994) & (z < 1.700) & (ax < lg); im[gv] = GRAV; im[gv] *= (1 + .16 * (np.sin((x * .7 + z) * 210) > .72) - .24 * ss(.55, 1.0, ax / np.maximum(lg, .004)))[gv][:, None]; risco(gv, x, z, [(-.02, 1.639), (.02, 1.639)], .006, GRAV * .55)   # gravata com nó
    for sx in (1, -1):                                                    # frente: borda, lapela com bico, pesponto, bolso
        L = tor & fr & (x * sx > 0); zs_ = np.linspace(.955, 1.30, 14); [risco(L, ax, z, [(float(abre(a)), a), (float(abre(b_)), b_)], .0065, LN) for a, b_ in zip(zs_[:-1], zs_[1:])]
        zl_ = np.array([1.66, 1.60, 1.545, 1.525, 1.47, 1.38, 1.27]); lw = np.array([.050, .058, .066, .054, .050, .034, .002]); fora = np.interp(z, zl_[::-1], (abre(zl_) + lw)[::-1]); lap = L & (z > 1.27) & (z < 1.70) & (ax > A_) & (ax < fora); im[lap] = np.minimum(255, JAL * 1.07); som = L & (z > 1.26) & (z < 1.68) & (ax >= fora) & (ax < fora + .012); im[som] *= .84
        for a, b_ in zip(range(6), range(1, 7)): risco(L, ax, z, [(float(abre(zl_[a]) + lw[a]), zl_[a]), (float(abre(zl_[b_]) + lw[b_]), zl_[b_])], .0055, LN)
        for a, b_ in zip(np.linspace(1.27, 1.62, 9)[:-1], np.linspace(1.27, 1.62, 9)[1:]): risco(L, ax, z, [(float(abre(a)), a), (float(abre(b_)), b_)], .0055, LN)
        risco(L, ax, z, [(float(abre(1.535)) + .012, 1.540), (float(abre(1.535)) + .064, 1.535)], .0045, LN, .8); risco(L, ax, z, [(.215, 1.40), (.17, 1.375), (.13, 1.385)], .012, JAL * .80, .6); risco(L, ax, z, [(.21, 1.12), (.16, 1.09), (.10, 1.10)], .012, JAL * .82, .6)
    [im.__setitem__(tor & fr & (np.hypot(ax - abre(zb) - .013, z - zb) < .0062) & (x > 0), (118, 122, 132)) for zb in (1.225, 1.12, 1.015)]
    for img, cx, cz, lw, lh in ((img_cracha(), -.140, 1.405, .062, .083), (img_bolso(), .140, 1.410, .076, .106)):   # decalque: anda junto com o pano
        img = np.array(img, float); m = tor & fr & (np.abs(x - cx) < lw / 2) & (np.abs(z - cz) < lh / 2); f_ = (img.shape[0] - 1) / lh; cz_, cx_ = (cz + lh / 2 - z[m]) * f_, (x[m] - cx + lw / 2) / lw * (img.shape[1] - 1); q = np.stack([ndi.map_coordinates(ndi.uniform_filter(img[..., c], 4), [cz_, cx_], order=1) for c in range(4)], -1); al = q[:, 3:] / 255; im[m] = im[m] * (1 - al) + q[:, :3] * al
        so = tor & fr & (np.abs(x - cx) < lw / 2 + .004) & (np.abs(z - cz + .006) < lh / 2) & ~m & (z < cz); im[so] *= .80
    tr_ = tor & ~fr; risco(tr_, x, z, [(0, 1.62), (0, .955)], .006, JAL * .66); risco(tr_, x, z, [(-.16, 1.53), (0, 1.505), (.16, 1.53)], .006, JAL * .68)                             # costas: costura, pala, martingale
    mt_ = tr_ & (ax < .085) & (np.abs(z - 1.085) < .020); im[mt_] = JAL * 1.02; [risco(tr_, x, z, q, .0055, LN) for q in ([(-.085, 1.105), (.085, 1.105)], [(-.085, 1.065), (.085, 1.065)], [(-.085, 1.065), (-.085, 1.105)], [(.085, 1.065), (.085, 1.105)])]; im[tr_ & (np.hypot(ax - .068, z - 1.085) < .007)] = (118, 122, 132)
    pes_ = s & (z > 1.705) & (np.hypot(x, y - .025) < .066); im[pes_] = PELE * .80; vd = s & fr & (z > 1.702) & (ax < .030); im[vd] = PELE * .78
    cal = s & (z <= .944) & (z > .070); im[cal] = CAL; lx = ax - .155; v2 = 1 - .20 * ss(.05, .10, np.abs(lx)) + .14 * np.exp(-(lx / .012) ** 2) * fr; im[cal] *= v2[cal][:, None]; D[cal] = 1
    for sx in (1, -1):
        L = cal & (x * sx > 0)
        for zc, a, f in ((.52, .06, .4), (.18, .07, .5), (.125, .06, .5)): risco(L & fr, ax, z, [(.155 - a, zc + .012), (.155, zc - .006), (.155 + a, zc + .016)], .011, CAL * .70, f); risco(L & ~fr, ax, z, [(.155 - a, zc + .015), (.155, zc), (.155 + a, zc + .012)], .011, CAL * .70, f)
    pe = s & (z <= .070); D[pe] = 1; im[pe] = SAP; im[pe & (y < -.12)] = SAP * 1.35; im[pe & (z < .018)] = (22, 18, 18)
    p, no, s = P_['arms']; x, y, z = p[..., 0], p[..., 1], p[..., 2]; ax = np.abs(x); man = s & (ax < .80); D[s & (ax > .36)] = 1; mao = s & ~man; im[mao] = PELE * .95; im[mao & (no[..., 2] < -.35)] *= .86; im[man] = JAL * .98; im[man] *= (1 - .15 * ss(.2, -.8, no[..., 2]))[man][:, None]
    a_ = np.arctan2(z - 1.56, y - .03)
    for xc, f in ((.47, .12), (.515, .16), (.56, .10), (.70, .08)): im[man] *= (1 - f * np.exp(-((ax - xc - .012 * np.sin(a_ * 2 + xc * 40)) / .008) ** 2))[man][:, None]
    im = im * (1 + (D - 1) * .75)[..., None]; im[ok] *= (1 + .04 * (gr(4, N) - .5))[ok][:, None]; return salvar(espalhar(q15(im), ok, 5), 'ittu_corpo'), M
# ── peças (atlas próprio 256)
NJ = 256; P_SAIA, P_GOLA, P_CAMISA, P_BOLSO, P_CRACHA, P_PUNHO, P_PORTA = (0, 0, 256, 120), (0, 122, 160, 28), (0, 152, 160, 28), (164, 122, 40, 50), (206, 122, 42, 56), (0, 182, 160, 24), (164, 180, 48, 56)
def jaleco(A, O, M):
    bt = M['body'].bvh(); X = Malha('jaleco'); V_ = np.array([v.co[:] for v in O['body'].data.vertices])
    def dois(v, f, uv, w): X.junta(v, f, uv, w); X.junta(v, [q[::-1] for q in f], [q[::-1] for q in uv], w)
    def faixa(an, pn, w): R_, n = len(an), len(an[0]); v = [tuple(p) for r in an for p in r]; x0, y0, l, h = pn; U = lambda i, j: (x0 + 1 + (l - 2) * j / (n - 1), y0 + 1 + (h - 2) * i / (R_ - 1)); dois(v, [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(R_ - 1) for j in range(n - 1)], [[U(i, j), U(i + 1, j), U(i + 1, j + 1), U(i, j + 1)] for i in range(R_ - 1) for j in range(n - 1)], w)
    # saia: nasce por dentro da barra do corpo e desce até o joelho, aberta na frente
    n = 28; zs = [1.000, .955, .90, .83, .74, .65, .56]; S_ = []; a0 = math.asin(.085 / .20)
    for i, z in enumerate(zs):
        r = []; k = max(0, (.955 - z) / .395)
        for j in range(n + 1):
            a = a0 + (2 * math.pi - 2 * a0) * j / n; d = Vector((math.sin(a), -math.cos(a), 0)); h = bt.ray_cast(Vector((0, -.01, .972)) + d, -d)[0]; L = (h - Vector((0, -.01, .972))).length + (-.012 if i == 0 else .004 if i == 1 else .014); q = np.array(d[:2]) * L * (1 + (.10 + .10 * (math.cos(a) < 0)) * k) + (0, -.01); q[1] += .007 * k * math.sin(j * 1.9)
            if j in (0, n): q[0] = math.copysign(float(abre(max(z, .955))) + .030 * k, q[0])
            r.append((q[0], q[1], z))
        S_.append(r)
    gn = {g.index: g.name for g in O['body'].vertex_groups}; W_ = [{gn[g.group]: g.weight for g in v.groups} for v in O['body'].data.vertices]
    def pele_w(p):
        h, _, i, _ = bt.find_nearest(Vector(p)); f = M['body'].f[i]; a, b, c = (np.array(M['body'].v[k]) for k in f); u, v_, w_ = b - a, c - a, np.array(h) - a; d00, d01, d11, d20, d21 = u @ u, u @ v_, v_ @ v_, w_ @ u, w_ @ v_; D_ = d00 * d11 - d01 * d01 + 1e-15; k1, k2 = (d11 * d20 - d01 * d21) / D_, (d00 * d21 - d01 * d20) / D_; r = {}
        for j, k in zip(f, (1 - k1 - k2, k1, k2)):
            for n_, q in W_[j].items(): r[n_] = r.get(n_, 0) + q * max(0, k)
        return dict(sorted(r.items(), key=lambda q: -q[1])[:4])                    # o motor só usa 4 ossos por vértice
    def w_saia(p):                                                        # em cima acompanha a barra do corpo; embaixo, a coxa (atrás um pouco menos)
        k = float(ss(.945, .80, p[2])); e = float(ss(-.09, .09, p[0])); tz = 1 - .06 * float(ss(0, .12, p[1])); r = {b_: q * (1 - k * tz) for b_, q in pele_w((p[0], p[1], .972)).items()}
        for b_, q in (('thigh.L', e), ('thigh.R', 1 - e)): r[b_] = r.get(b_, 0) + k * tz * q
        return dict(sorted(r.items(), key=lambda q: -q[1])[:4])
    faixa(S_, P_SAIA, w_saia); wt = lambda p: {'spine.003': 1.} if p[2] < 1.66 else (lambda k: {'spine.003': 1 - k, 'spine.004': k})(float(ss(1.66, 1.75, p[2])) * .5)
    # golas dobradas (mesma construção da gola do Gaul): camisa por dentro, jaleco por fora
    def gola(g0, raios, pn, desce, ponta_):
        n = 18; an = [[], [], []]
        for i in range(n + 1):
            a = g0 + (2 * math.pi - 2 * g0) * i / n; c = (1 + math.cos(a)) / 2; ponta = max(0, 1 - min(i, n - i) / 2.2); dx, dy = math.sin(a), -math.cos(a)
            for k, (rx, ry, z_) in enumerate(raios):
                q = np.array([dx * rx, .020 + dy * (ry + (ponta_ * .4 * ponta if k == 2 else 0)), z_ - desce * c - (ponta_ * ponta if k == 2 else 0)]); h = bt.ray_cast(Vector((q[0], q[1], 2.2)), Vector((0, 0, -1)))[0]
                if h and k == 2: q[2] = max(q[2], h.z + .005)
                if k == 2 and c > .55: h2 = bt.ray_cast(Vector((q[0], -1, q[2])), Vector((0, 1, 0)))[0]; q[1] = min(q[1], h2.y - .006) if h2 else q[1]
                an[k].append(q)
        faixa(an, pn, wt)
    gola(math.radians(13), ((.060, .064, 1.752), (.067, .071, 1.757), (.079, .080, 1.728)), P_CAMISA, .034, .020); gola(math.radians(46), ((.078, .082, 1.742), (.089, .093, 1.752), (.114, .112, 1.712)), P_GOLA, .036, .016)
    # punho: aba curta da manga
    for s in (1, -1):
        an = [[(s * xx, .030 + math.cos(a) * R_ + dy, 1.560 + math.sin(a) * R_ + dz) for a in np.linspace(0, 2 * math.pi * s, 13)] for xx, R_, dy, dz in ((.66, .0565, 0, -.010), (.74, .0560, -.018, -.022), (.808, .0570, -.036, -.036))]; faixa(an, P_PUNHO, lambda p, s=s: {'forearm.' + ('L' if s > 0 else 'R'): 1.})
    def adesivo(cx, cz, lw, lh, pn, w, alvo, n=4, folga=.0045):                        # colado na superfície, com o peso dela
        v, f, u = [], [], []
        for j in range(n + 1):
            for i in range(n + 1): a, b = cx - lw / 2 + lw * i / n, cz + lh / 2 - lh * j / n; h = alvo.ray_cast(Vector((a, -1, b)), Vector((0, 1, 0)))[0]; v.append((a, (h.y if h else -.15) - folga, b))
        P = lambda i, j: (pn[0] + .5 + (pn[2] - 1) * i / n, pn[1] + .5 + (pn[3] - 1) * j / n)
        for j in range(n):
            for i in range(n): k = j * (n + 1) + i; f.append((k, k + n + 1, k + n + 2, k + 1)); u.append([P(i, j), P(i, j + 1), P(i + 1, j + 1), P(i + 1, j)])
        X.junta(v, f, u, w)
    sj = X.bvh(); [adesivo(s * .150, .79, .088, .115, P_BOLSO, w_saia, sj) for s in (1, -1)]
    print('peças', len(X.f), 'faces'); return X, pintar_jaleco(X)
def pintar_jaleco(X):
    im = np.zeros((NJ, NJ, 3)); im[:] = JAL; q = lambda pn: (slice(pn[1], pn[1] + pn[3]), slice(pn[0], pn[0] + pn[2])); v = lambda pn: np.linspace(0, 1, pn[3])[:, None]; u = lambda pn: np.linspace(0, 1, pn[2])[None]; LN = JAL * .50
    c = im[q(P_SAIA)]; U, V = u(P_SAIA), v(P_SAIA); c[:] = c * (.94 - .12 * (.5 + .5 * np.sin(U * 2 * math.pi * 9 + 2 * np.sin(U * 11))) * (.15 + .85 * V) - .05 * V)[..., None]; c[30:, 127:130] *= .60; c[-3:] *= .62; c[-8:-7] *= .82; c[:, :3] = LN; c[:, -3:] = LN; c[:, 7:8] *= .84; c[:, -8:-7] *= .84
    c = im[q(P_GOLA)]; c[:] = np.minimum(255, c * 1.05); c[:9] *= .80; c[-3:] = LN; c[:, :3] = LN; c[:, -3:] = LN
    c = im[q(P_CAMISA)]; c[:] = np.minimum(255, CAM * 1.22); c[:9] *= .72; c[-3:] = CAM * .55; c[:, :3] = CAM * .55; c[:, -3:] = CAM * .55
    c = im[q(P_PUNHO)]; c[:] *= .97; c[-2:] = LN; c[11:12] *= .70; c[:2] *= .92
    c = im[q(P_BOLSO)]; c[:] *= .97; c[:3] = LN; c[-2:] = LN; c[:, :2] = LN; c[:, -2:] = LN; c[8:9] *= .80
    im *= (1 + .04 * (gr(3, NJ) - .5))[..., None]; return salvar(q15(im), 'ittu_jaleco')

if __name__ == '__main__':
    R = original(); A, O = base_ittu(); tx, M = pintar_corpo(O); mb = material('ittu_corpo', tx)
    for o in O.values(): o.data.materials.clear(); o.data.materials.append(mb); [setattr(p, 'material_index', 0) for p in o.data.polygons]
    X, tx2 = jaleco(A, O, M); ob = X.objeto(A, material('ittu_jaleco', tx2), (NJ, NJ)); ob.matrix_parent_inverse = A.matrix_world.inverted(); normais(ob, 60); montar_cabeca_ittu(A, R); T_ = 0
    for o in bpy.data.objects:
        if o.type == 'MESH': o.data.calc_loop_triangles(); T_ += len(o.data.loop_triangles); print(o.name, len(o.data.loop_triangles))
    bpy.ops.export_scene.gltf(filepath=EXP + '/ittu_anim_v2.glb', export_format='GLB', export_animations=False); print('OK', T_, 'tri')
    # boca, olhos e pálpebras: mesmo gerador do elenco, com as medidas do rosto pintado (igual ao gaul.py)
    fonte = open('tools/blender/rostos_elenco.py').read().replace('+ .006, zl(x) + .008)', '+ .003, zl(x) + .008)').replace('(x, y + .006, zl(x) - .010)', '(x, yh(t, x, zl(x) - .010) + .004, zl(x) - .010)').replace('for r in range(3) for i in range(4)]);', 'for r in range(3) for i in range(4)] + [(0, 5, 10, 15), (15, 10, 5, 0), (4, 9, 14, 19), (19, 14, 9, 4)]);')
    ns = {}; exec(fonte[:fonte.rindex('fazer(sys.argv[-1])')], ns); PX = ns['PX']; px = lambda x: 336.6 + x / PX; pz = lambda z: (2.0 - z) / PX; e, b = OLHO, BOCA
    ns['EL']['ittu'] = (EXP + '/ittu_anim_v2.glb', 'head', 2.05, 0, {L: (px(k * e['x'] - e['rx']), px(k * e['x'] + e['rx']), pz(e['z'] + e['rz']), pz(e['z'] - e['rz'])) for L, k in (('R', -1), ('L', 1))}, ((px(-b['hw'] + .001), pz(b['z'])), (px(b['hw'] - .001), pz(b['z']))))
    ler_ = ns['arvore']; pronto = []
    def arvore(o):
        if not pronto: pronto.append(1); guardar_luz(ns)
        return ler_(o)
    ns['arvore'] = arvore; ns['fazer']('ittu')
