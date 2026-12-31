"""uso: <venv vox>/bin/python videos/344-terra-6161/vozes.py <pasta> <tomadas> [threads]: desenha as 5 vozes e grava as falas"""
import sys, os, time, torch, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__)); from falas import FALAS, DESENHO
D, N = sys.argv[1], int(sys.argv[2]); torch.set_num_threads(int(sys.argv[3]) if len(sys.argv) > 3 else 3)
from voxcpm import VoxCPM
SO = sys.argv[4].split(',') if len(sys.argv) > 4 else None      # só estas falas
m = VoxCPM.from_pretrained('openbmb/VoxCPM2', load_denoiser=False, optimize=False, device='cpu'); print('carregou', flush=True)
for q, (d, t) in DESENHO.items():
    if SO and q not in {b for a, b, *_ in FALAS if a in SO}: continue
    o = f'{D}/ref_{q}.wav'
    if not os.path.exists(o): torch.manual_seed(7); sf.write(o, m.generate(text=f'({d}){t}', cfg_value=2.0, inference_timesteps=10), m.tts_model.sample_rate); print('ref', q, flush=True)
for i in range(N):
    for id, q, tx, j in FALAS:
        if SO and id not in SO: continue
        o = f'{D}/{id}-{i + 1}.wav'
        if os.path.exists(o): continue
        t0 = time.time()
        for sem in range(4):
            try: torch.manual_seed(41 + i * 13 + sem * 101); w = m.generate(text=f'({j}){tx}', reference_wav_path=f'{D}/ref_{q}.wav', cfg_value=2.0, inference_timesteps=10); break
            except IndexError: print(id, 'caiu', flush=True)
        else: continue
        sf.write(o, w, m.tts_model.sample_rate); print(id, i + 1, round(len(w) / m.tts_model.sample_rate, 1), 's em', round(time.time() - t0), flush=True)
