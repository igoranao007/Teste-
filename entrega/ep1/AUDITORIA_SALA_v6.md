# AUDITORIA — SALA DO IGOR v6 (cenas 67 v7 e 68 v7) · 01/12

Sequência: `entrega/ep1/sequencia_sala_do_igor_v6.mp4` (133,6 s), montada com:
- 63 v3, 64 v3, 65 v5, 66 v4 (sem mudança);
- **67 v7** e **68 v7** (novas).

Preservado: v6 das duas cenas (`index_v6.html`) e a sequência v5. Imagens em `auditoria_sala_v6/`.

## Pedidos do diretor
1. **"Já que tem o Dom todo escuro, não tem sentido ser PNG"** (67).
   - O monitor agora mostra o **Dom 3D ao vivo**, o mesmo da 70/71: silhueta preta, olhos vermelhos presos na cabeça, contorno alaranjado, halo e faíscas.
   - A aura virou a função reutilizável `auraDom` em `lib/basedom2.js`.
   - O susto em tela cheia é a câmera avançando no Dom 3D. Não é mais um PNG ampliado.
   - A voz é a mesma.
2. **"Os olhos estão muito grandes, parece alienígena e fica engraçado"**: os olhos voltaram ao tamanho da 70/71 e não crescem mais. No susto só o brilho sobe, limitado pra continuar vermelho.
3. **"Mais destruição da porta: primeiro tiros, depois chutes, aí a katana cortando aos poucos — a cena mais importante, aura e ego"** (68: 40,5 → 51,5 s):
   - **Tiros (30–32,4 s):** 3 rajadas, 9 tiros.
     - Pesquisa: bala de arma leve não perfura aço de porta blindada; do lado de dentro fica, no máximo, um calombo na face. Fontes: testes DTIC de placas de aço; norma UL 752 de resistência balística.
     - Por isso: calombos pequenos, a chapa vibra e solta lascas de tinta. **Nenhum furo**, como você pediu.
   - **Chutes (33,4–36,8 s):** 4 chutes, cada um mais forte.
     - Chapa **amassada** de verdade (malha com ruído, rasa, vincos escuros), na altura de um chute, abaixo do volante.
     - A folha entorta um pouco a cada chute, cai pó, e o tremor de câmera cresce.
     - No 1º chute o Adryan e o Gusta **recuam**, e assim a porta inteira aparece sem ninguém na frente da câmera.
   - **Silêncio (37–38,4 s):** só o coração.
   - **Katana (38,4 s):** a perfuração e a queda continuam como antes.
   - **Corte (41,2–47,4 s):** 7 empurrões com pausa entre eles. Rastro em brasa que esfria (branco → laranja → vermelho-escuro), faíscas contínuas e **aura** amarela subindo da lâmina.
   - **Recuo (48,2 s):** a lâmina sai devagar e a luz entra pelo corte.
   - Um atacante que não aparece e corta aço como papel: a ideia é passar ego e poder.

## Som (gravações reais nos eventos novos)
- **Tiros:** o disparo **abafado** pelo aço + o "PANG" da bala na chapa (bart, CC0) + clank (BMacZero, CC0).
- **Chutes:** baque grave (explosão em tom baixo), batida, aço e a porta chacoalhando no batente.
- **Corte:** lima no aço em tom grave a cada empurrão (bart, CC0), com estalo elétrico e o zumbido da aura.
- **Volume:** os chutes crescem de −21 a −15 dB, a pausa fica em −24 e a katana estoura em −7.
- **Sincronismo medido no MP4:**
  - chutes: +10 e +30 ms;
  - katana: −30 a −60 ms;
  - tiros: média −7 ms.
  - Compensei os 50–80 ms de silêncio que os arquivos têm antes do ataque, medidos trilha por trilha.

## Erros meus pegos na conferência (antes de entregar)
- O "entortar" da porta **somava a cada quadro**, e a porta girava sem parar depois da queda. Corrigido.
- Duas vezes um comentário meu no meio da linha escondeu código. O verificador `tools/sintaxe.py` pegou antes do render.
- Os olhos presos no osso: escalar pra "1" os encolhia, porque o osso tem escala própria. Corrigido, partindo da escala original.

## Pendências (da auditoria da v5, não resolvidas nesta etapa)
- **63–66:** luz monocromática (verde/vermelho chapado) e a nuca do Igor tapando a câmera. Isso também acontece na **67, entre 5 e 9 s**.
- **Sala:** pobre de decoração.
- **Ordem combinada:** priorizei 67 e 68, que você pediu. As outras ficam pra próxima rodada.
