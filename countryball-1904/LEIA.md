# Countryball 1904: Império Russo × Império do Japão (15 s, 9:16)

O ataque surpresa a Porto Artur (noite de 8 para 9 de fev. de 1904) e Tsushima (27 de mai. de 1905), em estilo countryball.

| t (s) | cena |
|---|---|
| 0–3.1 | Porto Artur, fev. de 1904. A Rússia, confiante: "Japão? Aquele pequenininho? Ele nunca ataca!" |
| 3.1–6.2 | Noite. A Rússia dorme; os torpedeiros de Tōgō avançam ("shhh…"). "SURPRESAAA!" |
| 6.2–7.7 | Torpedos acertam a frota russa no ancoradouro. "O QUÊ?!" |
| 7.7–10.3 | "Cadê a declaração de guerra?!" / "Chega dia 10." (o rompimento foi em 6/2 e a declaração em 10/2) |
| 10.3–12.5 | "Vou chamar a Frota do Báltico!" A frota viaja de out. de 1904 a mai. de 1905 |
| 12.5–15 | Tsushima: a frota russa é destruída. Cartela 日露戦争 |

## Gerar
```
python3 tools/mapa-verde.py      # fundo (usa ../trailer-biff-japan/material/mapa)
python3 som.py                   # out/trilha.wav
node render.mjs                  # out/video-mudo.mp4  (--at=1.5,6.4 → previews/)
# ~8 min (WebGL por software)
ffmpeg -i out/video-mudo.mp4 -i out/trilha.wav -c:v libx264 -preset slow -crf 20 -maxrate 7000k -bufsize 10000k \
  -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart out/countryball-1904-3d.mp4
```

## 3D
As bolas, a coroa e os navios são renderizados em 3D (three.js r147, `lib/`) num WebGL fora da tela (`tres.js`) e colados no canvas 2D.
Mapa, olhos, falas, explosões e o contorno "desenhado à mão" continuam em 2D, no estilo countryball.
- `material/3d/coroa.glb`: "Low Poly Crown", de **Tianmaru** (OpenGameArt, **CC-BY 4.0**; o crédito precisa ir na descrição do vídeo), convertida do .blend com o Blender.
- `material/3d/encouracado.glb` e `torpedeiro.glb`: gerados por `blender -b --factory-startup -P tools/navios.py`. São um pré-dreadnought no estilo do Mikasa e um torpedeiro, porque os navios livres que achei eram modernos ou da Guerra Civil Americana. As cores seguem as pinturas de 1904–05: Japão cinza; Rússia em Porto Artur cinza-oliva; Frota do Báltico com casco preto e chaminés amarelas.
- `render.mjs` serve os arquivos por http falso (o GLTFLoader não lê `file://`) e liga o WebGL por SwiftShader.

## Material
- Bandeiras (Wikimedia Commons, domínio público): `Flag_of_the_Russian_Empire_(black-yellow-white).svg` e `Naval_ensign_of_the_Empire_of_Japan.svg` (a ponta de 16 raios da Marinha, que fez o ataque). Também foi baixada `Flag_of_Japan_(1870–1999).svg`.
- Fontes: Fredoka e Lilita One (OFL, Google Fonts), além de Shippori Mincho e Dela Gothic One (subconjuntos, OFL).
- Sons do myinstants.com, salvos em `material/externo/sons/` (fora do git). Para baixar de novo, use `https://www.myinstants.com/media/sounds/<arquivo>`:
  trepak ← piotr-ilitch-russian-dance-trepak.mp3 · ronco ← snore-mimimimimimi.mp3 · sneaky ← untitled_897.mp3 (Sneaky Snitch) ·
  surpresa ← surpresaaaaaaa.mp3 · explosao ← explosion-meme_dTCfAHs.mp3 · boom-dramatico ← shortboom.mp3 · faaah ← faaah.mp3 ·
  vine-boom ← vine-boom.mp3 · blyat ← blyaaaaaaaat.mp3 · tokyo-drum ← japanesedrumroll.mp3 · dun-dun ← dun-dun-dun-sound-effect-brass_8nFBccR.mp3 ·
  grilos ← awkward-silence-crickets-chirping-meme.mp3 · emotional-damage ← emotional-damage-meme.mp3 · violino-triste ← meme-violin-sad-violin.mp3 ·
  whoosh ← whoosh-wind.mp3 · risadinha, pop, boing, bonk, choro etc. foram baixados para testes mas não entram na mixagem final
