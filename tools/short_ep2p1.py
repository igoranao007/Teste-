#!/usr/bin/env python3
"""Short vertical (1080x1920) do EP2 Parte 1: as treze fichas.
1) node tools/vertical.mjs tools/short_ep2p1_planos.json <pasta>   (filma as cenas em pé)
2) short_ep2p1.py <episodio.mp4> <pasta> <pasta de sons> <saida.mp4>  (som do episodio, legenda, trilha e cartela)"""
import json, os, re, subprocess, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
EP, PV, SONS, OUT = sys.argv[1:5]; W, H, FPS, SR = 1080, 1920, 30, 48000
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FT = RAIZ+'/lib/fonts/Anton-Regular.ttf'
PL = json.load(open(RAIZ+'/tools/short_ep2p1_planos.json'))
AUD = {1070.03: 1067.00, 958.08: 958.20, 1206.05: 1205.85}   # planos em que o som anda separado da imagem
C = [(p['id'], AUD.get(p['v'], p['v']), p['n'], p['v']) for p in PL]
# legendas pelo relogio do episodio (segundos do audio)
LEG = [(855.33,856.6,'DONA LOURDES'),(858.18,859.0,'JOÃO'),(859.0,859.8,'CÍCERO'),
 (860.95,861.8,'DONA RITA'),(861.8,862.75,'ANTÔNIO'),
 (911.95,913.1,'EU VIM PEGAR|O ENDEREÇO'),(913.1,914.35,'DO PESSOAL QUE FEZ|O TESTE COMIGO'),(914.35,915.7,'PRA VISITAR|AS FAMÍLIAS'),
 (915.8,917.25,'SÓ QUE TEM UMA COISA|ESQUISITA AQUI'),(917.42,918.10,'A HORA DA MORTE'),(918.10,919.5,'É A MESMA|NAS TREZE FICHAS'),
 (921.95,923.85,'NOVE E DEZESSETE|DA MANHÃ'),(924.02,925.5,'QUE HORAS|EU ACORDEI, ITTU?'),
 (927.76,929.85,'É MELHOR VOCÊ|CONVERSAR COM O IGOR'),(942.74,944.3,'QUE HORAS|EU ACORDEI?'),(946.5,948.17,'NOVE E DEZESSETE'),
 (958.25,959.9,'OS APARELHOS|COMEÇARAM A APITAR'),(959.95,961.7,'OS TREZE|AO MESMO TEMPO'),
 (965.9,967.25,'AÍ VOCÊ SENTOU|NA CAMA'),(967.25,969.2,'E ME PERGUNTOU|QUE BARULHO ERA AQUELE'),
 (973.75,976.05,'O REMÉDIO TIRA|DE QUEM TÁ PERTO'),(976.1,977.5,'E ELES TAVAM|DO SEU LADO'),(977.60,978.72,'EU DEVIA|TER FALADO'),
 (1023.3,1024.25,'ELE SABE'),(1024.25,1025.55,'ELE SABE|DOS TREZE'),(1067.05,1068.5,'ENTRA, RAPAZ'),(1068.5,1069.55,'FECHA A PORTA'),
 (1127.35,1128.25,'PRESIDENTE?'),(1128.25,1129.35,'É O IGOR'),
 (1205.95,1207.2,'E TU TAVA|DO MEU LADO'),(1207.2,1208.05,'IGOR!'),(1208.05,1209.43,'TU FICOU|OLHANDO PRO CHÃO!')]
ALTO = (855.33, 921.95)   # nestas a legenda sobe, pra nao tampar o 09:17 da ficha
CARD = 9.8; HIT, T_EP, T_DATA = .55, 3.1, 5.3   # pancada da logo, "episodio 2 parte 1", "amanha as 19:30"
ini = np.cumsum([0]+[c[2] for c in C]); FIM = int(ini[-1]); TOT = FIM+round(CARD*FPS); N = TOT*SR//FPS
em = lambda v: ini[[c[3] for c in C].index(v)]/FPS

