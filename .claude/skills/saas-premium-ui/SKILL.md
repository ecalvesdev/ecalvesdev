---
name: saas-premium-ui
description: 'Design de produto premium (UI + UX) para qualquer app, sistema, SaaS, plataforma, app mobile ou PWA, B2B ou B2C. Cria telas novas, faz redesign com mudança que o dono enxerga e audita o que existe. Tira a "cara de IA" e de template com direções visuais em protótipo para o dono escolher, pares de fontes premium, tokens, arquitetura de navegação, padrões de celular, componentes com medidas exatas e verificação logada em 375 e 1280px. Use sempre que o usuário for criar, melhorar, redesenhar, organizar ou auditar qualquer tela, mesmo sem dizer "design": dashboard, CRM, painel admin, tabela, busca, checkout, perfil, onboarding, configurações, login, home de app. Gatilhos: "deixa mais bonito", "deixa profissional", "tá com cara de template", "tá com cara de IA", "não mudou nada", "quero um design de alto nível", "design premium", "redesign do app", "organizar a navegação", "a tela tá confusa", "melhorar UX", "melhora a UI", "estilo Linear", "estilo Airbnb", "improve the UI".'
---

# SaaS Premium UI

Esta skill faz um produto digital parecer caro e ser fácil de usar: o tipo de app em que a pessoa sente a qualidade antes de usar a primeira funcionalidade. Vale para ferramenta de trabalho (B2B: CRM, painel, admin, analytics) e para produto de consumidor (B2C: viagem, compras, saúde, educação, finanças pessoais), no desktop, no celular e em PWA.

## Por que telas feitas por IA parecem genéricas

Sem direção, o modelo escolhe a média estatística do que já viu: shadcn sem customização, gradiente roxo, quatro cards de KPI idênticos com ícone em bolinha, tudo em card com sombra e um "Bem-vindo de volta, João!" gigante no topo.

No redesign o vício é outro, e sai igualmente caro: o modelo protege o que já existe. Mantém fontes, superfícies e navegação, e só reorganiza blocos. As melhorias são reais, mas o dono olha e diz "não mudou nada". Ele tem razão, porque uma mudança que um leigo não enxerga não foi entregue.

Premium se apoia em quatro coisas:

1. **Intenção.** Cada decisão tem um motivo ligado ao usuário e à tarefa.
2. **Restrição.** Menos cor, menos caixas, menos efeitos. O pouco que sobra ganha peso.
3. **Densidade de detalhe.** O acabamento de 1% que ninguém nota sozinho, mas que todo mundo sente no conjunto.
4. **Mudança visível.** Quando o pedido é transformar, fonte, superfícies, imagem e navegação mudam de verdade, e o dono escolhe a nova linguagem olhando para ela, não lendo sobre ela.

## Escopo

Use para o **produto**: área logada, telas do app e as páginas públicas que fazem parte do uso (home de descoberta, busca, página de item, checkout). Em landing page de marketing os fundamentos daqui continuam valendo, mas o foco é a interface de uso diário, a que precisa ser bonita na milésima vez que alguém abre, não só na primeira.

## Escolha o modo

Identifique o modo antes de qualquer coisa, porque cada um tem uma entrega e portões diferentes.

| Modo | Quando | Entrega | Portões |
|---|---|---|---|
| **A · Novo** | a tela ou o produto ainda não existe ("cria o dashboard", "monta a tela de clientes", "começa o app") | tela ou produto funcionando, num sistema visual coerente | 2, 3 e 5 (veja a matriz) |
| **B · Redesign** | o produto existe e precisa mudar de cara ou de organização ("deixa mais bonito", "tá com cara de template", "não mudou nada", "quero design de alto nível", "reorganiza a navegação") | nova linguagem aplicada no produto (ou na área pedida), com antes e depois | 1 a 5 |
| **C · Revisão** | o pedido é opinião ou diagnóstico ("o que tá errado aqui?", "audita", "dá uma nota", "isso tá bom?") | relatório com nota, problemas por severidade e próximo passo | nenhum bloqueia; os cinco servem de lente, com prints como evidência |

Casos de fronteira:

- **"Melhora essa tela" sobre algo que já existe é modo B**, mesmo sendo uma tela só. Escala pequena não autoriza mudança tímida: a tela ainda precisa passar no teste do leigo.
- **Tela nova dentro de um produto com sistema visual bom é modo A, seguindo o sistema existente.** Não invente uma direção para uma tela só, porque o produto passaria a ter duas linguagens. Se o sistema existente for fraco, construa bem dentro dele e sugira o redesign em uma frase.
- **Revisão que termina em "então arruma" vira modo B**, e o relatório já serve como o "antes".

