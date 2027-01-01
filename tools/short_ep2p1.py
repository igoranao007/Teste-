#!/usr/bin/env python3
"""Short vertical (720x1280) do EP2 Parte 1: as treze fichas.
uso: short_ep2p1.py <episodio.mp4> <saida.mp4> [--folha folha.jpg]
Recorte 360x640 dobrado 2x (pixel exato); a faixa da legenda antiga (y>640) fica de fora."""
import subprocess, sys, unicodedata, numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont, ImageFilter
EP, OUT = sys.argv[1:3]; W, H, FPS, SR = 720, 1280, 30, 48000
FT = __file__.rsplit('/', 2)[0] + '/lib/fonts/PressStart2P-Regular.ttf'
# (video, audio, duração, centro x inicial, centro x final, largura do recorte, [(inicio no audio, fim, texto)])
C = [
 (867.97, 917.35, 1.95, 620, 690, 480, [(917.42,918.10,'A HORA|DA MORTE'),(918.10,918.52,'É A MESMA'),(918.52,919.4,'NAS TREZE|FICHAS')]),
 (921.93, 921.93, 1.43, 755, 775, 480, [(921.95,922.68,'NOVE E|DEZESSETE'),(922.68,923.4,'NOVE E|DEZESSETE|DA MANHÃ')]),
 (923.40, 923.40, 2.20, 450, 430, 360, [(924.02,925.02,'QUE HORAS|EU ACORDEI'),(925.02,925.6,'ITTU?')]),
 (927.63, 927.63, 2.22, 690, 560, 360, [(927.76,928.75,'É MELHOR VOCÊ|CONVERSAR'),(928.75,929.85,'COM O IGOR')]),
 (942.70, 942.70, 1.60, 400, 380, 360, [(942.74,944.3,'QUE HORAS|EU ACORDEI?')]),
 (946.27, 946.27, 1.90, 580, 570, 360, [(946.5,948.17,'NOVE E|DEZESSETE')]),
 (951.45, 951.45, 1.90, 640, 640, 360, []),
 (958.08, 958.20, 3.42, 505, 530, 360, [(958.25,959.24,'OS APARELHOS|COMEÇARAM'),(959.24,959.95,'A APITAR'),(959.95,960.58,'OS TREZE'),(960.58,961.7,'AO MESMO|TEMPO')]),
 (965.85, 965.85, 3.35, 525, 560, 360, [(965.9,967.25,'AÍ VOCÊ SENTOU|NA CAMA'),(967.25,968.0,'E ME|PERGUNTOU'),(968.0,969.2,'QUE BARULHO|ERA AQUELE')]),
 (973.72, 973.72, 5.00, 640, 590, 360, [(973.75,974.85,'O REMÉDIO TIRA'),(974.85,976.1,'DE QUEM|TÁ PERTO'),(976.1,977.44,'E ELES TAVAM|DO SEU LADO'),(977.60,978.72,'EU DEVIA|TER FALADO')]),
 (987.45, 987.45, 1.75, 650, 650, 480, []),
 (1023.20,1023.20,2.35, 640, 640, 360, [(1023.3,1024.25,'ELE SABE'),(1024.25,1025.55,'ELE SABE|DOS TREZE')]),
 (1070.03,1067.00,2.55, 640, 645, 360, [(1067.05,1068.5,'ENTRA, RAPAZ'),(1068.5,1069.55,'FECHA|A PORTA')]),
 (1097.95,1097.95,1.65, 560, 560, 360, []),
 (1119.60,1119.60,2.10, 710, 740, 360, []),
 (1127.20,1127.20,2.15, 640, 640, 360, [(1127.35,1128.25,'PRESIDENTE?'),(1128.25,1129.35,'É O IGOR')]),
 (1144.45,1144.45,2.85, 650, 680, 360, []),
 (1206.05,1205.85,3.58, 630, 635, 360, [(1205.95,1207.2,'E TU TAVA|DO MEU LADO'),(1207.2,1208.05,'IGOR!'),(1208.05,1209.6,'TU FICOU OLHANDO|PRO CHÃO!')]),
 (1209.72,1209.72,1.25, 645, 640, 360, []),
]
CARD = 4.0
n = [round(c[2]*FPS) for c in C]; ini = np.cumsum([0]+n); TOT = int(ini[-1]) + round(CARD*FPS)

