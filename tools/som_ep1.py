"""THE GREEN PATH — A SILENT WAR · EPISÓDIO 1 (reformulado): som de CADA CENA, no mesmo formato do v4 (tools/som4.py).
Pra cada cena escreve videos/<cena>/cues.json (efeitos sintetizados por audio/synth.py) e videos/<cena>/narration.json
(falas + sons gravados dos pacotes, com 'ganho' = som de cena sem cadeia de voz), e material/voz-ep1.json (volume da voz por
quadro, pra boca/cabeça). Depois: audio/.venv/bin/python audio/synth.py <cena> → audio/<cena>.wav
uso: audio/.venv/bin/python tools/som_ep1.py [prefixos...]      (sem prefixo = todas as cenas)"""
import json, math, os, subprocess, sys
import numpy as np
from scipy.io import wavfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
C4 = 'audio/voz/v4/cortadas/'
OGA = 'material/modelos/oga/100-CC0-SFX_0/'          # 100 CC0 SFX (OpenGameArt, CC0)
os.makedirs('audio/voz/ep1/mix', exist_ok=True)

# ── passos sincronizados com o motor (mesma conta do tools/som4.py: um som por contato do pé) ──
ALT = {'adryan': 1.76, 'gusta': 1.80, 'nicolas': 1.62, 'frentista': 1.74, 'metalis': 1.38}
PESO = {'adryan': .9, 'gusta': 1.0, 'nicolas': .8, 'frentista': 1.0, 'metalis': .6}
OFF = {'concreto': 4.8, 'mato': 1.3, 'madeira': -3.2, 'corredor': -.4, 'carpete': -.5, 'arrasto': -2.3}
PES = json.load(open('material/qa/pes.json'))

class Cena:
    def __init__(self, nome, dur): self.nome, self.dur, self.cues, self.segs, self.voz, self._seed = nome, dur, [], [], [], 0
    def cue(self, tipo, t, **o): self.cues.append({'type': tipo, 't': round(t, 3), **o})
    def passos(self, t0, t1, L, quem, sup, gain=0, passo=1.45, pan=0, e=.18, fase=0.0, ate=None):
        pc = PES[quem].get('passada', passo * ALT[quem] / 1.75); v = 1 / (1 - e)
        def u_de(u0): return v * u0 * u0 / (2 * e) if u0 < e else (1 - v * (1 - u0) ** 2 / (2 * e) if u0 > 1 - e else v * (u0 - e / 2))
        cont = sorted((n + PES[quem][pe] - fase, pe) for n in range(-1, int(L / pc) + 3) for pe in ('L', 'R'))
        for c, pe in cont:
            d = c * pc
            if d <= .02 or d > L: continue
            alvo, a, b = d / L, 0.0, 1.0
            for _ in range(30): m = (a + b) / 2; a, b = (m, b) if u_de(m) < alvo else (a, m)
            if ate is not None and t0 + a * (t1 - t0) > ate: continue
            self._seed += 1
            self.cue('pisada', t0 + a * (t1 - t0), sup=sup, peso=PESO[quem], seed=self._seed, gain=gain + OFF[sup] + (-1.5 if pe == 'L' else 0), pan=pan + (.06 if pe == 'R' else -.06))
    def som(self, arq, t, ganho=0, filtro=None):
        """som gravado (pacote CC0) tocado como 'som de cena' (sem cadeia de voz, sem abaixar o resto)."""
        out = f'audio/voz/ep1/mix/{self.nome[:2]}_{len(self.segs):02d}.wav'
        af = 'afade=t=in:d=0.005' + (',' + filtro if filtro else '')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', arq, '-af', af, '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s16le', out], check=True)
        sr, v = wavfile.read(out); self.segs.append({'file': out, 'start': round(t, 3), 'dur': round(len(v) / sr, 2), 'ganho': ganho})
    def fala(self, arq, t, quem, texto):
        out = f'audio/voz/ep1/mix/{self.nome[:2]}_{len(self.segs):02d}.wav'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', arq, '-af', 'highpass=f=75,afade=t=in:d=0.02', '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s16le', out], check=True)
        sr, v = wavfile.read(out); v = v.astype(np.float64) / 32768; q = int(sr / 30)
        env = [float(np.sqrt(np.mean(v[k:k + q] ** 2))) for k in range(0, len(v), q)]; mx = max(env) or 1
        env = [round(min(1, (e / mx) ** .6 * 1.15) if e / mx > .08 else 0, 2) for e in env]
        self.voz.append({'t': t, 'env': env, 'quem': quem, 'texto': texto})
        self.segs.append({'file': out, 'start': round(t, 3), 'dur': round(len(v) / sr, 2)})
    def sirene(self, t0, dur, ganho=-6, abaixa=-10, abafar=None, buracos=()):
        """SIRENE que ABAIXA sozinha durante as falas (manual: diálogo sempre à frente; a sirene sustenta a tensão sem cobrir a fala).
        Chamar DEPOIS de todas as falas da cena."""
        sr = 48000; base = sirene(max(dur, 12.0)); _, x = wavfile.read(base); x = x[:int(sr * dur)].astype(np.float64)
        g = np.ones(len(x))
        for v in self.voz:
            a, b = v['t'] - t0 - .2, v['t'] - t0 + len(v['env']) / 30 + .3
            ia, ib = max(0, int(a * sr)), min(len(x), int(b * sr))
            if ib > 0 and ia < len(x): g[ia:ib] = 10 ** (abaixa / 20)
        for a, b in buracos: g[max(0, int((a - t0) * sr)):max(0, int((b - t0) * sr))] = 10 ** (-30 / 20)   # um respiro de silêncio antes do golpe
        k = np.ones(int(sr * .15)) / int(sr * .15); g = np.convolve(g, k, mode='same')        # rampas suaves (sem "bombear")
        if abafar is not None:                                                                # depois do susto: a sirene fica ABAFADA (ouvido zunindo, no chão)
            from scipy import signal as _sg; ia = max(0, int((abafar - t0) * sr)); y = _sg.sosfilt(_sg.butter(2, 650, 'lowpass', fs=sr, output='sos'), x)
            m = np.clip((np.arange(len(x)) - ia) / (sr * .25), 0, 1); x = x * (1 - m) + y * m * .55
        out = f'audio/voz/ep1/mix/{self.nome[:2]}_sirene.wav'; wavfile.write(out, sr, (x * g).astype(np.int16))
        self.segs.append({'file': out, 'start': round(t0, 3), 'dur': round(len(x) / sr, 2), 'ganho': ganho})
    def deslocar(self, dt):
        """empurra tudo o que já foi marcado 'dt' segundos pra frente (abertura nova no começo da cena)"""
        for c in self.cues: c['t'] = round(c['t'] + dt, 3)
        for g in self.segs: g['start'] = round(g['start'] + dt, 3)
        for v in self.voz: v['t'] = round(v['t'] + dt, 3)
    def gravar(self):
        d = f'videos/{self.nome}'
        json.dump({'dur': self.dur, 'bpm': 120, 'fps': 30, 'music': {'style': 'nenhum'}, 'cues': self.cues}, open(f'{d}/cues.json', 'w'), indent=1)
        json.dump({'segments': self.segs, 'voz_db': -12, 'duck_db': -14, 'duck_sfx': True, 'limitador': True}, open(f'{d}/narration.json', 'w'), indent=1)   # 30/11: falas MAIS ALTAS (+6 dB), o resto abaixa mais sob elas
        print(f'{self.nome}: {len(self.cues)} cues, {len(self.segs)} sons/falas')

# ═══ 60 · POSTO ═══ (0–24 s = o plano 43 do v4, com o mesmo som; depois alojamento, pedra e o Adryan saindo)
def cena60():
    c = Cena('60-ep1-posto', 39)
    c.cue('motor', 0, d=4.5, gain=-4); c.cue('pneus', 0, d=4.2, gain=-4); c.cue('lampada', 0, d=39, rede=60, pisca=0, gain=-12); c.cue('grilos', 0, d=39, gain=-8)
    for t, g in ((5.0, -2), (13.15, -4), (15.3, -3), (18.32, -5), (20.55, -4)): c.cue('click', t, gain=g)
    c.cue('turbina', 5.1, d=.9, gain=-16); c.cue('tick', 14.65, gain=-4); c.cue('turbina', 15.4, d=2.9, gain=-10); c.cue('tick', 18.95, gain=-4)
    for a, b, L in ((5, 7, 1.91), (9.6, 11.9, 2.9), (13.9, 14.5, .76), (19.25, 20.05, .76), (20.85, 23.0, 2.9)): c.passos(a, b, L, 'frentista', 'concreto', gain=-2)
    c.cue('paper', 23.4, gain=-6)
    c.fala(C4 + 'adryan_p3a-1.wav', 5.6, 'adryan', 'Boa noite. Completa pra mim.')
    c.fala(C4 + 'adryan_p3b-2.wav', 14.2, 'adryan', 'Movimento fraco hoje, hein?')
    c.fala(C4 + 'adryan_p3c-1.wav', 18.6, 'adryan', 'Beleza... também não precisa conversar.')
    # frentista: janela → porta do alojamento (24,4–27,4) → entra (28,0–28,9) → a porta BATE (29,0) → lá dentro até a mesa (29,3–31,3)
    c.passos(24.4, 27.4, 4.82, 'frentista', 'concreto', gain=-9)
    c.som(OGA + 'door_open.ogg', 27.6, ganho=-16)
    c.passos(28.0, 28.9, 2.37, 'frentista', 'concreto', gain=-12)
    c.som(OGA + 'door_close_03.ogg', 29.0, ganho=-7)                                     # a porta bate (fora de quadro)
    c.passos(29.3, 31.3, 3.6, 'frentista', 'madeira', gain=-20)                           # lá dentro, abafado
    # a pedra: assobio curto no ar (27,9–28,5), PANCADA no teto (metal oco, 28,5) e quica no chão (29,05)
    c.cue('swoosh', 28.15, gain=-20)
    c.som(OGA + 'metal_05.ogg', 28.5, ganho=0)
    c.som(OGA + 'hit_02.ogg', 29.05, ganho=-15)
    c.cue('drone', 28.5, d=10.5, root=29, gain=-6)                                        # tensão a partir da pancada
    c.cue('sobe', 36.6, d=2.4, root=29, sem=3, gain=-10)
    # o Adryan abre a porta do carro (30,3), sai olhando o teto até a traseira (30,95–32,8), agacha e pega a pedra (34,0)
    c.cue('carro_abre', 30.3, gain=-4)
    c.passos(30.95, 32.8, 1.65, 'adryan', 'concreto', gain=-5)
    c.som(OGA + 'hit_01.ogg', 33.95, ganho=-22)                                           # a pedra raspa no chão quando ele pega
    c.gravar(); return c

