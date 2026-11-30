#!/usr/bin/env bash
# ELENCO v3 (30/11, diretor: "pesquisa as gesticulações humanas… vejo muita repetição"): acrescenta às 59 ações da v2 os GESTOS da Motifect
#   g_*  Emotes & Social (30): falar com as mãos, explicar, apontar, pensar (queixo), "nem pensar", braços cruzados, mão na testa, dar de ombros,
#        segurar/esperar, continência, rir, desanimar, ameaçar…
#   d_*  Daily Life (40): balançar a cabeça "não", acenar "sim", sentar ereto/largado, beber do copo, comer com garfo, digitar, pegar/pôr na mesa…
# Licença: Motifect — uso em projetos permitido, sem redistribuir os arquivos crus (ficam fora do git: material/modelos/motifect/).
# NUNCA sobrescreve: lê <prefixo>_anim_v2.blend e gera <prefixo>_anim_v3.blend/.glb + QA.
# uso: bash tools/animar_gestos_v3.sh <prefixo>      (ex.: material/producao/modelos-pagos/simple_character_psx/oliveira)
#      GIROS/PULSO no ambiente = repassa pro girar_ossos.py (Oliveira: halo e engrenagens)
set -euo pipefail
OUT=$1; B="blender -b --disable-autoexec"; TB=tools/blender; MF=material/modelos/motifect
SRC="${OUT}_anim_v2.blend"; V="${OUT}_anim_v3.blend"; LOG="${OUT}_anim_v3.log"; : > "$LOG"
run(){ "$@" >> "$LOG" 2>&1 || { echo "ERRO em: $*  (ver $LOG)"; tail -20 "$LOG"; exit 1; }; }
G=$(ls $MF/BVH_social/*.bvh | xargs -n1 basename | sed 's/\.bvh$//' | paste -sd,)
D=$(ls $MF/BVH_daily/*.bvh | xargs -n1 basename | sed 's/\.bvh$//' | paste -sd,)
CLIPES="$G" PREFIXO=g_ run $B "$SRC" --python $TB/animar_bvh.py -- "$MF/BVH_social" "$V"
CLIPES="$D" PREFIXO=d_ run $B "$V" --python $TB/animar_bvh.py -- "$MF/BVH_daily" "$V"
run $B "$V" --python $TB/aterrar.py -- "$V"
[ -n "${GIROS:-}" ] && run $B "$V" --python $TB/girar_ossos.py -- "$V"
run $B "$V" --python $TB/qa_animacoes.py -- "${OUT}_anim_v3_qa.json"
run $B "$V" --python $TB/exportar_glb.py -- "${OUT}_anim_v3.glb"
rm -f "${V}1"
echo "OK $(basename "$OUT"): $(grep -c '^QA .* OK$' "$LOG") ações OK de $(grep '^QA ' "$LOG" | grep -vc '^QA FIM' | tr -d ' ') — $(grep '^QA ' "$LOG" | grep -v ' OK$' | grep -v '^QA FIM' | sed 's/^QA //' | tr '\n' '|')"