def texto(linhas, tam=44, sub=None):
    """verde de monitor velho: contorno preto, brilho em volta e linhas de varredura"""
    f = ImageFont.truetype(FT, tam); larg = max(f.getlength(l) for l in linhas)
    if larg > W-70: f = ImageFont.truetype(FT, int(tam*(W-70)/larg)); 
    lh = int(f.size*1.7); h = lh*len(linhas)+120
    m = Image.new('L', (W, h)); d = ImageDraw.Draw(m)
    px = f.size/8; MAPA = {769: ['..##', '.##.'], 770: ['.##.', '#..#'], 771: ['.#.#', '#.#.'], 768: ['##..', '.##.']}
    for i, l in enumerate(linhas):
        x = (W-f.getlength(l))/2; y0 = 60+i*lh
        for ch in l:
            nf = unicodedata.normalize('NFD', ch); ac = MAPA.get(ord(nf[1])) if len(nf) > 1 else None
            d.text((x, y0), nf[0] if ac else ch, font=f, fill=255)
            for r, lin in enumerate(ac or []):
                for c, v in enumerate(lin):
                    if v == '#': d.rectangle([x+(1.5+c)*px, y0-(2.9-r)*px, x+(2.5+c)*px-1, y0-(1.9-r)*px-1], fill=255)
            x += f.getlength(ch)
    a = np.asarray(m, np.float32)/255
    g = lambda r: np.asarray(m.filter(ImageFilter.GaussianBlur(r)), np.float32)/255
    borda = np.asarray(m.filter(ImageFilter.MaxFilter(9)), np.float32)/255
    brilho = np.clip(g(5)*.9+g(16)*1.1, 0, 1)
    y = np.arange(h)[:, None]; var = np.where(y % 4 < 2, 1., .62)
    cor = np.array([70, 255, 70], np.float32); rgb = np.zeros((h, W, 3), np.float32)
    rgb += a[..., None]*var[..., None]*(cor+np.array([70, 0, 70])*(1-(y % lh)/lh)[..., None])
    return dict(rgb=rgb, a=a, borda=borda, brilho=brilho[..., None]*np.array([20, 190, 30]), h=h)
def cola(fr, T, yc, k=1.):
    y0 = int(yc-T['h']/2); s = fr[y0:y0+T['h']].astype(np.float32)
    s = s*(1-.55*np.clip(T['brilho'][..., 1:2]/190, 0, 1)*k)
    s = s*(1-T['borda'][..., None]*k) + (T['rgb']+T['brilho']*(1-T['a'][..., None]))*k
    fr[y0:y0+T['h']] = np.clip(s, 0, 255)

