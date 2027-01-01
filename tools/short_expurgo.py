#!/usr/bin/env python3
"""Short vertical (1080x1920) do EP2 Parte 1: o Expurgo (a reuniao do Dom com a equipe, ate o Luan tocar na tela).
1) node tools/vertical.mjs tools/short_expurgo_planos.json <pasta>   (filma as cenas em pé)
2) short_expurgo.py <episodio.mp4> <pasta> <pasta de sons> <saida.mp4>  (som do episodio, legenda, trilha e cartela)"""
import json, os, re, subprocess, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
EP, PV, SONS, OUT = sys.argv[1:5]; W, H, FPS, SR = 1080, 1920, 30, 48000
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FT = RAIZ+'/lib/fonts/Anton-Regular.ttf'
PL = json.load(open(RAIZ+'/tools/short_expurgo_planos.json'))
B = 1535.1333; AUD = {PL[6]["v"]: PL[6]["v"]-.12}   # B = inicio da cena no episodio
C = [(p['id'], AUD.get(p['v'], p['v']), p['n'], p['v']) for p in PL]
# legendas pelo relogio do episodio (segundos do audio)
LEG = [(5.70,8.0,'TODAS AS ONZE|TÊM CASA EM VOLTA'),(8.0,9.98,'SENHOR, ME DÁ|UMA SEMANA'),(9.98,11.5,'E EU TIRO|ESSE POVO DE LÁ'),(11.5,12.95,'SEM DISPARAR|UM TIRO'),
 (13.74,15.5,'ELAS LIGAM|ÀS SEIS DA MANHÃ'),(15.95,18.5,'E AÍ VÃO PUXAR DE QUEM|MORA NA RUA DO LADO'),(20.9,22.4,'A PESSOA NÃO VAI|NEM SABER'),(22.4,23.5,'DO QUE MORREU'),
 (24.4,26.5,'ENTÃO A GENTE ENTRA|E QUEBRA AS MÁQUINAS'),(26.8,28.95,'É SÓ MANDAR UMA EQUIPE|PRA CADA CIDADE'),
 (50.4,51.25,'QUEBRA HOJE'),(51.3,53.1,'AMANHÃ ELES|MONTAM OUTRA'),(53.35,54.95,'EU QUERO QUE|NÃO SOBRE NADA'),
 (69.7,71.35,'EU ENTRO|NA TELEVISÃO AGORA'),(71.35,72.5,'EM TODOS|OS CANAIS'),(72.5,73.95,'E PEÇO|PRA SAÍREM'),(74.1,75.8,'A GENTE SÓ DISPARA|À MEIA-NOITE'),
 (80.05,81.7,'E SE ALGUÉM|NÃO QUISER SAIR?'),(84.25,85.05,'ELES VÃO SAIR'),(85.1,86.5,'EU VOU|PEDIR DIREITO'),
 (89.02,91.5,'EU PRECISO REGISTRAR|A OPERAÇÃO, SENHOR'),(91.9,93.3,'QUE NOME|EU COLOCO?'),(97.06,98.05,'VAI SE CHAMAR'),(98.05,99.3,'EXPURGO')]
