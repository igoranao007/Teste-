#!/bin/bash
# TESTE DE LUTA: faixas pretas 2.39, som e limite de tamanho (13 MB, Discord). uso: tools/montar_luta.sh <mix.wav> <saida.mp4>
set -e; V=out/190-teste-luta.mp4; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); T=$(mktemp -d); K=$(python3 -c "print(int(12.5*8192/$D-160))")
F="drawbox=0:0:iw:128:black:fill,drawbox=0:ih-128:iw:128:black:fill,scale=1280:720:flags=lanczos,format=yuv420p"
ffmpeg -y -v error -i $V -t $D -vf "$F" -an -c:v libx264 -preset medium -b:v ${K}k -pass 1 -passlogfile $T/p -f null /dev/null
ffmpeg -y -v error -i $V -i "$1" -t $D -map 0:v -map 1:a -vf "$F" -c:v libx264 -preset medium -b:v ${K}k -pass 2 -passlogfile $T/p -af "loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100" -c:a aac -b:a 160k -movflags +faststart "$2"; rm -r "$T"; ls -la "$2"