# ═══ 61 · O METALIS ═══ (a conversa da moedinha do v4, agora os dois de pé; o Adryan volta pro carro e vai)
def cena61():
    c = Cena('61-ep1-metalis', 42)
    c.cue('lampada', 0, d=42, rede=60, pisca=0, gain=-12); c.cue('grilos', 0, d=42, gain=-8)
    c.cue('drone', 0, d=3, root=29, gain=-8)
    c.passos(1.8, 9.8, 6.4, 'metalis', 'arrasto', gain=-3, e=.12)
    c.som(OGA + 'hit_02.ogg', 8.95, ganho=-16)                                            # a pedra cai no chão
    c.cue('tick', 24.6, gain=-6)                                                           # a moeda sai do bolso
    c.som(OGA + 'bell_01.ogg', 25.85, ganho=-30)                                           # tilintar da moeda na mão dele
    c.passos(31.0, 32.7, 1.66, 'adryan', 'concreto', gain=-5)
    c.cue('carro_fecha', 33.5, gain=-3)
    c.cue('motor', 34.0, d=8, rpm=1.0, gain=-6); c.cue('motor', 34.6, d=5, rpm=1.4, gain=-2); c.cue('pneus', 34.8, d=4.8, gain=-3)
    c.cue('sobe', 37.0, d=5, root=29, sem=3, gain=-8)
    for arq, t, quem, txt in (('metalis_p4a-1', 2.4, 'metalis', 'Ô, Adryan! Meu parceiro! Tem uma moedinha aí?'),
                              ('adryan_p4a-2', 7.6, 'adryan', 'Ah, não... Metalis. Você de novo?'),
                              ('metalis_p4b-1', 10.4, 'metalis', 'Ué, vai me deixar na mão? Tô numa situação complicada, meu jovem.'),
                              ('adryan_p4b-1', 14.9, 'adryan', 'Você sempre tá numa situação complicada.'),
                              ('metalis_p4c-1', 20.6, 'metalis', 'É a vida, meu amigo. A vida não tá fácil pra ninguém.'),
                              ('adryan_p4c-1', 24.4, 'adryan', 'Toma. Agora deixa a gente ir.'),
                              ('metalis_p4d-1', 27.8, 'metalis', 'Sabia que podia contar contigo!'),
                              ('adryan_p4d-1', 30.2, 'adryan', 'Vai cuidar da tua vida, Metalis.'),
                              ('metalis_p4e-1', 35.0, 'metalis', 'Boa viagem!')):
        c.fala(C4 + arq + '.wav', t, quem, txt)
    c.gravar(); return c

# ═══ 62 · NICOLAS SOZINHO ═══ (plano 49 do v4 + a mão na arma nas costas)
def cena62():
    c = Cena('62-ep1-nicolas', 9)
    c.cue('grilos', 0, d=9, gain=-6); c.cue('chiado', 1.5, d=1.2, gain=-14); c.cue('sobe', 2, d=7, root=27, sem=2, gain=-6)
    c.cue('click', 3.35, gain=-10)                                                         # a mão fecha na coronha
    for t in (3.0, 3.8, 4.6, 5.4, 6.2, 7.0, 7.8): c.cue('heart', t, gain=-2)
    c.cue('boom', 8.8, gain=-8)
    c.gravar(); return c

def escolhida(quem, id_):
    """a tomada escolhida (audio/voz/ep1/ESCOLHIDAS.txt: 'i67 2'), senão a 1ª que existir; None se ainda não foi gerada."""
    esc = {}
    if os.path.exists('audio/voz/ep1/ESCOLHIDAS.txt'):
        for l in open('audio/voz/ep1/ESCOLHIDAS.txt'):
            p = l.split('#')[0].split()
            if len(p) == 2: esc[p[0]] = p[1]
    for n in ([esc[id_]] if id_ in esc else []) + ['1', '2', '3', '4']:
        f = f'audio/voz/ep1/{quem}/{id_}-{n}.wav'
        if os.path.exists(f): return f
    return None

# ═══ 63 · A ENTREGA (POV do Adryan) ═══ (plano 52 do v4 em POV; "Então... o ARG-14" é fala nova)
def cena63():
    c = Cena('63-ep1-sala', 14)
    c.cue('drone', 0, d=14, root=31, gain=-6); c.cue('range', .2, gain=-10)               # a porta abrindo
    c.passos(.3, 3.6, 2.35, 'adryan', 'carpete', gain=-6); c.passos(.3, 3.6, 2.4, 'gusta', 'carpete', gain=-8, fase=.25)
    c.cue('paper', 5.85, gain=-8)                                                          # a maleta na mesa
    for t in (6.0, 7.25, 8.5, 9.75): c.cue('paper', t, gain=-6)                            # as pastas
    c.fala(C4 + 'igor_p12a-3.wav', 2.2, 'igor', 'Trouxeram?')
    c.fala(C4 + 'igor_p12b-1.wav', 7.2, 'igor', 'Todos eles têm potencial. Um potencial que não pode ser desperdiçado.')
    f = escolhida('igor', 'i67')
    if f: c.fala(f, 11.4, 'igor', 'Então... o ARG-14.')
    c.gravar(); return c

SCI = 'material/modelos/oga/sci-fi-sfx/'                                                   # 50 CC0 sci-fi SFX (OpenGameArt, CC0)
def sirene(dur=12.0):
    """SIRENE do bunker: gravação CC0 da internet (material/sons/sirene/FONTES.md) — sobe, segura e some, ciclo de ~3,5 s com pausa
    (pedido do diretor, 30/11: a sintetizada antiga era rápida e alta demais). Repete com emenda suave até 'dur'."""
    out = f'audio/voz/ep1/mix/sirene_cc0_{int(dur)}s.wav'
    if os.path.exists(out): return out
    tmp = 'audio/voz/ep1/mix/_sirene_fonte.wav'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'material/sons/sirene/oga_sirens_alarm_noise.mp3', '-ac', '1', '-ar', '48000', tmp], check=True)
    sr, x = wavfile.read(tmp); x = x.astype(np.float64) / 32768; os.remove(tmp)
    n, cf = int(sr * dur), int(sr * .4); y = x.copy()
    while len(y) < n + cf: r = np.linspace(0, 1, cf); y = np.concatenate([y[:-cf], y[-cf:] * (1 - r) + x[:cf] * r, x[cf:]])
    y = y[:n]; y[:int(sr * .08)] *= np.linspace(0, 1, int(sr * .08)); y = y / (np.max(np.abs(y)) + 1e-9) * .7
    wavfile.write(out, sr, (y * 32767).astype(np.int16)); return out

# ═══ 64 · A FITA (POV) ═══ (som do plano 53 do v4)
def cena64():
    c = Cena('64-ep1-fita', 12)
    c.cue('drone', 0, d=12, root=31, gain=-6); c.cue('click', 1.2, gain=5); c.cue('click', 1.55, gain=5); c.cue('whoosh_slow', 1.8, gain=-10); c.cue('chiado', 3, d=6, gain=-6); c.cue('paper', 9.6, gain=4)
    f = escolhida('igor', 'i64')
    if f: c.fala(f, 6.2, 'igor', 'Então é isso. O ARG-14.')
    c.gravar(); return c

# ═══ 65 · O COMPUTADOR NOVO ═══ (som do plano 54 do v4 + o clique do mouse + a fala nova)
def cena65():
    c = Cena('65-ep1-computador', 19)
    c.cue('drone', 0, d=19, root=31, gain=-6); c.cue('cut', 2.65, gain=-7); c.cue('turbina', 2.7, d=1.3, gain=-9); c.cue('ui_blip', 3.2); c.cue('lamp_click', 3.7, gain=2); c.cue('rede', 3.7, d=15, gain=-6)
    t = 0.0
    while t < 4.6: c.cue('type', 4.5 + t, gain=3); t += .13 + (np.sin(t * 37) + 1) * .05
    c.cue('click', 14.6, gain=4)                                                           # o clique do mouse
    for t in (15.2, 16.0, 16.8): c.cue('ui_blip', t)
    c.cue('chiado', 15.1, d=3.9, gain=-3)
    f = escolhida('igor', 'i66')
    if f: c.fala(f, 10.2, 'igor', 'Preciso apagar imediatamente os experimentos que o Wallen fez.')
    c.gravar(); return c

# ═══ 66 · TELA ARG-14 ═══ (som do plano 55 do v4)
def cena66():
    c = Cena('66-ep1-tela', 11)
    c.cue('ui_blip', .45); c.cue('ui_blip', 1.65); c.cue('click', 4.4, gain=6); c.cue('ui_blip', 4.85); c.cue('chiado', 0, d=11, gain=-4)
    for k in range(25): c.cue('tick', 5.0 + k * .24)
    c.gravar(); return c

# ═══ 67 · O DOM, A QUEDA E A SIRENE ═══
def cena67():
    c = Cena('67-ep1-dom', 26)
    c.cue('chiado', 0, d=4.5, gain=-6)
    for k in range(11): c.cue('ui_blip', .1 + k * .33, gain=-4)
    c.cue('whoosh_slow', 3.9, gain=-2); c.cue('chiado', 4.5, d=7.8, gain=-1); c.cue('sobe', 4.5, d=8, root=27, sem=3, gain=-4); c.cue('braam', 4.6, d=3.6, root=33, gain=-6)
    c.fala('audio/voz/v5/cortadas/igor_p15a.wav', .5, 'igor', 'Como, caralho, isso aconteceu? Como?!')
    c.fala('audio/voz/v5/cortadas/dom_p15.wav', 5.3, 'dom', 'Finalmente... depois de tanto tempo, nos encontramos. Dessa vez você não vai escapar, Igor.')
    f = escolhida('igor', 'i69')
    if f: c.fala(f, 12.35, 'igor', '(susto)')
    c.som(OGA + 'wooden_02.ogg', 13.15, ganho=-2); c.som(OGA + 'metal_03.ogg', 13.2, ganho=-4); c.cue('estrondo', 13.2, d=.9, gain=-6)   # a cadeira e ele no chão
    c.cue('braam', 13.5, d=3.6, root=29, gain=-4); c.cue('heart', 15.6, gain=-4); c.cue('heart', 16.4, gain=-4)
    f = escolhida('igor', 'i70')
    if f: c.fala(f, 16.6, 'igor', 'Malditos! Eles me acharam!')
    c.passos(13.85, 15.25, 1.27, 'adryan', 'carpete', gain=-5)                              # recua pro meio da sala com a sirene
    # o SUSTO: o Dom avança na tela (11,85) — o motivo da queda
    c.cue('grito', 11.85, d=.7, gain=4, sem_duck=1); c.cue('glitch', 11.85, d=.6, gain=6, sem_duck=1); c.cue('impact', 11.85, gain=4, sem_duck=1); c.cue('boom', 11.86, gain=0, sem_duck=1)   # o SUSTO (tela cheia): pro espectador pular
    c.som(SCI + 'teleport_02.ogg', 11.86, ganho=4)
    c.sirene(13.5, 7.5, ganho=-19)                                                         # SIRENE (abaixa sob as falas)
    c.deslocar(5.0)                                                                       # 30/11: abertura de 5 s em TELA CHEIA (carregando → hack → LOCAL DESCOBERTO)
    c.cue('chiado', 0, d=5.1, gain=-6)
    for k in range(10): c.cue('tick', .15 + k * .22, gain=-2)                                 # 50 → 60 (engasga) → 69
    c.cue('ui_blip', 1.4, gain=-4); c.cue('ui_blip', 2.0, gain=-4)
    c.cue('glitch', 2.3, d=.4, gain=0); c.cue('glitch', 2.9, d=.5, gain=2); c.cue('tape_stop', 3.1, gain=0); c.cue('chiado_sobe', 2.6, d=1.0, gain=-2)   # a invasão
    for k in range(5): c.cue('ui_blip', 2.95 + k * .12, gain=0)
    c.cue('braam', 3.25, d=2.0, root=33, gain=-2)
    for k in range(4): c.som(SCI + 'beep_02.ogg', 3.75 + k * .33, ganho=-4)                   # LOCAL DESCOBERTO piscando
    c.gravar(); return c

