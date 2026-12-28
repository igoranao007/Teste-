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
- [ ] R13: Metalis olha pro Nicolas quando fala com ele
- [ ] R13: Phantom fala com o Metalis limpando as lâminas e guardando nas costas
- [ ] R13, fim: risada do Metalis, corta no rosto do Corsa, UMA asa cresce devagar e cobre o rosto; os dois no mesmo lugar, um de frente pro outro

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
- [ ] Pose, asa-escudo na diagonal e impacto iguais à referência (R13, último plano)
> "Sei lá / Essa asa tá estranho e duro"
- [ ] Refazer a asa: arco curvo (sem quina), penas em leque com sobreposição, abrindo em onda, com atraso e balanço, e cedendo quando leva o golpe
> "Essa cena final aí não gostei não / Antiga era melhor pq é mais suspense do que está por vir"
- [ ] Final da cabana volta a ser o antigo: SEM golpe, SEM clarão. Corta antes do ataque chegar

- [x] Asa refeita: curva, penas em leque, mola (não é mais dura)
- [x] Final da cabana de volta ao suspense da versão antiga: o golpe nunca aparece. Mandado com som em 28/12
- [x] Cadeira do Corsa com o vídeo que o diretor mandou
