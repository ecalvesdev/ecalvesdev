# Arquitetura de informação e navegação

Leia este arquivo antes de desenhar qualquer pixel em um redesign de produto inteiro, e sempre que o dono disser algo como "tá confuso", "não sei onde fica X", "parece que tem duas home" ou "o design não mudou nada" depois de uma rodada de ajustes visuais.

**Por que vem antes do pixel:** uma pessoa que não sabe onde está dentro do produto descreve isso como "o design não está bom". Ela não tem vocabulário para dizer "a área logada e a vitrine disputam o mesmo job". Se a estrutura estiver confusa, trocar fonte, cor e sombra produz telas mais bonitas que continuam confusas, e o dono continua insatisfeito sem saber explicar por quê. Corrigir a estrutura primeiro também barateia o visual: cada área com um job claro pede um layout óbvio.

> Neste arquivo, "IA" significa **arquitetura de informação** (como o conteúdo e as áreas se organizam), não inteligência artificial.

## Sumário
1. [Auditoria de arquitetura](#auditoria-de-arquitetura)
2. [As três áreas: Descobrir · Usar o que é meu · Conta](#as-três-áreas)
3. [Equivalentes B2B](#equivalentes-b2b)
4. [Shells: uma moldura por público, a mesma navegação para a mesma pessoa](#shells)
5. [Estado logado das páginas públicas](#estado-logado-das-páginas-públicas)
6. [Onde mora o Perfil](#onde-mora-o-perfil)
7. [Abas e navegação local](#abas-e-navegação-local)
8. [Busca](#busca)
9. [Prévia pública do conteúdo pago](#prévia-pública-do-conteúdo-pago)
10. [Entregável: o mapa de áreas](#entregável-o-mapa-de-áreas)
11. [Checklist de arquitetura](#checklist-de-arquitetura)

---

## Auditoria de arquitetura

Faça isto em 15–20 minutos, antes de propor direção visual, porque as pranchas de direção já desenham as abas e as áreas. O resultado é um mapa de áreas (ver "Entregável: o mapa de áreas") que o dono valida antes de qualquer tela nova ser construída.

**1. Liste as rotas reais.** Abra o arquivo de rotas (`App.tsx`, `routes/`, `app/` no Next.js, `pages/`) e anote todas as telas, inclusive as esquecidas: Perfil, Ajuda, telas de erro, área de parceiro, admin.

**2. Anote quem vê cada tela.** Os públicos típicos são: visitante, logado sem compra, logado com compra (ou assinante ativo), assinatura vencida, parceiro/operador e admin. A mesma rota pode mudar muito de um público para outro, e é aí que mora a maior parte da confusão.

**3. Escreva o job de cada tela em uma frase**, como a pergunta que a pessoa traz: "o que tem para fazer nessa cidade?", "cadê o ingresso que eu comprei?", "como troco minha senha?". Se você não consegue escrever a frase, a tela não tem job, e provavelmente é um "painel" com um pouco de tudo.

**4. Agrupe pelo job e procure os sintomas abaixo.** Jobs iguais espalhados em lugares diferentes geram duplicação. Jobs diferentes no mesmo layout geram confusão.

| Sintoma que você observa | Diagnóstico | Correção |
|---|---|---|
| A home pública e o "Início" da área logada têm o mesmo hero, a mesma busca, o mesmo trilho de fotos | Duas telas disputam o job de descobrir | Um único Descobrir para todos. O logado ganha só uma faixa pessoal (seção 5) |
| A pessoa logada clica no logo e "sai do app": somem as abas, aparece "Entrar" | Shells diferentes para a mesma pessoa | Mesma navegação nas páginas públicas e logadas (seção 4) |
| "Onde estão as coisas que eu comprei?" | O que é da pessoa está misturado com a vitrine | Uma área "Meus X" com layout de uso, não de venda |
| O Perfil é uma página comprida com nome, compras, senha, tutorial e logout empilhados | A conta não tem estrutura | Layout de conta com seções (seção 6) |
| As abas mudam de página para página, ou a aba acesa some ao abrir um detalhe | Navegação inconsistente | Mesmas abas em todo lugar, e a aba de origem acesa nas telas filhas (seção 7) |
| A busca de três campos virou um botão "Para onde?" no celular | Campos escondidos: a pessoa acha que só existe "onde" | Campos visíveis lado a lado + folha em passos (seção 8) |
| A busca do visitante volta vazia ou só com categorias | O conteúdo pago está bloqueado também para a vitrine | Prévia pública (seção 9) |
| A mesma coisa tem dois nomes ("Passe", "Guia", "Plano") | Vocabulário não decidido | Um substantivo por conceito, igual em aba, título e botão |

**5. Desenhe o mapa de áreas e use-o nas pranchas.** As direções visuais mostram as abas propostas, então o mapa existe antes delas. Ao perguntar, siga a ordem da skill: uma decisão por vez, com imagem, primeiro a direção visual (que o dono escolhe em segundos olhando) e depois o mapa de áreas. Se a queixa principal é de estrutura ("tá confuso", "não acho o que comprei"), inverta e aprove o mapa primeiro. Quem não é designer decide estrutura muito melhor olhando um esboço de abas e telas do que lendo uma lista.

---

## As três áreas

Quase todo produto de consumidor, e boa parte dos B2B, se organiza em três jobs. Cada um responde a uma pergunta diferente e por isso merece um layout diferente:

```
     DESCOBRIR                USAR O QUE É MEU            CONTA
  "o que existe e         "cadê o que eu tenho e      "quem sou eu aqui,
   vale a pena?"           como uso agora?"            o que paguei?"
 ─────────────────────   ─────────────────────────   ──────────────────────
  vitrine: busca no        cartões com estado e        seções + formulários,
  topo, foto grande,       atalho direto (abrir,       cartão da pessoa
  trilhos, filtros         mostrar, continuar)         com números
  igual para todos;        só para quem tem algo       só para quem tem conta
  logado ganha uma faixa
  pessoal
```

| Área | Job | Layout que pede | O que não deve ter |
|---|---|---|---|
| **Descobrir** | Ajudar a escolher. Converter quem ainda não comprou | Busca em destaque, fotografia, coleções em trilhos, filtros, prova de valor (contagens, selos) | Dados da conta, configurações, uma segunda "home" para logados |
| **Usar o que é meu** | Dar acesso rápido ao que a pessoa já tem | Cartões com estado (validade, progresso, próxima data) e uma ação direta em cada um; atalhos para o uso no momento (mostrar cupom, abrir mapa, continuar aula) | Hero de vitrine, texto de venda, pitch do produto que ela já comprou |
| **Conta** | Gerir a relação: dados, compras, segurança, ajuda | Layout de configurações: cartão da pessoa + lista de seções | Conteúdo comprado (isso é "Usar"), vitrine |

**Referências que o dono provavelmente já usa** (e por isso entende sem explicação, Lei de Jakob):

- **Airbnb:** Explorar (descobrir) · Favoritos · Viagens (usar o que é meu) · Mensagens · Perfil (conta). A busca de Explorar é idêntica para quem já viajou; o logado só ganha "Continuar buscando".
- **Netflix:** Início é descoberta; "Continuar assistindo" e "Minha lista" são faixas pessoais dentro dela; a conta mora em outro lugar, com layout próprio.
- **Spotify:** Início · Buscar · Sua biblioteca. A biblioteca não tem vitrine nenhuma: é lista, filtro e acesso direto.
- **Apps de assinatura e serviço:** delivery (Início · Busca · Pedidos · Perfil), ingressos (Explorar · Meus ingressos · Conta), academia (Aulas · Minhas reservas · Treino · Perfil), cursos (Catálogo · Meus cursos · Conta).

**Como o padrão se traduz em abas, por tipo de produto:**

| Produto | Descobrir | Usar o que é meu | Conta | Observação |
|---|---|---|---|---|
| Guia de viagem para turistas | Descobrir | Meus guias · Cupons · Mapa | Perfil | Cupons e Mapa são "usar" com ferramenta própria, por isso viram abas |
| Delivery | Início · Busca | Pedidos | Perfil | "Pedidos" mostra o pedido em andamento no topo |
| Ingressos e eventos | Explorar | Meus ingressos | Conta | O ingresso abre como bilhete com QR (ver `produto-consumidor.md`) |
| Academia ou estúdio | Aulas | Minhas reservas · Treino | Perfil | A próxima aula reservada aparece também como faixa pessoal em Aulas |
| Cursos online | Catálogo | Meus cursos | Conta | "Continuar de onde parou" no topo do catálogo para quem tem curso |

Use **3 a 5 áreas no total** na navegação global. Menos que 3 e você está escondendo jobs dentro de menus; mais que 5 e a barra inferior do celular deixa de caber, além de cada escolha ficar mais lenta (Lei de Hick).

---

## Equivalentes B2B

O mesmo raciocínio vale para ferramentas de trabalho, com outros nomes. O que muda é que "usar o que é meu" costuma ser o workspace inteiro, e "conta" se divide em pessoal e da organização.

| Job | Consumidor | Ferramenta B2B | Exemplos |
|---|---|---|---|
| Chegar e saber o que fazer | Descobrir / Início | **Home** ou **Visão geral**: o que precisa de atenção agora | Linear (My issues), Stripe (Home) |
| O que chegou para mim | Mensagens | **Inbox** / Notificações / Minhas tarefas | Linear, Slack, Attio |
| Usar o que é meu | Viagens, Meus guias | **Workspace**: os objetos do domínio (Projetos, Clientes, Faturas, Leads) | Attio (Records), Vercel (Projects) |
| Conta | Perfil | **Configurações** pessoais (perfil, notificações, segurança) separadas das **Configurações do workspace** (membros, billing, integrações) | Linear, Slack, Notion |
| Operação interna | — | **Admin** em shell próprio | Painéis internos |

Duas regras que evitam a confusão mais comum em B2B:

- **Separe configurações pessoais das do workspace.** Misturar "minha foto" com "plano da empresa" faz a pessoa comum entrar em telas que ela não pode mudar e faz o admin procurar billing no lugar errado.
- **A Home não é um catálogo de atalhos para as outras áreas.** Ela responde "o que precisa de mim agora?" (tarefas vencendo, aprovações pendentes, métrica fora do normal). Se a Home só repete os itens da sidebar em cards, ela não tem job.

---

## Shells

**Shell** é a moldura persistente de uma área: cabeçalho, navegação, rodapé. Os erros mais comuns são ter shells demais (um por página "especial") ou ter shells diferentes para a mesma pessoa.

**Quantos shells:** um por **público com job diferente**, não por grupo de páginas. Um produto de consumidor com parceiros e admin tem tipicamente três:

| Shell | Público | Modo | Navegação |
|---|---|---|---|
| Produto | Visitante e cliente | Consumidor (ver `produto-consumidor.md`) | Celular: barra de abas inferior. Desktop: navegação no topo + avatar |
| Operação | Parceiro, lojista, instrutor | Ferramenta | Sidebar ou topo denso, tabelas |
| Admin | Equipe interna | Ferramenta | Sidebar com as entidades do sistema |

**Para a mesma pessoa, a navegação não muda.** Quando um cliente logado passa de uma página pública (home, página de uma cidade, busca) para uma tela da área logada, ele deve ver as mesmas abas, na mesma ordem, com a aba certa acesa. Se o shell público troca as abas por "Entrar / Criar conta" ou some com a barra inferior, a pessoa sente que saiu do app e perde a confiança de que vai conseguir voltar.

Na prática:

- **Celular:** a barra de abas aparece também nas páginas públicas quando a pessoa está logada. O cabeçalho público esconde os atalhos que a barra já oferece (o botão "Meus guias" e o menu da conta), para não duplicar.
- **Desktop:** a navegação no topo tem os mesmos itens da barra do celular. O Perfil sai das abas e vira o **avatar** no canto direito, com um menu curto (Meus X, Perfil, Ajuda, Sair). Esse é o padrão que as pessoas já conhecem.
- **O logo leva para Descobrir**, que é a home de todos. Não crie uma "home do logado" separada.
- **Rodapé e conteúdo ganham folga** para a barra inferior (altura da barra + área segura), senão o último item fica escondido atrás dela.

**Shells de operação** (parceiro, admin) são outro produto para outra pessoa: podem e devem usar o modo ferramenta. Dê a eles uma marca visível de onde se está ("Portal do parceiro"), um caminho de volta ("Ver como cliente") e não misture suas abas com as do cliente.

**Mapa celular ↔ desktop** do mesmo shell de consumidor:

| No celular | No desktop | Por quê |
|---|---|---|
| Barra de abas inferior (3–5) | Navegação horizontal no topo, mesmos itens e ordem | A pessoa reconhece o produto nas duas telas |
| Aba "Perfil" | Avatar no canto direito com menu | Conta é secundária no desktop, onde há espaço para o avatar |
| Folha inferior (bottom sheet) | Popover ancorado ou modal centralizado | No desktop, a folha de baixo para cima atravessa a tela inteira sem motivo |
| Botão de ação fixo no rodapé ("Comprar · R$ 29,90") | Cartão fixo na coluna lateral | O polegar está embaixo; o olho, no desktop, varre à direita |
| Detalhe em tela própria com "voltar" | Detalhe na mesma página ou em painel lateral | Há largura para manter o contexto |

---

## Estado logado das páginas públicas

Toda página pública tem pelo menos dois estados (visitante e logado), e muitas vezes quatro. Desenhe-os de propósito, porque é aí que o produto parece "duas coisas coladas".

**Regra:** é a **mesma página**, com o mesmo layout. O que muda é pouco e é pessoal:

1. **Uma faixa pessoal no topo**, logo abaixo da busca: "Seus guias", "Continue de onde parou", "Continuar assistindo", "Sua próxima aula". De 1 a 3 cartões compactos (foto, nome, estado como "válido até 26 out") e um link "Abrir meus guias". Ela é o atalho de quem voltou para usar, sem transformar a vitrine em outra tela.
2. **O apelo de venda vira estado.** Na página de algo que a pessoa já comprou, o botão "Comprar guia · R$ 29,90" vira "Você já tem este guia · Abrir". Vender de novo o que a pessoa já pagou é o jeito mais rápido de fazê-la desconfiar do produto.
3. **O cabeçalho troca "Entrar / Criar conta" pelo avatar**, e no celular aparece a barra de abas.
4. **O pitch encolhe.** O hero de marketing que explica o produto para o visitante ("Descubra o melhor da cidade com cupons exclusivos") pode virar uma linha ou sumir para quem já é cliente.

| Página | Visitante | Logado sem compra | Logado com compra | Compra vencida |
|---|---|---|---|---|
| Home (Descobrir) | Pitch curto + busca + coleções | Busca + coleções, sem pitch | Busca + **faixa pessoal** + coleções | Faixa pessoal com "Renovar" |
| Página de um item (cidade, curso, evento) | Prévia + preço + o que desbloqueia | Igual, com CTA "Comprar" | Conteúdo completo, CTA "Abrir" | Prévia + "Renovar · R$ X" |
| Busca | Resultados com prévia pública | Igual | Resultados completos, os seus primeiro | Prévia + aviso de renovação |
| Cabeçalho | Logo · Entrar · Criar conta | Logo · abas · avatar | Logo · abas · avatar | Logo · abas · avatar |

Verifique cada estado com uma conta de teste por público (ver `verificacao.md`). O estado "logado com compra" das páginas públicas é o mais esquecido, porque quem desenvolve costuma testar a home deslogado e a área logada logado.

---

## Onde mora o Perfil

O Perfil é sobre **a pessoa e a relação dela com o produto**, não sobre o conteúdo que ela comprou (isso fica em "Usar o que é meu").

**Desktop: layout de conta com menu lateral.**

```
┌───────────────────────────┬─────────────────────────────────────────┐
│ Perfil                    │ Minhas compras                          │
│ ┌───────────────────────┐ │                                         │
│ │ (M) Marina Teixeira   │ │  conteúdo da seção (máx. 720px):        │
│ │ marina@exemplo.com.br │ │  lista, formulário ou detalhes          │
│ │ 2 guias · R$ 184 eco- │ │                                         │
│ │ nomizados · desde 2025│ │                                         │
│ └───────────────────────┘ │                                         │
│ ▸ Sobre mim               │                                         │
│ ▸ Minhas compras   (ativo)│                                         │
│ ▸ Senha e segurança       │                                         │
│ ▸ Ajuda                   │                                         │
└───────────────────────────┴─────────────────────────────────────────┘
   coluna de 260–300px          cada seção tem URL própria
```

**Celular: lista de seções, cada uma abre em tela própria.** É o padrão dos Ajustes do iPhone e do Android, que todo mundo já sabe usar.

- A tela inicial do Perfil mostra o **cartão da pessoa** e a **lista de seções**: linhas de 56–64px com ícone de 22px, rótulo (16/600), uma linha de apoio (13–14, `--text-secondary`, "Guias, validade e reembolso") e chevron à direita.
- Tocar abre a seção em tela cheia com "‹ Perfil" no topo esquerdo.
- "Sair da conta" fica no fim da lista, como botão de texto discreto. Não é ação primária.
- Esconda no celular as seções que não têm nada para fazer ali (por exemplo, "Sobre mim" quando não há campo editável), em vez de abrir uma tela vazia.

**O cartão da pessoa:** inicial ou foto, nome, e-mail e **dois ou três números que contam a relação** com o produto: "2 guias ativos · R$ 184,30 economizados · cliente desde mar 2025"; "38 pedidos · 4,9 de nota"; "52 aulas feitas · 6 semanas seguidas". Esses números transformam uma tela burocrática em lembrete do valor que a pessoa recebe, o que pesa na renovação (efeito pico-final). O Airbnb faz isso com anos na plataforma, avaliações e viagens.

**Seções típicas**, nesta ordem: Sobre mim · Minhas compras (ou Assinatura) · Notificações · Senha e segurança · Ajuda. Links de outras áreas que a pessoa tem permissão de acessar (painel de admin, portal do parceiro) entram no fim da lista com ícone de "abre outra área" (↗), visíveis só para quem tem o papel.

**Cada seção tem URL** (`/perfil/compras` ou `/perfil?secao=compras`). Isso permite mandar o link "veja sua compra aqui" no e-mail e faz o botão voltar do navegador funcionar como esperado.

---

## Abas e navegação local

Existem três tipos de "abas" e elas não devem se parecer:

| Tipo | Função | Visual | Exemplo |
|---|---|---|---|
| **Navegação global** | Trocar de área | Barra inferior (celular) ou itens no topo (desktop), ícone + rótulo | Descobrir · Meus guias · Perfil |
| **Abas locais** | Trocar de visão dentro de uma tela | Texto com sublinhado de 2px no ativo, ou controle segmentado | Praias · Comer · Passeios · Noite |
| **Filtros** | Restringir uma lista | Chips (pílulas) que ligam e desligam, com contagem | "Com cupom (12)" |

Quando os três usam o mesmo visual, a pessoa não sabe se vai mudar de lugar ou só filtrar o que está vendo.

**Regras das abas locais:**

- De 2 a 6. No celular, rolagem horizontal com a última cortada pela borda (o corte avisa que há mais) e `scroll-snap`.
- Ficam grudadas abaixo do cabeçalho quando a lista é longa, para a pessoa trocar de categoria sem voltar ao topo.
- O estado vai para a URL (`?cat=praias`), para o voltar e o compartilhar funcionarem.
- Mostre a contagem quando ajuda a decidir ("Praias 12").

**Regras da navegação global:**

- **A aba de origem continua acesa nas telas filhas.** Ao abrir o detalhe de um lugar a partir de "Meus guias", "Meus guias" continua aceso. Faça a aba acender por prefixo de rota (por exemplo, uma expressão regular por aba), não por igualdade exata, senão a pessoa perde a referência de onde está.
- **Tocar na aba já ativa volta à raiz dela** (e ao topo da lista). É a convenção do iOS e do Android, e as pessoas usam isso para "voltar ao começo".
- **Nomes concretos e possessivos onde é da pessoa:** "Meus guias", "Meus ingressos", "Pedidos". O mesmo nome aparece na aba, no título da tela e nos links que levam até ela.
- **Detalhe no celular tem "voltar" no canto superior esquerdo**, além do gesto de borda. A pessoa não deve precisar da barra de abas para sair de um detalhe.

---

## Busca

### Escolha o padrão pela pergunta

| A pessoa sabe… | Padrão | Exemplo |
|---|---|---|
| O nome do que procura | **Campo único** de texto com sugestões enquanto digita, agrupadas por tipo | "Praia do…", "pizza", "Ana Souza" |
| As dimensões, não o nome | **Multi-campo**: 2–3 perguntas curtas | Onde / Quando / Quem; Data / Horário / Pessoas; Origem / Destino |
| O que quer fazer na ferramenta | **⌘K** (command palette) no modo ferramenta | "Criar fatura", "Ir para clientes" |

Em B2B o equivalente do multi-campo é a barra de filtros (período, status, responsável) acima da tabela. Os princípios abaixo (mostrar o valor atual, editar sem perder o resto, estado na URL) valem igual.

### Multi-campo no celular: campos visíveis + folha em passos

**O erro comum:** encolher os três campos num botão único "Para onde?" que abre uma folha com as três perguntas empilhadas. A pessoa vê só "Para onde?", conclui que a busca é só por lugar e nunca descobre que dá para filtrar por data e por perfil. Dentro da folha, as três perguntas empilhadas viram uma rolagem longa com um calendário no meio.

**O padrão que funciona:**

```
Na página: os três campos lado a lado, sempre visíveis
┌────────────┬────────────┬────────────┬──────┐
│ ONDE       │ QUANDO     │ QUEM       │      │
│ Paraty     │ Datas      │ Perfil     │ [⌕]  │  ← valor atual ou placeholder
└────────────┴────────────┴────────────┴──────┘

Tocar em "Quando" abre a folha já nesse passo
┌──────────────────────────────────────────────┐
│ ✕            Planeje sua viagem              │
├──────────────┬───────────────┬───────────────┤
│ ✓ Onde       │ 2 Quando      │ 3 Quem        │  ← abas de progresso
│ Paraty       │ Datas         │ Perfil        │
│              │ ━━━━━━━━━━━━━ │               │  ← passo atual
├──────────────┴───────────────┴───────────────┤
│ Quando você vai?                             │  ← um passo por vez
│ [ calendário de 1 mês ]                      │
│                                              │
├──────────────────────────────────────────────┤
│ [ Pular ]              [ ⌕  Buscar         ] │  ← rodapé fixo
└──────────────────────────────────────────────┘
```

Detalhes que fazem diferença:

- **Os campos na página** são uma faixa única com 3 segmentos e um botão de buscar de 44px. Cada segmento tem micro-rótulo (11–12px, caixa-alta, `--text-tertiary`) e valor (14–15px). Valor preenchido em `--text` com peso 600; placeholder em `--text-tertiary`. Assim a pessoa vê de relance o que já escolheu.
- **A folha abre no passo tocado**, não sempre no primeiro. Tocar em "Quando" e cair em "Onde" parece erro.
- **Abas de progresso no topo:** número do passo (ou ✓ quando preenchido), rótulo e o valor escolhido embaixo. Tocar numa aba pula para ela. O passo atual tem sublinhado no accent.
- **Um passo por vez**, com título grande e humano ("Para onde você vai?", "Quando você vai?", "Quem vai com você?").
- **Avanço automático:** escolheu a cidade, vai para as datas; marcou ida e volta, espera ~250ms (para a pessoa ver o período marcado) e vai para "Quem". Cada toque a menos conta, e o avanço mostra que existem outros passos. O último passo não fecha sozinho: a pessoa pode querer revisar.
- **Rodapé fixo com duas ações:** à esquerda, "Pular" nos passos opcionais (vira "Próximo" quando o passo tem valor, e "Limpar" no último); à direita, **"Buscar" sempre visível e habilitado**, mesmo sem nada preenchido (buscar sem filtro = ver tudo). Ninguém deveria ser obrigado a percorrer os três passos para buscar.
- **No passo "Onde":** campo de filtro grudado no topo, a opção "Todas as cidades" primeiro, cada opção com miniatura de foto e uma linha de contexto ("Costa Verde · 2h de São Paulo"), as indisponíveis no fim com "Em breve".
- **No passo "Quando":** 1 mês no celular e 2 no desktop, dias passados desabilitados, período destacado, texto de apoio que muda ("Agora escolha a data de volta") e "Limpar datas".
- **Acessibilidade:** `role="dialog"` com rótulo, `aria-current="step"` no passo ativo, foco no título do passo ao trocar, `Esc` e o "✕" fecham e devolvem o foco ao campo que abriu.

A lógica de avanço é pequena. Em React, por exemplo:

```tsx
type Passo = 'onde' | 'quando' | 'quem'

// no celular troca o passo da folha; no desktop troca o popover aberto
const avancar = (p: Passo) => (desktop ? setPopover(p) : setPasso(p))

function escolherCidade(id: string) {
  setBusca((b) => ({ ...b, cidade: id }))
  avancar('quando')
}

function escolherDatas(de: string, ate: string) {
  setBusca((b) => ({ ...b, de, ate }))
  if (de && ate) setTimeout(() => avancar('quem'), 250) // deixa ver o período marcado
}

function buscar() {
  const q = new URLSearchParams(Object.entries(busca).filter(([, v]) => v))
  fecharTudo()
  navigate(`/buscar${q.size ? `?${q}` : ''}`) // estado na URL: voltar e compartilhar funcionam
}
```

### Multi-campo no desktop: barra em pílula + popover que avança

- Barra única com os três segmentos separados por divisores finos e o botão de buscar redondo na ponta. O segmento aberto fica "levantado" (fundo branco e sombra curta) sobre a barra em `--bg-subtle`.
- Clicar num segmento abre um **popover ancorado abaixo dele**, não uma folha nem um modal.
- O mesmo avanço automático: escolher a cidade fecha o popover de "Onde" e abre o de "Quando".
- Clique fora ou `Esc` fecha. O valor escolhido já fica visível no segmento.

### A página de resultados

- **Resumo editável da busca no topo:** "Paraty · 12–15 jan · Família", em que cada parte reabre a folha (ou o popover) naquele passo. A pessoa ajusta uma dimensão sem refazer as outras.
- **Resultados agrupados por tipo**, com contagem: Cidades (2) · Roteiros (6) · Lugares (36). Mostre primeiro o tipo mais provável para a busca.
- **Filtros como chips** abaixo do resumo, e alternância lista/mapa quando há localização.
- **Tudo na URL**, para voltar do detalhe e cair no mesmo lugar da lista.
- **Zero resultado nunca é beco sem saída:** diga o que foi buscado, sugira como ampliar ("Sem datas, há 14 roteiros em Paraty", "Cidades perto: Trindade, Angra dos Reis") e mostre itens populares embaixo.

---

## Prévia pública do conteúdo pago

**O problema:** em produtos com conteúdo pago, é comum proteger os dados no banco (regras de acesso por linha, RLS, middleware) de modo que só quem comprou consegue ler. Isso é correto, mas tem um efeito colateral: a busca e as listas do visitante voltam vazias ou só com a "casca" (cidades, categorias). O produto parece vazio exatamente para quem precisa ser convencido a comprar.

**A solução: uma camada de prévia pública,** separada do conteúdo pago, com só os campos de vitrine. Decida com o dono, campo a campo, o que é isca e o que é o produto:

| Campo | Prévia pública | Só para quem comprou |
|---|---|---|
| Nome, categoria, bairro ou cidade | ✓ | |
| Foto principal | ✓ | Galeria completa |
| Selo ("tem cupom", "mais procurado") e contagens | ✓ | |
| Descrição completa, dica do especialista | Uma linha, no máximo | ✓ |
| Endereço exato, telefone, horários | | ✓ |
| Código do cupom, valor exato do desconto, QR | | ✓ |
| Roteiro passo a passo | Título e duração | ✓ |

**Faça a prévia no servidor, nunca escondendo com CSS.** Qualquer campo que chega ao navegador pode ser lido nas ferramentas do desenvolvedor, então "blur" ou `display: none` em cima do dado pago é vazamento. Crie uma visão ou função no servidor que devolve só as colunas permitidas. Num banco Postgres (Supabase, por exemplo):

```sql
-- Prévia pública: só colunas de vitrine. A visão roda com os privilégios do dono,
-- por isso ela escolhe as colunas a dedo e não expõe nada além delas.
create view lugares_previa as
  select id, cidade_id, nome, categoria, foto_url, (cupons_ativos > 0) as tem_cupom
  from lugares
  where publicado;

grant select on lugares_previa to anon, authenticated;
-- A tabela "lugares" continua protegida: descrição, endereço, cupons só para quem comprou.
```

**Na interface:**

- **O cartão da prévia é o mesmo cartão de quem comprou**, com foto, nome, categoria e selo. Não borre o cartão inteiro nem coloque um cadeado enorme em cima: isso parece quebrado ou manipulador. O cadeado aparece só na ação ("Ver detalhes com o guia") ou no campo específico ("Código: ••••••").
- **Conte o que está do outro lado:** "36 lugares e 20 cupons no guia de Paraty". Número concreto convence mais que adjetivo.
- **Tocar numa prévia abre a página do item** com a parte pública e uma seção clara do que desbloqueia, com preço e um único CTA. Para quem comprou, a mesma rota mostra tudo.
- **Logado com compra vê os seus primeiro** e sem nenhum sinal de bloqueio.

**Equivalente B2B:** recursos de plano superior aparecem com selo "Pro" e uma prévia do valor (um relatório de exemplo, os primeiros resultados), em vez de sumirem ou virarem um modal de venda (ver `ux-saas.md`, Permissões). Workspace novo mostra dados de exemplo em vez de tabelas vazias.

---

## Entregável: o mapa de áreas

Entregue a arquitetura como um documento curto que o dono consiga aprovar em uma conversa. Formato:

```markdown
## Mapa de áreas · <produto>

Públicos: visitante · cliente (com compra) · cliente vencido · parceiro · admin

| Área | Job (pergunta da pessoa) | Telas | Shell | Celular / desktop |
|---|---|---|---|---|
| Descobrir | "o que vale a pena aqui?" | Home, Cidade, Busca, Item | Produto | Aba 1 / topo |
| Meus guias | "como uso o que comprei agora?" | Lista, Detalhe, Roteiro | Produto | Aba 2 / topo |
| Cupons | "qual cupom uso aqui?" | Lista, Bilhete | Produto | Aba 3 / topo |
| Perfil | "minha conta e minhas compras" | Perfil + 4 seções | Produto | Aba 5 / avatar |
| Portal do parceiro | "quantos cupons foram usados?" | Painel, Validar | Operação | Sidebar |

Estado logado das páginas públicas: faixa "Seus guias" na home; CTA vira "Abrir"; mesmas abas.

Mudanças propostas (em ordem):
1. Unificar a home pública e o "Início" logado em Descobrir.
2. Criar o layout de conta do Perfil.
3. Barra de abas também nas páginas públicas para quem está logado.

Decisão que preciso de você: aprovar as 5 abas (Descobrir · Meus guias · Cupons · Mapa · Perfil).
```

Acompanhe o mapa de um esboço visual simples (as abas e as 3–4 telas-chave em caixas) e peça **uma decisão por vez**. Na ordem padrão, esta é a segunda pergunta, feita depois que o dono escolheu a direção visual na prancha (`redesign.md`); vira a primeira só quando a queixa principal é de estrutura. Em qualquer ordem, nenhuma tela é construída antes de o mapa estar aprovado.

---

## Checklist de arquitetura

Arquitetura de informação (IA), antes do visual e de novo antes de entregar:

- [ ] Cada área responde a uma pergunta diferente, escrita em uma frase, e tem um layout que combina com ela (vitrine, uso ou conta)
- [ ] Não existem duas telas disputando o mesmo job (por exemplo, home pública e "Início" logado parecidos)
- [ ] 3 a 5 áreas na navegação global, com nomes concretos e iguais em aba, título e links
- [ ] O que a pessoa comprou ou salvou tem uma área própria, sem cara de vitrine
- [ ] Para a mesma pessoa, a navegação é igual nas páginas públicas e na área logada (mesma barra no celular, mesmos itens no topo no desktop)
- [ ] O logo leva para Descobrir. Não existe uma "home do logado" separada
- [ ] Páginas públicas têm o estado logado desenhado: faixa pessoal, CTA que vira "Abrir", sem vender de novo o que já foi comprado
- [ ] O Perfil tem layout de conta: menu lateral no desktop, lista de seções no celular, cartão da pessoa com números, URL por seção
- [ ] A aba de origem continua acesa nas telas filhas; tocar na aba ativa volta à raiz
- [ ] Navegação global, abas locais e filtros têm visuais diferentes
- [ ] Busca multi-campo: campos visíveis lado a lado no celular, folha em passos com avanço automático, "Pular" e "Buscar" sempre visível; popover que avança no desktop
- [ ] Busca e listas nunca voltam vazias para quem ainda não comprou: há prévia pública feita no servidor, e os campos pagos não chegam ao navegador
- [ ] Zero resultado tem sugestões concretas para ampliar
- [ ] Filtros, abas e item aberto estão na URL
- [ ] Shells de operação (parceiro, admin) são separados, no modo ferramenta, com caminho de volta
- [ ] Cada público foi percorrido com uma conta de teste (ver `verificacao.md`)
