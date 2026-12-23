"""TRAILER DO EP2 v2 — falas com o MESMO programa e as MESMAS referências do EP1 (Chatterbox multilíngue; pedido do diretor: "pega a minha voz do EP1").
Igor = audio/voz/igor-ref.wav · Dom = voz pública do modelo + tools/vilao.sh · Oliveira = Cadu (Piper, CC0). Quazin segue provisório (tools/falas_ep2_trailer.py).
uso: <venv-chatterbox>/bin/python tools/falas_ep2_trailer_v2.py <pasta de saída> <tomadas> [ids...]"""
import sys, os, glob, subprocess, time, torch, soundfile as sf
D, N, SO = sys.argv[1], int(sys.argv[2]), sys.argv[3:]; os.makedirs(D, exist_ok=True); torch.set_num_threads(3)
# (id, quem, texto, exaggeration, cfg, temperatura) — mesma faixa de valores do EP1. O Igor NÃO diz que o Dom matou alguém (correção do diretor)
F = [('i1', 'igor', 'Gaúl... precisamos conversar.', .55, .5, .7),
     ('i2', 'igor', 'Sei que você está sumido há um bom tempo. Há quatro anos.', .6, .45, .7),
     ('i3', 'igor', 'E a guerra... já começou.', .6, .45, .7),
     ('i4', 'igor', 'O Dom se rebelou. Ele não aceitou que estava errado.', .65, .45, .75),
     ('i5', 'igor', 'Ele se separou de nós. E ninguém sabe onde ele está.', .6, .45, .7),
     ('d1', 'dom', 'Você sabia disso, Igor! A culpa é tua!', 1.0, .3, .85),
     ('o1', 'oliveira', 'Você está no lado errado, Quazin. Você ainda tem chance de ficar vivo.', .65, .4, .75)]
cadu = f'{D}/_cadu.wav'
if not os.path.exists(cadu):
    c = sorted(glob.glob('audio/voz/ep1/amostras/cadu-*[an].wav'))[:6]
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *sum([['-i', x] for x in c], []), '-filter_complex', ''.join(f'[{i}:a]' for i in range(len(c))) + f'concat=n={len(c)}:v=0:a=1,loudnorm=I=-18', '-ar', '24000', '-ac', '1', cadu], check=True)
REF = {'igor': 'audio/voz/igor-ref.wav', 'oliveira': cadu}
import perth
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker = perth.DummyWatermarker
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
m = ChatterboxMultilingualTTS.from_pretrained(device='cpu'); print('carregou', flush=True)
for i in range(N):
    for id, q, tx, ex, cfg, tp in F:
        out = f'{D}/{id}_{i + 1}.wav'
        if (SO and id not in SO) or os.path.exists(out): continue
        t0 = time.time(); torch.manual_seed(31 + i); w = m.generate(tx, language_id='pt', audio_prompt_path=REF.get(q), exaggeration=ex, cfg_weight=cfg, temperature=tp)
        sf.write(out, w.squeeze(0).cpu().numpy(), m.sr); print(id, i + 1, round(w.shape[-1] / m.sr, 1), 's em', round(time.time() - t0), flush=True)
