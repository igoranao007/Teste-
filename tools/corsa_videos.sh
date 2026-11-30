#!/bin/bash
# EP1 cena 69 (Kessinburgh): os 3 vídeos do Corsa viram FOLHAS DE QUADROS (12 qps, 112×84, 16 colunas) pra tela do computador dele,
# e o áudio vira wav (som que sai do computador). Material de terceiros: tudo em referencia/derivados/ (fora do git).
# uso: bash tools/corsa_videos.sh
set -e; R=material/producao/minisserie/referencia; D=$R/derivados; mkdir -p $D
for spec in "1 corsa_video1_igor_dancando 0 4.2" "2 corsa_video2_pardal_skate 0 3.2" "3 corsa_video3_meme_homer 0 8.3"; do
  set -- $spec; n=$1; f=$2; ss=$3; du=$4
  ffmpeg -v error -y -ss $ss -t $du -i $R/$f.mp4 -vf "fps=12,scale=112:84:force_original_aspect_ratio=decrease,pad=112:84:(ow-iw)/2:(oh-ih)/2:black,tile=16x8" -frames:v 1 $D/corsa_v$n.png
  ffmpeg -v error -y -ss $ss -t $du -i $R/$f.mp4 -vn -ac 1 -ar 48000 $D/corsa_v$n.wav
  echo "v$n: $(python3 -c "print(int($du*12))") quadros"
done