## Os portões

Portão é um ponto em que o trabalho só avança quando uma condição é verdadeira. Eles existem porque os erros mais caros desta skill (redesign invisível, direção que o dono não queria, regressão em produção) só aparecem tarde, quando corrigir custa o projeto inteiro. A numeração abaixo é a única da skill: o checklist e as referências usam os mesmos números.

1. **Contrato aceito.** Uma lista curta do que é intocável e do que é negociável, confirmada pelo dono. Sem contrato, o modelo trata "identidade da marca" como "tudo que já existe", e o redesign sai tímido.
2. **Arquitetura conferida.** Cada área tem um job distinto e um layout que deixa esse job evidente, as páginas públicas têm o estado logado desenhado e a mesma pessoa vê a mesma navegação em todo lugar. Estrutura confusa o dono descreve como "design feio", e nenhum pixel conserta.
3. **Direção escolhida por imagem.** Duas ou três direções realmente diferentes, como protótipo de alta fidelidade com conteúdo real, e o dono escolhe olhando. Gosto se decide com imagem: descrição em texto gera um "pode ser" vago e retrabalho depois.
4. **Teste do leigo passou.** Com o antes e o depois lado a lado, uma pessoa que não é designer diria em 3 segundos que é outro produto, e melhor? Se a resposta honesta for "ficou mais arrumadinho", volte e mude o que se vê: fonte, superfícies, tratamento de imagem, navegação.
5. **Verificado de verdade.** Renderizado e percorrido em 375px e 1280px+, logado em cada papel (visitante, cliente, parceiro, admin, o que o produto tiver), clicando nos fluxos principais, com console limpo e sem regressão nas telas que já existiam (contraste, classes homônimas). Código que compila não é tela verificada.

**Qual portão vale para cada pedido.** Esta é a única matriz; o checklist aponta para ela.

| Portão | Ajuste pontual ("arruma o espaçamento") | Tela nova num sistema que já tem direção | Produto novo (modo A) | Redesign (modo B) |
|---|---|---|---|---|
| 1 · Contrato | não se aplica | não se aplica | não se aplica: ainda não há o que preservar | obrigatório |
| 2 · Arquitetura | só se mexer em navegação | se a tela cria ou muda uma área | obrigatório | obrigatório |
| 3 · Direção por imagem | não se aplica | não se aplica: use a direção existente | obrigatório com dono disponível; sem dono, veja abaixo | obrigatório |
| 4 · Teste do leigo | não se aplica | não se aplica | não se aplica: não há "antes" | obrigatório |
| 5 · Verificação | a tela em 375 e 1280, sem regressão | completa nas telas tocadas | completa | completa, com antes e depois |

Classifique pelo que o pedido quer dizer, não pelo tamanho. "Deixa mais bonito", "tá com cara de template", "quero um design mais refinado" e "leva para outro nível" pedem linguagem nova, mesmo sobre uma tela só. Na dúvida, trate como redesign: errar para o lado tímido custa rodadas inteiras de retrabalho, e errar para o lado ousado custa só uma escolha diferente na prancha.

### Quando ninguém pode escolher

Em pedido de uma tacada só (pipeline automático, "faz aí que depois eu vejo", ninguém para responder), não pare esperando resposta, porque uma entrega boa é um ponto de partida melhor do que uma pergunta sem dono:

- Infira o contrato sendo conservador no que é marca (logo, tons de cor, conteúdo, funcionalidades, rotas) e ousado no resto. Fonte "do manual" entra como negociável. Tire o modo (ferramenta ou consumidor) dos sinais que o projeto já dá: README, comentários, dados de acesso, rotas, meta viewport.
- Escolha a direção mais forte para o contexto. Em redesign, prefira a que mais se afasta do estado atual sem trair o produto, porque errar para o lado tímido custa o retrabalho inteiro, e errar para o lado ousado custa um ajuste.
- Aplique, passe os portões 4 e 5 você mesmo e, na entrega, declare o contrato que assumiu e mostre as alternativas em uma frase: *"Também considerei uma linha mais técnica (Geist, densa, estilo Linear) e uma mais calorosa (raios generosos, superfícies claras). Se quiser comparar, monto as pranchas."*