LEG = [(a+B, b+B, q) for a, b, q in LEG]; ALTO = ()
CARD = 8.6; HIT, T_EP, T_DATA = .55, 2.7, 4.6   # pancada da logo, "episodio 2 parte 1", "amanha as 19:30"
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
gl, ch = pcm(s('estatica_1')), pcm(s('estatica_2'))   # TV falhando no comeco e no fim; no meio, so a cena
poe(gl[:int(1.25*SR)], .08, .26, fo=.25); poe(ch[int(3*SR):int(3.35*SR)], 1.62, .15, fo=.1); poe(ch[:int(.42*SR)], TC-.42, .30, fo=.01)
# CARTELA: silencio, UMA batida grave e limpa, e a cauda some sozinha. Nada toca quando os textos entram.
A = TC+HIT
u = np.arange(int(6.5*SR))/SR; ata = np.minimum(1, u*120)
nota = sum(a*np.sin(2*np.pi*73.42*h*(1+.0004*h*h)**.5*u)*np.exp(-u*(.55+.28*h)) for h, a in enumerate([1, .7, .42, .26, .15, .08], 1))*ata   # re grave, feito piano: da pra ouvir no celular
sub = np.sin(2*np.pi*(36.7*u+30*(1-np.exp(-u*10))/10))*np.exp(-u*1.1)*ata
poe(np.repeat((nota*.62+sub*.9)[:,None],2,1).astype(np.float32), A, .68, fo=2.); x = pcm(s('impacto_2'), af='lowpass=f=900'); poe(x[int(.25*SR):], A, .22, fo=2.)
f = int(1.3*SR); mix[-f:] *= lin(1,0,f)[:,None]
raw = OUT+'.f32'; mix.tofile(raw); IN = ['-f','f32le','-ar',str(SR),'-ac','2','-i',raw]
I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg','-hide_banner','-nostdin',*IN,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1]); print('LUFS bruto', I)
rg = np.random.default_rng(3)
def falha(fr, f, neve=0.):
    """TV falhando: faixas rasgadas, cor separada, linha rolando e neve"""
    o = fr.copy()
    for _ in range(int(4+16*f)):
        y = int(rg.integers(0, H)); h = int(rg.integers(8, 30+int(190*f))); o[y:y+h] = np.roll(o[y:y+h], int(rg.normal(0, 190*f)), 1)
    d = int(4+26*f); o[..., 0] = np.roll(o[..., 0], d, 1); o[..., 2] = np.roll(o[..., 2], -d, 1)
    if f > .55: o = np.roll(o, int(rg.normal(0, 420*(f-.5))), 0)
    o = o.astype(np.float32); o[::4] *= .72; o[1::4] *= .72; y = int(rg.integers(0, H-140)); o[y:y+140] = o[y:y+140]*1.25+30*f
    if neve > 0: o = o*(1-neve)+np.repeat(np.repeat(rg.random((H//4, W//6)), 4, 0), 6, 1)[..., None]*255*np.array([.82, 1, .9])*neve
    return np.clip(o, 0, 255).astype(np.uint8)
def abre(fr, x):
    """a TV liga: risco de luz, neve, imagem rasgando ate firmar"""
    if x < .05: return np.zeros_like(fr)
    if x < .18:
        o = np.zeros_like(fr); h = int(3+(x-.05)/.13*80); o[H//2-h:H//2+h] = falha(fr, 1, .9)[H//2-h:H//2+h]; o[H//2-3:H//2+3] = 255; return o
    if x < .60: return falha(fr, 1., .85-.5*(x-.18)/.42)
    if x < 1.3: return falha(fr, .85*(1.3-x)/.70+.06, .30*(1.3-x)/.70)
    return falha(fr, .55, .18) if 1.62 < x < 1.80 or 1.90 < x < 1.97 else fr
enc = subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',*IN,'-af',f'volume={-14-I:.2f}dB,alimiter=limit=0.84:attack=4:release=120:level=0',
  '-c:v','libx264','-preset','fast','-crf','22','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-ar',str(SR),'-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for i, (pid, a0, n, _) in enumerate(C):
    dec = subprocess.Popen(['ffmpeg','-v','error','-nostdin','-i',f'{PV}/{pid}.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); a1 = a0+n/FPS
    L = [(a, b, texto(q.split('|'))) for a, b, q in LEG if a < a1 and b > a0]
    for k in range(n):
        b = dec.stdout.read(W*H*3); assert len(b) == W*H*3, (pid, k); fr = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(); ta = a0+k/FPS
        for a, z, T in L:
            if a <= ta < z: cola(fr, T, (270 if a in ALTO else 1395)-14*max(0, 1-(ta-a)/.1), min(1, .45+(ta-a)/.1))
        if i == 0: fr = abre(fr, k/FPS)
        if i == len(C)-1 and n-k <= 13: q = 1-(n-k)/13; fr = falha(fr, .35+.65*q, .75*q)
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