def quadros(i):
    v, _, _, x0, x1, w, _ = C[i]; x0 -= w/2; x1 -= w/2; z = n[i]
    if w == 360: vf = f"crop=360:640:'{x0}+({x1-x0})*n/{z}':0,scale=720:1280:flags=neighbor"
    else:  # bilhete: mais aberto, com o proprio papel desfocado atras
        h2 = int(640*720/w)//2*2
        vf = f"split[a][b];[b]crop=360:640:{int((x0+x1)/2+w/2-180)}:0,scale=720:1280,gblur=22,eq=brightness=-.12[f];[a]crop={w}:640:'{x0}+({x1-x0})*n/{z}':0,scale=720:{h2}[c];[f][c]overlay=0:{20 if i < 2 else 100}"
    r = subprocess.run(['ffmpeg','-v','error','-nostdin','-threads','2','-ss',f'{v:.3f}','-i',EP,'-frames:v',str(z),'-vf',vf+',format=rgb24','-f','rawvideo','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, H, W, 3)
def som(i):
    r = subprocess.run(['ffmpeg','-v','error','-nostdin','-ss',f'{C[i][1]:.3f}','-t',f'{n[i]/FPS+.05}','-i',EP,'-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    a = np.frombuffer(r, np.float32).reshape(-1, 2).copy(); k = n[i]*SR//FPS; a = a[:k]
    a = np.pad(a, ((0, k-len(a)), (0, 0))); f = int(.03*SR); a[:f] *= np.linspace(0,1,f)[:,None]; a[-f:] *= np.linspace(1,0,f)[:,None]
    return a
def trilha(N):
    """cama grave que cresce + pancadas nas viradas, feita aqui"""
    t = np.arange(N)/SR; T = N/SR; rng = np.random.default_rng(7)
    g = sum(a*np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*.11*t*k)) for k,(f,a) in enumerate([(41,.5),(55.3,.35),(61.9,.25),(82.6,.12),(87.2,.1)],1))
    r = np.fft.rfft(rng.standard_normal(N)); fr = np.fft.rfftfreq(N,1/SR); r *= np.exp(-(fr/260)**2)*(fr>40); r = np.fft.irfft(r,N); r /= np.abs(r).max()
    s = (g*.10+r*.10)*(.35+.65*(t/T)**1.4)
    for i, a in ((0,.5),(13,.8),(16,.9),(len(C),1.)):
        b = int(ini[i]*SR/FPS); u = t[:min(N-b,int(2.6*SR))]
        s[b:b+len(u)] += a*.55*np.sin(2*np.pi*(34*u+22*(1-np.exp(-u*9))/3))*np.exp(-u*2.1)*np.minimum(1,u*200)
    f = int(.9*SR); s[-f:] *= np.linspace(1,0,f); s[:2400] *= np.linspace(0,1,2400)
    return np.repeat(s[:,None],2,1).astype(np.float32)

with ThreadPoolExecutor(4) as ex: A = list(ex.map(som, range(len(C))))
N = TOT*SR//FPS; voz = np.concatenate(A); mix = trilha(N); mix[:len(voz)] += voz*1.0
wav = OUT+'.f32'; mix.astype(np.float32).tofile(wav)
enc = subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-f','f32le','-ar',str(SR),'-ac','2','-i',wav,
  '-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar',str(SR),'-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
folha = []
with ThreadPoolExecutor(2) as ex:
    fila = [ex.submit(quadros, i) for i in range(2)]
    for i in range(len(C)):
        Q = fila[i].result(); fila[i] = None
        if i+2 < len(C): fila.append(ex.submit(quadros, i+2))
        assert len(Q) == n[i], (i, len(Q), n[i])
        L = [(a, b, texto(t.split('|'))) for a, b, t in C[i][6]]; vistos = set()
        for k in range(n[i]):
            fr = Q[k].copy(); ta = C[i][1]+k/FPS
            for j, (a, b, T) in enumerate(L):
                if a <= ta < b:
                    cola(fr, T, (1070 if i < 2 else 920) - 9*max(0, 1-(ta-a)/.1), min(1, .45+(ta-a)/.1))
                    if j not in vistos and ta-a > .2: vistos.add(j); folha.append(fr.copy())
            if (not L and k in (3, n[i]-3)) or (L and k in (0, n[i]-1)): folha.append(fr.copy())
            enc.stdin.write(fr.tobytes())
LG = Image.open(__file__.rsplit('/', 2)[0]+'/material/producao/minisserie/logo_oficial_the_green_path_a_silent_war.png')
LG = LG.crop(LG.getchannel('A').getbbox()).convert('RGBa'); LG = np.asarray(LG.resize((660, round(660*LG.height/LG.width)), Image.LANCZOS).convert('RGBA'), np.float32)
t2, t3 = texto(['EPISÓDIO 2', 'PARTE 1'], 48), texto(['AMANHÃ', 'ÀS 19:30'], 60)
for k in range(TOT-int(ini[-1])):
    fr = np.zeros((H, W, 3), np.uint8); s = k/FPS; o = min(1, max(0, s-.25)/.5)
    fr[400:400+len(LG), 30:690] = LG[..., :3]*(LG[..., 3:]/255)*o
    if s > 1.0: cola(fr, t2, 780, min(1, (s-1.0)/.15))
    if s > 1.5: cola(fr, t3, 980, min(1, (s-1.5)/.15))
    enc.stdin.write(fr.tobytes())
folha.append(fr)
enc.stdin.close(); enc.wait(); import os; os.remove(wav); print('dur', TOT/FPS, 'saida', enc.returncode)
if '--folha' in sys.argv:
    c = 12; im = Image.new('RGB', (150*c, 267*((len(folha)+c-1)//c)))
    for i, f in enumerate(folha): im.paste(Image.fromarray(f).resize((150, 267)), (150*(i%c), 267*(i//c)))
    im.save(sys.argv[sys.argv.index('--folha')+1], quality=85)