def texto(linhas, tam=156):
    """letra grossa verde com brilho em volta e linha de varredura fina"""
    f = ImageFont.truetype(FT, tam); esp = lambda f: f.size*.045; comp = lambda f, l: f.getlength(l)+esp(f)*(len(l)-1); larg = max(comp(f, l) for l in linhas)
    if larg > W-110: f = ImageFont.truetype(FT, int(tam*(W-110)/larg))
    lh = int(f.size*1.22); h = lh*len(linhas)+180; m = Image.new('L', (W, h)); d = ImageDraw.Draw(m)
    for i, l in enumerate(linhas):
        x = (W-comp(f, l))/2
        for ch in l: d.text((x, 90+i*lh-f.size*.14), ch, font=f, fill=255); x += f.getlength(ch)+esp(f)
    g = lambda r: np.asarray(m.filter(ImageFilter.GaussianBlur(r)), np.float32)[..., None]/255
    a = np.asarray(m, np.float32)[..., None]/255; borda = np.asarray(m.filter(ImageFilter.MaxFilter(15)), np.float32)[..., None]/255
    fora = np.asarray(Image.fromarray((borda[..., 0]*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(20)), np.float32)[..., None]/255; br = np.clip(fora*1.1, 0, 1)*(1-borda); y = np.arange(h)[:, None, None]; var = np.where(y % 6 < 4, 1., .8); q = (((y-90) % lh)/lh)
    cor = np.array([110, 255, 70])*(1-q)+np.array([40, 190, 30])*q
    # pronto pra colar: fundo*mul + soma
    return ((1-.72*br)*(1-borda)).astype(np.float32), (a*var*cor+br*(1-a)*np.array([12, 120, 20])).astype(np.float32), h
def cola(fr, T, yc, k=1.):
    mul, soma, h = T; y0 = int(yc-h/2); s = fr[y0:y0+h].astype(np.float32); fr[y0:y0+h] = np.clip(s*(1-k+k*mul)+soma*k, 0, 255)

def pcm(arq, ss=None, dur=None, af=None):
    r = subprocess.run(['ffmpeg','-v','error','-nostdin',*(['-ss',f'{ss:.4f}'] if ss is not None else []),*(['-t',f'{dur:.4f}'] if dur else []),'-i',arq,'-vn',*(['-af',af] if af else []),'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2).copy()
def voz():
    P = []
    for i, (_, a, n, _) in enumerate(C):
        k = n*SR//FPS; x = pcm(EP, a, n/FPS+.05)[:k]; x = np.pad(x, ((0, k-len(x)), (0, 0))); f = int(.03*SR)
        cont = lambda p, q: abs(C[p][1]+C[p][2]/FPS-C[q][1]) < .02      # conversa que segue direto: sem emenda no som
        if i == 0 or not cont(i-1, i): x[:f] *= np.linspace(0,1,f)[:,None]
        if i == len(C)-1 or not cont(i, i+1): x[-f:] *= np.linspace(1,0,f)[:,None]
        P.append(x)
    return np.concatenate(P)
mix = np.zeros((N, 2), np.float32); v = voz(); mix[:len(v)] += v
def poe(x, t, g, fi=.01, fo=.05):
    x = x.copy(); a, b = int(fi*SR), int(fo*SR); x[:a] *= np.linspace(0,1,a)[:,None]; x[-b:] *= np.linspace(1,0,b)[:,None]; i = int(t*SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[:N-i]; mix[i:i+len(x)] += x*g/max(1e-6, np.abs(x).max())
s = lambda n: f'{SONS}/{n}.mp3'; TC = FIM/FPS; lin = np.linspace
t = np.arange(FIM*SR//FPS)/SR; cama = sum(a*np.sin(2*np.pi*f*t+.6*np.sin(.7*t*k)) for k, (f, a) in enumerate([(41.2,.5),(55,.35),(61.7,.25),(82.4,.12)], 1))*.07*(.5+.5*t/t[-1])
cama[-int(.12*SR):] *= lin(1,0,int(.12*SR)); mix[:len(cama)] += cama[:, None]
poe(pcm(s('impacto_2')), .0, .45, fo=1.5)                         # abre batendo
poe(pcm(s('impacto_1')), em(867.92), .40); poe(pcm(s('impacto_2')), em(1097.95), .6, fo=1.5); poe(pcm(s('braam_1')), em(1144.45), .55, fo=.5)
r = pcm(s('riser_2')); pico = int(np.abs(r).max(1).argmax()); poe(r[:max(pico, SR*4)], TC-max(pico, SR*4)/SR, .42, fi=1.5, fo=.04)   # sobe ate o corte
# CARTELA: meio segundo de silencio, pancada grave + braam na logo, cauda longa, segunda pancada menor na data
A = TC+HIT
for n, dt, g in [('impacto_3',0,.8),('braam_2',0,.95),('impacto_2',0,.6)]:
    x = pcm(s(n)); at = int(np.argmax(np.abs(x).max(1) > .35*np.abs(x).max())); poe(x[max(0, at-480):], A+dt, g, fo=2.)
u = np.arange(int(4.5*SR))/SR; sub = np.sin(2*np.pi*(33*u+26*(1-np.exp(-u*6))/6))*np.exp(-u*.9)*np.minimum(1, u*300); poe(np.repeat(sub[:,None],2,1).astype(np.float32), A, .6, fo=1.)
poe(pcm(s('impacto_1')), TC+T_EP, .28, fo=.6); poe(pcm(s('impacto_2')), TC+T_DATA, .5, fo=2.); poe(pcm(s('braam_3')), TC+T_DATA, .5, fo=1.)
f = int(1.3*SR); mix[-f:] *= lin(1,0,f)[:,None]
raw = OUT+'.f32'; mix.tofile(raw); IN = ['-f','f32le','-ar',str(SR),'-ac','2','-i',raw]
I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg','-hide_banner','-nostdin',*IN,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1]); print('LUFS bruto', I)
enc = subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',*IN,'-af',f'volume={-14-I:.2f}dB,alimiter=limit=0.84:attack=4:release=120:level=0',
  '-c:v','libx264','-preset','fast','-crf','22','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-ar',str(SR),'-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for i, (pid, a0, n, _) in enumerate(C):
    dec = subprocess.Popen(['ffmpeg','-v','error','-nostdin','-i',f'{PV}/{pid}.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); a1 = a0+n/FPS
    L = [(a, b, texto(q.split('|'))) for a, b, q in LEG if a < a1 and b > a0]
    for k in range(n):
        b = dec.stdout.read(W*H*3); assert len(b) == W*H*3, (pid, k); fr = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(); ta = a0+k/FPS
        for a, z, T in L:
            if a <= ta < z: cola(fr, T, (270 if a in ALTO else 1395)-14*max(0, 1-(ta-a)/.1), min(1, .45+(ta-a)/.1))
        enc.stdin.write(fr.tobytes())
    dec.wait()
LG = Image.open(RAIZ+'/material/producao/minisserie/logo_oficial_the_green_path_a_silent_war.png'); LG = LG.crop(LG.getchannel('A').getbbox())
pre = np.asarray(LG, np.float32); LG = Image.fromarray((pre[..., :3]*(pre[..., 3:]/255)).astype(np.uint8))      # ja sobre preto
e = lambda x: min(1, max(0, x))**2*(3-2*min(1, max(0, x)))
T1, T2 = texto(['EPISÓDIO 2', 'PARTE 1'], 130), texto(['AMANHÃ', 'ÀS 19:30'], 175)
for k in range(TOT-FIM):
    x = k/FPS; fr = Image.new('RGB', (W, H)); q = x-HIT
    if q >= 0:
        w = int(930*(1+.065*(1-np.exp(-q*.35))+.10*np.exp(-q*7))); h = round(w*LG.height/LG.width); g = LG.resize((w, h), Image.BILINEAR); tela = Image.new('RGB', (W, H)); tela.paste(g, ((W-w)//2, 620-h//2))
        halo = np.asarray(tela.resize((W//8, H//8)).filter(ImageFilter.GaussianBlur(7)).resize((W, H), Image.BILINEAR), np.float32); forca = .35+1.9*np.exp(-q*2.2)
        fr = np.asarray(tela, np.float32)*(1+1.2*np.exp(-q*5))+halo*forca; fr = np.clip(fr*e(q/.12), 0, 255).astype(np.uint8)
    else: fr = np.zeros((H, W, 3), np.uint8)
    if x > T_EP: cola(fr, T1, 1030+18*(1-e((x-T_EP)/1.4)), e((x-T_EP)/1.4))
    if x > T_DATA: cola(fr, T2, 1420+18*(1-e((x-T_DATA)/1.4)), e((x-T_DATA)/1.4))
    enc.stdin.write(fr.tobytes())
enc.stdin.close(); enc.wait(); os.remove(raw); print('dur', TOT/FPS, 'cartela em', TC, 'saida', enc.returncode)
