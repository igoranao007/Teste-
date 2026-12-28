"""grava as falas da v2. uso: <venv>/bin/python tools/vozes_v2.py vox|cb <elenco> <saida> <tomadas> <prefixos,…|tudo> [threads]"""
import sys, os, time, torch, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__)); from falas_v2 import V2; from falas_ep2_p1 import dito
MOTOR, EL, D, N, PRE = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]; torch.set_num_threads(int(sys.argv[6]) if len(sys.argv) > 6 else 3); os.makedirs(D, exist_ok=True)
CB = {'igor', 'dom'}; F = [f for f in V2 if (PRE == 'tudo' or f[0].startswith(tuple(PRE.split(',')))) and (f[1] in CB) == (MOTOR == 'cb') and (MOTOR == 'cb' or os.path.exists(f'{EL}/{f[1]}.wav'))]
_o = PRE.split(','); F.sort(key=lambda f: next((i for i, x in enumerate(_o) if f[0].startswith(x)), 999))   # grava na ordem pedida
if MOTOR == 'cb':
    import perth
    if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker = perth.DummyWatermarker
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS; m = ChatterboxMultilingualTTS.from_pretrained(device='cpu')
    def gera(q, t, j): return m.generate(t, language_id='pt', audio_prompt_path='audio/voz/igor-ref.wav' if q == 'igor' else None, exaggeration=j[0], cfg_weight=j[1], temperature=j[2]).squeeze(0).cpu().numpy(), m.sr
else:
    from voxcpm import VoxCPM; m = VoxCPM.from_pretrained('openbmb/VoxCPM2', load_denoiser=False, optimize=False, device='cpu')
    def gera(q, t, j): return m.generate(text=(f'({j})' if j else '') + t, reference_wav_path=f'{EL}/{q}.wav', cfg_value=2.0, inference_timesteps=10), m.tts_model.sample_rate
print('carregou', len(F), flush=True)
for i in range(N):
    for id, q, tx, fala, j in F:
        o = f'{D}/{id}-{i + 1}.wav'
        if os.path.exists(o): continue
        t0 = time.time(); torch.manual_seed(53 + i * 17)
        try: w, sr = gera(q, dito(fala or tx).lstrip('. '), j)
        except IndexError: print(id, 'caiu', flush=True); continue
        sf.write(o, w, sr); print(id, i + 1, round(len(w) / sr, 1), 's em', round(time.time() - t0), flush=True)
print('FIM')