## Modo B · Redesign em sete passos

Leia `references/redesign.md` antes de começar. O resumo:

1. **Fotografe o antes.** Prints das telas principais em 375 e 1280, deslogado e logado em cada papel. As públicas saem com `scripts/capturar.sh <url>`; as logadas, com `scripts/capturar.sh <url> -S .auth/<papel>.json`, depois de salvar a sessão de cada conta de teste (`references/verificacao.md`). Sem o antes não existe teste do leigo, nem conversa concreta com o dono.
2. **Feche o contrato (Portão 1).** Costuma ser intocável: logo ou símbolo, os tons de cor da marca, conteúdo, funcionalidades, rotas e dados. Costuma ser negociável: fontes, layout, navegação, componentes, superfícies, tratamento de imagem, densidade e raios. Fonte do manual de marca não é sagrada quando é genérica ou ruim: pergunte e mostre a alternativa na prancha. Mande as duas listas ao dono numa mensagem curta.
3. **Revise a arquitetura (Portão 2)** antes de prototipar, porque a prancha já desenha as abas e as áreas propostas. Se a estrutura mudar, ela vira uma decisão separada, com esboço (a ordem das perguntas está em "Entrega").
4. **Prototipe 2–3 direções (Portão 3).** Use `assets/prancha-direcoes.html`: por direção, três telas de celular (390×844) e uma de desktop, com o conceito em uma frase, o par de fontes e a paleta. As direções precisam ser diferentes de verdade (outra fonte, outro tratamento de superfície, outra navegação), não três tons da mesma ideia. Use conteúdo e fotos reais do produto, capture as pranchas e mostre as imagens. Se o dono misturar ("a fonte da B com as cores da A"), resolva a mistura numa direção só e mostre de novo.
5. **Aplique na ordem de impacto:** fundação (fontes, tokens, base, shell e navegação, componentes base) → telas → estados → detalhes. O protótipo escolhido é a referência fiel: quando o app divergir dele, quem muda é o app. Em app com muitas telas, leia `references/orquestracao.md` (fundação primeiro, telas em paralelo com cada agente dono dos seus arquivos, integração, verificação).
6. **Passe no teste do leigo (Portão 4)** com o antes e o depois lado a lado.
7. **Verifique (Portão 5) e entregue** com prints, na linguagem do dono.

## Modo A · Novo

- **Produto inteiro sem sistema visual:** siga o processo completo, com o mapa de áreas (Portão 2) antes da primeira tela. Se o dono estiver disponível, mostre 2–3 direções na prancha antes de construir (Portão 3). Prototipar custa uma hora; refazer o produto com outra cara custa dias.
- **Tela nova num produto que já tem sistema:** leia os tokens, componentes e fontes que existem e trabalhe dentro deles, aplicando a qualidade desta skill (hierarquia, estados, dados reais, detalhes).

## Modo C · Revisão

Renderize as telas e use os prints como evidência. Pontue com a rubrica de `references/checklist.md` (parte 2), use `references/anti-padroes.md` como lente e confira a arquitetura (áreas, estado logado, navegação no celular). Entregue a nota, os problemas por severidade (crítico, alto, médio), as 3 correções de maior impacto e qual modo resolve. Não altere código a menos que peçam.

## O processo (modos A e B)

Siga em ordem. Cada etapa reduz o risco da seguinte.

### 1. Leitura do produto

Antes de escrever código, entenda o que está sendo desenhado:

- **Domínio e persona.** Dev, financeiro, vendedor, gestor, turista, paciente, aluno.
- **Tipo de produto.** Ferramenta de trabalho (B2B: uso intenso, muita informação, eficiência) ou produto de consumidor (B2C: uso ocasional, confiança e desejo pesam tanto quanto a função). Muitos produtos têm os dois: um marketplace tem a área do cliente (consumidor) e os painéis do parceiro e do admin (ferramenta). Cada área recebe o seu modo, com os mesmos tokens.
- **Dispositivo e contexto.** Mesa com monitor grande, ou celular na rua, no sol, com uma mão e pressa. Quando o uso principal é no celular, o desenho começa em 375px e o desktop é a adaptação.
- **Papéis.** Quem entra (visitante, cliente com e sem compra, parceiro, admin) e o que cada um vê. Isso define a navegação de cada um e as contas de teste da verificação.
- **O job da tela.** A única coisa que o usuário veio fazer ali. Se você não consegue dizer em uma frase, a tela vai sair confusa.
- **Ativos e restrições.** Logo, cores, fotos reais, stack, componentes em uso; público mais velho, acessibilidade, setor regulado. Restrição real vence a estética.

