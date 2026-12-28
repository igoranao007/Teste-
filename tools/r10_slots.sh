#!/bin/bash
# R10 (A luzinha): monta as falas q10_00..16 na ordem nova, a partir das tomadas escolhidas. uso: bash tools/r10_slots.sh <pasta okp>
O=$1; f(){ cp "$O/$1.wav" "$O/$2.wav"; }
ffmpeg -y -v error -i $O/p18_01.wav -i $O/p19_00.wav -filter_complex "[0:a]atrim=7.78:13.6,asetpts=PTS-STARTPTS,afade=t=in:d=0.04,apad=pad_dur=0.55[a];[1:a]aresample=24000[b];[a]aresample=24000[a2];[a2][b]concat=n=2:v=0:a=1" -ac 1 $O/q10_00.wav </dev/null
ffmpeg -y -v error -i $O/p19_05.wav -filter_complex "[0:a]asplit[x][y];[x]atrim=0:3.38,afade=t=out:st=3.30:d=0.08,asetpts=PTS-STARTPTS[a];[y]atrim=4.55:7.68,afade=t=in:d=0.05,asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1" $O/q10_05.wav </dev/null
f r10_06 q10_01; for n in 02 03 04 06 07 09 11 13 14; do f p19_$n q10_$n; done; f r10_04 q10_15; f r10_01 q10_08; f r10_05 q10_10; f r10_02 q10_12; f r10_03 q10_16
[ -f $O/r10_13.wav ] && f r10_13 q10_13; true
