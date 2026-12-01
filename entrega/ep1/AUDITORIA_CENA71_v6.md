# AUDITORIA — CENA 71 v6 · dedos do Phantom (pedido do diretor: "agora os dedos estão deformados")

Arquivo: `entrega/ep1/71-casa-phantom_v6.mp4` (a v5 continua guardada). Evidências: `auditoria71v6/`.

## Problema
Na v5 a luva rasgava quando os dedos dobravam (na pegada da arma e na do quadro) — `03_dobra_v4_rasgando.png`.

## Causa (medida, não suposta)
- **Mapa de pesos** (`01_pesos_v4_errado.png`: azul = mão, verde = dedos, vermelho = polegar):
  - a região que o v4 tratou como "polegar" era o lado do **indicador e parte do dorso**;
  - torcer o "polegar" rasgava a luva no meio da mão.
- **Análise da malha** (componentes conectadas depois da junta dos nós):
  - a luva reduzida tem os **4 dedos separados**, com 7 a 10 vértices cada;
  - **não tem polegar separado**: ele se fundiu na redução de 353 mil pra 7 mil faces.
- **A rampa de peso na junta** era curta (cerca de 1,8 cm), então a dobra virava um degrau.

## Correção
- **`tools/blender/phantom_dedos_v5.py`** gerou `phantom_classica_anim_v5`; o v4 continua intacto.
  - O polegar fica sem peso: o osso continua no rig, mas sem efeito.
  - Os 4 dedos dobram juntos com rampas largas e suaves: a junta dos nós vai de 3,5 a 6 cm do pulso, a do meio de 6,5 a 8,8 cm.
  - A mistura com o antebraço ficou igual, e a geometria e as 129 animações não mudaram.
- **Também tentei os pesos automáticos do Blender (Bone Heat)**, e eles deram resultado pior (`v5_poses` no rascunho): o calor do "polegar" invadia o indicador. Descartei.
- **Limite de dobra:** testei −0,75, −0,9 e −1,0 rad (`04_dobra_v5_limites.png`).
  - Até −0,9 a dobra é limpa; além disso a malha de 7 a 10 vértices por dedo amassa.
  - A cena agora limita a busca de contato e a pegada da arma a −0,9.
- **O verificador `tools/sintaxe.py` pegou um erro meu antes do render:** um comentário no meio de uma linha escondia o laço de contato. Corrigi antes de renderizar.

## Teste
- Closes da mão na arma (de lado e de frente) e no quadro (do olho dele e por trás), comparados com antes: `05_maos_na_cena_v6.jpg`.
- Folhas de 2 quadros por segundo de 9 a 40 s: sem rasgos.

## Limitação
- Os dedos dobram em bloco e a mão fecha como uma luva de PS1, sem polegar visível.
- Um polegar de verdade exige **remodelar as mãos a partir do original** (353 mil faces), o que mexe no modelo definitivo. Só com a sua autorização.