Os dois modos de produto pedem escalas diferentes. Aplicar o modo ferramenta num app de consumidor deixa tudo pequeno e frio; o contrário deixa a ferramenta lenta e infantil.

| | Modo ferramenta (B2B) | Modo consumidor (B2C, celular) |
|---|---|---|
| Texto base | 13–14px | 15–16px, metadados a partir de 13px |
| Alvos | controles de 28–36px | toque de 44px ou mais |
| Navegação | sidebar de ~240px + topbar de ~48px | barra de abas inferior (4–5 abas) no celular, top nav no desktop |
| Densidade | alta, linhas de 36–44px | média, um assunto por bloco |
| Imagem | fragmentos da própria UI | foto real como protagonista |
| Escolhas | menus, filtros, tabelas | folhas (bottom sheets), passos, cartões |
| Referências | Linear, Vercel, Stripe, Attio | Airbnb, Apple, bancos digitais |

Para o modo consumidor, leia `references/produto-consumidor.md`.

Declare a leitura em uma linha antes de começar:

> **Leitura:** CRM para SDRs que passam o dia na ferramenta · modo ferramenta · job da tela: decidir quem abordar agora · direção Graphite · densidade alta.

> **Leitura:** guia de viagem para turistas, uso no celular na rua · modo consumidor · áreas: Descobrir, Meus guias, Conta · job da home: achar o que fazer hoje · foto protagonista.

Se a leitura for ambígua e a resposta mudar tudo, faça **uma** pergunta. Se der para inferir, decida e siga.

### 2. Arquitetura de informação antes do pixel (Portão 2)

Muito do que o dono chama de "tela feia" ou "confusa" é estrutura: duas áreas que parecem iguais, o que é "meu" misturado com a vitrine, uma opção que some no celular. Pixel bonito não conserta isso, então confira antes:

- **Cada área tem um job e um layout próprios.** Padrão comum em consumidor: *Descobrir* (buscar e explorar, igual para todos), *Usar o que é meu* (o que comprei ou criei, com atalhos, sem cara de vitrine) e *Conta* (perfil, compras, segurança, ajuda, com menu próprio). Em B2B: trabalho do dia (listas, inbox), análise e configuração.
- **Páginas públicas têm estado logado.** Para quem entrou, a home de descoberta ganha uma faixa pessoal ("Continuar de onde parou", "Seus guias"), em vez de virar uma segunda home com um hero parecido.
- **A navegação é a mesma em todos os shells.** Quem está logado vê as mesmas abas em todas as páginas, públicas ou não.
- **Nada essencial fica escondido atrás de um botão no celular.** Se a busca tem três campos no desktop, os três aparecem no celular. Tocar num deles abre uma folha em passos, com avanço automático para o próximo.
- **Conteúdo pago tem prévia pública.** Nome, foto, categoria e o que a pessoa ganha ao comprar ficam visíveis; os detalhes, fechados. Busca que volta vazia para quem ainda não comprou mata a venda.

Padrões, exemplos e a folha de busca em passos: `references/arquitetura-e-navegacao.md`.

### 3. Direção, fontes e tokens

| Direção | Personalidade | Use para | Inspiração |
|---|---|---|---|
| **Obsidian** | escuro, técnico, preciso | dev tools, IA técnica, automação, infra | Linear, Raycast |
| **Graphite** | neutro, monocromático, denso | B2B, analytics, admin, CRM, operações | Vercel, Attio |
| **Porcelain** | claro, quente, editorial, calmo | produtividade, conteúdo, educação, criadores | Notion, Arc, Craft |
| **Ledger** | sóbrio, exato, confiável | fintech, contabilidade, jurídico, ERP | Mercury, Ramp |
| **Aurora** | escuro com luz controlada | IA generativa, ferramentas criativas | v0, Runway, Perplexity |
| **Editorial fotográfica** | claro, foto sangrada, serifa nos títulos, linhas finas | consumidor com conteúdo visual: viagem, gastronomia, imóveis, eventos | Airbnb, Apple, revistas |
| **Consumidor caloroso** | claro, macio, raios generosos, superfícies tintadas | consumidor do dia a dia: saúde, finanças pessoais, hábitos, educação | bancos digitais, apps de bem-estar |

