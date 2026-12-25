#!/usr/bin/env bash
# Voz de VILÃO do Dom, versão CLARA (diretor, 25/12: "em alguns momentos o áudio da fala fica bugado"). Mesmo tom grosso do vilao.sh (−4 semitons + oitava abaixo),
# mas: a oitava de baixo fica só no corpo da voz (até 260 Hz), a faixa que dá clareza SOBE em vez de descer, e sem eco aqui (o eco é o da sala de cada cena).
# uso: bash tools/vilao_claro.sh entrada.wav saida.wav
set -euo pipefail
IN="$1"; OUT="$2"; SR=$(ffprobe -v 0 -select_streams a:0 -show_entries stream=sample_rate -of csv=p=0 "$IN")
ffmpeg -y -loglevel error -i "$IN" -filter_complex "\
[0:a]asplit=2[a][b];\
[a]${TOM:-asetrate=${SR}*0.79,aresample=${SR},atempo=1.2658},highpass=f=60,equalizer=f=120:t=q:w=1.1:g=4,equalizer=f=330:t=q:w=1.0:g=-2.5,equalizer=f=2700:t=q:w=1.0:g=5,highshelf=f=5200:g=3[voz];\
[b]asetrate=${SR}*0.5,aresample=${SR},atempo=2.0,lowpass=f=260,lowpass=f=260,volume=0.45[sub];\
[voz][sub]amix=inputs=2:normalize=0,acompressor=threshold=-20dB:ratio=3:attack=8:release=140,\
asoftclip=type=tanh:threshold=0.95,loudnorm=I=-16:TP=-1.5" -ar 48000 -ac 1 "$OUT"
