"""Baixa a PRÉVIA HQ (mp3) de sons do Freesound SEM conta, conferindo a licença na própria página.
uso: python3 tools/fs_preview.py <pasta-saida> <usuario/id> [...]   (ex.: casiba842/554307)
Grava <pasta>/<id>_<nome>.mp3 e anota título, autor, licença e link em <pasta>/LICENCAS.txt. Aceita CC0 e CC-BY (3.0/4.0)."""
import sys, re, os, html, requests
out = sys.argv[1]; os.makedirs(out, exist_ok=True); UA = {"User-Agent": "Mozilla/5.0 asset-fetch"}
for ref in sys.argv[2:]:
    user, sid = ref.split('/'); url = f'https://freesound.org/people/{user}/sounds/{sid}/'
    pg = requests.get(url, headers=UA, timeout=60).text
    lic = re.search(r'creativecommons.org/(publicdomain/zero/1.0|licenses/by/[34].0)/', pg); tit = re.search(r'<title>Freesound - ([^<]+)</title>', pg)
    prev = re.search(r'https://cdn.freesound.org/previews/[^"]+-hq\.mp3', pg)
    if not (lic and prev): print('PULEI', ref, 'licença?', bool(lic)); continue
    nome = re.sub(r'[^a-zA-Z0-9]+', '_', html.unescape(tit.group(1)).split(' by ')[0])[:40]
    arq = f'{out}/{sid}_{nome}.mp3'; dado = requests.get(prev.group(0), headers=UA, timeout=120).content
    if len(dado) < 1000: print('VAZIO', ref, len(dado)); continue
    open(arq, 'wb').write(dado)
    L = 'CC0' if 'zero' in lic.group(1) else 'CC-BY ' + lic.group(1)[-3:]
    with open(f'{out}/LICENCAS.txt', 'a') as f: f.write(f'{os.path.basename(arq)} | "{html.unescape(tit.group(1))}" | {L} | {url}\n')
    print('ok', L, arq)
