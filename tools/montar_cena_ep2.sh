#!/bin/bash
# EP2: junta os pedaços do vídeo de uma cena + som + legenda. uso: tools/montar_cena_ep2.sh <saida.mp4> <som.wav (o .ass fica do lado)> <MB máximo> <pedaço1.mp4> [pedaço2.mp4 …]
set -e; O=$1; W=$2; MB=$3; shift 3; T=$(mktemp -d); for p in "$@"; do echo "file '$(realpath "$p")'" >> $T/l.txt; done; cp "${W%.*}.ass" $T/leg.ass
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$W"); BV=$(python3 -c "print(int(min(6000,($MB*8*1000*.965)/$D-100)))")k
# volume de internet (−16 LUFS), sem esmagar
N="loudnorm=I=-16:TP=-1.5:LRA=14"; M=$(ffmpeg -hide_banner -i "$W" -af "$N:print_format=json" -f null - 2>&1 | python3 -c "import sys,re,json; j=json.loads(re.findall(r'\{[^{}]*\}',sys.stdin.read())[-1]); print(f\"measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true\")")
VF="ass=$T/leg.ass"; [ "${BV%k}" -lt 1500 ] && VF="$VF,scale=1280:720:flags=area"
ffmpeg -y -v error -f concat -safe 0 -i $T/l.txt -an -vf "$VF" -c:v libx264 -preset slow -b:v $BV -pass 1 -passlogfile $T/p -pix_fmt yuv420p -f null /dev/null
ffmpeg -y -v error -f concat -safe 0 -i $T/l.txt -i "$W" -map 0:v -map 1:a -vf "$VF" -c:v libx264 -preset slow -b:v $BV -pass 2 -passlogfile $T/p -pix_fmt yuv420p -af "$N:$M" -ar 44100 -c:a aac -b:a 96k -shortest -movflags +faststart "$O"; rm -rf $T; ls -la "$O" | awk '{print $5/1e6" MB"}'; echo "vídeo $BV"
