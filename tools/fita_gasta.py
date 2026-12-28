# fita_gasta.py <saida.mp4> <quadros> <arq:ini:dur[:zoom[:lento]]>…  → emenda os trechos e gasta como fita VHS velha (cor borrada, linha torta, risco, rolagem no corte, "PLAY")
import sys, subprocess, numpy as np, cv2
sai, N = sys.argv[1], int(sys.argv[2]); T = []; W, H = 1280, 720; w, h = 480, 270
for a in sys.argv[3:]:
    p = a.split(':'); T.append((p[0], float(p[1]), float(p[2]), float(p[3]) if len(p) > 3 else 1, float(p[4]) if len(p) > 4 else 1, p[5] if len(p) > 5 else '.5,.5'))
o = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', sai], stdin=subprocess.PIPE)
R = np.random.default_rng(7); k = 0; yy = np.arange(h); XX, YY = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
for n, (arq, ini, dur, zm, lento, foco) in enumerate(T):
    fx, fy = map(float, foco.split(',')); q = int(round(dur * 30)) if n < len(T) - 1 else N - k
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ini), '-t', str(q / 30 / lento + .1), '-i', arq, '-vf', f'fps=30,scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, stdin=subprocess.DEVNULL).stdout
    F = np.frombuffer(b, np.uint8).reshape(-1, H, W, 3)
    for i in range(q):
        if k >= N: break
        f = F[min(len(F) - 1, int(i / lento))]; z = zm * (1 + .05 * i / q); cw, ch = W / z, H / z; x0, y0 = (W - cw) * fx, (H - ch) * fy
        M = np.float32([[w / cw, 0, -x0 * w / cw], [0, h / ch, -y0 * h / ch]]); f = cv2.warpAffine(f, M, (w, h), flags=cv2.INTER_AREA if z < 2 else cv2.INTER_LINEAR)
        t = k / 30; ds = i / 30; forte = max(0, 1 - ds / .30) + max(0, 1 - (q - i) / 30 / .12)      # nos cortes a imagem rola e rasga
        dx = 1.1 * np.sin(yy * .09 + t * 7) + R.normal(0, .35, h); by = (t * 46) % (h * 1.9); fa = np.exp(-((yy - by) / 9.) ** 2); dx = dx + fa * (7 + 5 * np.sin(t * 31)) + forte * 26 * np.sin(yy * .05 + t * 40); dx[-9:] += 14 + 8 * R.random()
        rl = forte * 34 * (1 if n else .4); f = cv2.remap(f, XX + dx[:, None].astype(np.float32), (YY + rl) % h, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        y = cv2.cvtColor(f, cv2.COLOR_BGR2YCrCb).astype(np.float32); l = cv2.GaussianBlur(y[..., 0], (3, 1), .7); l = l + .5 * (l - cv2.GaussianBlur(l, (9, 1), 2)); c = cv2.blur(y[..., 1:], (17, 3)); c = np.roll(c, 4, 1); c = 128 + (c - 128) * .72
        l = l * .86 + 20 + R.normal(0, 7.5, (h, w)) + (fa * 34)[:, None] * R.random((h, w)) ; l *= (.965 + .035 * (yy % 2))[:, None] * (.96 + .04 * R.random())
        for _ in range(R.poisson(.7 + 9 * forte)): a = R.integers(0, h); b0 = R.integers(0, w - 40); l[a, b0:b0 + R.integers(20, 200)] += 90
        f = cv2.cvtColor(np.clip(np.dstack([l, c]), 0, 255).astype(np.uint8), cv2.COLOR_YCrCb2BGR); f = cv2.resize(f, (W, H), interpolation=cv2.INTER_LINEAR)
        if k < 95 and (k // 15) % 4 != 3: cv2.putText(f, 'PLAY', (66, 96), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (236, 240, 232), 4, cv2.LINE_8); cv2.fillConvexPoly(f, np.int32([[186, 66], [186, 96], [212, 81]]), (236, 240, 232))
        o.stdin.write(f.tobytes()); k += 1
o.stdin.close(); o.wait(); print(sai, k, 'quadros')