# ═══ 68 · A PORTA-BUNKER, O BOTÃO, A SALA SECRETA E A KATANA (POV do Adryan) — v4 (30/11): 40,5 s, mais respiro, clímax ═══
def cena68():
    c = Cena('68-ep1-porta', 40.5)
    for t, quem, id_, txt in ((1.0, 'igor', 'i71c', 'Fecha essa porta imediatamente!'), (5.2, 'adryan', 'a71', 'Mas é o Nicolas, ele tá só!'),
                              (8.6, 'igor', 'i71b', 'Ele vai ficar bem. O Nicolas conhece os procedimentos de sobrevivência.'),
                              (16.4, 'gusta', 'g71', 'Ele vai ficar bem. Mas se ficar na rebeldia, iremos morrer.')):
        f = (escolhida(quem, 'i71a') if id_ == 'i71c' else None) or escolhida(quem, id_)
        if f: c.fala(f, t, quem, txt)
    c.passos(13.6, 15.0, .55, 'adryan', 'carpete', gain=-2); c.passos(14.0, 14.9, .75, 'gusta', 'carpete', gain=-3); c.cue('hit_soft', 14.95, gain=-8)
    c.passos(21.7, 22.9, 1.3, 'adryan', 'carpete', gain=-3); c.passos(21.7, 22.5, .35, 'gusta', 'carpete', gain=-4)
    c.som(OGA + 'metal_07.ogg', 22.7, ganho=-10); c.cue('range', 22.75, d=1.3, gain=-2)                # a folha de aço gira
    c.som(OGA + 'slam_04.ogg', 24.1, ganho=2); c.cue('estrondo', 24.1, d=.8, gain=-4)                  # a porta BATE
    c.passos(24.3, 24.8, .4, 'adryan', 'carpete', gain=-5)
    for k in range(4): c.som(OGA + 'tools_02.ogg', 25.05 + k * .6, ganho=-8)                          # o volante, golpe a golpe
    c.som(OGA + 'machine_02.ogg', 25.1, ganho=-12); c.som(OGA + 'key_open_01.ogg', 27.4, ganho=-2)     # trincos
    c.cue('respira', 27.45, d=1.0, ritmo=1.2, forte=.5)
    c.cue('click', 28.85, gain=6); c.som(SCI + 'retro_beep_03.ogg', 28.9, ganho=-4)                    # o BOTÃO
    for k in range(3): c.som(SCI + 'beep_02.ogg', 29.15 + k * .55, ganho=-12)
    c.som(SCI + 'teleport_02.ogg', 28.95, ganho=-6); c.cue('sobe', 28.95, d=2.6, root=31, sem=5, gain=-6)
    c.som(SCI + 'loop_machine_02.ogg', 30.4, ganho=-16)
    # PANCADAS do lado de fora (cada uma mais forte) · a KATANA
    for t, arq, met, g in ((30.0, 'slam_06.ogg', 'metal_03.ogg', 0), (31.1, 'slam_05.ogg', 'metal_05.ogg', 2), (31.9, 'slam_07.ogg', 'metal_09.ogg', 4)):
        c.som(OGA + arq, t, ganho=g); c.som(OGA + met, t + .02, ganho=g - 3); c.cue('estrondo', t, d=.8, gain=-6 + g)
    c.cue('hit_low', 31.9, gain=-2)
    c.cue('lamina', 32.6, gain=8, sem_duck=1); c.cue('estrondo', 32.6, d=2.2, gain=6, sem_duck=1); c.cue('boom', 32.6, gain=4, sem_duck=1); c.cue('sub_drop', 32.6, gain=4, sem_duck=1)
    c.cue('impact', 32.6, gain=4, sem_duck=1); c.cue('braam', 32.62, d=5.0, root=26, gain=3, sem_duck=1); c.cue('taiko', 32.6, gain=2, sem_duck=1)
    c.som(OGA + 'metal_12.ogg', 32.6, ganho=8); c.som(OGA + 'metal_01.ogg', 32.63, ganho=6); c.som(OGA + 'slam_07.ogg', 32.6, ganho=8); c.som(OGA + 'explosion.ogg', 32.6, ganho=2)
    c.cue('vibra', 32.72, d=2.6, gain=6, sem_duck=1); c.cue('zumbido', 32.75, d=5.5, gain=4, sem_duck=1)                                     # a lâmina vibrando · o ouvido zunindo
    c.cue('heart', 33.0, gain=-5); c.cue('whoosh_in', 33.7, gain=-4)                                   # ele se joga
    c.cue('baque_corpo', 33.4, gain=-3); c.cue('baque_corpo', 34.5, gain=0)                            # o Gusta e o Adryan no chão
    c.cue('respira', 34.6, d=5.6, ritmo=1.6, forte=1.0); c.cue('heart', 35.2, gain=-6); c.cue('heart', 36.0, gain=-7); c.cue('heart', 36.9, gain=-8)
    c.cue('range', 37.6, d=1.0, gain=-6); c.som(OGA + 'metal_10.ogg', 37.65, ganho=-9)               # a lâmina RECUA (raspando no aço)
    c.sirene(0, 40.5, ganho=-21, abafar=32.6, buracos=[(32.2, 32.6)])                                                          # a sirene (CC0) baixa; abafada depois do estrondo
    c.gravar(); return c

C71 = 'material/modelos/oga/cena71/'
PS = C71 + '31-pings-and-metal-filing-sounds/x/pings and scrapes/pings and scrapes - Marker #'   # bart, CC0: pings e lima no metal
GUN = 'material/modelos/oga/guns_sounds/sounds/'
def _trecho(a, b, extra=''):
    return f'atrim=start={a:.3f}:end={b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0, b - a - .06):.3f}:d=0.06' + (',' + extra if extra else '')
def _grave(k, lp=None):
    return f'aresample=48000,asetrate={int(48000 * k)},aresample=48000' + (f',lowpass=f={lp}' if lp else '')
def cena68_v7():
    """68 v7 (01/12, diretor: "a cena mais importante da série — aura e ego"): mesma 1ª parte (falas, porta, volante, botão); a destruição vira
    TIROS (abafados pelo aço, só o PANG na chapa) → CHUTES (cada um mais forte, a porta chacoalha) → SILÊNCIO → KATANA → o CORTE de pouco em
    pouco (lima no aço, grave) → recua. Gravações (OpenGameArt) nos sons novos. Tempos = videos/68-ep1-porta (v7)."""
    TIROS = [30.0, 30.17, 30.34, 31.15, 31.3, 32.0, 32.12, 32.24, 32.36]; CHUTES = [33.4, 34.7, 35.85, 36.8]
    T_KAT, T_TRAVA, T_CAI, T_CORTE, T_RECUA = 38.4, 39.4, 40.3, (41.2, 47.4), 48.2
    c = Cena('68-ep1-porta', 51.5); rng = np.random.default_rng(6807)
    for t, quem, id_, txt in ((1.0, 'igor', 'i71c', 'Fecha essa porta imediatamente!'), (5.2, 'adryan', 'a71', 'Mas é o Nicolas, ele tá só!'),
                              (8.6, 'igor', 'i71b', 'Ele vai ficar bem. O Nicolas conhece os procedimentos de sobrevivência.'),
                              (16.4, 'gusta', 'g71', 'Ele vai ficar bem. Mas se ficar na rebeldia, iremos morrer.')):
        f = (escolhida(quem, 'i71a') if id_ == 'i71c' else None) or escolhida(quem, id_)
        if f: c.fala(f, t, quem, txt)
    c.passos(13.6, 15.0, .55, 'adryan', 'carpete', gain=-2); c.passos(14.0, 14.9, .75, 'gusta', 'carpete', gain=-3); c.cue('hit_soft', 14.95, gain=-8)
    c.passos(21.7, 22.9, 1.3, 'adryan', 'carpete', gain=-3); c.passos(21.7, 22.5, .35, 'gusta', 'carpete', gain=-4)
    c.som(OGA + 'metal_07.ogg', 22.7, ganho=-10); c.cue('range', 22.75, d=1.3, gain=-2)
    c.som(OGA + 'slam_04.ogg', 24.1, ganho=2); c.cue('estrondo', 24.1, d=.8, gain=-4)
    c.passos(24.3, 24.8, .4, 'adryan', 'carpete', gain=-5)
    for k in range(4): c.som(OGA + 'tools_02.ogg', 25.05 + k * .6, ganho=-8)
    c.som(OGA + 'machine_02.ogg', 25.1, ganho=-12); c.som(OGA + 'key_open_01.ogg', 27.4, ganho=-2)
    c.cue('respira', 27.45, d=1.0, ritmo=1.2, forte=.5)
    c.cue('click', 28.85, gain=6); c.som(SCI + 'retro_beep_03.ogg', 28.9, ganho=-4)
    for k in range(3): c.som(SCI + 'beep_02.ogg', 29.15 + k * .55, ganho=-12)
    c.som(SCI + 'teleport_02.ogg', 28.95, ganho=-6); c.som(SCI + 'loop_machine_02.ogg', 30.4, ganho=-16)
    # (os arquivos têm ~50–80 ms de silêncio antes do ataque: medido nos stems, compensado abaixo)
    # TIROS: o disparo lá fora, ABAFADO pelo aço (grave, sem estalo) + o PANG da bala na chapa (o que se ouve de dentro)
    for i, t0 in enumerate(TIROS):
        c.som(GUN + ['cz.wav', 'cz.wav', 'sks.wav'][i % 3], t0 - .05, ganho=2, filtro=_trecho(*[(.14, .8), (.14, .8), (.355, 1.0)][i % 3], 'lowpass=f=900'))   # recortado no INÍCIO medido do disparo (cz 0,14 s · sks 0,355 s)   # só o 1º disparo de cada arquivo (eles têm vários)
        c.som(PS + ['25', '26', '25'][i % 3] + '.wav', t0 - .08, ganho=4 - 2 * rng.random(), filtro=_grave(.75 + .15 * rng.random()))
        c.som(C71 + 'mechanical-sounds/clank1.wav', t0 - .04, ganho=-2, filtro=_grave(.6, 1500))
    # CHUTES: cada um mais forte — o baque surdo (explosão grave), o aço batendo e a porta CHACOALHANDO no batente
    for i, t0 in enumerate(CHUTES):
        g = -8 + 2.5 * i
        c.som(C71 + '2-high-quality-explosions/x/explosions/explodemini.wav', t0, ganho=g, filtro=_trecho(0, .9, _grave(.45, 220)))
        c.som(OGA + ['slam_06.ogg', 'slam_05.ogg', 'slam_07.ogg', 'slam_07.ogg'][i], t0, ganho=g + 2, filtro=_trecho(0, .8))
        c.som(OGA + ['metal_03.ogg', 'metal_05.ogg', 'metal_09.ogg', 'metal_12.ogg'][i], t0 + .02, ganho=g - 2, filtro=_trecho(0, .9, _grave(.7)))
        c.som(C71 + 'mechanical-sounds/rattle1.wav', t0 + .08, ganho=g - 4, filtro=_trecho(0, .7))
        c.som(C71 + 'earthquake-and-open-sesame/shake.flac', t0 + .02, ganho=g - 6, filtro=_trecho(0, .8, _grave(.6, 400)))
    # SILÊNCIO antes da katana: só o coração e a respiração (a sirene some num buraco)
    for k, t0 in enumerate((37.15, 37.7, 38.15)): c.som(C71 + 'heartbeat-single-sound/heartbeat.mp3_.flac', t0, ganho=-10 + 2 * k, filtro=_trecho(.05, .95, 'lowpass=f=400'))
    # a KATANA perfura: o aço rasgando + estrondo grave + a "aura" (magia sombria grave)
    c.som(OGA + 'metal_12.ogg', T_KAT, ganho=10); c.som(OGA + 'metal_01.ogg', T_KAT + .03, ganho=8); c.som(OGA + 'explosion.ogg', T_KAT, ganho=5)
    c.som(C71 + '2-high-quality-explosions/x/explosions/explode.wav', T_KAT, ganho=7, filtro=_grave(.5, 350))
    c.som(C71 + '3-dark-magic-spells/x/dark_magic/fout-03.flac', T_KAT + .05, ganho=-2, filtro=_grave(.6))
    c.som(PS + '30.wav', T_KAT + .05, ganho=2, filtro=_trecho(0, .5, _grave(.55)))
    c.cue('zumbido', T_KAT + .15, d=5.5, gain=2, sem_duck=1)
    c.cue('whoosh_in', T_TRAVA + .3, gain=-4); c.som(OGA + 'hit_03.ogg', T_TRAVA, ganho=-2); c.som(OGA + 'hit_01.ogg', T_CAI, ganho=2)   # o Gusta e o Adryan no chão
    c.cue('respira', T_CAI + .1, d=10, ritmo=1.6, forte=1.0)
    for k, t0 in enumerate((T_CAI + .8, T_CAI + 1.6, T_CAI + 2.5)): c.som(C71 + 'heartbeat-single-sound/heartbeat.mp3_.flac', t0, ganho=-12 - k, filtro=_trecho(.05, .95, 'lowpass=f=400'))
    # o CORTE, de pouco em pouco: cada empurrão = a lima no aço (grave, arrastada) + crepitar de faísca
    EMP = 7; DUR_E = (T_CORTE[1] - T_CORTE[0]) / EMP
    for k in range(EMP):
        t0 = T_CORTE[0] + k * DUR_E; d = DUR_E * .62
        c.som(PS + ('30' if k % 2 == 0 else '28') + '.wav', t0, ganho=2, filtro=_trecho(.1, .1 + d, _grave(.6 - .02 * k)))
        c.som(PS + '30.wav', t0 + .02, ganho=-6, filtro=_trecho(.4, .4 + d, 'highpass=f=1500'))
        c.som(C71 + 'electricity-sound-effects/electricFX.mp3', t0 + .05, ganho=-18, filtro=_trecho(2.35, 2.35 + d * .8))
    c.som(C71 + 'force-field-electric-hum/hjm-shield_hum_50.wav', T_CORTE[0] - .3, ganho=-14, filtro=_trecho(0, T_RECUA - T_CORTE[0] + 1.2, _grave(.6) + ',afade=t=in:d=1'))   # a aura da lâmina
    # RECUA: a lâmina sai devagar raspando
    c.som(PS + '28.wav', T_RECUA, ganho=-2, filtro=_trecho(0, 1.2, _grave(.5)))
    c.som(OGA + 'metal_10.ogg', T_RECUA + .05, ganho=-8)
    c.sirene(0, 51.5, ganho=-21, abafar=T_KAT, buracos=[(36.95, T_KAT)])
    c.gravar(); return c

