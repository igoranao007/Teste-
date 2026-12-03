#!/bin/bash
# V5 F4 (batalha de Cruz Formosa): os SOLDADOS (yugg0 Modern Rebel Soldier 1 e 2, rig Mixamo) com clipes Motifect retargetados
# (mesmo retarget com a FRENTE corrigida dos civis_v5b). Saída: material/modelos/itch/trailer4/soldados_v5/<nome>.glb (fora do git).
Y=material/modelos/itch/trailer4; OUT=$Y/soldados_v5; TMP=${TMPDIR:-/tmp}/soldados; mkdir -p $OUT $TMP
CL="run_jog,run_sprint,crouch_walk_forward,crouch_idle,idle_alert,idle_neutral,idle_looking_around,walk_cautious,knockdown_fall,hit_react_chest"
gera() { b=$1; fbx=$2; tex=$3; esc=$4; texdir=$5
  ESCALA=$esc TEXDIR=$texdir TEXTURA=$tex blender -b --python tools/blender/prep_mixamo.py -- "$fbx" $TMP/$b.blend 2>&1 | grep PREP
  SEM_DESLOC=1 ALINHAR=1 CLIPES="$CL" blender -b $TMP/$b.blend --python tools/blender/animar_bvh.py -- material/modelos/motifect/BVH $TMP/${b}_a.blend 2>&1 | grep -E "BVH OK|FRENTE|Erro|Error" | cut -c1-140 | head -5
  blender -b --python tools/para_glb.py -- $TMP/${b}_a.blend $OUT/$b.glb 2>&1 | grep -E "RESUMO|Erro|Error" | cut -c1-200; }
gera Soldado_1 "$Y/yugg0__modern-rebel-soldier-character-psx-ps1/x/Modern Rebel Soldier Character/Models/Modern Rebel Soldier Character.fbx" "" 0.736 "$Y/yugg0__modern-rebel-soldier-character-psx-ps1/x/Modern Rebel Soldier Character/Textures"
gera Soldado_2 "$Y/yugg0__modern-rebel-soldier-character-2-psx-ps1/x/Modern Rebel Soldier 2/ModernRebelSoldier.fbx" "$Y/yugg0__modern-rebel-soldier-character-2-psx-ps1/x/Modern Rebel Soldier 2/Textures/ModerdRebelSoldier_Texture.png" 0.435 ""
ls -la $OUT