Tokens completos, CSS pronto e detalhes-assinatura de cada uma estão em `references/direcoes-visuais.md`. Se o produto já tem cores de marca, use a direção como esqueleto e aplique os tons da marca (o arquivo mostra como fazer isso sem quebrar contraste).

**A fonte é a maior alavanca de mudança percebida.** Trocar o par de fontes muda a cara do produto mais do que qualquer outra decisão isolada, e manter uma fonte genérica anula boa parte do resto. Escolha um par do catálogo de `references/direcoes-visuais.md` com intenção: uma sans de produto bem desenhada em tamanhos pequenos para a interface e, quando o produto pede personalidade (consumidor, editorial), uma display serifada ou com caráter só para títulos e números de destaque. Evite as fontes que o catálogo marca como genéricas ou datadas, inclusive quando vierem do manual: nesse caso, mostre a alternativa na prancha e deixe o dono decidir vendo.

**Tokens primeiro.** Componente não recebe hex solto. Monte as variáveis seguindo o contrato de tokens da direção (cor, tipografia, espaço, raio, sombra, movimento) e inclua `assets/base.css` depois delas (foco, seleção, scrollbar, números tabulares, `kbd`, skeleton, reduced motion). O `base.css` lê o tamanho do corpo de `--text-body`: as direções de consumidor definem 16px, e sem o token o corpo fica nos 14px de ferramenta. Em projeto existente, os tokens globais mudam o produto inteiro de uma vez, antes de tocar em qualquer tela.

**Nomes novos não podem colidir com os antigos.** Antes de criar uma classe ou variável, procure o nome no projeto e use um prefixo da área (`.app-stat`, não `.stat-value`). Uma classe homônima redefinida com `color: var(--text)` deixa invisível um preço que estava sobre fundo escuro, numa tela que você nem abriu.

### 4. Estrutura e hierarquia

- **Shell conhecido, de acordo com o modo.** Ferramenta: sidebar, topbar e área de conteúdo. Consumidor: barra de abas inferior no celular e top nav no desktop, com as mesmas abas. O usuário já sabe usar esses padrões (Lei de Jakob). Isso não impede trocar a navegação num redesign; impede inventar uma que ninguém sabe usar.
- **Uma ação primária por tela.** Todo o resto é secundário ou ghost. Dois primários lado a lado significam que ninguém decidiu o que importa.
- **Hierarquia por tipografia, espaço e alinhamento, não por caixas.** Antes de criar um card, pergunte se um divisor ou um espaço resolve. Card dentro de card quase nunca é a resposta.
- **Organize pelo job.** O que responde à pergunta principal vai no topo, maior. O que é de consulta vai depois, menor. No consumidor, a foto e o nome vêm antes dos metadados.

### 5. Componentes e efeitos

- Receitas com medidas exatas (de modo ferramenta; no consumidor, converta pela tabela do topo do arquivo) em `references/componentes.md`: shell, sidebar, topbar, botões, inputs, tabelas, badges, tabs, menus, command palette, modais, sheets, toasts, empty states, skeletons, configurações, auth, onboarding, billing.
- Dashboards, KPIs e gráficos: `references/dados-e-graficos.md`. Gráfico com o estilo padrão da biblioteca é um dos sinais mais fortes de tela genérica.
- Cartão com foto, barra de abas, folhas, onboarding curto e estados vazios de consumidor: `references/produto-consumidor.md`.
- **Vidro (estilo Liquid Glass) só no que flutua:** menus, paleta, modais, folhas e barras fixas. O conteúdo da página é sólido, porque é o desfoque que comunica "camada acima". A receita, a armadilha do pai com `backdrop-filter` (ele vira a raiz do desfoque e o menu filho fica translúcido sem desfocar a página) e os fallbacks estão em `references/efeitos-e-movimento.md`. A camada pronta está em `assets/vidro.css`: ponha `.glass`, `.glass-strong`, `.glass-bar`, `.glass-host` ou `.glass-scrim` no **painel** que flutua. Os seletores genéricos (`.menu`, `.modal`, `.topbar`) vêm comentados de propósito, porque em muitos projetos esses nomes são o invólucro de tela cheia, e o vidro ali apaga a página. Barra com `.glass-host` precisa estar posicionada (sticky, fixed ou relative), porque o vidro se ancora nela.
- **Movimento curto e que não esconde nada.** Entrada de até 200ms, só opacidade e um deslocamento pequeno. Conteúdo que depende da animação para aparecer fica invisível quando ela congela (aba em segundo plano, painel embutido, captura de tela).