# ═══ 68 v8 (01/12) — sons GRAVADOS nos pontos que o diretor cobrou: TIRO de verdade (não genérico), CORAÇÃO e RESPIRAÇÃO audíveis ═══
FFSL = 'material/modelos/oga/cena68/the-free-firearm-sound-library/Prepared SFX Library/'   # "The Free Firearm Sound Library" (bart/Still North Media, CC0): armas reais gravadas a 96 kHz
FS68 = 'material/modelos/freesound/cena68/'                                                   # Freesound, CC0 (lista e links em LICENCAS.txt)
def _audivel(lp=None):   # o coração (grave, 100–400 Hz) some em caixinha de celular: realça o 'tum' em 180 Hz e o estalo em 1,2 kHz
    return 'highpass=f=45,equalizer=f=180:width_type=q:w=1.2:g=6,equalizer=f=1200:width_type=q:w=1.5:g=9' + (f',lowpass=f={lp}' if lp else '')
def cena68_v8():
    """68 v8 (01/12, notas do diretor): corredor lá fora com gente descendo a escada; o Adryan fecha a porta sozinho; TIROS = rajadas REAIS de
    submetralhadora 9 mm (Carl Gustav M45, gravação de campo CC0) atrás do aço + o PANG de cada bala na chapa; CHUTES; SILÊNCIO com CORAÇÃO
    (gravação real, acelerado) e RESPIRAÇÃO (gravações reais) bem audíveis; os pés lá fora se arrastando; a KATANA a um palmo do rosto;
    o corte; a lâmina recua; escurece com o coração. Tempos = videos/68-ep1-porta (v8)."""
    TIROS = [30.0, 30.104, 30.206, 31.1, 31.206, 31.304, 32.0, 32.104, 32.204, 32.352]; CHUTES = [33.4, 34.7, 35.85, 36.8]
    T_KAT, T_TRAVA, T_CAI, T_CORTE, T_RECUA, T_FIM = 41.0, 42.0, 42.9, (43.8, 50.0), 50.8, (53.9, 54.9)
    c = Cena('68-ep1-porta', 55.5); rng = np.random.default_rng(6808)
    for t, quem, id_, txt in ((1.0, 'igor', 'i71c', 'Fecha essa porta imediatamente!'), (5.2, 'adryan', 'a71', 'Mas é o Nicolas, ele tá só!'),
                              (8.6, 'igor', 'i71b', 'Ele vai ficar bem. O Nicolas conhece os procedimentos de sobrevivência.'),
                              (16.4, 'gusta', 'g71', 'Ele vai ficar bem. Mas se ficar na rebeldia, iremos morrer.')):
        f = (escolhida(quem, 'i71a') if id_ == 'i71c' else None) or escolhida(quem, id_)
        if f: c.fala(f, t, quem, txt)
    c.passos(13.6, 15.0, .55, 'adryan', 'carpete', gain=-2); c.passos(14.0, 14.9, .75, 'gusta', 'carpete', gain=-3); c.cue('hit_soft', 14.95, gain=-8)
    # a porta: o Gusta sai de lado, o Adryan vai até a porta, espia, puxa a folha e bate
    c.passos(21.95, 22.65, .8, 'adryan', 'carpete', gain=-3); c.passos(21.7, 22.45, 1.25, 'gusta', 'carpete', gain=-5)
    c.som(FS68 + '368835_Footsteps_Down_Stairs_wav.mp3', 21.9, ganho=-9, filtro=_trecho(1.7, 4.0, 'highpass=f=120,lowpass=f=2600,aecho=0.8:0.5:45|90:0.35|0.2'))   # gente DESCENDO a escada lá fora
    c.som(OGA + 'metal_07.ogg', 23.05, ganho=-8); c.cue('range', 23.15, d=.9, gain=-2)          # a mão na borda da folha · a dobradiça
    c.som(OGA + 'slam_04.ogg', 24.1, ganho=2); c.cue('estrondo', 24.1, d=.8, gain=-4)
    c.som(FS68 + '368835_Footsteps_Down_Stairs_wav.mp3', 24.15, ganho=-17, filtro=_trecho(4.0, 6.4, 'lowpass=f=380,afade=t=out:st=1.6:d=0.8'))   # os passos continuam, abafados pelo aço
    c.passos(24.3, 24.8, .4, 'adryan', 'carpete', gain=-5)
    for k in range(4): c.som(OGA + 'tools_02.ogg', 25.05 + k * .6, ganho=-8)
    c.som(OGA + 'machine_02.ogg', 25.1, ganho=-12); c.som(OGA + 'key_open_01.ogg', 27.4, ganho=-2)
    c.som(FS68 + '554906_Male_Breath_Scared_Frozen_Loop_Stereo_wa.mp3', 27.3, ganho=-12, filtro=_trecho(0, 2.2))
    c.cue('click', 28.85, gain=6); c.som(SCI + 'retro_beep_03.ogg', 28.9, ganho=-4)
    for k in range(3): c.som(SCI + 'beep_02.ogg', 29.15 + k * .55, ganho=-12)
    c.som(SCI + 'teleport_02.ogg', 28.95, ganho=-6); c.som(SCI + 'loop_machine_02.ogg', 30.4, ganho=-16)
    # TIROS: 3 RAJADAS reais (Carl Gustav M45, G_33P) — os disparos medidos na gravação: 4,252/4,356/4,458 · 8,000/8,106/8,204 · 0,290/0,394/0,494/0,642
    # atrás do aço e no corredor de concreto: corta o agudo (2,8 kHz) e ganha as reflexões do corredor; cada bala BATE na chapa (o PANG)
    G33 = FFSL + 'Carl Gustav M45/G_33P.wav'
    for t0, (a, b) in ((30.0, (4.252, 4.95)), (31.1, (8.0, 8.7)), (32.0, (0.29, 1.15))):
        c.som(G33, t0 - .004, ganho=7, filtro=_trecho(a - .004, b, 'highpass=f=45,lowpass=f=2800,aecho=0.8:0.55:38|80:0.4|0.22'))
        c.som(G33, t0 - .004, ganho=-2, filtro=_trecho(a - .004, b, 'lowpass=f=160'))                                   # o peito do disparo (o aço vibra no grave)
    for i, t0 in enumerate(TIROS):
        c.som(PS + ['25', '26', '25'][i % 3] + '.wav', t0 - .08, ganho=1 - 2 * rng.random(), filtro=_grave(.8 + .15 * rng.random()))
        c.som(C71 + 'mechanical-sounds/clank1.wav', t0 - .04, ganho=-6, filtro=_grave(.6, 1500))
    # CHUTES: cada um mais forte
    for i, t0 in enumerate(CHUTES):
        g = -6 + 2.5 * i
        c.som(C71 + '2-high-quality-explosions/x/explosions/explodemini.wav', t0, ganho=g, filtro=_trecho(0, .9, _grave(.45, 220)))
        c.som(OGA + ['slam_06.ogg', 'slam_05.ogg', 'slam_07.ogg', 'slam_07.ogg'][i], t0, ganho=g + 2, filtro=_trecho(0, .8))
        c.som(OGA + ['metal_03.ogg', 'metal_05.ogg', 'metal_09.ogg', 'metal_12.ogg'][i], t0 + .02, ganho=g - 2, filtro=_trecho(0, .9, _grave(.7)))
        c.som(C71 + 'mechanical-sounds/rattle1.wav', t0 + .08, ganho=g - 4, filtro=_trecho(0, .7))
        c.som(C71 + 'earthquake-and-open-sesame/shake.flac', t0 + .02, ganho=g - 6, filtro=_trecho(0, .8, _grave(.6, 400)))
    # SILÊNCIO (36,95 → 41,0): a sirene some; RESPIRAÇÃO ofegante (real) → ele anda até a porta (passos lentos) → os PÉS lá fora se arrastam
    # (a sombra na fresta) → ele PRENDE a respiração → só o CORAÇÃO (real, acelerado, cada vez mais alto) → a lâmina
    c.som(FS68 + '831389_Human_Breathing_Exhausted_Panicked.mp3', 36.95, ganho=-4, filtro=_trecho(.45, 2.35, 'afade=t=out:st=1.4:d=0.5'))
    c.som(FS68 + '554307_Scared_Male_Heavy_Breathing.mp3', 38.2, ganho=-8, filtro=_trecho(15.5, 17.6, 'afade=t=in:d=0.3,afade=t=out:st=1.7:d=0.4'))
    c.som(FS68 + '554307_Scared_Male_Heavy_Breathing.mp3', 40.1, ganho=-6, filtro=_trecho(2.8, 3.15))                       # puxa o ar… e PRENDE
    c.passos(38.3, 40.3, .95, 'adryan', 'carpete', gain=-7)
    for t0, a in ((39.65, 2.55), (40.1, 2.84)):
        c.som(FS68 + '459964_Footsteps_on_concrete.mp3', t0, ganho=-6, filtro=_trecho(a, a + .35, 'lowpass=f=700,aecho=0.6:0.4:30:0.3'))   # os pés DO OUTRO LADO se arrastando
    c.som(FS68 + '455440_Real_heartbeat_sound_fastest.mp3', 36.95, ganho=-5, filtro=_trecho(10.0, 14.1, _audivel() + ',afade=t=in:d=1.2,volume=1'))
    c.som(FS68 + '455440_Real_heartbeat_sound_fastest.mp3', 40.3, ganho=-4, filtro=_trecho(14.1, 14.8, _audivel()))           # sem respiração: só o coração
    # a KATANA perfura (a um palmo do rosto): aço rasgando + estrondo + a aura · ele ARFA de susto
    c.som(OGA + 'metal_12.ogg', T_KAT, ganho=10); c.som(OGA + 'metal_01.ogg', T_KAT + .03, ganho=8); c.som(OGA + 'explosion.ogg', T_KAT, ganho=5)
    c.som(C71 + '2-high-quality-explosions/x/explosions/explode.wav', T_KAT, ganho=7, filtro=_grave(.5, 350))
    c.som(C71 + '3-dark-magic-spells/x/dark_magic/fout-03.flac', T_KAT + .05, ganho=-2, filtro=_grave(.6))
    c.som(PS + '30.wav', T_KAT + .05, ganho=2, filtro=_trecho(0, .5, _grave(.55)))
    c.som(FS68 + '831389_Human_Breathing_Exhausted_Panicked.mp3', T_KAT + .12, ganho=-2, filtro=_trecho(.5, 1.0))
    c.cue('zumbido', T_KAT + .15, d=5.5, gain=2, sem_duck=1)
    c.cue('whoosh_in', T_TRAVA + .3, gain=-4); c.som(OGA + 'hit_03.ogg', T_TRAVA, ganho=-2); c.som(OGA + 'hit_01.ogg', T_CAI, ganho=2)
    # no chão: respiração em pânico (real) e o coração
    c.som(FS68 + '831389_Human_Breathing_Exhausted_Panicked.mp3', T_CAI + .1, ganho=-5, filtro=_trecho(2.0, 9.5, 'afade=t=out:st=6.6:d=0.9'))
    c.som(FS68 + '554307_Scared_Male_Heavy_Breathing.mp3', T_CAI + 7.4, ganho=-13, filtro=_trecho(20.0, 31.0, 'afade=t=in:d=1,afade=t=out:st=10:d=1'))
    c.som(FS68 + '455440_Real_heartbeat_sound_fastest.mp3', T_CAI + .5, ganho=-6, filtro=_trecho(30.0, 35.0, _audivel() + ',afade=t=out:st=4:d=1'))
    # o CORTE, de pouco em pouco
    EMP = 7; DUR_E = (T_CORTE[1] - T_CORTE[0]) / EMP
    for k in range(EMP):
        t0 = T_CORTE[0] + k * DUR_E; d = DUR_E * .62
        c.som(PS + ('30' if k % 2 == 0 else '28') + '.wav', t0, ganho=2, filtro=_trecho(.1, .1 + d, _grave(.6 - .02 * k)))
        c.som(PS + '30.wav', t0 + .02, ganho=-6, filtro=_trecho(.4, .4 + d, 'highpass=f=1500'))
        c.som(C71 + 'electricity-sound-effects/electricFX.mp3', t0 + .05, ganho=-18, filtro=_trecho(2.35, 2.35 + d * .8))
    c.som(C71 + 'force-field-electric-hum/hjm-shield_hum_50.wav', T_CORTE[0] - .3, ganho=-14, filtro=_trecho(0, T_RECUA - T_CORTE[0] + 1.2, _grave(.6) + ',afade=t=in:d=1'))
    c.som(PS + '28.wav', T_RECUA, ganho=-2, filtro=_trecho(0, 1.2, _grave(.5)))
    c.som(OGA + 'metal_10.ogg', T_RECUA + .05, ganho=-8)
    # o fim: a luz pela fenda… escurece, só o coração (o ECG real, mais lento) até o preto
    c.som(FS68 + '860298_ECG_real_human_heartbeat.mp3', T_RECUA + 1.6, ganho=-4, filtro=_trecho(0, 4.9, _audivel() + ',afade=t=out:st=3.4:d=1.4'))
    c.sirene(0, T_FIM[1], ganho=-21, abafar=T_KAT, buracos=[(36.95, T_KAT)])
    c.gravar(); return c

