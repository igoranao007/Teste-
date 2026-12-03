#!/bin/bash
# Gera os CIVIS do trailer v4 (Elbolilloduro Characters PSX, rig Mixamo) com os clipes de fuga Motifect retargetados → GLB
# V5b (retarget com a FRENTE corrigida — a v5 andava de lado). Saída: material/modelos/itch/trailer4/civis_v5b/<nome>.glb (V5: 15 clipes NO LUGAR — o deslocamento vem da rota, na velocidade medida da captura) (fora do git). Uso: bash tools/civis_v4.sh
R=material/modelos/itch/trailer4/elbolilloduro__characters-psx/x/Characters_psx_1.2/Characters_psx_02; OUT=material/modelos/itch/trailer4/civis_v5b; TMP=${TMPDIR:-/tmp}/civis; mkdir -p $OUT $TMP
for n in Male/Character_03 Male/Character_05 Male/Character_08 Male/Character_11 Male/Character_14 Male/Character_Male_36 Female/Character_30_Female Female/Character_33_Female Female/Character_38_Female Female/Character_44_Female Female/Character_49_Female Female/Character_52_Female; do
  b=$(basename $n); TEXTURA=$R/Textures/$b.png blender -b --python tools/blender/prep_mixamo.py -- $R/Models/Rig/$n.fbx $TMP/$b.blend > /dev/null 2>&1
  SEM_DESLOC=1 ALINHAR=1 CLIPES="walk_forward,walk_confident,walk_tired,walk_cautious,walk_carrying_heavy,run_jog,run_sprint,run_panic,crouch_walk_forward,idle_neutral,idle_looking_around,idle_alert,turn_left_90,turn_right_90,stop_from_run" blender -b $TMP/$b.blend --python tools/blender/animar_bvh.py -- material/modelos/motifect/BVH $TMP/${b}_a.blend 2>&1 | grep -E "BVH OK|FRENTE walk_forward" | cut -c1-120
  blender -b --python tools/para_glb.py -- $TMP/${b}_a.blend $OUT/$b.glb 2>&1 | grep RESUMO | cut -d'|' -f2-7
done