### 6. Estados e dados reais

Interface premium parece viva e habitada.

- **Dados plausíveis.** Nomes reais e variados (brasileiros se o produto é BR), números quebrados (R$ 48.392,17; 12,4%), datas relativas ("há 3 min"), textos de tamanhos diferentes. Fotos reais do produto, não placeholders. Nada de "John Doe", "Acme Inc", "Lorem ipsum" ou "50%".
- **Estados projetados.** Vazio, carregando (skeleton no formato final), erro (causa + saída), parcial, sem permissão, sem compra (com a prévia e o caminho para comprar) e sucesso. Detalhes em `references/ux-saas.md`.
- **Não troque amplitude por estilo.** Num redesign, faça o inventário do antes (funcionalidades, colunas, filtros, ações, estados, tema escuro) e entregue pelo menos o mesmo. A versão mais bonita perde para a mais completa quando quem usa sente falta de algo que existia, e esse é o tipo de perda que o dono só descobre depois.

### 7. A camada de valor percebido

É o que separa "bonito" de "caro". Escolha os que fazem sentido para a tela, não todos em todo lugar:

- **Em qualquer produto:** anel de foco customizado e consistente; `::selection` com a cor de destaque; números tabulares onde números se alinham; datas relativas com a data absoluta no tooltip; microcopy com verbo específico ("Convidar membro", não "Enviar"), em sentence case e português natural.
- **Ferramenta:** command palette (⌘K) e atalhos visíveis em tooltips e menus; bordas finas com transparência e realce interno de 1px no escuro; ações que aparecem no hover da linha; copiar com feedback de ✓; toggles otimistas; indicador "ao vivo" onde há tempo real.
- **Consumidor:** foto grande com véu de leitura na cor da marca (não preto); estado pressionado visível em tudo que se toca; folhas que sobem com o vidro da camada flutuante; avanço automático em escolhas de vários passos; um objeto-assinatura ligado ao domínio (num guia de viagem, o cupom desenhado como bilhete de embarque).
- **Um único momento de marca por tela** (um gradiente, um brilho, uma textura, o objeto-assinatura) em vez de efeito espalhado.

### 8. Verificação (Portão 5, obrigatória)

A maior parte do produto vive atrás do login, e é lá que um redesign quebra sem ninguém ver. Siga `references/verificacao.md`; o mínimo:

- **Contas de teste por papel.** Crie as que faltarem (cliente com compra, cliente sem compra, parceiro, admin temporário) e entre com cada uma.
- **Larguras 375 e 1280+**, e 768 se houver layout intermediário. Use `scripts/capturar.sh`: o Chrome headless não desce abaixo de ~500px de largura, e o script contorna isso com um iframe. O iframe não leva a sessão (cookies e `localStorage` de outro site ficam bloqueados), então telas logadas saem com `-S`, que usa o Playwright com a sessão salva de cada papel.
- **Fluxos clicados, não só telas abertas:** busca, ação principal (comprar, criar, salvar), estado vazio, erro, abrir e fechar menus e folhas.
- **Contraste nas telas que já existiam**, procurando regressões causadas pelos tokens e classes novos.
- **Efeitos no Chrome real.** Painéis embutidos às vezes não renderizam `backdrop-filter` e congelam animações; confira antes de "corrigir" o que não está quebrado.
- **Uma ação primária por contexto:** conte os botões preenchidos acima da dobra em 375 e em 1280. Dois com o mesmo peso significam que ninguém decidiu o que importa.
- **Console sem erros**, build e tipos passando.

Depois rode o checklist de `references/checklist.md`. Corrija e só então entregue.

### 9. Entrega

O dono quase nunca é designer. Ele decide com imagem e linguagem simples, uma coisa por vez.

- **Mostre antes e depois lado a lado** (ou a prancha, na escolha de direção), em 375 e 1280.
- **Fale do que a pessoa vai ver e sentir:** "as fotos ocupam a largura toda e o preço aparece primeiro", e não "ajustei hierarquia e tokens".
- **Uma decisão por vez, sempre com prévia.** A auditoria de arquitetura acontece antes da prancha, e a prancha já mostra as abas propostas. Mas pergunte primeiro a direção visual, porque é a decisão que o dono toma em segundos, olhando, e ela destrava o resto. Depois venha o mapa de áreas, com esboço. A exceção é quando a queixa principal é de estrutura ("tá confuso", "não acho o que comprei"): aí o mapa vem primeiro. Nunca um questionário.
- **Resumo curto:** a leitura, a direção, as 3 a 5 decisões que mais fizeram diferença (e por quê), o que dá para personalizar e o que ficou para depois. Em pedido de uma tacada só, o contrato que você assumiu e as alternativas em uma frase.

