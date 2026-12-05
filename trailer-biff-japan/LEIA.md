# Trailer FNEJ — Federação New Era Japan (30 s, 1920×1080, 30 fps)

| tempo | cena |
|---|---|
| 0 – 4,2 s | logo BIFF (Barloth Island) no vermelho |
| 4,2 – 6,6 s | o tempo é apagado (estilo King Crimson): congela, negativo magenta, estilhaços com rastro, cosmos, colapso |
| 6,6 – 12,2 s | 1954 → 1902 com relógio voltando (tique-taque desacelerando) |
| 12,3 – 14,9 s | gravura 1902: "1902 · 大日本帝國 × ロシア帝國", os dois impérios frente a frente |
| 14,9 – 18,3 s | mapa com relevo: 1902 (Império Russo ocupa a Manchúria, aliança Anglo-Japonesa) → vira para 8–9 fev 1904 (Porto Artur, Chemulpo, avanço até o Yalu) |
| 18,3 – 21 s | gravura 1904: Guerra Russo-Japonesa — palitos com as bandeiras imperiais, encouraçados pré-dreadnought (estilo Mikasa × Retvizan) + Kimigayo (1880, domínio público) |
| 21 – 26,3 s | POLÍTICA · FUTEBOL · GUERRA · RESENHA (visual FNEJ: mangá, magenta, ゴゴゴ) |
| 26,3 – 30 s | EM BREVE → logo FNEJ + 2027 |

## Montar
```bash
python3 som.py                 # out/trilha.wav
node render.mjs                # out/video-mudo.mp4  (node render.mjs --at=5,22 → previews/)
ffmpeg -y -i out/video-mudo.mp4 -i out/trilha.wav -c:v libx264 -preset slow -crf 21 -pix_fmt yuv420p \
  -c:a aac -b:a 256k -shortest -movflags +faststart out/trailer-fnej-2027.mp4
```
Tempos de tudo em `timeline.json` (vídeo e som leem o mesmo arquivo).

## Áudio do anime (opcional)
Coloque os arquivos em `material/externo/` (fora do git) e rode `python3 som.py` + o ffmpeg de novo:
- `king-crimson-sfx.mp3` → entra em 4,2 s (ajuste fino: `"kcSfxOffset"` no timeline.json)
- `king-crimson-voz.mp3` → entra em 3,3 s (ajuste: `"kcVoice"`)

Com o efeito original presente, o efeito sintetizado fica baixinho por baixo.
Fontes: Anton, Oswald, Archivo Black, Space Mono, Cinzel, Shippori Mincho B1, Dela Gothic One (todas OFL).

## Mapa
`python3 tools/mapa.py <pasta>` gera `material/mapa/` (relevo Terrarium z7 + Natural Earth 50m via world-atlas) e o escudo BIFF branco
(`material/biff-escudo-branco.png`, a partir do escudo oficial). Retratos: Imperador Meiji (foto de Uchida Kuichi, 1873) e Nicolau II (1898),
ambos de Wikimedia Commons. Não houve batalha Rússia × Japão em 1902: o mapa mostra 1902 (ocupação da Manchúria, aliança Anglo-Japonesa de 30/jan)
e vira para 8–9/fev/1904, início da guerra.
