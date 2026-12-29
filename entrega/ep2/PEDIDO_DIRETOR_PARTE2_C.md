# Pedido do diretor, 28/12 (palavras dele)

> Cadê os agentes estão trabalhando / Ainda vejo bugs sinceramente / Luan não perdeu o braço / Braço do Pedro sumiu

> Inclusive os olhos do Olivera sempre é amarelo
> Inclusive um modelo melhor pra asas do Corsa e tals no equipamento dele / Até naquela arma
> Na nova cena da final: Quando o metalis rir, aparece a cena focando no Corsa na cara fazendo uma das asas crescendo devagar pra proteger o rosto dele pronto pra se defender do ataque
> Inclusive eles não estão perto nem faz sentido
> Uma melhora é o metalis que quando fala com Nicolas ele fica olha pro nada no lado esquerdo ou direto nem faz sentido
> Seria legal quando Phantom tivesse limpando as lâminas e colocado em suas costas ele fala ao msm tempo com metalis
> Agr cozinha mano eu confio em vc

## O que fazer
- [x] R10: braço esquerdo do Luan (apertando o curativo da barriga); braços do Pedro segurando a câmera
- [x] `tools/confere_bracos.mjs`: mede braço dentro do tronco; rodar em toda cena antes de renderizar
- [x] Oliveira: olho SEMPRE amarelo, em toda cena da Parte 2 (R05, R07, R07 B, R08, R09, R10)
- [x] Corsa: asas, equipamento e a arma com modelo novo (`lib/corsa2.js`, folha na página 314)
- [x] R13: Metalis olha pro Nicolas quando fala com ele
- [x] R13: Phantom fala com o Metalis limpando as lâminas e guardando nas costas
- [x] R13, fim: risada do Metalis, corta no rosto do Corsa, UMA asa cresce devagar e cobre o rosto; os dois no mesmo lugar, um de frente pro outro

## 28/12, sobre o Corsa novo (mandado no meio do trabalho)
> "Que isso na cabeça e no olho mano mano ficou ficou ruim dms"
> "Botava aquele binóculos com mais detalhes que nem teve na versão antiga / Coloca as cores verdes predominante"
> "Inclusive na hora de proteger usando uma asa / Entre a metade do corpo pra cabeça"
- [x] Capacete e óculos fora; binóculo de visão noturna com detalhe (dois tubos, anel de foco, ponte, tira)
- [x] Verde predominante: asas, armadura, farda, luz e maça
- [x] Asa de escudo cobre da metade do corpo até a cabeça
> "Não ficou legal com binóculos não / Coloca um capuz que nem o pano pô tipo do Doom da Marvel / No caso pra se proteger era só uma asa pra ver como fica com pose de herói"
- [x] Binóculo fora. Capuz de pano verde com sombra dentro, pano no ombro e dois fechos
- [x] Uma asa só na frente (a outra recolhida), base aberta, maça baixa na mão: pose de herói (página 314, 16 a 22 s)
> "Tipo assim pai se liga nas cores, efeitos visuais e jeito que ele vai se defender" (com imagem de referência)
O que a imagem mostra: base baixa e larga (joelho direito dobrado, perna esquerda esticada), asa ESQUERDA na diagonal, do alto da cabeça até o joelho, virada pro golpe; rosto à vista dentro do capuz; maça baixa na direita; clarão amarelo-branco batendo na asa, riscos de luz, pedra voando; tudo verde-escuro com contorno verde claro; câmera de baixo, torta.
- [x] Pose, asa-escudo na diagonal e impacto iguais à referência (R13, último plano)
> "Sei lá / Essa asa tá estranho e duro"
- [x] Refazer a asa: arco curvo (sem quina), penas em leque com sobreposição, abrindo em onda, com atraso e balanço, e cedendo quando leva o golpe
> "Essa cena final aí não gostei não / Antiga era melhor pq é mais suspense do que está por vir"
- [x] Final da cabana volta a ser o antigo: SEM golpe, SEM clarão. Corta antes do ataque chegar

- [x] Asa refeita: curva, penas em leque, mola (não é mais dura)
- [x] Final da cabana de volta ao suspense da versão antiga: o golpe nunca aparece. Mandado com som em 28/12
- [x] Cadeira do Corsa com o vídeo que o diretor mandou

