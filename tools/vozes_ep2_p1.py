"""EP2 · PARTE 1 — grava as falas do roteiro.
IGOR, DOM = Chatterbox (o mesmo do EP1; Igor = audio/voz/igor-ref.wav) · os outros = VoxCPM2: referência + jeito de falar de cada frase (JEITO).
uso: <venv>/bin/python tools/vozes_ep2_p1.py vox|cb <pasta do elenco novo (gaul_1.wav…)> <pasta de saída> <tomadas> <prefixo: c02> [threads]"""
import sys, os, time, torch, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__)); from falas_ep2_p1 import falas, dito
MOTOR, EL, D, N, PRE = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]; torch.set_num_threads(int(sys.argv[6]) if len(sys.argv) > 6 else 2); os.makedirs(D, exist_ok=True)
CB = {'igor', 'dom'}
JEITO = {'c02_02': 'busy, not looking up, casual', 'c02_04': 'tired chuckle, friendly, kind', 'c02_05': 'patiently explaining something simple to a friend, calm', 'c02_07': 'matter of fact, quiet', 'c02_09': 'quiet, flat', 'c02_11': 'heavy, slow, ashamed, almost a whisper',
         'c02_13': 'low, sad', 'c02_15': 'quiet, tense, explaining carefully', 'c02_17': 'bitter, quiet', 'c02_19': 'slow, broken, very quiet', 'c02_20': 'worried, tired, confessing', 'c02_22': 'relieved, then worried', 'c02_24': 'sad, tender'}
# Igor: (exaggeration, cfg, temperatura) — a faixa do EP1
TOM = {'c02_03': (.6, .45, .75), 'c02_08': (.7, .4, .8), 'c02_10': (.95, .35, .85), 'c02_12': (.5, .5, .7), 'c02_14': (.6, .45, .7), 'c02_16': (.55, .45, .7), 'c02_18': (.5, .5, .7), 'c02_21': (.75, .4, .8), 'c02_23': (.5, .5, .7), 'c02_25': (.5, .5, .7)}
F = [f for f in falas() if f[0].startswith(tuple(PRE.split(','))) and ((f[1] in CB) == (MOTOR == 'cb'))]
if MOTOR == 'cb':
    import perth
    if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker = perth.DummyWatermarker
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    m = ChatterboxMultilingualTTS.from_pretrained(device='cpu')
    def gera(id, q, tx, i=0): ex, cf, tp = TOM.get(id, (.6, .45, .7)); w = m.generate(dito(tx, id, i), language_id='pt', audio_prompt_path='audio/voz/igor-ref.wav' if q == 'igor' else None, exaggeration=ex, cfg_weight=cf, temperature=tp); return w.squeeze(0).cpu().numpy(), m.sr
else:
    from voxcpm import VoxCPM
    m = VoxCPM.from_pretrained('openbmb/VoxCPM2', load_denoiser=False, optimize=False, device='cpu')
    def gera(id, q, tx, i=0): r = f'{EL}/{q}.wav'; j = JEITO.get(id); return m.generate(text=(f'({j})' if j else '') + dito(tx, id, i), reference_wav_path=r, cfg_value=2.0, inference_timesteps=10), m.tts_model.sample_rate
print('carregou', len(F), flush=True)
for i in range(N):
    for id, q, tx in F:
        o = f'{D}/{id}-{i + 1}.wav'
        if os.path.exists(o): continue
        t0 = time.time(); torch.manual_seed(41 + i * 13); w, sr = gera(id, q, tx, i); sf.write(o, w, sr); print(id, i + 1, round(len(w) / sr, 1), 's em', round(time.time() - t0), flush=True)
