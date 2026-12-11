# Checklist de entrega e rubrica de auditoria

## Sumário
- [Parte 0: portões de qualidade](#parte-0-portões-de-qualidade) (passa ou não passa, antes de tudo)
- [Parte 1: checklist antes de entregar](#parte-1-checklist-antes-de-entregar) (acabamento, item a item)
- [Parte 2: rubrica de auditoria](#parte-2-rubrica-de-auditoria) (nota de 0 a 100 + magnitude da mudança)

Use as três partes em ordem. Os portões dizem se o trabalho **pode** ser entregue. O checklist diz se ele está **bem acabado**. A rubrica mede **quanto** melhorou e serve para mostrar o ganho ao usuário.

---

## Parte 0: portões de qualidade

**Por que existem:** uma tela pode passar em todos os itens de acabamento e mesmo assim fracassar. Foi o que aconteceu num projeto real: o agente melhorou hierarquia, espaçamento e tokens em três rodadas, a rubrica subia, e o dono do produto (que não é designer) respondeu "o design basicamente não mudou nada". As falhas que custam caro são de processo (ninguém perguntou o que podia mudar, ninguém mostrou opções), de estrutura (áreas com jobs diferentes e a mesma cara) e de verificação (ninguém abriu o app logado no celular). Os portões pegam exatamente isso.

Cada portão é binário. Se um falhar, volte e resolva antes de polir qualquer detalhe, porque acabamento em cima de uma direção errada é retrabalho garantido.

**Quais portões valem para cada pedido:** use a matriz da seção "Os portões" do `SKILL.md`. Ela é a única, e os números abaixo são os mesmos de lá. Em resumo: redesign passa pelos cinco; produto novo passa pelo 2, pelo 3 (quando há dono para escolher) e pelo 5, porque não tem o que preservar nem um "antes"; ajuste pontual passa só pelo 5.

### 1. Contrato
- [ ] Existe uma lista curta, confirmada com o dono (ou declarada na entrega, se ninguém pode responder), do que é **intocável** e do que é **negociável**.

*Passa quando:* o contrato está escrito na conversa (ou num arquivo do projeto) e cobre explicitamente logo, cores, **fonte**, navegação, layout, componentes, funcionalidades e conteúdo.
*Por quê:* sem contrato, o agente presume que tudo que parece "da marca" é sagrado, e o redesign vira reorganização. Na prática, quase sempre o intocável se resume ao logo, aos tons de cor e às funcionalidades. A fonte "do manual" costuma ser negociável e é a troca de maior impacto. Pergunte sobre ela com uma proposta na mão.
*Como fazer:* `redesign.md`.

### 2. Arquitetura
- [ ] Cada área do produto tem um job distinto, dito em uma frase, e um layout que deixa esse job evidente.
- [ ] As páginas públicas foram vistas no estado logado.
- [ ] A navegação é a mesma em todas as páginas de um mesmo tipo de usuário.
- [ ] Nenhuma opção que existe no desktop some atrás de um botão único no celular.

*Passa quando:* você consegue preencher esta tabela sem que duas linhas fiquem parecidas:

| Área | Job em uma frase | Layout / shell |
|---|---|---|
| Descobrir | encontrar algo novo (igual para todos) | busca + vitrine; logado ganha só uma faixa pessoal |
| Meus itens | usar o que já é meu | cartões de uso com atalhos, sem cara de vitrine |
| Conta | gerenciar dados, compras e segurança | menu de seções + conteúdo em lista |

E o teste rápido funciona: tampe o título e o item ativo do menu. Ainda dá para saber em que área você está?
*Por quê:* quando a home logada repete a vitrine e o perfil mistura atalhos de uso, a pessoa perde o mapa mental e não acha o que comprou. Isso nenhum ajuste de pixel conserta.
*Como fazer:* `arquitetura-e-navegacao.md`. A auditoria acontece antes da prancha; a ordem das perguntas ao dono está no `SKILL.md`, em "Entrega".

### 3. Direção escolhida por imagem
- [ ] O dono escolheu a direção olhando protótipos renderizados, e não lendo descrições.

*Passa quando:* houve uma prancha com 3 direções **radicalmente** diferentes (fonte, superfícies, forma dos componentes e navegação diferentes entre si), com o conteúdo e as fotos reais do produto, e a escolha ficou registrada. A direção aplicada segue o protótipo escolhido de perto. Sem ninguém para escolher, passa quando você escolheu a mais forte para o contexto e citou as alternativas em uma frase na entrega.
*Por quê:* gosto não se decide por texto. "Editorial com serifa" significa coisas diferentes para cada pessoa, e uma imagem resolve em segundos o que três rodadas de conversa não resolvem. Três opções parecidas não contam: se as três têm a mesma fonte e o mesmo tipo de card, a pessoa não está escolhendo nada.
*Como fazer:* `redesign.md` e o modelo `assets/prancha-direcoes.html`. Capture com `scripts/capturar.sh`.

### 4. Teste do leigo (antes e depois)
- [ ] Prints de antes e depois, na mesma rota, mesmo estado e mesmo tamanho de tela, lado a lado.
- [ ] Uma pessoa que não é designer percebe que é outro visual em poucos segundos, sem legenda.

*Passa quando:* o par de prints existe (375px e desktop) e a diferença salta aos olhos. Para se autoavaliar antes de mostrar, conte as camadas que mudaram: fonte, paleta de superfícies, forma dos componentes (raio, borda, sombra), navegação ou shell, tratamento de imagem e layout da tela principal. Em pedido de linguagem nova, menos de 3 camadas é sinal de redesign tímido.
*Por quê:* melhorias de hierarquia e espaçamento são reais, mas invisíveis para quem não é do ramo, e é essa pessoa que aprova e paga. "Mudou o quê?" é reprovação, mesmo que a rubrica tenha subido.

### 5. Verificação
Quatro partes, todas necessárias.

**5a. Celular em 375px**
- [ ] Navegação principal alcançável com o polegar (barra de abas inferior com 3 a 5 destinos quando o uso é no celular).
- [ ] Alvos de toque com pelo menos 44px de altura.
- [ ] Texto legível: base de 15–16px e metadados de 13px ou mais em produto de consumidor (14px de base em ferramenta B2B).
- [ ] Sem rolagem horizontal acidental, nada cortado, nada dependendo de hover.

**5b. Logado em todos os papéis**
- [ ] Existe uma conta de teste para cada papel (visitante, usuário sem compra, usuário com compra, parceiro, admin, conforme o produto).
- [ ] Os fluxos principais de cada papel foram percorridos clicando, em 375px e em 1280px ou mais, com prints logados (`scripts/capturar.sh -S`).
- [ ] Console sem erros e build passando.

**5c. Sem regressão nas telas antigas**
- [ ] Antes de criar uma classe ou variável, você procurou o nome no projeto. Classes novas têm prefixo da área ou escopo.
- [ ] As telas que **não** eram alvo, mas usam os seletores ou tokens alterados, foram reabertas e conferidas (contraste principalmente).
- [ ] CSS pronto colado no projeto (como `vidro.css`) não ligou seletores genéricos que no projeto são outra coisa.
- [ ] Funcionalidades, rotas e dados continuam iguais.

**5d. Amplitude não encolheu**
- [ ] Inventário do antes contra o depois: toda funcionalidade, coluna, filtro, ação e estado (vazio, carregando, erro, sem permissão, tema escuro se existia) que havia antes continua existindo, ou saiu por decisão declarada na entrega.
- [ ] Cada tela tem no máximo um botão preenchido (ação primária) por contexto visível; conte os botões preenchidos acima da dobra em 375 e em 1280.

*Passa quando:* há prints em 375px das telas principais, você consegue listar o que viu em cada papel, e sabe dizer quais telas antigas a mudança global afetou e as viu depois dela. "O build passou" não é verificação.
*Por quê:* redesign que troca amplitude por estilo é percebido como piora por quem usa o produto todo dia (em testes cegos, a versão mais bonita perdeu quando entregou menos estados e recursos). E em produto de consumidor o celular **é** o produto, usado na rua, no sol, com uma mão. A maior parte do produto vive atrás do login, e cada papel vê telas diferentes. E CSS global não tem escopo: uma classe nova com o mesmo nome de uma antiga muda telas que ninguém está olhando (num caso real, preços ficaram invisíveis em produção, texto escuro sobre fundo escuro).
*Como fazer:* `produto-consumidor.md`, `verificacao.md` e `orquestracao.md` (namespacing de CSS).

---

## Parte 1: checklist antes de entregar

Passe por cada grupo. Se um item falhar, corrija antes de entregar. Se possível, renderize a tela e olhe o screenshot (nos dois temas, se houver), porque metade destes problemas só aparece na imagem.

### Fundação
- [ ] Todas as cores vêm de tokens. Nenhum hex solto em componente (exceção: cores de avatar derivadas do nome)
- [ ] Fontes carregadas (Google Fonts ou `next/font`), sem cair na fonte do sistema
- [ ] Fonte escolhida de propósito (par do catálogo de `direcoes-visuais.md`), e não herdada por inércia
- [ ] `assets/base.css` aplicado depois dos tokens (foco, seleção, scrollbar, tabular, reduced motion), e o corpo no tamanho do modo (`--text-body` definido no consumidor)
- [ ] Espaçamentos em múltiplos de 4, raios do conjunto da direção, uma altura de controle por tamanho

### Arquitetura e navegação
- [ ] Cada área tem job e layout próprios (ver portão 2)
- [ ] Item ativo, título da página e URL contam a mesma história. O usuário sempre sabe onde está
- [ ] Páginas públicas no estado logado mudam só o necessário (faixa pessoal, avatar, atalho para "meus itens")
- [ ] Conteúdo pago ou restrito aparece como prévia para quem ainda não tem acesso, em vez de lista vazia
- [ ] Nomes de áreas concretos ("Meus guias", "Faturas"), e não "Hub", "Central" ou "Gestão"

### Hierarquia
- [ ] O job da tela é óbvio em 3 segundos: o que mais importa está no topo à esquerda e é o maior
- [ ] Uma única ação primária por contexto
- [ ] Hierarquia por cor do texto (primário/secundário/terciário), e não só por tamanho
- [ ] Sem card dentro de card. Seções separadas por espaço ou divisor (atenção especial às telas de conta e configurações)
- [ ] O accent ocupa no máximo ~10% da superfície e marca só o que importa

### Componentes
- [ ] Todo elemento interativo tem hover, active, focus-visible e disabled
- [ ] Botões com verbo + objeto, e ícones de um único set em 16px (20px em produto de consumidor)
- [ ] Tabelas: números à direita e tabulares, sem zebra, hover nas linhas, ações no hover
- [ ] Gráficos reestilizados (grid fino, eixos discretos, tooltip customizado, série protagonista)
- [ ] KPIs com contexto de comparação e cor do delta pela semântica

### Mobile e consumidor
- [ ] Os itens do portão 5a conferidos
- [ ] Modais viram folhas (bottom sheets) no celular, com rodapé de ação fixo e alcançável
- [ ] Fluxos com várias perguntas usam folha em passos, com avanço automático onde a escolha já é a confirmação (`ux-saas.md`)
- [ ] Em produto de consumidor, a foto é protagonista (proporção fixa, `object-fit: cover`, sem texto ilegível por cima)

### Efeitos e movimento
- [ ] Vidro (blur) só em camadas que flutuam: menus, folhas, modais, barras fixas. Nunca no conteúdo da página
- [ ] O desfoque funciona de verdade: nenhum ancestral do menu tem `backdrop-filter`, `filter`, `opacity` < 1 ou `mask` (ver `efeitos-e-movimento.md`)
- [ ] O vidro está no painel que flutua, e não no invólucro de tela cheia (o `.modal` do Bootstrap, por exemplo)
- [ ] Fallback sólido para navegadores sem `backdrop-filter` e para `prefers-reduced-transparency`
- [ ] Animações de entrada com 200ms ou menos, só opacidade e deslocamento pequeno, sem conteúdo escondido à espera de JS

### Estados e dados
- [ ] Dados plausíveis e localizados (nomes BR, R$ 1.234,56, datas pt-BR), e nenhum John Doe/Acme/Lorem
- [ ] Empty state, loading (skeleton) e erro desenhados, ou pelo menos previstos no código
- [ ] Textos longos truncam com elegância (`truncate` + tooltip). Números grandes não quebram o layout
- [ ] Estado de quem ainda não comprou ou não tem acesso desenhado (prévia + ação para obter)

### Detalhes de valor percebido
- [ ] Pelo menos 3 detalhes da camada de valor percebido aplicados (⌘K, kbd, tabular, realce interno, datas relativas, ao vivo, copiar com ✓, "continue de onde parou"…)
- [ ] Um único momento de marca por tela (se houver gradiente/brilho/textura, só ele)
- [ ] Nenhum item da tabela de "cara de IA" do SKILL.md presente, nem da Parte 1 de `anti-padroes.md`

### Acessibilidade e responsivo
- [ ] Texto importante com contraste AA. `--text-tertiary` só em metadados
- [ ] Contraste reconferido também nas telas antigas que usam os tokens alterados
- [ ] Status não dependem só de cor. Botões só com ícone têm `aria-label`
- [ ] Funciona em 375px (sidebar vira drawer ou barra de abas, tabela rola ou vira lista) e em 1440px+ (sem linhas de texto gigantes)
- [ ] `prefers-reduced-motion` respeitado

### Código
- [ ] Componentes reaproveitáveis (não o mesmo botão copiado com classes diferentes)
- [ ] Classes novas procuradas no projeto antes de criar e prefixadas pela área (ou com escopo do framework)
- [ ] HTML semântico (`button`, `a`, `nav`, `main`, `table`, `label`)
- [ ] Sem erros no console. Build e checagem de tipos passando

---

## Parte 2: rubrica de auditoria

Pontue a tela (ou o app) de 0 a 10 em cada dimensão. Mostre a tabela ao usuário, liste os problemas por severidade e diga o que vai mudar. Depois do redesign, pontue de novo: é um jeito concreto de mostrar o ganho.

A nota principal vai de 0 a 100 (dez dimensões). A **magnitude da mudança** é medida à parte, só depois de um redesign, porque ela não avalia a tela, e sim a distância entre o antes e o depois.

| Dimensão | 0–3 (genérico) | 4–6 (ok) | 7–8 (bom) | 9–10 (premium) |
|---|---|---|---|---|
| **Sistema visual** | cores e tamanhos aleatórios | algum padrão | tokens consistentes | tokens + direção coerente, nada fora do sistema |
| **Hierarquia** | tudo com o mesmo peso | título claro, o resto disputa | job da tela evidente | lê-se em 3s, com ritmo e respiro intencionais |
| **Cor** | arco-íris ou gradiente IA | paleta definida mas excessiva | accent contido | cor = significado, neutros com temperatura |
| **Tipografia** | fonte padrão, bold em tudo | fonte boa, escala irregular | escala certa para o modo (ferramenta ou consumidor) | par de fontes com personalidade, tracking, pesos, tabular e mono no lugar certo |
| **Componentes** | defaults de biblioteca | customizados em parte | todos os estados | acabamento de produto de referência |
| **Dados e conteúdo** | Lorem/John Doe | dados genéricos | dados plausíveis | dados realistas, localizados e bem formatados |
| **UX e estados** | só o caminho feliz | alguns estados | estados principais + feedback | todos os estados, desfazer, teclado, otimismo |
| **Detalhes** | nenhum | 1–2 | vários | a camada de valor percebido inteira, com sobriedade |
| **Arquitetura e navegação** | áreas se misturam (home logada = vitrine, perfil = início), navegação muda de página para página | áreas existem, mas com layouts parecidos; estado logado das páginas públicas esquecido | cada área com job e shell próprios, navegação consistente | o usuário sabe onde está em qualquer tela; transições naturais entre áreas (vitrine logada com faixa pessoal); conteúdo restrito com prévia |
| **Mobile / consumidor** | desktop encolhido: texto miúdo, alvos pequenos, opções escondidas, rolagem horizontal | cabe na tela, mas texto e alvos no limite, hambúrguer para tudo | abas inferiores, alvos de 44px, escala certa, folhas no lugar de modais | pensado para o polegar e para a rua: foto protagonista, ação principal ao alcance, fluxos em passos com avanço automático |

Em ferramenta B2B de uso no desktop, avalie **Mobile / consumidor** pelo que o celular precisa fazer ali (consultar, aprovar, responder): 7 ou mais significa que essas tarefas funcionam bem em 375px.

### Magnitude da mudança (só em redesign)

| 0–3 (tímido) | 4–6 (retoque) | 7–8 (nova linguagem) | 9–10 (transformação coerente) |
|---|---|---|---|
| reorganizou blocos; mesma fonte, mesmas superfícies, mesmos componentes. Um leigo pergunta "mudou o quê?" | trocou cor, raio ou sombra, mas a linguagem é reconhecivelmente a mesma | fonte nova, superfícies e componentes redesenhados, navegação revista. Um leigo percebe na hora | linguagem nova aplicada no app inteiro, fiel ao protótipo escolhido, com o intocável preservado |

Compare a magnitude com o que foi pedido, porque mais nem sempre é melhor. Pedido de linguagem nova ("leva para outro nível", "tá com cara de template") tem alvo de 7 ou mais: abaixo disso, volte para as direções antes de entregar, mesmo com nota principal alta. Pedido de ajuste ("melhora o espaçamento dessa tabela") tem alvo baixo, e uma mudança enorme ali seria desrespeitar o pedido.

### Formato do relatório de auditoria

```
## Auditoria · <nome da tela ou do app>
Nota atual: 41/100

| Dimensão | Nota | Principal problema |
|---|---|---|
| Sistema visual | 4 | 6 tons de cinza diferentes, raios de 4 a 24px |
| Arquitetura e navegação | 3 | "Início" logado repete a vitrine pública; perfil mistura atalhos de uso |
| Mobile / consumidor | 3 | busca de 3 campos vira um botão único "Para onde?" no celular |
| ... | | |

### Crítico (quebra uso, hierarquia ou estrutura)
1. Quem ainda não comprou vê a busca vazia: o conteúdo pago está bloqueado sem prévia
2. Dois botões primários no header: "Novo" e "Importar" competem
### Alto (dá cara de genérico)
1. 4 cards de KPI idênticos com ícones em bolinhas coloridas
2. Fonte genérica em todas as telas, mantida por ser "da marca"
### Médio (acabamento)
1. Números da tabela sem tabular-nums, desalinhados

### Contrato proposto (confirme antes de seguir)
Intocável: logo, tons da cor da marca, funcionalidades e rotas.
Negociável: fonte, layout, navegação, componentes, superfícies.

### Plano (em ordem de impacto)
1. Mapa de áreas → 2. Prancha com 3 direções → escolha → 3. Fundação (fonte, tokens, shell e navegação)
→ 4. Áreas e telas principais → 5. Estados e prévias → 6. Verificação logado em todos os papéis
```

Depois do redesign, feche com:

```
Nota após o redesign: 79/100 (antes: 41/100)
Magnitude da mudança: 8/10 · teste do leigo: prints antes/depois em 375px e 1280px anexados
Portões: 1 a 5 passaram (contrato, arquitetura, direção por imagem, teste do leigo, verificação)
As mudanças que mais pesaram: <3 a 5 itens, em linguagem que o dono consiga repetir para o cliente dele>
```

Mostre os prints antes de qualquer texto. Para quem não é designer, a imagem é a prova, e a tabela é só o apoio.