## Princípios de fundo

As regras que guiam as decisões quando nenhuma receita cobre o caso.

**Cor é significado, não decoração.** Cerca de 90% da tela é neutra. O accent aparece em 5–10% da superfície: ação primária, item ativo, foco e série principal do gráfico. Cores secundárias da marca ganham um papel fixo (por exemplo, amarelo só para desconto). Quando tudo é colorido, nada se destaca.

**Neutros têm temperatura.** Cinza puro e preto puro parecem sem acabamento. Derive os neutros do tom da marca, levemente frios ou quentes, sempre da mesma família.

**Profundidade sutil.** Separe camadas com uma coisa por vez: borda fina **ou** sombra suave **ou** mudança de superfície. No escuro, elevação é superfície mais clara com realce interno, não sombra preta.

**Tipografia pelo modo.** Ferramenta: base de 13–14px. Consumidor: 15–16px, com metadados a partir de 13px. Em ambos: pesos 400, 500 e 600; tracking negativo nos tamanhos grandes (−0,01em a −0,03em); hierarquia mais pelo contraste de cor do texto do que pelo tamanho.

**Densidade intencional.** Ferramenta mostra muito sem parecer lotada (linhas de 36–44px, alinhamento rígido). Consumidor respira (um assunto por bloco, foto grande). Arejado demais numa ferramenta parece amador; denso demais num app de consumidor parece planilha.

**Movimento com função.** De 120 a 240ms, ease-out, sem bounce. Movimento serve para continuidade (abrir, fechar, reordenar) e feedback (pressionar, salvar). Nada anima em loop sem motivo, e `prefers-reduced-motion` é respeitado.

**Consistência rígida.** Um set de ícones, uma escala de espaço (múltiplos de 4px), um conjunto de raios, uma altura de controle por tamanho. O cérebro percebe inconsistência mesmo sem saber nomear, e lê isso como "feito às pressas".

**Coragem proporcional ao pedido.** Quem pede redesign está pedindo mudança visível. Preserve o contrato e mude o resto com convicção; prudência demais também é um erro de design.

## Sinais de "cara de IA" (evite)

Os mais comuns. A lista completa, com o porquê e a correção de cada um, está em `references/anti-padroes.md`.

| Sinal | Faça em vez disso |
|---|---|
| Gradiente roxo→azul/rosa em botão, título ou fundo | Accent sólido. Gradiente só como momento de marca, uma vez |
| 4 cards de KPI idênticos com ícone em bolinha colorida | Faixa única de métricas dividida por linhas finas, com uma métrica protagonista |
| Tudo em card com `shadow-lg` + `rounded-2xl` | Seções separadas por espaço e divisores. Card só para o que é de fato uma unidade |
| shadcn sem customização (zinc, Inter padrão, raio 0,5rem) | Tokens da direção escolhida aplicados no tema |
| Emoji como ícone, sets misturados, ícone em todo rótulo | Um set só (Lucide, Phosphor ou Tabler), 16px, traço 1,5, só onde ajuda a escanear |
| Badges arco-íris | Ponto + texto, ou badge suave (fundo a ~12%), com no máximo 4 cores semânticas |
| `hover:scale-105`, bounce, tudo entrando em cascata | Mudança de fundo/borda em 150ms; entrada de até 200ms que não esconde conteúdo |
| "Bem-vindo de volta, João!" gigante no topo | Título objetivo + o que precisa de atenção agora |
| John Doe, Acme, Lorem ipsum, números redondos, foto de banco genérica | Dados, textos e fotos reais e localizados |
| Gráfico com cores e grid padrão da biblioteca | Grid horizontal fino, eixos discretos, uma série em destaque, tooltip estilizado |
| Glassmorphism e blobs desfocados em tudo | Conteúdo sólido; vidro só em camadas flutuantes, com a receita de `efeitos-e-movimento.md` |
| Preto puro + branco puro | Quase-preto e quase-branco com temperatura |
| **Redesign tímido:** mesmas fontes, superfícies e navegação, blocos só reordenados | Contrato do que é intocável, 2–3 direções em protótipo, teste do leigo com antes e depois |
| **Fonte genérica mantida** "porque é a da marca" | Par do catálogo de fontes mostrado na prancha; a marca é o logo e os tons, a fonte se negocia |
| **Home logada igual à vitrine pública**, com um hero parecido | Descoberta igual para todos com uma faixa pessoal; o que é "meu" numa área própria, com layout próprio |
| **Opção escondida atrás de um botão no celular** ("Para onde?" que esconde datas e pessoas) | Campos visíveis lado a lado; tocar abre uma folha em passos com avanço automático |

