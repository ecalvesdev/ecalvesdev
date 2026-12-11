# Anti-padrões: a "cara de IA" e como sair dela

Cada item abaixo diz o que é, por que falha e o que fazer no lugar. Use como lente de auditoria.

O arquivo tem duas partes, e elas falham de jeitos diferentes:

- **Parte 1 (R1–R12): os que fazem um redesign fracassar.** São erros de processo, estrutura e verificação. A tela pode até ficar "bonita", mas o dono não percebe a mudança, o usuário se perde ou algo quebra onde ninguém olhou. Todos vieram de um projeto real e custaram rodadas inteiras de retrabalho. Confira estes primeiro.
- **Parte 2 (1–46): os que dão "cara de IA".** São sinais visuais de template. Um único sinal já derruba o valor percebido, porque o olho do usuário, mesmo leigo, reconhece o "template".

## Sumário
- **Parte 1:** [Processo e redesign](#processo) (R1–R3) · [Arquitetura e navegação](#arquitetura) (R4–R5) · [Mobile e consumidor](#mobile) (R6–R7) · [Superfícies, efeitos e movimento](#efeitos) (R8–R10) · [Código e verificação](#codigo) (R11–R12)
- **Parte 2:** [Cor](#cor) · [Superfícies e profundidade](#superficies) · [Tipografia](#tipografia) · [Layout e hierarquia](#layout) · [Ícones e imagens](#icones) · [Movimento](#movimento) · [Dados e conteúdo](#dados) · [Componentes](#componentes) · [UX](#ux)

---

# Parte 1 · Os que fazem um redesign fracassar

## Processo

**R1. Redesign tímido: reorganizar sem mudar a linguagem**
O agente move seções, troca quatro cards por uma faixa, ajusta espaçamentos e tokens, mas mantém a fonte, as superfícies, o formato dos botões, a navegação e o tratamento das imagens.
*Por que acontece:* orientações como "preserve a identidade" e "comece pelos tokens" são lidas como "não mude nada que dê para ver". Mudar pouco parece seguro.
*Por que falha:* melhorias de hierarquia são reais, mas invisíveis para quem não é designer, e é essa pessoa que aprova. Ela pediu "outro nível" e recebeu a mesma tela arrumada. No caso real foram três rodadas até alguém mostrar opções de verdade.
*Como perceber:* coloque antes e depois lado a lado. Se é preciso procurar a diferença, é tímido. Outro sinal: a lista de mudanças só tem verbos como "mover", "reorganizar" e "ajustar espaçamento".
*Faça:* contrato do redesign (o que é intocável de verdade, normalmente só logo e tons de cor) → prancha com 3 direções radicalmente diferentes → aplicar a escolhida por inteiro: fonte, superfícies, componentes, navegação e imagem. Feche com o teste do leigo. Ver `redesign.md`.
*Cuidado com o oposto:* se o pedido foi pontual ("melhora o espaçamento dessa tabela"), mudança pequena é a resposta certa. Diferencie "arruma isso" de "leva para outro nível".

**R2. Fonte genérica mantida por "ser da marca"**
Manter a fonte do manual de marca, ou a que já estava no projeto, mesmo quando ela é genérica, desenha mal em tamanhos pequenos ou envelhece a interface.
*Por que falha:* a fonte está em 100% das telas, então é a mudança de maior impacto percebido por pixel. Mantê-la congela a percepção, faça o que fizer no resto. Em produtos pequenos, a "fonte da marca" quase sempre foi escolhida às pressas junto com o logo e não é um ativo protegido. No caso real, o dono disse depois que a fonte era o que mais o incomodava, mas ninguém tinha perguntado.
*Faça:* no contrato, pergunte sobre a fonte explicitamente e já com uma proposta. Mostre a mesma tela com 2 ou 3 pares de fontes na prancha. Se a fonte for mesmo intocável (registrada, usada em embalagem e fachada), mantenha-a no logo e nos títulos de marketing e escolha uma fonte de interface que converse com ela. Catálogo de pares em `direcoes-visuais.md`.

**R3. Pedir decisão de gosto por texto**
Descrever direções em palavras ("Opção A: minimalista e técnica; Opção B: editorial e calorosa") e pedir ao dono que escolha, ou pior, escolher sozinho e aplicar no app inteiro.
*Por que falha:* cada pessoa imagina uma coisa diferente para "editorial". A escolha feita no texto vira surpresa (e retrabalho) quando aparece na tela. Quem não é designer não consegue avaliar uma descrição, mas reage na hora a uma imagem.
*Faça:* protótipos HTML de alta fidelidade das 3 direções, com conteúdo e fotos reais, capturados como imagem (`assets/prancha-direcoes.html`, `scripts/capturar.sh`). Uma decisão por vez, sempre com prévia. A auditoria de arquitetura vem antes da prancha (as abas propostas aparecem nela), mas a primeira pergunta ao dono é a direção visual e a segunda, o mapa de áreas. Se a queixa principal for de estrutura, inverta.

## Arquitetura

**R4. Home logada igual à vitrine, e perfil misturado com início**
A área logada abre num "Início" com hero e cards de descoberta parecidos com os da página pública. O perfil traz atalhos de uso. A pessoa não sabe se está comprando, usando ou configurando.
*Por que falha:* cada área tem um job diferente: descobrir algo novo, usar o que já é meu, gerenciar a minha conta. Quando os layouts se parecem, o usuário perde o mapa mental e não acha o que comprou. Num guia de viagem para turistas, quem tinha pago abria o app e via de novo a vitrine de vendas.
*Como perceber:* tampe o título e o item ativo do menu. Se não dá para saber em que área você está, as áreas não estão diferenciadas.
*Faça:* três áreas com job e layout próprios. **Descobrir** é igual para todos, e quem está logado ganha só uma faixa pessoal ("Continue de onde parou", "Seus guias"). **Meus itens** mostra cartões de uso com atalhos, sem cara de vitrine. **Conta** tem layout próprio, com menu de seções e o cartão da pessoa. A barra de navegação é a mesma em todas as páginas de quem está logado. Ver `arquitetura-e-navegacao.md`.

**R5. Busca ou listagem vazia para quem ainda não comprou**
A busca pública só devolve o que é gratuito (cidades, categorias), porque o conteúdo pago está bloqueado no banco por permissão. Quem mais precisa ser convencido vê uma busca pobre ou vazia.
*Por que falha:* a busca é a vitrine. Resultado vazio comunica "não tem nada aqui" e mata a conversão. O bloqueio está certo para os detalhes, mas errado para a existência do conteúdo.
*Faça:* uma prévia pública. Um endpoint, view ou função dedicada devolve só os campos seguros (nome, categoria, foto, nota, "tem cupom") e mantém fechado o que é o valor em si (endereço, código, roteiro completo). Não afrouxe a permissão da tabela inteira para isso: um `select *` esquecido vaza o que é pago. Na interface, o item da prévia tem a mesma cara do item completo, com um selo discreto e uma ação contextual para obter acesso. Ver "Prévia pública de conteúdo pago" em `ux-saas.md`.

## Mobile

**R6. Opções escondidas atrás de um único botão no celular**
No desktop a busca tem três campos (Onde, Quando, Quem). No celular vira um botão "Para onde?" que abre uma folha com tudo empilhado. Variações: todos os filtros atrás de um ícone, abas que viram dropdown.
*Por que falha:* o que não se vê não existe. O rótulo do botão define o que a pessoa acha que dá para fazer: no caso real, o dono achou que a busca só tinha "onde". Economizar 40px de altura custou a funcionalidade.
*Faça:* mostre as opções também no celular, compactas. Na busca, três segmentos lado a lado com rótulo pequeno e valor. Tocar em um abre a folha em passos já naquele passo, com avanço automático. Em filtros, os mais usados ficam como chips roláveis visíveis e o resto em "Filtros (2)". Ver "Folha em passos" em `ux-saas.md`.

**R7. Tipografia e densidade de ferramenta B2B num app de consumidor**
Base de 13–14px, metadados de 11–12px, linhas densas e alvos de 32px num app usado no celular, na rua.
*Por que falha:* as regras de densidade de SaaS B2B pressupõem alguém sentado, diante de um monitor, usando a ferramenta o dia inteiro. No sol, com uma mão e com pressa, a mesma escala vira ilegível e os toques erram o alvo.
*Faça:* o modo consumidor: base de 15–16px, metadados de 13px ou mais, alvos de 44px, foto protagonista, barra de abas inferior. Ver `produto-consumidor.md`. O item 15 da Parte 2 vale para ferramenta B2B, não para este caso.
*Armadilha silenciosa:* a escala certa está nos tokens, mas um CSS base carregado depois deles reimpõe `font-size: 14px` no `body`, e ninguém percebe. O `assets/base.css` da skill lê `--text-body` por isso; confira o tamanho computado do corpo em 375px (DevTools → Computed), e não só o que está escrito nos tokens. As medidas de `componentes.md` também são de ferramenta: no consumidor, converta pela tabela do topo daquele arquivo.

## Efeitos

**R8. Card dentro de card nas seções de conta**
Página de Conta ou Configurações montada como um card grande, com um card por seção dentro e, dentro de cada seção, um card por item (endereço, cartão, compra). Três níveis de caixa.
*Por que falha:* telas de conta são longas e de leitura. Cada borda a mais é ruído, e cada nível come de 16 a 32px de padding lateral: em 375px sobra pouco para o conteúdo. É onde o "tudo em card" mais aparece, porque o agente trata cada grupo como um componente.
*Faça:* menu de seções (lateral no desktop; no celular, uma lista em que cada linha abre a seção) e o conteúdo da seção em lista com divisores: rótulo à esquerda, valor, "Editar" à direita. Um único nível de contêiner. Cartão só para o que é um objeto de verdade: o cartão da pessoa (avatar, nome, números) e uma compra.

**R9. Blur em tudo, ou blur que não funciona**
Duas falhas opostas com o mesmo efeito. (a) Vidro em cards, seções e no fundo da página: pesa no desempenho, reduz contraste e, quando tudo é vidro, nada parece flutuar. (b) Um menu suspenso translúcido **sem desfoque nenhum**, com a página nítida atrás da lista, porque o cabeçalho pai tem `backdrop-filter`.
*Por que (b) acontece:* um elemento com `backdrop-filter` vira "raiz de fundo" (backdrop root) para os descendentes. O menu dentro dele só desfoca o que está dentro do cabeçalho, e não a página. O mesmo vale para ancestrais com `filter`, `opacity` menor que 1, `mask` ou `clip-path`.
*Faça:* vidro só nas camadas que flutuam (menus, folhas, modais, barras fixas). Receita: branco a 74–86% + `saturate(1.8) blur(24px)` + borda interna clara de 1px + sombra suave. Scrim de modal com `blur(10px)`. Se uma barra com vidro contém menus, mova o vidro dela para um `::before` posicionado atrás do conteúdo. Tenha fallback sólido (`@supports not (backdrop-filter: blur(1px))`) e respeite `prefers-reduced-transparency`. Confira no Chrome de verdade, porque painéis de pré-visualização embutidos às vezes não renderizam `backdrop-filter`. Ver `assets/vidro.css` e `efeitos-e-movimento.md`.

**R10. Animação de entrada longa que esconde conteúdo**
Seções que começam invisíveis e entram em 0,6s, com escadinha de 80ms entre itens. Listas que só aparecem quando rolam até a tela.
*Por que falha:* o conteúdo fica invisível justamente quando a pessoa olha. Em aba em segundo plano, em screenshots e em alguns painéis, a animação congela ou nem roda, e a página fica em branco. Repetida a cada navegação, cansa, e tem cara de site de template, não de produto.
*Faça:* entrada de 200ms ou menos, só opacidade e um deslocamento de 4 a 8px. O conteúdo precisa estar visível se a animação não rodar: nada de `opacity: 0` na classe base esperando um JS ou um IntersectionObserver acrescentar a classe de entrada. Escadinha só em listas curtas, com o total abaixo de 250ms. Respeite `prefers-reduced-motion`. Ver `efeitos-e-movimento.md`.

## Codigo

**R11. Classe nova que sobrescreve uma classe global**
Criar `.stat-value { color: var(--ink) }` para a tela nova sem perceber que `.stat-value` já existia em outra tela, sobre fundo escuro. Resultado num caso real: preços invisíveis em produção, texto escuro sobre fundo escuro.
*Por que falha:* CSS global não tem escopo, e a regra que carrega por último vale em todas as telas. O agente só olha a tela em que está mexendo, então a regressão aparece justamente onde ninguém está olhando.
*Faça:* antes de criar uma classe, procure o nome no projeto (`grep -rn "stat-value" src`). Prefixe classes novas pela área (`.acc-`, `.disc-`, `.ops-`) ou use o escopo do framework (CSS Modules, componentes com estilo próprio). Um arquivo de CSS por área, cada um com um único dono. Depois de mudar algo global, reabra as telas antigas que usam aquele seletor ou token e confira o contraste. Ver `orquestracao.md`.
*O mesmo vale para CSS pronto que você cola.* Uma camada de vidro com `.modal { background: branco 86% }` parece inofensiva, mas em muitos projetos `.modal` é o invólucro de tela cheia, e a página inteira some atrás de um véu branco. Por isso o `assets/vidro.css` só liga as utilidades `.glass*`: os nomes genéricos ficam comentados até um `grep` confirmar que são o painel.

**R12. Entregar sem testar logado (e sem percorrer cada papel)**
Verificar só a página pública e as telas que abrem sem login, e declarar pronto porque "o build passou".
*Por que falha:* a maior parte do produto vive atrás do login, e cada papel vê telas diferentes: visitante, cliente sem compra, cliente com compra, parceiro, admin. No caso real, preços sumiram numa tela logada e a busca confusa no celular só aparecia tocando nela. Nada disso aparece no build.
*Faça:* contas de teste por papel (no seed do projeto), os fluxos principais percorridos clicando em 375px e em 1280px ou mais, prints de cada tela logada (`scripts/capturar.sh -S` com a sessão salva de cada papel), console aberto. Ver `verificacao.md`.

---

# Parte 2 · Os que dão "cara de IA"

## Cor

**1. Gradiente roxo→azul (ou roxo→rosa) em botões, títulos e fundos**
*Por que denuncia:* é a estética padrão de "startup de IA", vista em milhares de templates. Não diz nada sobre o produto.
*Faça:* accent sólido. Se a marca pedir um gradiente, use-o uma única vez como momento de marca (a borda da caixa de prompt, o logo, o painel do login).

**2. Texto em gradiente nos títulos**
*Faça:* título em `--text` com peso 600 e tracking negativo. A força vem da tipografia.

**3. Accent espalhado por tudo (links, ícones, bordas, badges, gráficos, títulos)**
*Por que denuncia:* quando tudo é destacado, nada é. A tela fica barulhenta e barata.
*Faça:* accent só na ação primária, no item ativo, no foco e na série principal. Todo o resto neutro.

**4. Preto puro (#000) com branco puro (#FFF), ou cinzas sem temperatura**
*Faça:* quase-preto com um toque de tom (#08090A, #0A0B0D) e quase-branco (#EDEEF0), sempre na mesma família.

**5. Badges arco-íris: cada status de uma cor saturada**
*Faça:* no máximo 4 cores semânticas, em versão suave (fundo a ~10%), ou ponto + texto.

**6. Sidebar com cada ícone de uma cor**
*Faça:* ícones monocromáticos em `--text-tertiary`. O ativo vira `--text`.

## Superficies

**7. Tudo dentro de card com `shadow-lg` + `rounded-2xl`**
*Por que denuncia:* é o default dos geradores. Fragmenta a tela em caixinhas que competem entre si.
*Faça:* agrupe por espaço e divisores. Card só para o que é de fato uma unidade (um painel de gráfico, um item de kanban). Sombras pequenas e com camadas.

**8. Card dentro de card dentro de card**
*Faça:* no máximo um nível de contêiner. Dentro dele, use divisores, títulos de seção e espaço. O lugar onde isso mais aparece são as telas de conta e configurações (ver R8).

**9. Separação tripla: borda forte + sombra grande + fundo diferente no mesmo elemento**
*Faça:* uma técnica por vez (borda fina **ou** sombra suave **ou** troca de superfície).

**10. Glassmorphism e blobs desfocados em tudo**
*Faça:* superfícies sólidas. Blur só em overlays (topbar rolada, menus, modais). A receita de vidro que funciona, e a armadilha que faz o desfoque sumir, estão em R9.

**11. shadcn/ui sem customização**
*Por que denuncia:* zinc + Inter padrão + raio 0,5rem + `shadow-sm` em card virou uma assinatura de "fiz com IA em 5 minutos".
*Faça:* aplique os tokens da direção no tema e ajuste os defaults (altura do botão, peso, tamanho do texto da tabela, borda dos cards).

**12. Bordas arredondadas demais (rounded-full em botão e input, rounded-3xl em painel) num app de dados**
*Faça:* raios de 6–8px em controles e 10–14px em painéis. Pill só em tags, avatares e status. Em produto de consumidor, raios maiores podem fazer parte da direção escolhida; o que denuncia é o raio enorme por padrão, sem intenção.

## Tipografia

**13. Fonte padrão por omissão, ou Space Grotesk / Poppins como "fonte moderna"**
*Faça:* uma fonte de produto com bom desenho em tamanhos pequenos (Inter, Geist, Instrument Sans, Hanken Grotesk) e uma mono para dados técnicos. Em produto de consumidor, um par com personalidade (serifa nos títulos + sans no texto, por exemplo) costuma valer mais. A fonte herdada "da marca" também entra aqui quando é genérica (ver R2).

**14. Bold (700/800) em tudo e títulos enormes**
*Faça:* 600 nos títulos, 500 em rótulos e botões, 400 no texto. Títulos de página de 20–24px em ferramenta. A hierarquia vem da cor do texto.

**15. Texto de 16px em tudo, como num blog, numa ferramenta B2B**
*Faça:* base de 13–14px em ferramenta de uso intenso no desktop, com tabelas e menus em 13px. Em app de consumidor no celular vale o contrário: 15–16px de base (ver R7).

**16. Números proporcionais em tabelas e KPIs (os dígitos "dançam")**
*Faça:* `tabular-nums` sempre que números se comparam.

**17. Title Case Em Português ("Criar Novo Projeto")**
*Faça:* sentence case ("Criar novo projeto").

## Layout

**18. "Welcome back, John! 👋" gigante no topo do dashboard**
*Por que denuncia:* ocupa o espaço mais valioso da tela com zero informação.
*Faça:* título objetivo + o que precisa de atenção agora ("3 faturas vencem hoje").

**19. Quatro cards de KPI idênticos com ícone em bolinha e "+12,5% vs last month"**
*Faça:* faixa única dividida por linhas finas, com uma métrica protagonista, contexto de comparação e cor do delta pela semântica (ver `dados-e-graficos.md`).

**20. Grade de três "feature cards" iguais dentro do app**
*Faça:* apresente as funcionalidades no contexto em que são usadas, ou num checklist de ativação.

**21. Tudo centralizado**
*Faça:* alinhe à esquerda numa grade. Centralize só empty states, auth e diálogos curtos.

**22. Densidade errada: padding de 32px em linha de tabela, ou cockpit lotado sem hierarquia**
*Faça:* a densidade da direção escolhida, com alinhamento rígido e respiro entre seções (e não dentro de cada item).

**23. Dois ou mais botões primários competindo**
*Faça:* uma primária por contexto. As demais secundárias, ghost ou dentro de `⋯`.

## Icones

**24. Emoji como ícone (🚀 📊 💰) na navegação, nos cards ou nos títulos**
*Faça:* um set de ícones (Lucide, Phosphor, Tabler) em 16px e traço de 1,5.

**25. Ícone em todo rótulo, botão e título**
*Faça:* ícones onde ajudam a escanear (navegação, ações frequentes, status). Títulos e rótulos de formulário raramente precisam.

**26. Sets de ícones misturados (traço fino ao lado de sólido grosso)**
*Faça:* um set e um peso só.

**27. Ilustrações genéricas 3D ou bonecos estilo unDraw**
*Faça:* fragmentos da própria UI, ícone em contêiner sutil, ou ilustração de traço fino monocromática. Em produto de consumidor, foto real do conteúdo vale mais que qualquer ilustração.

## Movimento

**28. `hover:scale-105` em cards e botões**
*Por que denuncia:* parece site de template e faz o layout "pular".
*Faça:* mudança de fundo/borda/sombra em 120–150ms.

**29. Animações bounce/spring exageradas, tudo entrando com fade-up em cascata**
*Faça:* ease-out curto e sem overshoot. Animação de entrada só onde há continuidade (abrir menu, sheet, novo item na lista). Quando a entrada esconde o conteúdo até terminar, o problema deixa de ser estético e vira de uso (ver R10).

**30. Elementos animando em loop sem motivo (pulse no CTA, gradiente girando)**
*Faça:* movimento contínuo só para estados contínuos (ao vivo, processando).

## Dados

**31. John Doe, Jane Smith, Acme Inc, Lorem ipsum, example@email.com**
*Por que denuncia:* grita "protótipo" e impede de avaliar o design com conteúdo real.
*Faça:* nomes, empresas e textos plausíveis e locais (Mariana Couto, Lumen Odontologia, ana@lumen.com.br), com tamanhos variados.

**32. Números redondos e perfeitos (1.000, 50%, $10,000, +12,5% em todos)**
*Faça:* números quebrados e coerentes entre si (o total bate com a soma, a variação bate com os valores).

**33. Formato americano num produto brasileiro ($1,234.56, 10/12/2026 ambíguo)**
*Faça:* `Intl` com pt-BR (R$ 1.234,56 · 12 out).

**34. Gráfico com estilo padrão de biblioteca (multicolorido, grid em xadrez, legenda gigante, pontos em todo dado)**
*Faça:* o estilo de `dados-e-graficos.md`: grid horizontal fino, série protagonista no accent, tooltip estilizado, sem pontos em repouso.

**35. Pizza com 8 fatias, gráfico 3D, dois eixos Y**
*Faça:* barras horizontais ordenadas, donut de até 4 fatias, ou dois gráficos.

## Componentes

**36. Botões "Submit", "Click here", "OK"**
*Faça:* verbo + objeto ("Salvar cliente").

**37. Item ativo da sidebar com fundo de cor forte + texto branco**
*Faça:* fundo `--surface-active` com texto `--text`.

**38. Inputs sem estados (foco, erro, desabilitado) ou com o foco padrão azul do navegador**
*Faça:* os estados de `componentes.md` e o foco de `assets/base.css`.

**39. Modal para tudo (ver detalhes, editar, configurar)**
*Faça:* sheet lateral para ver/editar sem perder contexto, edição inline para propriedades, modal só para tarefas curtas e focadas. No celular, folha de baixo para cima.

**40. Tabela com zebra, bordas verticais em todas as células e tudo centralizado**
*Faça:* só divisores horizontais, texto à esquerda, números à direita, hover em vez de zebra.

## UX

**41. Spinner central em tela inteira para qualquer carregamento**
*Faça:* skeleton no formato do conteúdo, só na área que carrega.

**42. Empty state "No data found" com uma nuvem triste**
*Faça:* explique o que vai existir aqui, o valor e a ação para começar (ver `componentes.md`). Se o vazio é porque a pessoa ainda não tem acesso, o problema é outro (ver R5).

**43. "Tem certeza?" para toda ação**
*Faça:* desfazer para o reversível, confirmação explícita só para o irreversível.

**44. Erro genérico ("Something went wrong")**
*Faça:* o que aconteceu + o que fazer + tentar de novo.

**45. Copy de marketing dentro do produto ("Unlock your full potential 🚀")**
*Faça:* texto funcional e direto.

**46. Nenhum atalho de teclado, nenhuma busca global**
*Faça:* ⌘K + os atalhos básicos de `ux-saas.md`, visíveis em tooltips. Em app de consumidor no celular, o equivalente é uma busca sempre a um toque e os valores recentes já preenchidos.
