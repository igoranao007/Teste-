#!/bin/bash
# TESTE DE LUTA: faixas pretas 2.39, som e limite de tamanho (13 MB, Discord). uso: tools/montar_luta.sh <mix.wav> <saida.mp4> [video] [tabela.json de reenquadramento]  · opcionais: MB=12.5 AUD=160 LARG=1280 PRE=medium TUNE="-tune animation" (filme longo em 13 MB: LARG=960 fica mais limpo)
set -e; V=${3:-out/190-teste-luta.mp4}; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); T=$(mktemp -d); K=$(python3 -c "print(int(${MB:-12.5}*8192/$D-${AUD:-160}))")
# janela 2.39 reenquadrada plano a plano (a crista não pode bater na faixa): [segundo em que o plano começa, y da janela no quadro 1080 — 128 = centro, 0 = topo]
Y=$(python3 - "${4:-}" <<'P'
import sys, json
K=[(0,110),(2.35,30),(3.6,50),(5.4,0),(5.9,128),(7.42,60),(8.45,128),(9.42,40),(10.44,40),(12.1,100),(13.46,128),(14.2,60),(15.45,128),(17.1,128),(18.1,60),(18.78,90),(19.4,50),(20.5,110),(21.028,128),(22.4,20),(25.1,128),(26.4,40),(28.0,90),(29.0,100),(30.25,60),(31.6,40),(32.95,128),(33.6,80),(34.15,100),(34.58,60),(35.72,128),(37.485,70),(39.135,20),(40.685,60)]
if sys.argv[1]: K=json.load(open(sys.argv[1]))
e=str(K[-1][1])
for (a,y),(b,_) in list(zip(K,K[1:]))[::-1]: e=f"if(lt(t\\,{b-.005:.3f})\\,{y}\\,{e})"
print(e)
P
)
F="crop=1920:824:0:$Y,pad=1920:1080:0:128:black,scale=${LARG:-1280}:-2:flags=lanczos,format=yuv420p"
ffmpeg -y -v error -i $V -t $D -vf "$F" -an -c:v libx264 -preset ${PRE:-medium} ${TUNE:-} -b:v ${K}k -pass 1 -passlogfile $T/p -f null /dev/null
ffmpeg -y -v error -i $V -i "$1" -t $D -map 0:v -map 1:a -vf "$F" -c:v libx264 -preset ${PRE:-medium} ${TUNE:-} -b:v ${K}k -pass 2 -passlogfile $T/p -af "loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100" -c:a aac -b:a ${AUD:-160}k -movflags +faststart "$2"; rm -r "$T"; ls -la "$2"