## Stack

- **React + Tailwind + shadcn/ui** (Lovable, v0, Next.js, Vite). Mantenha os componentes do shadcn, que são acessíveis, e reestilize pelo tema e pelas classes. Mapeamento de variáveis em `references/direcoes-visuais.md`.
- **CSS próprio em app grande:** um arquivo de fundação (tokens, base, componentes compartilhados) e um arquivo por área (`app.css`, `public.css`, `admin.css`). Isso evita colisão de nomes e permite trabalhar áreas em paralelo.
- **HTML único** (protótipos, pranchas, artifacts): tokens no `:root` + Google Fonts + ícones por CDN.
- **Celular e PWA:** `100dvh` em vez de `100vh`, `env(safe-area-inset-*)` com `viewport-fit=cover` nas barras fixas, campos com fonte de pelo menos 16px (abaixo disso o iOS dá zoom ao focar), fotos com `aspect-ratio` e `object-fit: cover`.
- **Ícones:** Lucide (padrão), Phosphor ou Tabler. Um set por produto, 16px na ferramenta, 20–24px no consumidor e em empty states.
- **Gráficos:** Recharts (React), Chart.js ou ECharts (HTML), ou SVG inline para sparklines. Sempre reestilizados.
- **Fontes:** Google Fonts com `display=swap`, `next/font` ou `@fontsource`. Nunca a fonte do sistema por omissão.

## Referências

| Arquivo | Quando ler |
|---|---|
| `references/redesign.md` | Todo modo B: contrato do redesign, direções em protótipo e escolha, ordem de aplicação, teste do leigo |
| `references/orquestracao.md` | Redesign ou construção de app com muitas telas: fundação, telas em paralelo por posse de arquivo, integração, prompts para subagentes, namespacing de CSS |
| `references/arquitetura-e-navegacao.md` | Antes do pixel em qualquer produto com mais de uma área, login ou papéis; busca, abas, shells, estado logado, prévia de conteúdo pago |
| `references/produto-consumidor.md` | Produto B2C ou de uso principal no celular: escala, alvos de toque, foto, barra de abas, folhas, estados vazios, onboarding |
| `references/direcoes-visuais.md` | Sempre: tokens, fontes e assinatura da direção; catálogo de pares de fontes; aplicar no Tailwind/shadcn; trocar o accent pela cor da marca |
| `references/componentes.md` (modo ferramenta) | Ao construir qualquer componente ou layout: medidas exatas e trechos de código. As medidas são de ferramenta; no modo consumidor, a tabela de conversão no topo do arquivo manda para `produto-consumidor.md` |
| `references/dados-e-graficos.md` | Dashboards, KPIs, gráficos, tabelas numéricas, formatação de números |
| `references/efeitos-e-movimento.md` | Vidro, desfoque, sombras, elevação e animação de entrada |
| `references/ux-saas.md` | Fluxos, estados, formulários, feedback, permissões, teclado, acessibilidade, responsivo, microcopy |
| `references/anti-padroes.md` | Modos B e C, ou quando algo "parece IA" e você não sabe dizer por quê |
| `references/verificacao.md` | Antes de entregar qualquer coisa nos modos A e B: contas de teste, larguras, fluxos, prints, armadilhas de captura |
| `references/checklist.md` | Antes de entregar, e como rubrica de nota no modo C |
| `assets/base.css` | Copie para o projeto: acabamentos globais que funcionam com qualquer direção |
| `assets/vidro.css` | Quando houver menus, modais, folhas ou barras fixas: utilidades de vidro (`.glass`…) com fallbacks; seletores genéricos só depois de conferir com grep |
| `assets/prancha-direcoes.html` | Portão 3: modelo de prancha para comparar direções (3 celulares + 1 desktop), com os tokens já no contrato da skill |
| `scripts/capturar.sh` | Prints de desktop e celular para o antes e depois, as pranchas e a verificação; `comparar` monta o lado a lado; `-S` captura telas logadas |