# ═══ 69 · KESSINBURGH — CASMIRON (base dos renegados anti-caos; SEM FALAS) ═══
def cena69_v4():   # (V4, 32,5 s — preservada)
    c = Cena('69-ep1-kessinburgh', 32.5); DV = 'material/producao/minisserie/referencia/derivados/'
    c.cue('drone', 0, d=31, root=28, gain=-10); c.cue('lampada', 0, d=31, rede=60, pisca=0, gain=-14); c.som(SCI + 'loop_ambient_01.ogg', 0, ganho=-20)
    c.cue('whoosh_slow', 0, gain=-6)                                                       # corte casado do verde da 68 → a farda verde
    for k in range(11): c.cue('tick', 1.0 + k * .1, gain=-6)                               # KESSINBURGH sendo escrito
    for k in range(8): c.cue('tick', 2.2 + k * .1, gain=-8)                                # — CASMIRON
    for t in (.4, 1.4, 4.5, 7.0, 18.7, 19.2, 21.9): c.cue('paper', t, gain=-8)                # o lápis do Dod no papel
    c.cue('lamp_click', 5.5, gain=-6); c.cue('lamp_click', 22.35, gain=-6); c.cue('tick', 20.6, gain=-4)   # o botão do rádio · o dedo na tela
    for k in range(6): c.cue('ui_blip', .8 + k * 2.0, gain=-14)                            # o radar
    c.cue('radio', 0, d=6, gain=-6); c.cue('radio', 18, d=5, gain=-6)
    # o computador do Corsa: o áudio dos vídeos sai da caixinha (material de terceiros, fora do git: referencia/derivados)
    for f, t, g in (('c69_v1.wav', 7.5, -6), ('c69_v2.wav', 8.8, -6), ('c69_v3.wav', 10.0, -3)):
        if os.path.exists(DV + f): c.segs.append({'file': DV + f, 'start': t, 'dur': 8.3, 'ganho': g})
    c.cue('click', 8.8, gain=4); c.cue('click', 10.0, gain=4); c.cue('hit_soft', 11.5, gain=-6); c.cue('hit_soft', 12.4, gain=-6)   # cliques · o Corsa bate na mesa rindo
    # colheres nas latas (Zangão a cada 2,3 s, Entrada a cada 2,7 s)
    for k in range(5):
        for t0, per in ((0.4, 2.3), (1.2, 2.7)):
            t = 13.5 + t0 + k * per
            if t < 24.9: c.som(OGA + 'dishes_0%d.ogg' % (1 + k % 4), t, ganho=-16)
    for k in range(6): c.cue('tick', 15.8 + k * .5, gain=-12)                               # o relógio que o Entrada olha
    # o ALERTA
    # o ALERTA no estilo analog horror: o sinal CAI (chiado) → barras de cor + 3 'cabeçalhos de dados' → silêncio → TOM DE ATENÇÃO contínuo
    c.cue('glitch', 23.0, d=.35, gain=4, sem_duck=1); c.cue('chiado', 23.0, d=.4, gain=6)
    for k in range(3): c.cue('cabecalho', 23.45 + k * .52, d=.42, seed=7 + k, gain=2, sem_duck=1)
    c.cue('atencao', 25.15, d=6.4, gain=2, sem_duck=1); c.cue('braam', 25.15, d=4.0, root=29, gain=-4); c.cue('sub_drop', 25.15, gain=-2)
    c.som(OGA + 'metal_01.ogg', 23.55, ganho=-10)                                           # a colher bate na lata (param de comer)
    c.cue('range', 26.6, d=.7, gain=-10); c.cue('range', 27.6, d=.8, gain=-8); c.cue('range', 28.6, d=.8, gain=-9)                # cadeiras rangendo (Corsa, Dod)
    c.cue('sobe', 28.6, d=3.0, root=29, sem=3, gain=-6)
    c.gravar(); return c

# ── CENA 69 v5 (30/11): a MESMA tabela de tempo da cena (videos/69-ep1-kessinburgh/index.html, KN): s = tempo da história, R = tempo real.
KN69 = [(0, 0), (9.5, 7.5), (14.0, 10.5), (18.5, 13.5), (26.0, 18.5), (31.5, 22.4), (33.0, 23.0), (34.6, 24.0), (35.9, 25.15), (39.6, 26.6), (45.0, 29.6), (49.0, 31.6), (50.0, 32.5)]
def R69(s):
    for (r0, s0), (r1, s1) in zip(KN69, KN69[1:]):
        if s <= s1: return r0 + (r1 - r0) * (s - s0) / (s1 - s0)
    return KN69[-1][0]
