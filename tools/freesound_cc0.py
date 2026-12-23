"""Sons CC0 do freesound.org (prévia em alta, sem conta). uso: python3 tools/freesound_cc0.py <pasta> "nome=busca[|min|max]" ...   → <pasta>/<nome>_<i>.mp3 + FONTES.md"""
import sys, re, os, html, urllib.parse, subprocess, concurrent.futures as cf
d = sys.argv[1]; os.makedirs(d, exist_ok=True); UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130 Safari/537.36'
get = lambda u, *a: subprocess.run(['curl', '-sL', '-m', '40', '-A', UA, *a, u], capture_output=True).stdout
def um(it):
    nome, b = it.split('=', 1); b, mn, mx = (b.split('|') + ['0', '999'])[:3] if '|' in b else (b, '0', '999')
    f = f'license:"Creative Commons 0" duration:[{mn} TO {mx}]'; pg = get('https://freesound.org/search/?' + urllib.parse.urlencode({'q': b, 'f': f, 's': 'Rating (highest first)'})).decode('utf8', 'ignore')
    ids = re.findall(r'data-sound-id="(\d+)"', pg); mp = re.findall(r'data-mp3="([^"]+)"', pg); ti = re.findall(r'data-title="([^"]*)"', pg); du = re.findall(r'data-duration="([\d.]+)"', pg); out = []
    for i, (a, u, t, s) in enumerate(list(zip(ids, mp, ti, du))[:3]):
        arq = f'{d}/{nome}_{i + 1}.mp3'; open(arq, 'wb').write(get(u.replace('-lq', '-hq'))); out.append(f'- `{nome}_{i + 1}.mp3` · {html.unescape(t)} · {float(s):.1f} s · https://freesound.org/s/{a}/ · CC0')
    return out or [f'- {nome}: NADA']
with cf.ThreadPoolExecutor(2) as ex: L = [l for r in ex.map(um, sys.argv[2:]) for l in r]
open(f'{d}/FONTES.md', 'a').write('\n'.join(L) + '\n'); print('\n'.join(L))
