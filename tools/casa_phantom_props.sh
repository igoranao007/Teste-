#!/bin/bash
# Recria material/modelos/itch/minisserie/psx_casa/ (fora do git) a partir dos pacotes do itch (ASSETS.md) — cena 71 v2.
# Baixar antes: python3 tools/itch.py material/modelos/itch/minisserie https://swickster.itch.io/retro-furniture-psx-style-asset-pack \
#   https://sillyshrimp.itch.io/psx-office-chair https://akneeee.itch.io/psx-furniture-pack   (e descompactar cada zip em <pasta>/x/)
set -e
M=material/modelos/itch/minisserie; S=$M/swickster__retro-furniture-psx-style-asset-pack/x/PSXFurniture; O=$M/psx_casa; mkdir -p $O
conv(){ n=$1; tex=$2; shift 2; env "$@" TEXTURA=$S/Textures/$tex.png TRIS=2000 TEX=128 blender -b --python tools/blender/psx_prop.py -- $S/Models/$n.fbx $O/$n.glb | grep PSX_PROP; }
conv Couch Couch ALTURA=.85; conv CoffeeTable Table ALTURA=.42; conv FloorLamp Lamp ALTURA=1.6; conv TableLamp Lamp ALTURA=.5
conv GrandfatherClock Clock ALTURA=1.95; conv Radiator Radiator ALTURA=.6; conv Dresser Drawers ALTURA=.9; conv Rug Rug COMPRIMENTO=2.2
# a planta (só o objeto 'Pot' do pacote da Akneeee)
T=$(mktemp -d); cat > $T/so_um.py <<'PY'
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; ENT, NOME, OUT = a
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=ENT)
for o in list(bpy.context.scene.objects):
    if not o.name.startswith(NOME): bpy.data.objects.remove(o, do_unlink=True)
    else: o.parent = None
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB')
PY
blender -b --python $T/so_um.py -- $M/akneeee__psx-furniture-pack/x/furniture_without_scene.glb Pot $T/pot.glb >/dev/null
TRIS=800 TEX=128 ALTURA=1.0 blender -b --python tools/blender/psx_prop.py -- $T/pot.glb $O/Planta.glb | grep PSX_PROP
# a cadeira de escritório VERMELHA: o atlas é cinza de 16 bits (ler como 16 bits!); os quadrantes de estofado viram vermelho
C=$M/sillyshrimp__psx-office-chair/x/OfficeChairPSX
audio/.venv/bin/python -I - "$C/Textures/PSXChairAtlas.png" "$O/PSXChairAtlas_vermelha128.png" <<'PY'
import sys, numpy as np
from PIL import Image
a=np.array(Image.open(sys.argv[1])).astype(np.float64)/65535.0; h,w=a.shape
def ramp(l, st):
    xs=[p for p,_ in st]; return np.stack([np.interp(l, xs, [c[i] for _,c in st]) for i in range(3)], -1)
VERM=[(0,(14,2,2)),(.15,(70,8,8)),(.3,(150,26,20)),(.5,(205,44,34)),(.8,(235,90,76)),(1,(250,150,130))]
out=a[...,None].repeat(3,-1)*255
out[:h//2,:w//2]=ramp(a[:h//2,:w//2],VERM); out[:h//2,w//2:]=ramp(a[:h//2,w//2:]*.62,VERM); out[h//2:,:w//2]=ramp(a[h//2:,:w//2]*1.6,VERM)
Image.fromarray(out.clip(0,255).astype(np.uint8)).resize((128,128),Image.NEAREST).save(sys.argv[2])
PY
TEXTURA=$O/PSXChairAtlas_vermelha128.png TRIS=2000 TEX=128 ALTURA=1.0 blender -b --python tools/blender/psx_prop.py -- $C/Models_Files/PSXOfficeChair.fbx $O/OfficeChair_vermelha.glb | grep PSX_PROP
rm -rf $T
