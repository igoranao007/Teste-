# AUDITORIA — TRAILER OFICIAL v1 · The Green Path: A Silent War · 01/12
Arquivos (61 s, 1920×1080, 30 qps, −12,7 LUFS), fora do git:
- `trailer_oficial_v1_vozB.mp4` (**recomendado**)
- `trailer_oficial_v1_vozA.mp4`
- `trailer_oficial_v1_vozC.mp4`

Montagem reproduzível: `tools/trailer_oficial.py <A|B|C> <saída>`. Cenas: `videos/80–85-trailer-*`. Plano: `PLANO_TRAILER_OFICIAL.md`.

## Conferência pedida na diretiva (item 11)
| Ponto | Resultado | Prova |
|---|---|---|
| **Carro**: rodas girando, suspensão, câmera acompanhando | ✔ Rodas giram pela distância percorrida. A carroceria balança (2 frequências de irregularidade, arfagem, rolagem). A câmera acompanha de lado e depois para na estrada, com o farol estourando em branco. | `auditoria_v1/01_…` |
| **Posto**: cenário e frentista originais | ✔ Cópia da cena 60 aprovada, no trecho do frentista abastecendo. Um movimento lateral lento. | `01_…` |
| **Igor**: mouse, teclado, mãos e articulações | ✔ O **mouse se desloca de verdade sobre a mesa** e a mão direita vai junto, com cliques. A esquerda digita. A cabeça salta de ponto em ponto da tela e reage ao alerta. A tela é do ARG-14 (código, janelas, CARREGANDO %, ACESSO EXTERNO DETECTADO). | `02_…` |
| **Base do Dom**: vazia, alerta de Casmiron funcionando | ✔ Ninguém. Monitores desligados (dois com chiado morrendo), papéis no chão, cadeira caída. **O telão com o MESMO alerta da cena 70** ("Ilha de Barloth · Casmiron (capital) · alvo localizado") é a luz da sala. | `03_…` |
| **Sala destruída**: mesma sala, passagem secreta aberta | ✔ A mesma montagem das cenas 63–68: monitor tombado com a tela rachada, teclado e mouse jogados, cadeira caída, papéis, livros no chão, luz de emergência. A passagem é a **mesma da cena 68** (atrás da estante da direita), aberta, com o interior velado: aparece o verde, não o conteúdo. | `03_…` |
| **Bandeira**: tecido, dobras, vento, fogo, rasgos, sangue | ✔ **Simulação de pano** (Verlet: 46×31 partículas, ligações estruturais, de cisalhamento e de dobra, gravidade, vento com rajadas, preso no mastro). Fogo com frentes irregulares: o pano chamusca, a borda vira brasa, **abre buraco e as ligações queimadas se soltam**. Há uma linha de rasgo por tensão. Chamas, fumaça, brasas e cinza, e a luz do fogo ilumina o tecido. **Sangue** respinga e escorre, escuro e molhado (brilha com o fogo). | `04_…` |
| **Narração**: natural, inteligível, sincronizada | ✔ As 6 frases foram transcritas do **vídeo final** e estão corretas nas 3 versões. A trilha abaixa só durante as falas (−5 dB; −9 dB na última, que cai no pico do som). | abaixo |
| **Marcas** | ✔ A Toca do Anão aparece no lugar da A24: translúcida dentro da 1ª cena, como no teaser, e na vinheta final. O desenho é o original, só sem os cantos pretos do quadrado (recorte circular). A logo The Green Path surge sobre a bandeira na última fala. O texto da estreia fica legível, com uma faixa escura atrás. | `04_…` |

Transcrição do vídeo final (versão B):
1. "A paz acabou."
2. "A ilha de Barlot foi dividida em duas."
3. "A gente era tão unido."
4. "E agora só sobrou o caos."
5. "Eu não sei mais o que fazer."
6. "…Deus tem a piedade da ilha de Barloth."
   - A transcrição ouve "tem a" no lugar de "tenha". A tomada isolada sai "que Deus tenha piedade".

## Pesquisa e ferramentas
- **Trilha:** separação de fontes **Demucs (htdemucs)** pra tirar as vozes do teaser. Conferido: a transcrição não acha fala na trilha limpa.
- **Voz:** **Chatterbox** multilíngue, local, clonando a gravação do diretor (autorização expressa). 3 tomadas por frase, escolhidas por transcrição.
- **Rádio:**
  - banda de 300–3400 Hz, EQ em 1,7 kHz, compressor 5:1, saturação suave (tanh);
  - **gravações reais CC0** do clique de abrir e de fechar o rádio e do chiado AM (Freesound: magnuswaker, LukaCafuka).
- **Tecido:** integração de Verlet com restrições (o método clássico de pano em tempo real), escrito no próprio motor do projeto.

## Limitações (sem esconder)
- ⚠ **Direitos:** a trilha é do teaser da A24 (decisão do diretor). O YouTube pode reivindicar os direitos ou bloquear o trailer.
- **Reflexos** do carro: o motor PS1 do projeto não tem reflexo de ambiente. Há a luz do farol e a poça de luz no chão.
- **Mãos do Igor:** o modelo tem luva sem dedos separados. O mouse anda e a mão vai junto, mas o mouse fica quase todo coberto pela mão no plano lateral.
- **Olhos do Igor:** o modelo não tem osso de olho. A leitura da tela é feita pela cabeça.
- **Fogo da bandeira:** chamas no estilo PS1 (sprites com ruído), não simulação de fluido. A queda de pedaços soltos é pequena.
- **Narração:** 3 versões pra o diretor escolher. A recomendação é a B, a mais clara. A C mantém a voz real dele em 2 frases.
