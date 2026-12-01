"""TRAILER OFICIAL — narração com a VOZ DO DIRETOR (autorização expressa na diretiva de 01/12: clonar, ajustar entonação, cadência, pausas, reescrever).
Referência: a gravação dele (material/producao/minisserie/referencia/derivados/trailer_narracao_diretor.mp3). Chatterbox multilíngue LOCAL.
Interpretação pedida: transmissão de rádio militar no colapso de uma nação — tristeza, cansaço, desespero contido, nada de narrador de trailer.
Por isso: exaggeration médio (emoção sem exagero), cfg baixo (fala mais lenta e solta), temperatura média. 3 tomadas de cada frase.
uso: <venv-chatterbox>/bin/python tools/narracao_trailer.py   → audio/voz/trailer/<id>-<n>.wav"""
import os, torch, torchaudio
REF = 'material/producao/minisserie/referencia/derivados/trailer_narracao_diretor.mp3'
FRASES = [('t1', "A paz acabou.", .55, .3, .7),
          ('t2', "A Ilha de Barloth... foi dividida em duas.", .55, .3, .7),
          ('t3', "A gente era tão unido...", .6, .3, .72),
          ('t4', "E agora... só sobrou o caos.", .6, .3, .72),
          ('t5', "Eu não sei mais o que fazer...", .6, .3, .72),
          ('t6', "Que Deus tenha piedade da Ilha de Barloth.", .65, .28, .72)]
os.makedirs('audio/voz/trailer', exist_ok=True)
ref = 'audio/voz/trailer/ref_diretor.wav'
if not os.path.exists(ref): os.system(f"ffmpeg -y -loglevel error -i {REF} -af loudnorm=I=-18 -ar 24000 -ac 1 {ref}")
import perth
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker = perth.DummyWatermarker
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
for nome, txt, ex, cfg, temp in FRASES:
    for i in range(3):
        out = f'audio/voz/trailer/{nome}-{i+1}.wav'
        if os.path.exists(out): continue
        torch.manual_seed(51 + i)
        w = m.generate(txt, language_id='pt', audio_prompt_path=ref, exaggeration=ex, cfg_weight=cfg, temperature=temp)
        torchaudio.save(out, w, m.sr); print('ok', out, round(w.shape[-1] / m.sr, 2), 's', flush=True)
