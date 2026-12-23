"""TRAILER DO EP2 — falas (VoxCPM2 local, Apache-2.0). uso: python tools/falas_ep2_trailer.py <pasta com ref/> <tomadas> [ids...]
Igor = voz do diretor (audio/voz/original.mp3) · Dom = a mesma voz pública do EP1 (depois passa no tools/vilao.sh) · Oliveira = Cadu (voz livre) ·
Quazin = voz INVENTADA pelo modelo (descrição em texto; não é a voz de ninguém) até ele mandar áudio."""
import torch, time, sys, os, soundfile as sf
torch.set_num_threads(4); from voxcpm import VoxCPM
D = sys.argv[1]; N = int(sys.argv[2]); SO = sys.argv[3:]
QB = '(Homem adulto brasileiro de 30 anos, voz grave, rouca e cheia, masculina, falando firme e cansado)'
F = [('i1', 'igor', '', 'Gaul... precisamos conversar.'),
     ('i1b', 'igor', '(voz séria e firme)', 'Gaúl! Precisamos conversar.'), ('i1c', 'igor', '(voz séria e firme)', 'Gáu-ul. Precisamos conversar.'),   # o modelo comia o nome
     ('i2', 'igor', '(voz séria, baixa e cansada)', 'Sei que você está sumido há um bom tempo. Há quatro anos.'),
     ('i3a', 'igor', '(voz séria e tensa)', 'O Dom se rebelou. Ele não aceitou que estava errado.'),
     ('i3b', 'igor', '(voz séria e tensa)', 'E então, ele o matou. E se separou.'),
     ('d1', 'dom', '(gritando com muita raiva)', 'Você sabia disso, Igor! A culpa é tua!'),
     ('qb', 'nova', QB, 'Eu lutei por essa cidade a minha vida inteira. Eu perdi amigos, perdi a minha casa, e mesmo assim eu continuo de pé.'),
     ('q1', 'quazin', '(gritando alto, com raiva e desespero, voz grave)', 'Por quê?! Por que estão fazendo isso?!'),
     ('o1', 'oliveira', '(voz grave, calma e ameaçadora)', 'Você está no lado errado, Quazin. Você ainda tem chance de ficar vivo.'),
     ('q2', 'quazin', '(voz grave e firme, com ódio contido)', 'Sangue de inocentes está em suas mãos. Jamais estarei ao lado de genocidas.')]
m = VoxCPM.from_pretrained('openbmb/VoxCPM2', load_denoiser=False, optimize=False, device='cpu'); print('carregou', flush=True)
for i in range(N):
    for id, q, est, tx in F:
        out = f'{D}/v/{id}_{i + 1}.wav'
        if (SO and id not in SO) or os.path.exists(out): continue
        r = f'{D}/ref/{q}.wav'
        if q == 'quazin' and not os.path.exists(r): r = f'{D}/v/qb_1.wav'                      # a mesma voz inventada nas duas falas
        t0 = time.time(); torch.manual_seed(21 + i); kw = dict(reference_wav_path=r) if os.path.exists(r) else {}
        w = m.generate(text=est + tx, cfg_value=2.2, **kw); sr = m.tts_model.sample_rate; sf.write(out, w, sr); print(id, i + 1, round(len(w) / sr, 1), 's em', round(time.time() - t0), flush=True)