def cena69():
    c = Cena('69-ep1-kessinburgh', 50.0); DV = 'material/producao/minisserie/referencia/derivados/'; R = R69; FIM = 49.0
    c.cue('drone', 0, d=FIM, root=28, gain=-10); c.cue('lampada', 0, d=FIM, rede=60, pisca=0, gain=-14)
    k = 0.0
    while k < FIM - .5: c.som(SCI + 'loop_ambient_01.ogg', k, ganho=-20); k += 6.22                  # v5: o loop (6,2 s) EMENDADO até o fim (na v4 sumia aos 6 s)
    c.cue('whoosh_slow', 0, gain=-6)
    for k in range(11): c.cue('tick', R(1.0 + k * .1), gain=-6)                                       # KESSINBURGH sendo escrito (letra a letra, no quadro da letra)
    for k in range(8): c.cue('tick', R(2.2 + k * .1), gain=-8)                                        # — CASMIRON
    for t in (.4, 1.4, 4.5, 7.0, 18.7, 19.3): c.cue('paper', R(t), gain=-8)                           # o lápis do Dod no papel
    c.cue('lamp_click', R(5.5), gain=-6); c.cue('lamp_click', R(22.35), gain=-6); c.cue('tick', R(20.6), gain=-4)   # o botão do rádio · o dedo na tela
    t = 1.0
    while t < R(23.0) - .5: c.cue('ui_blip', t, gain=-14); t += 2.6                                     # o radar
    c.cue('radio', 0, d=R(6.0), gain=-6); c.cue('radio', R(18.0), d=R(23.0) - R(18.0), gain=-6)
    # o computador do Corsa: o áudio de cada vídeo vai SÓ até o clique (na v4 vazava 0,55 s e 0,35 s por cima do vídeo seguinte)
    TR1, TR2, TR3 = R(7.5), R(8.8), R(10.0)
    import subprocess
    for nome, src, ss, du in (('c69v5_v1.wav', 'corsa_v1.wav', 1.0, TR2 - TR1), ('c69v5_v2.wav', 'corsa_v2.wav', 0.0, TR3 - TR2)):
        if os.path.exists(DV + src):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', '%.3f' % du, '-i', DV + src, '-af', 'afade=t=out:st=%.3f:d=0.04' % (du - .04), '-ar', '48000', '-ac', '1', DV + nome], check=True)
    for f, t, g in (('c69v5_v1.wav', TR1, -6), ('c69v5_v2.wav', TR2, -6), ('c69_v3.wav', TR3, -3)):
        if os.path.exists(DV + f): c.segs.append({'file': DV + f, 'start': round(t, 3), 'dur': 8.3, 'ganho': g})
    c.cue('click', TR2, gain=4); c.cue('click', TR3, gain=4)
    c.cue('hit_soft', R(11.52), gain=-6); c.cue('hit_soft', R(12.42), gain=-6); c.cue('hit_soft', R(13.05), gain=-6)   # o Corsa bate na coxa rindo (3×)
    # o ENTRADA: o talher no prato a cada colherada (fase .45, 1 volta / 2,7 s da história: encosta no prato em ciclo ≈ .84)
    for n in range(40):
        s0 = (n + .84 - .45) * 2.7
        if 13.5 < s0 < 18.5 and not (14.65 < s0 < 16.4): c.som(OGA + 'dishes_0%d.ogg' % (1 + n % 4), R(s0), ganho=-17)
    c.cue('hit_soft', R(16.15), gain=-16)                                                               # a caneca volta pra mesa
    t = R(16.4)
    while t < R(17.6): c.cue('tick', t, gain=-12); t += 1.0                                             # o relógio da parede (1 tique por segundo, real)
    # o ALERTA (analog horror): o sinal CAI (chiado) → barras + 3 'cabeçalhos' → TOM DE ATENÇÃO contínuo até o corte
    c.cue('glitch', R(23.0), d=.56, gain=4, sem_duck=1); c.cue('chiado', R(23.0), d=.64, gain=6)
    for k in range(3): c.cue('cabecalho', R(23.45 + k * .52), d=.45, seed=7 + k, gain=2, sem_duck=1)
    c.cue('atencao', R(25.15), d=R(31.55) - R(25.15), gain=2, sem_duck=1); c.cue('braam', R(25.15), d=6.0, root=29, gain=-4); c.cue('sub_drop', R(25.15), gain=-2)
    c.som(OGA + 'metal_01.ogg', R(23.55), ganho=-10)                                                    # o talher cai no prato (param de comer)
    c.cue('range', R(26.6), d=1.2, gain=-10); c.cue('range', R(27.6), d=1.3, gain=-8); c.cue('range', R(28.6), d=1.3, gain=-9)   # cadeiras: Zangão/Entrada, Corsa, Dod
    c.cue('sobe', R(28.6), d=R(31.6) - R(28.6), root=29, sem=3, gain=-6)
    c.gravar(); return c

# ═══ 70 · A BASE DO DOM ═══ (vozes: Oliveira = Cadu · Luan = Faber · Dom = voz pública + tools/vilao.sh; escolhidas em audio/voz/ep1/ESCOLHIDAS.txt)
# as falas em sequência com as PAUSAS DE ATUAÇÃO do roteiro; a cena (videos/70-ep1-base-dom) lê os tempos daqui (material/voz-ep1.json, plano '70')
ORDEM70 = [('oliveira', 'o701', 'Casmiron City? Sério?', .55), ('luan', 'l701', 'Não esperava que o Igor iria se esconder justo nesta cidade que ele odiava tanto.', 1.6),
    ('oliveira', 'o702', 'Então quer dizer que o Igor tem apoio da máfia casmirenha? Eles não se odiavam? Por que a máfia permitiu ele estar nesta cidade?', 1.8),
    ('dom', 'd701', 'Vocês já tiveram contato com o Igor. Eu esperava que vocês soubessem que ele faz de tudo em prol dos seus objetivos.', .35),
    ('dom', 'd702', 'Entenda: se for pra se aliar a um satanás, ele se alia. Pra ele não existem limites éticos.', .8),
    ('luan', 'l702', 'Dom, já que sabemos a localidade, podemos matar ele, né? Eu e o Oliveira podemos ir agora pra Casmiron City.', .5),
    ('dom', 'd703', 'Não, não, não, não. Eu não quero que matem o Igor. Ele precisa ser capturado vivo.', .55),
    ('oliveira', 'o703', 'Mas, senhor Dom, por que insiste em deixar o Igor vivo? Sabe que isso é arriscado!', 1.4),
    ('dom', 'd704', 'Eu preciso que ele esteja errado... e ele está errado.', .9),
    ('oliveira', 'o704', 'Então... podemos ir agora?', .6), ('dom', 'd705', 'Não. Já chamei certas pessoas para esta operação.', .5),
    ('luan', 'l703', 'Quem?', 0)]
def arq70(quem, id_):
    f = escolhida(quem, id_)
    if not f: return f
    c = f.replace('.wav', '-corte.wav')                                                  # o SILÊNCIO do fim sai (a d703 tinha 5,4 s mudos: virava pausa artificial na cena)
    if not os.path.exists(c) or os.path.getmtime(c) < os.path.getmtime(f):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f, '-af', 'areverse,silenceremove=start_periods=1:start_threshold=-36dB:start_silence=0.25,areverse', c], check=True)
    f = c
    if quem != 'dom': return f
    v = f.replace('.wav', '-vilao.wav')
    if not os.path.exists(v) or os.path.getmtime(v) < os.path.getmtime(f): subprocess.run(['bash', 'tools/vilao.sh', f, v], check=True, capture_output=True)
    return v
def cena70():
    t = 5.2; plano = []
    for quem, id_, txt, pausa in ORDEM70:
        f = arq70(quem, id_)
        if not f: print('  (falta a fala', id_, ')'); continue
        sr, v = wavfile.read(f); d = len(v) / sr; plano.append((f, t, quem, txt, d, id_)); t += d + pausa
    fim = plano[-1][1] + plano[-1][4]; preto = fim + .55; dur = math.ceil((preto + .9) * 10) / 10
    c = Cena('70-ep1-base-dom', dur)
    for f, t0, quem, txt, d, _ in plano: c.fala(f, t0, quem, txt)
    c.cue('drone', 0, d=preto, root=26, gain=-12); c.cue('zumbido', 0, d=preto, gain=-22); c.cue('whoosh_slow', .1, gain=-8)
    for k in range(1, 5): c.cue('tick', .8 + k * .125, gain=-6)                                          # BASE
    for k in range(1, 12): c.cue('tick', 1.5 + k / 11, gain=-8)                                          # — LOCAL: ????
    k = 2.0
    while k < preto - 1: c.cue('ui_blip', k, gain=-18); k += 3.1                                          # o telão (sinal travado)
    T = {id_: (t0, d) for (f, t0, quem, txt, d, id_) in plano}
    def ini(i): return T[i][0]
    def fim_(i): return T[i][0] + T[i][1]
    # v2 (sala de guerra): os dois VIRAM pro Dom (m_turn_180: passos ~0,4/0,8/1,2/1,6 s depois do início do giro) — o Oliveira pesado, a armadura tilinta
    vira = fim_('o702') + .15
    for k, dt in enumerate((.4, .8, 1.2, 1.6)):
        c._seed += 1; c.cue('pisada', vira + dt, sup='concreto', peso=1.3, seed=c._seed, gain=-8 + OFF['concreto'], pan=-.25)
        c._seed += 1; c.cue('pisada', vira + .25 + dt, sup='concreto', peso=.95, seed=c._seed, gain=-10 + OFF['concreto'], pan=.25)
    for dt in (.45, 1.25): c.som(OGA + 'metal_0%d.ogg' % (1 + int(dt * 10) % 3), vira + dt, ganho=-22)
    c.cue('zumbido', 0, d=preto, gain=-26)                                                               # a parede de monitores do Dom
    c.cue('braam', ini('d702') + 1.4, d=3.2, root=29, gain=-12)                                           # "...se aliar a um satanás"
    c.cue('sub_drop', ini('d705'), gain=-12); c.cue('boom', preto, gain=-8)                               # "já chamei certas pessoas" · o corte seco pro preto
    c.gravar(); return c

EXP = 'material/modelos/oga/explosions_1/'                                                   # explosões (OpenGameArt, "Unnamed" Viktor Hahn, CC BY-SA 3.0 — CRÉDITO nos créditos finais)
def cena71():
    """71 · a casa do Phantom — FIM DO EPISÓDIO 1. Tempos = videos/71-ep1-casa-phantom (T_ABRE 3,2 · T_BALANCA 18,2 · T_EXPLODE 20,6 · T_DOM 26 · T_FALA 27,6 · T_PRETO 33,6 · T_FIM 34,4)."""
    T_ABRE, T_BAL, T_EX, T_DOM, T_FALA, T_PRETO, T_FIM = 3.2, 18.2, 20.6, 26.0, 27.6, 33.6, 34.4
    c = Cena('71-ep1-casa-phantom', 40.0)
    for k in range(len('4 HORAS ANTES')):                                                    # o letreiro batido à máquina (0,6 → 1,7 s)
        if '4 HORAS ANTES'[k] != ' ': c.cue('key', .6 + 1.1 * k / 13, gain=-10)
    c.cue('carriage', 1.85, gain=-12)
    # A CASA (quente, calma): grilos lá fora, o relógio, o rádio baixinho, o zumbido da luminária
    c.cue('grilos', T_ABRE, d=T_EX - T_ABRE + .1, gain=-28)
    c.cue('radio', T_ABRE, d=T_EX - T_ABRE, gain=-36)
    c.cue('lampada', T_ABRE, d=T_EX - T_ABRE, rede=60, pisca=0, gain=-30)
    k = T_ABRE + .3
    while k < T_EX: c.cue('tick', k, gain=-14); k += 1.0                                      # o relógio de parede
    for t0 in (5.1, 11.4, 16.9): c.cue('range', t0, d=.9, gain=-25)                           # a cadeira em duas pernas, rangendo baixinho
    for t0 in (9.9, 12.0, 14.5): c.som(OGA + 'paper_0%d.ogg' % (1 + int(t0) % 4), t0, ganho=-24)   # mexe no porta-retrato, coça o queixo
    c.cue('range', T_BAL + .2, d=1.4, gain=-15)                                               # QUASE CAI: rangido forte
    # A PAREDE EXPLODE
    c.som(EXP + 'explosion04.wav', T_EX - .02, ganho=-2)
    c.cue('estrondo', T_EX, d=1.4, gain=-4); c.cue('boom', T_EX, gain=-6); c.cue('sub_drop', T_EX + .05, gain=-8)
    c.som(OGA + 'wooden_01.ogg', T_EX + .2, ganho=-10)                                        # a cadeira bate no chão
    rng = np.random.default_rng(711)
    for k in range(16):                                                                       # tijolos caindo e quicando no assoalho
        t0 = T_EX + .45 + 1.6 * rng.random() ** 1.6; c.som(OGA + 'hit_0%d.ogg' % (1 + k % 4), t0, ganho=-17 - 9 * rng.random())
    c.som(OGA + 'glass_02.ogg', T_EX + .5, ganho=-18)                                         # o vidro do quadro que cai
    c.som(OGA + 'slam_03.ogg', T_EX + .75, ganho=-16)
    c.cue('zumbido', T_EX + .25, d=5.0, gain=-21)                                             # zumbido no ouvido
    for k in range(6): c.som(OGA + 'hit_0%d.ogg' % (1 + k % 4), T_EX + 2.6 + k * .55 + .3 * rng.random(), ganho=-27)   # entulho assentando
    c.cue('drone', T_EX + 1.2, d=T_PRETO - T_EX - 1.0, root=26, gain=-15)                    # o frio que entra pelo buraco
    c.cue('grilos', T_EX + 3.5, d=T_PRETO - T_EX - 3.5, gain=-34)                             # o quintal de novo, distante
    # O DOM
    c.cue('whoosh_slow', T_DOM - .6, gain=-14); c.cue('hit_soft', T_DOM + .6, gain=-14)       # a silhueta na poeira · os olhos acendem
    f = arq70('dom', 'd711')
    if f: c.fala(f, T_FALA, 'dom', 'Phantom... podemos conversar?')
    else: print('  (falta a fala d711)')
    c.cue('braam', T_PRETO - .05, d=4.0, root=26, gain=-9); c.cue('boom', T_PRETO, gain=-7)   # o corte seco pro preto
    c.cue('sub_drop', T_FIM, gain=-12)
    c.gravar(); return c

