"""Lê um ZIP GRANDE do itch.io sem baixar inteiro: pede só os pedaços necessários (HTTP Range).
uso: python3 tools/zip_remoto.py <url-da-pagina-itch> listar
     python3 tools/zip_remoto.py <url-da-pagina-itch> <pasta-saida> <trecho-do-nome> [...]   (extrai só os arquivos cujo nome contém o trecho)
Serve pra pacotes de áudio de ~900 MB quando o disco não comporta o zip."""
import sys, re, io, os, zipfile, requests
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) asset-fetch"}
class Remoto(io.RawIOBase):
    def __init__(s, sess, url): s.s, s.u, s.p = sess, url, 0; h = sess.get(url, headers={'Range': 'bytes=0-0'}, allow_redirects=True, timeout=60); s.u = h.url; s.n = int(h.headers['Content-Range'].split('/')[1])
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s, o, w=0): s.p = o if w == 0 else s.p + o if w == 1 else s.n + o; return s.p
    def read(s, k=-1):
        if k < 0: k = s.n - s.p
        if k == 0 or s.p >= s.n: return b''
        r = s.s.get(s.u, headers={'Range': f'bytes={s.p}-{min(s.n, s.p + k) - 1}'}, timeout=300); d = r.content; s.p += len(d); return d
    def readinto(s, b): d = s.read(len(b)); b[:len(d)] = d; return len(d)
pag = sys.argv[1].rstrip('/'); s = requests.Session(); s.headers.update(UA)
pg = s.get(pag, timeout=60).text; tok = re.search(r'name="csrf_token" value="([^"]+)"', pg); tok = tok.group(1) if tok else s.cookies.get("itchio_token", "")
dp_url = s.post(pag + '/download_url', data={'csrf_token': tok}, timeout=60).json()['url']; dp = s.get(dp_url, timeout=60).text
up = re.search(r'data-upload_id="(\d+)"', dp).group(1)
f = s.post(f'{pag}/file/{up}', params={'source': 'game_download', 'after_download_lightbox': 'true'}, headers={'Referer': dp_url}, data={'csrf_token': tok}, timeout=60).json()['url']
z = zipfile.ZipFile(io.BufferedReader(Remoto(s, f), buffer_size=1 << 20))
if sys.argv[2] == 'listar':
    for i in z.infolist(): print(f'{i.file_size/1e6:8.1f} MB  {i.filename}')
else:
    out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    for i in z.infolist():
        if any(t.lower() in i.filename.lower() for t in sys.argv[3:]) and not i.is_dir():
            dst = os.path.join(out, os.path.basename(i.filename)); open(dst, 'wb').write(z.read(i)); print('ok', dst, f'{i.file_size/1e6:.1f} MB')