## 28/12, à tarde
> "Não gostei muito não irmão / negócio demorado / O riso não é macabro pode pegar na Net / focar na cara do Corsa quando a asa proteger ele / NUNCA Metalis vai avançar / Cadê aquele soco onde o Corsa joga negócio pra impedir o Metalis de matar e o Metalis é arremessado longe / tem que está longe / mandíbula do Sonic exe seria goat"
- [x] Final refeito e mandado (46 s)
> "Inclusive não faz muito sentido ter a campainha numa cabana logo após a destruição do país"
- [x] Dom bate na porta; falas novas ("Eu bati duas vezes." / "E eu não atendi! Eu tô escondido, cara. É assim que funciona!")
> "Vejo vários bugs aí nas mãos e no braço principalmente no Nicolas / o Corsa no golpe deveria ser mais rápido / quando ele pegar de volta deveria ter umas linhas de energia conectado a mão / Quero uma introdução da música e mudar a cena pra mais épica e suspense ao máximo / Betrayal, Akira Yamaoka, muito inspirado"
- [x] Mãos e braços do Nicolas (e conferir Metalis e Corsa) de perto
- [x] Golpe mais rápido
- [x] Linhas de energia da mão até a maça
- [x] Música própria industrial inspirada, com introdução, e a cena montada em cima dela
> "Inclusive com a música rolando / Como seria o fim dele pra uma cena do Quazin com Ittu? Em silêncio ou corte rápido?"
- Respondido: os dois. A música cresce, some no auge, preto de 1 s, volta com tudo no título, morre no meio da batida e entra uns 4 s de silêncio até a respiração do Quazin.
- [x] Montar assim

## 28/12, tarde: título, transformação do Metalis e mãos
- "Ficou bom / Só creio que a mandíbula tá feio / Seria legal se fosse assim / Aos poucos o metalis se transforma nisso?" (foto: rosto comprido, olho fundo e preto, boca gigante com uma fileira de dente em cima e outra embaixo, garra) → música e título APROVADOS.
- "Pq a mão do corsa e dod sempre some / Corrige também / Depois disso bora rederizar logo pra eu assitir o EP2 parte 2"
- Sobre a máscara de carne: "Tá horrível e feio … Trabalha pesado nisso, ele cresce um pouco mais também / Não faz isso rápido não / Também ele não pode perder a identidade" → REPROVADA.
- "A parte de baixo do nariz me incomoda muito / Não tem algo pra pesquisar na net e pegar modelos aí / Vc pode modificar / Os braços cresce, as mãos também e aparece unhas / O corpo cresce de forma assustadora e monstruosa"
- "Deveria ter mais transformação detalhada com disfarce / Tipo tela piscando preto, sangue jorrando e tals / Os dentes acho feio / Ele se treme e uma aura de energia amarela ao redor dele / Pois ele tem uma super velocidade"
- Feito: corpo do "Glutton Demon" (OpenGameArt, CC0) repintado e crescendo de dentro dele, cabeça do próprio Metalis, apagões curtos entre estágios, sangue, aura e vulto amarelo, dentes finos em duas fileiras.
- Depois da v3: "A aura não ficou legal não / Ficou menos assustador / Quero que a transformação seja nível de terror mano pra dar medo / Se quiser pesquisar na internet como é, estratégia e tals / Metalis tem que gritar como se ele estivesse com dor e depois rir que nem esse som aí / O grito de terror como se ele tivesse sido torturado" e "Não gostei da transformação dele parado / Achei paia inclusive".
- Feito (v4): sem aura e sem contorno; ele cai, arranha o chão, se debate na árvore; relâmpago mostra o corpo se torcendo; silêncio, olho no escuro, risada. Grito em `tools/grito_metalis.py` (gritos de ator, CC0 do freesound).
- Sobre a v4: "Curti DMS aí sim / Faltou bem mais terror".
- Feito (v5): Metalis encardido e contra a luz; cabeça chacoalhando rápido demais e parando; olhos amarelos dentro das piscadas pretas; no escuro a cabeça entorta, o olho apaga, some todo som (1,1 s) e vem o susto; risada nasce no preto. Ele continua sem avançar: quem chega perto é a câmera.

## 28/12, depois de assistir a metade 1 da Parte 2 (9:18)
- "Os agentes não serviriam de nada. A primeira parte da parte 2 tá bugada. Cortou cenas, repetiu cenas, sem desenvolvimento."
- "Teve sons de inglês e tals, que perdeu a imersão."
- "Certos momentos ficava parado feito estátua esperando o outro atacar. Tem que melhorar isso. A tarde toda esperando."

## Depois de ver a metade 1 (28/12)
- "Certos momentos ficava parado feito estátua esperando o outro atacar"
- "Cara tudo bugado e tals / Tudo msm sem zueira, mal tem desenvolvimento / Se a primeira parte tá assim nem quero imaginar as outras cenas / Nunca faça isso"
- "Nem só isso como a luta e parte que vc mandou tá 100% bugado"
- Regra nova: nada sai sem os agentes assistirem ao vídeo MONTADO e o que eles acharem ser corrigido.

## 29/12, montagem final (v2)
- "Opa opa vi o negócio da bandeira / Não seria substituído por destruições de outras cidades": bandeiras e fábrica fora da fita do Igor; no lugar, Santa Clarissa, Monte Calvário, Cruz Formosa e Aulton sendo destruídas (imagens do trailer), com explosão no som.
- Lutas: consertos do relatório do diretor assistente aplicados na montagem (PUBLICO_VIDEO_LUTAS.md e DIRETOR_VIDEO_LUTAS.md).