def cena71_v2():
    """71 v2 · a casa do Phantom — FIM DO EP1, versão "mais épica" (01/12). Tempos = videos/71-ep1-casa-phantom (v2):
    T_ABRE 3,2 · T_TREME 19 · T_BALANCA 23,3 · T_EXPLODE 25 · T_DOM 31 · T_GIRA 35,3 · T_FALA 38,2 · T_FREEZE 45 · T_PRETO 48,6 · T_FIM 49,2."""
    T_ABRE, T_TREME, T_BAL, T_EX, T_DOM, T_GIRA, T_FALA, T_FRZ, T_PRETO, T_FIM = 3.2, 19.0, 23.3, 25.0, 31.0, 35.3, 38.2, 45.0, 48.6, 49.2
    c = Cena('71-ep1-casa-phantom', 54.0); rng = np.random.default_rng(712)
    for k in range(len('4 HORAS ANTES')):
        if '4 HORAS ANTES'[k] != ' ': c.cue('key', .6 + 1.1 * k / 13, gain=-10)
    c.cue('carriage', 1.85, gain=-12)
    # A CASA (quente): grilos, rádio baixinho, a luminária, o RELÓGIO DE PÊNDULO — que PARA quando o suspense começa
    c.cue('grilos', T_ABRE, d=T_TREME - T_ABRE + .3, gain=-28); c.cue('radio', T_ABRE, d=T_TREME - T_ABRE, gain=-36)
    c.cue('lampada', T_ABRE, d=T_EX - T_ABRE, rede=60, pisca=0, gain=-30)
    k = T_ABRE + .3
    while k < T_TREME: c.cue('tick', k, gain=-13); k += 1.0
    for t0 in (5.1, 11.4, 16.9): c.cue('range', t0, d=.9, gain=-26)                                # a cadeira de rodinhas rangendo baixinho
    for t0 in (10.8, 13.0, 16.4): c.som(OGA + 'paper_0%d.ogg' % (1 + int(t0) % 4), t0, ganho=-24)
    # SUSPENSE: o ronco que sobe, a caneca tilintando, o coração, a luminária falhando, as letras ゴゴゴ (rufar grave)
    c.cue('sobe', T_TREME, d=T_EX - T_TREME - .35, root=24, sem=7, gain=-12)
    c.cue('drone', T_TREME + .5, d=T_EX - T_TREME - .85, root=22, gain=-16)
    k = T_TREME + .2
    while k < 20.9: c.cue('click', k, gain=-22 - 6 * rng.random()); k += .07 + .05 * rng.random()   # a caneca vibrando no tampo
    for k, t0 in enumerate((20.2, 21.0, 21.7, 22.3, 22.8, 23.25, 23.65, 24.0, 24.3, 24.55)): c.cue('heart', t0, gain=-14 + k * .5)
    for t0 in np.arange(19.0, T_EX, 1 / 7.3):
        if int(t0 * 7.3) % 5 == 0 and t0 > 20.1: c.cue('lamp_click', t0, gain=-24)               # a luminária falha (mesmo ritmo do pisca do vídeo)
    for g0 in (21.6, 23.2, T_DOM + 1.4, T_GIRA + 1.2, T_FALA - .4, 41.7):
        for i in range(6): c.cue('tom', g0 + i * .14, f=52 + 3 * i, gain=-17 - i)                   # ゴ ゴ ゴ…
    c.cue('range', T_BAL + .2, d=1.4, gain=-15)                                                    # quase cai
    c.cue('reverse', T_EX - 1.05, d=1.0, gain=-10)                                                 # o ar sendo puxado… e
    # A PAREDE EXPLODE
    c.som(EXP + 'explosion04.wav', T_EX - .02, ganho=-1); c.som(EXP + 'explosion07.wav', T_EX + .12, ganho=-6)
    c.cue('estrondo', T_EX, d=1.6, gain=-3); c.cue('boom', T_EX, gain=-5); c.cue('sub_drop', T_EX + .05, gain=-7)
    c.som(OGA + 'wooden_01.ogg', T_EX + .2, ganho=-10)
    for k in range(18):
        t0 = T_EX + .45 + 1.7 * rng.random() ** 1.6; c.som(OGA + 'hit_0%d.ogg' % (1 + k % 4), t0, ganho=-16 - 9 * rng.random())
    c.som(OGA + 'glass_02.ogg', T_EX + .5, ganho=-17); c.som(OGA + 'slam_03.ogg', T_EX + .75, ganho=-15)
    c.cue('zumbido', T_EX + .25, d=5.0, gain=-20)
    for k in range(6): c.som(OGA + 'hit_0%d.ogg' % (1 + k % 4), T_EX + 2.6 + k * .55 + .3 * rng.random(), ganho=-27)
    # O PODER DELE CHEGANDO: estalos elétricos na fumaça, o ronco que sobe
    for t0 in np.arange(T_EX + 2.6, T_DOM, .45): c.cue('zap', t0 + .2 * rng.random(), gain=-24 + 8 * (t0 - T_EX - 2.6) / 3.4)
    c.cue('sobe', T_EX + 2.5, d=T_DOM - T_EX - 2.5, root=26, sem=12, gain=-10)
    # O SURTO: o Dom aparece flutuando
    c.cue('whoosh_in', T_DOM - .3, gain=-6); c.cue('braam', T_DOM, d=4.5, root=24, gain=-4); c.cue('taiko', T_DOM, gain=-4); c.cue('boom', T_DOM, gain=-6)
    c.cue('sub_drop', T_DOM + .05, gain=-6); c.cue('impact', T_DOM, gain=-8)
    c.som(OGA + 'weird_02.ogg', T_DOM + .3, ganho=-16)                                              # o entulho subindo do chão
    c.cue('hit_soft', T_DOM + .8, gain=-10); c.cue('zap', T_DOM + .82, gain=-12)                   # os olhos acendem
    c.cue('drone', T_DOM + .5, d=T_FRZ - T_DOM - .5, root=24, gain=-13)                            # a aura (o zumbido grave do poder)
    for t0 in np.arange(T_DOM + 1.2, T_FRZ, .9): c.cue('zap', t0 + .3 * rng.random(), gain=-26)
    c.cue('range', T_GIRA, d=2.3, gain=-18)                                                        # a cadeira GIRA pro Dom
    f = arq70('dom', 'd711')
    if f: c.fala(f, T_FALA, 'dom', 'Phantom... podemos conversar?')
    else: print('  (falta a fala d711)')
    # TO BE CONTINUED: o quadro congela (fita parando), a seta entra
    c.cue('tape_stop', T_FRZ - .05, gain=-8); c.cue('cut', T_FRZ, gain=-8); c.cue('swoosh', T_FRZ + .15, gain=-10)
    c.cue('braam', T_FRZ + .55, d=3.6, root=26, gain=-12)
    c.cue('boom', T_PRETO, gain=-7); c.cue('sub_drop', T_FIM, gain=-12)
    c.gravar(); return c

