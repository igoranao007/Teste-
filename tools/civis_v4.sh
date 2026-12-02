#!/bin/bash
# Gera os CIVIS do trailer v4 (Elbolilloduro Characters PSX, rig Mixamo) com os clipes de fuga Motifect retargetados → GLB
# Saída: material/modelos/itch/trailer4/civis/<nome>.glb (fora do git). Uso: bash tools/civis_v4.sh
R=material/modelos/itch/trailer4/elbolilloduro__characters-psx/x/Characters_psx_1.2/Characters_psx_02; OUT=material/modelos/itch/trailer4/civis; TMP=${TMPDIR:-/tmp}/civis; mkdir -p $OUT $TMP
for n in Male/Character_03 Male/Character_05 Male/Character_08 Male/Character_11 Male/Character_14 Male/Character_Male_36 Female/Character_30_Female Female/Character_33_Female Female/Character_38_Female Female/Character_44_Female Female/Character_49_Female Female/Character_52_Female; do
  b=$(basename $n); TEXTURA=$R/Textures/$b.png blender -b --python tools/blender/prep_mixamo.py -- $R/Models/Rig/$n.fbx $TMP/$b.blend > /dev/null 2>&1
  ALINHAR=1 CLIPES="run_panic,run_sprint,run_jog,walk_carrying_heavy,crouch_walk_forward,walk_cautious" blender -b $TMP/$b.blend --python tools/blender/animar_bvh.py -- material/modelos/motifect/BVH $TMP/${b}_a.blend 2>&1 | grep "BVH OK" | cut -c1-80
  blender -b --python tools/para_glb.py -- $TMP/${b}_a.blend $OUT/$b.glb 2>&1 | grep RESUMO | cut -d'|' -f2-7
done
