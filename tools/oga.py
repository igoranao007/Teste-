"""Baixa os arquivos de páginas do OpenGameArt (opengameart.org/content/<nome>), mostrando a LICENÇA de cada uma.
uso: python3 tools/oga.py <pasta-saida> <nome-da-pagina> [...]      (ex.: heartbeat-sounds)
Pula a página se a licença não for uma das aceitas (CC0, CC-BY 3.0/4.0, OGA-BY): a aceita fica anotada em <pasta>/<nome>/LICENCA.txt.
Não usa conta nem chave. Arquivos > 40 MB são pulados."""
import sys, re, os, html, requests
out, nomes = sys.argv[1], sys.argv[2:]
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) asset-fetch"}
ACEITAS = ('CC0', 'CC-BY 3.0', 'CC-BY 4.0', 'OGA-BY 3.0', 'CC-BY-SA 3.0', 'CC-BY-SA 4.0')
for nome in nomes:
    url = 'https://opengameart.org/content/' + nome
    pg = requests.get(url, headers=UA, timeout=60).text
    lic = sorted(set(re.findall(r"<div class='license-name'>([^<]+)</div>", pg)))
    autor = re.search(r'field-name-author-submitter.*?<a href="/users/[^"]+">([^<]+)</a>', pg, re.S)
    autor = html.unescape(autor.group(1)) if autor else '?'
    arqs = sorted(set(u for u in re.findall(r'https://opengameart.org/sites/default/files/[^"\'\s<>]+', pg)
                      if '/styles/' not in u and 'audio_preview' not in u and 'license_images' not in u and 'pictures/' not in u))
    ok = [l for l in lic if l in ACEITAS]
    print(f'== {nome} | autor: {autor} | licença: {lic} | arquivos: {[a.rsplit("/", 1)[1] for a in arqs]}')
    if not ok: print('   (licença não aceita: pulei)'); continue
    d = os.path.join(out, nome); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'LICENCA.txt'), 'w').write(f'{url}\nautor: {autor}\nlicença(s): {", ".join(lic)}\n')
    for a in arqs:
        fn = requests.utils.unquote(a.rsplit('/', 1)[1]); dst = os.path.join(d, fn)
        if os.path.exists(dst): continue
        h = requests.head(a, headers=UA, timeout=60, allow_redirects=True); tam = int(h.headers.get('content-length', 0))
        if tam > 40e6: print(f'   pulei {fn} ({tam / 1e6:.0f} MB)'); continue
        with requests.get(a, headers=UA, stream=True, timeout=300) as g:
            g.raise_for_status()
            with open(dst, 'wb') as f:
                for ch in g.iter_content(1 << 16): f.write(ch)
        print(f'   ok {fn} ({os.path.getsize(dst) / 1e6:.1f} MB)')
