"""TESTE de vozes (não oficial): monta original × antes × agora → videos/153-vozes-teste/{cenas.json,dur.js} + mistura .wav
uso: python tools/vozes_teste.py <lista.json> <saida.wav>   lista = [[quem, rótulo, legenda, arquivo], …]"""
import sys, json, subprocess, numpy as np
SR = 48000; L = json.load(open(sys.argv[1])); V = 'videos/153-vozes-teste/'
def le(f):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    y = np.frombuffer(r, np.float32).copy(); a = y[np.abs(y) > .02]; y *= .11 / np.sqrt((a ** 2).mean())          # mesmo volume pra todas: comparação justa
    return np.tanh(y / .9) * .9
pedacos, cenas, t = [], [], 0.
for quem, rot, sub, f in L:
    y = le(f); d = np.ceil((.45 + len(y) / SR + .5) * 30) / 30; z = np.zeros(int(round(d * SR)), np.float32); a = int(.45 * SR); z[a:a + len(y)] = y
    cenas.append(dict(quem=quem, t=round(t, 4), rotulo=rot, sub=sub)); pedacos.append(z); t += d
m = np.concatenate(pedacos); q = SR // 30; r = np.sqrt((m[:len(m) // q * q].reshape(-1, q) ** 2).mean(1)); b = np.clip(r / .2, 0, 1) ** .6 * (r > .008)
json.dump(dict(cenas=cenas, boca=[round(float(x), 3) for x in b]), open(V + 'cenas.json', 'w'), ensure_ascii=False); open(V + 'dur.js', 'w').write(f'VIDEO.dur={t:.4f}\n')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', sys.argv[2]], input=m.tobytes(), check=True); print(round(t, 2), 's')
