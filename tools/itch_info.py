"""Lê páginas do itch.io SEM baixar: título, autor, preço, licença declarada, formatos/tags e os arquivos (com tamanho).
uso: python3 tools/itch_info.py <url> [...]      ou      python3 tools/itch_info.py --busca <url-de-listagem>  (lista os jogos/assets da página)"""
import sys, re, html, requests
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) asset-research"}
def limpa(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
if sys.argv[1] == '--busca':
    for url in sys.argv[2:]:
        pg = requests.get(url, headers=UA, timeout=60).text
        vis = set()
        for m in re.finditer(r'<a([^>]*class="title game_link"[^>]*)>(.*?)</a>', pg, re.S):
            h = re.search(r'href="([^"]+)"', m.group(1))
            if h and h.group(1) not in vis: vis.add(h.group(1)); print(h.group(1), '|', limpa(m.group(2)))
    sys.exit()
for url in sys.argv[1:]:
    try: pg = requests.get(url, headers=UA, timeout=60).text
    except Exception as e: print('==', url, 'ERRO', e); continue
    tit = re.search(r'<title>([^<]+)</title>', pg); preco = re.search(r'"price":"([^"]+)"', pg) or re.search(r'class="dollars[^"]*">([^<]+)<', pg)
    minp = re.search(r'"min_price":(\d+)', pg)
    info = {}
    for linha in re.findall(r'<tr><td>([^<]+)</td><td>(.*?)</td></tr>', pg): info[linha[0].strip()] = limpa(linha[1])[:160]
    lic = sorted(set(m.strip() for m in re.findall(r'(CC0[^<."]{0,30}|CC[- ]BY[^<"]{0,30}|Creative Commons[^<"]{0,60}|public domain|[Cc]ommercial[^<.]{0,90}|redistribut[^<.]{0,90}|resell[^<.]{0,80}|credit[^<.]{0,80})', pg)))[:8]
    arqs = re.findall(r'<strong class="name"[^>]*title="([^"]+)"[^>]*>.*?<span class="file_size"><span>([^<]+)</span>', pg, re.S)
    print('==', url); print('   título:', html.unescape(tit.group(1)) if tit else '?', '| preço:', preco.group(1) if preco else ('grátis/pwyw' if not minp or minp.group(1) == '0' else 'min ' + minp.group(1)))
    for k in ('Status', 'Author', 'Made with', 'Tags', 'License', 'Asset license', 'Average session', 'Category'):
        if k in info: print(f'   {k}:', info[k])
    print('   licença (texto da página):', lic)
    print('   arquivos:', arqs[:12])