C71 = 'material/modelos/oga/cena71/'   # GRAVAÇÕES reais baixadas do OpenGameArt pra cena 71 v3 (licenças em cada pasta: LICENCA.txt; créditos CC-BY no ASSETS.md)
def cena71_v3(armas=False):
    """71 v3 (01/12, diretor: "esses sons parecem de IA — pega da internet algo que impacte"): SÓ GRAVAÇÕES (nada sintetizado), mesmos tempos da v2."""
    T_ABRE, T_TREME, T_BAL, T_EX, T_DOM, T_GIRA, T_FALA, T_FRZ, T_PRETO, T_FIM = 3.2, 19.0, 23.3, 25.0, 31.0, 35.3, 38.2, 45.0, 48.6, 49.2
    c = Cena('71-ep1-casa-phantom', 54.0); rng = np.random.default_rng(713)
    BFH = C71 + '75-cc0-breaking-falling-hit-sfx/x/bfh1_'
    def trecho(a, b, extra=''):                                   # pedaço [a, b] de um arquivo, com rampas pra não estalar
        return f'atrim=start={a}:end={b},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0, b - a - .06)}:d=0.06' + (',' + extra if extra else '')
    def grave(k, lp=None):                                        # abaixa o tom (k < 1): a mesma gravação, mais pesada
        return f'aresample=48000,asetrate={int(48000 * k)},aresample=48000' + (f',lowpass=f={lp}' if lp else '')
    # 4 HORAS ANTES: a máquina de escrever (teclas gravadas, sorteadas)
    for k in range(len('4 HORAS ANTES')):
        if '4 HORAS ANTES'[k] != ' ': c.som(C71 + 'typewriter-sounds/typewriter%d.wav' % (1 + int(rng.random() * 4)), .6 + 1.1 * k / 13, ganho=-8, filtro='atrim=end=0.25,afade=t=out:st=0.18:d=0.07')
    c.som(C71 + 'typewriter-sounds/typewriter5.wav', 1.85, ganho=-8)
    # A CASA: grilos lá fora (CC0), o RELÓGIO de pêndulo (christoph, CC-BY 3.0) — que PARA quando o suspense começa
    c.som(C71 + 'crickets-ambient-noise-loopable/crickets-oneloop.mp3', T_ABRE, ganho=-20, filtro=f'atrim=end={T_TREME - T_ABRE + .4},afade=t=in:d=1.5,afade=t=out:st={T_TREME - T_ABRE - .2}:d=0.6')
    c.som(C71 + 'clock-ticking/clock.ogg', T_ABRE - .5, ganho=-2, filtro=f'atrim=end={T_TREME - T_ABRE + .45},afade=t=out:st={T_TREME - T_ABRE + .35}:d=0.08')
    for t0 in (5.1, 11.4, 16.9): c.som(C71 + 'office-chair-roll-sfx-sound-effect/Office Chair Roll Sfx.wav', t0, ganho=-20, filtro=trecho(.55, 1.4))   # a cadeira de rodinhas
    for t0 in (10.8, 13.0, 16.4): c.som(OGA + 'paper_0%d.ogg' % (1 + int(t0) % 4), t0, ganho=-22)
    # SUSPENSE: o RONCO que sobe (gravação de rumble, mais grave), a caneca tilintando, o CORAÇÃO acelerando, a luminária estalando
    c.som(C71 + 'background-rumble-noise/background_ambience.wav', T_TREME, ganho=-20, filtro=trecho(.5, .5 + T_EX - T_TREME - .3, grave(.7, 900) + f',afade=t=in:d={T_EX - T_TREME - .6}:curve=exp'))
    c.som(C71 + 'rumble-fx/rumble.wav', T_TREME + .5, ganho=-15, filtro=trecho(1, 1 + T_EX - T_TREME - .8, 'afade=t=in:d=4'))
    k = T_TREME + .2
    while k < 20.9: c.som(BFH + 'glass_hit_0%d.ogg' % (1 + int(rng.random() * 2)), k, ganho=-30 - 6 * rng.random(), filtro='atrim=end=0.08,afade=t=out:st=0.05:d=0.03'); k += .08 + .06 * rng.random()
    for k, t0 in enumerate((20.2, 21.0, 21.7, 22.3, 22.8, 23.25, 23.65, 24.0, 24.3, 24.55)):
        c.som(C71 + 'heartbeat-single-sound/heartbeat.mp3_.flac', t0, ganho=-17 + k * .7, filtro=trecho(.05, .95, 'lowpass=f=400'))
    for t0 in np.arange(19.0, T_EX, 1 / 7.3):
        if int(t0 * 7.3) % 5 == 0 and t0 > 20.1: c.som(C71 + 'electricity-sound-effects/electricFX.mp3', t0, ganho=-24, filtro=trecho(.95, 1.12))
    for g0 in (21.6, 23.2, T_DOM + 1.4, T_GIRA + 1.2, T_FALA - .4, 41.7):                           # ゴゴゴ: um tremor de terra grave a cada rastro de letras
        c.som(C71 + 'earthquake-and-open-sesame/shake.flac', g0, ganho=-20 if g0 < T_EX else -14, filtro=trecho(0, 1.2, grave(.75, 500)))
    c.som(C71 + 'office-chair-roll-sfx-sound-effect/Office Chair Roll Sfx.wav', T_BAL + .2, ganho=-12, filtro=trecho(.55, 2.2))   # quase cai
    c.som(C71 + '2-high-quality-explosions/x/explosions/explode.wav', T_EX - 1.05, ganho=-10, filtro='areverse,' + trecho(.6, 1.65))   # o ar sugado (a explosão AO CONTRÁRIO)
    # A PAREDE EXPLODE: duas explosões gravadas em camadas + a mesma mais grave (peso), entulho de verdade
    c.som(EXP + 'explosion04.wav', T_EX + .035, ganho=5); c.som(C71 + '2-high-quality-explosions/x/explosions/explode.wav', T_EX + .04, ganho=4)   # v5: medido no MP4 — o clarão aparece no quadro 751 (25,033 s); antes o som vinha 53 ms ADIANTADO
    c.som(C71 + '2-high-quality-explosions/x/explosions/explode.wav', T_EX + .05, ganho=5, filtro=grave(.55, 300))
    c.som(BFH + 'wood_breaking_0%d.ogg' % 1, T_EX + .15, ganho=-8); c.som(BFH + 'rock_breaking_01.ogg', T_EX + .1, ganho=-6)
    for k in range(20):
        t0 = T_EX + .4 + 1.8 * rng.random() ** 1.6; c.som(BFH + ['rock_falling_0%d', 'wood_falling_0%d', 'rock_hit_01'][k % 3].replace('%d', str(1 + k % 2)) + '.ogg' if k % 3 != 2 else BFH + 'rock_hit_01.ogg', t0, ganho=-12 - 9 * rng.random())
    c.som(BFH + 'glass_breaking_03.ogg', T_EX + .5, ganho=-12); c.som(BFH + 'wood_hit_02.ogg', T_EX + .22, ganho=-10)   # o vidro do quadro · a cadeira bate
    c.som(BFH + 'glass_falling_02.ogg', T_EX + .69, ganho=-16)                                                         # o porta-retrato cai no chão
    for k in range(7): c.som(BFH + 'rock_falling_0%d.ogg' % (3 + k % 6), T_EX + 2.4 + k * .5 + .3 * rng.random(), ganho=-24)
    # O PODER CHEGANDO: estalos elétricos de verdade na fumaça, o ronco subindo
    segs = [(2.35, 3.0), (4.7, 5.3), (6.75, 7.4), (7.85, 8.5), (11.25, 11.9), (3.2, 3.8), (5.6, 6.2)]
    for i, t0 in enumerate(np.arange(T_EX + 2.6, T_DOM, .55)):
        a, b = segs[i % len(segs)]; c.som(C71 + 'electricity-sound-effects/electricFX.mp3', t0, ganho=-20 + 8 * (t0 - T_EX - 2.6) / 3.4, filtro=trecho(a, b))
    c.som(C71 + 'background-rumble-noise/background_ambience.wav', T_EX + 2.4, ganho=-6, filtro=trecho(3, 3 + T_DOM - T_EX - 2.4, grave(.6, 700) + ',afade=t=in:d=2.5:curve=exp'))
    # O SURTO: ele aparece flutuando — explosão grave + magia sombria (qubodup, CC0) mais grave + terremoto
    c.som(C71 + 'air-whoosh/whoosh2_0.wav', T_DOM - .5, ganho=4, filtro=trecho(1.2, 2.2))
    c.som(C71 + '2-high-quality-explosions/x/explosions/explode.wav', T_DOM, ganho=4, filtro=grave(.5, 400))
    c.som(C71 + '3-dark-magic-spells/x/dark_magic/fout-03.flac', T_DOM, ganho=1, filtro=grave(.7))
    c.som(C71 + 'earthquake-and-open-sesame/shake.flac', T_DOM + .05, ganho=0, filtro=grave(.8, 600))
    c.som(BFH + 'rock_falling_01.ogg', T_DOM + .4, ganho=-12, filtro='areverse'); c.som(BFH + 'rock_falling_03.ogg', T_DOM + .7, ganho=-14, filtro='areverse')   # o entulho SUBINDO (queda ao contrário)
    c.som(C71 + 'wooden-debris/Moving Wood.wav', T_DOM + .6, ganho=-10, filtro=grave(.8))
    c.som(C71 + '3-dark-magic-spells/x/dark_magic/fout-02.flac', T_DOM + .8, ganho=-4)                                 # os olhos acendem
    hum = T_FRZ - T_DOM - .5                                                                                                # a AURA: o zumbido do campo de força, mais grave (Varkalandar, CC-BY)
    for k in range(int(hum // 9.5) + 1):
        d = min(9.9, hum - k * 9.5)
        if d > .3: c.som(C71 + 'force-field-electric-hum/hjm-shield_hum_50.wav', T_DOM + .5 + k * 9.5, ganho=-14, filtro=trecho(0, d, grave(.75)) + (',afade=t=in:d=1' if k == 0 else ''))
    for i, t0 in enumerate(np.arange(T_DOM + 1.2, T_FRZ, 1.1)):
        a, b = segs[(i + 3) % len(segs)]; c.som(C71 + 'electricity-sound-effects/electricFX.mp3', t0 + .3 * rng.random(), ganho=-24, filtro=trecho(a, b))
    c.som(C71 + 'office-chair-roll-sfx-sound-effect/Office Chair Roll Sfx.wav', T_GIRA, ganho=-10, filtro=trecho(.55, 2.3, 'atempo=0.8'))   # a cadeira GIRA
    f = arq70('dom', 'd711')
    if f: c.fala(f, T_FALA, 'dom', 'Phantom... podemos conversar?')
    else: print('  (falta a fala d711)')
    # TO BE CONTINUED: o quadro congela num golpe seco; a seta entra com o vento
    c.som(C71 + '2-high-quality-explosions/x/explosions/explodemini.wav', T_FRZ, ganho=-4, filtro=trecho(0, .5, grave(.6, 500)))
    c.som(C71 + 'air-whoosh/whoosh2_0.wav', T_FRZ + .1, ganho=6, filtro=trecho(1.4, 2.0))
    c.som(C71 + '4-atmospheric-ghostly-loops/x/atmosmoody/atmoseerie03.mp3.flac', T_FRZ + .3, ganho=-8, filtro=trecho(0, T_PRETO - T_FRZ - .3, 'afade=t=in:d=0.8'))
    c.som(C71 + '2-high-quality-explosions/x/explosions/explode.wav', T_PRETO, ganho=0, filtro=grave(.45, 300))
    c.som(C71 + 'earthquake-and-open-sesame/shake.flac', T_FIM, ganho=-12, filtro=trecho(0, 3.5, grave(.6, 300)))
    if armas:   # v4: na hora do giro ele SACA duas pistolas (vento do saque, a mão pegando) e ENGATILHA as duas apontando pro Dom (SpringySpringo, CC0)
        RG = C71 + 'gun-reload-sounds/gunreload1.wav'
        c.som(C71 + 'air-whoosh/whoosh2_0.wav', T_GIRA + .25, ganho=-2, filtro=trecho(1.5, 1.9))
        c.som(RG, T_GIRA + .58, ganho=-10, filtro=trecho(.08, .3)); c.som(RG, T_GIRA + .61, ganho=-11, filtro=trecho(.08, .3))   # v5: a mão PEGA a coronha em +0,58 s (medido no vídeo)
        c.som(RG, T_GIRA + 1.52, ganho=-3, filtro=trecho(1.2, 1.55)); c.som(RG, T_GIRA + 1.66, ganho=-4, filtro=trecho(1.2, 1.55))   # engatilha quando os braços assentam (+1,55 s)
    c.gravar(); return c
def cena71_v4(): return cena71_v3(armas=True)

CENAS = {'60': cena60, '61': cena61, '62': cena62, '63': cena63, '64': cena64, '65': cena65, '66': cena66, '67': cena67, '68': cena68_v8, '69': cena69, '70': cena70, '71': cena71_v4}   # 71: v4 (01/12: só gravações + as pistolas); cena71, _v2 e _v3 ficam no código
if __name__ == '__main__':
    pre = sys.argv[1:]; voz = json.load(open('material/voz-ep1.json')) if os.path.exists('material/voz-ep1.json') else {}
    for k, fn in CENAS.items():
        if pre and not any(k.startswith(p[:2]) for p in pre): continue
        c = fn(); voz[k] = c.voz
    json.dump(voz, open('material/voz-ep1.json', 'w'))
