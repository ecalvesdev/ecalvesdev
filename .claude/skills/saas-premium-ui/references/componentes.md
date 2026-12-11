# Componentes

Receitas com medidas exatas. Os trechos de código usam as classes do mapeamento Tailwind de `direcoes-visuais.md` (`bg-surface`, `text-fg-secondary`, `border-line`…). Em CSS puro, troque pelas variáveis equivalentes.

As medidas são o padrão para densidade média. Em densidade alta (Obsidian, power users), desça um degrau: controles de 28px, linhas de 36px, texto de 13px. Em densidade baixa (Porcelain), suba um.

**Estas medidas são do modo ferramenta** (B2B, desktop, mouse). Num produto de consumidor ou de uso principal no celular, elas deixam tudo pequeno e difícil de tocar. Use as receitas daqui pela estrutura (estados, anatomia, comportamento) e troque as medidas pela coluna da direita, que vem de `produto-consumidor.md`:

| Medida | Modo ferramenta (este arquivo) | Modo consumidor |
|---|---|---|
| Texto base | 14 / 22 | 16 / 24 (`--text-body`) |
| Texto de interface (botão, linha, campo) | 13–14 | 15–16 (`--text-ui`); campo de formulário com 16px, senão o iOS dá zoom |
| Metadado | 12 / 16 | 13–14 / 18, nunca menos de 13 (`--text-meta`) |
| Altura de controle | 32 padrão, 40 no máximo | 44 padrão (`--h-md`), 52–56 no botão principal (`--h-lg`) |
| Linha de lista / tabela | 36–44 | 56–72, com miniatura |
| Ícone | 16 | 20–24 |
| Título de página | 20–24 | 28–34 (display de 40–56 em capa) |
| Modal | centralizado | folha inferior (bottom sheet) no celular |
| Navegação | sidebar de ~240 + topbar de ~48 | barra de abas inferior no celular, topo no desktop |

## Sumário
1. [Escalas](#escalas)
2. [App shell](#app-shell)
3. [Sidebar](#sidebar)
4. [Topbar e breadcrumbs](#topbar)
5. [Page header](#page-header)
6. [Botões](#botões)
7. [Inputs e formulários](#inputs)
8. [Tabelas e listas](#tabelas)
9. [Badges, status e avatares](#badges)
10. [Tabs e segmented control](#tabs)
11. [Menus, popovers e tooltips](#menus)
12. [Command palette](#command-palette)
13. [Modais e sheets](#modais-e-sheets)
14. [Toasts](#toasts)
15. [Empty states](#empty-states)
16. [Loading e skeletons](#loading)
17. [Configurações](#configurações)
18. [Login e cadastro](#auth)
19. [Onboarding](#onboarding)
20. [Billing e planos](#billing)
21. [Lista + detalhe e kanban](#lista-detalhe)
22. [Interfaces de IA (chat, prompt, geração)](#ia)

---

## Escalas

**Espaço** (múltiplos de 4): 4 · 8 · 12 · 16 · 20 · 24 · 32 · 40 · 48 · 64. Dentro de um componente, use 4–12. Entre componentes, 16–24. Entre seções, 32–48.

**Tipografia de produto:**

| Uso | Tamanho / altura | Peso | Tracking |
|---|---|---|---|
| Micro-rótulo (caixa-alta) | 11 / 16 | 500 | +0,06em |
| Metadado, legenda, eixo | 12 / 16 | 400–500 | 0 |
| Texto denso, tabela, menu | 13 / 20 | 400–500 | 0 |
| Texto base | 14 / 22 | 400 | 0 |
| Título de seção/card | 14–16 / 24 | 600 | −0,01em |
| Título de página | 20–24 / 28–32 | 600 | −0,02em |
| Número de KPI | 24–32 / 32–40 | 600 | −0,02em a −0,03em |
| Número herói | 40–48 / 48–56 | 600 | −0,03em |

**Hierarquia por cor do texto, nessa ordem de preferência:** `fg` (o que importa) → `fg-secondary` (apoio) → `fg-tertiary` (metadado). Mudar a cor resolve mais casos que mudar o tamanho.

**Alturas de controle:** 24 (xs, dentro de tabelas) · 28 (sm) · 32 (padrão em app) · 36 (md, formulários) · 40 (lg, auth e onboarding).

**Raios concêntricos:** elemento dentro de elemento usa `raio interno = raio externo − padding`. Um card de 12px com padding de 4px leva um item de 8px dentro. Ignorar isso é um sinal sutil de descuido.

---

## App shell

```
┌──────────┬────────────────────────────────────────────┐
│ Sidebar  │ Topbar 48px (breadcrumb · busca ⌘K · ações)│
│ 240px    ├────────────────────────────────────────────┤
│ bg-subtle│ Conteúdo (bg)                              │
│          │  padding 24–32px · max-w conforme a tela   │
└──────────┴────────────────────────────────────────────┘
```

- Sidebar com `bg-subtle` e borda direita de 1px (`border-line`). Conteúdo em `bg`.
- Variante "inset" (muito elegante): o conteúdo vira um painel `bg-surface` com `rounded-lg`, margem de 8px e `shadow-xs` dentro de um fundo `bg-subtle` que envolve a sidebar. Use em Porcelain e Aurora.
- Largura do conteúdo: tabelas e dashboards ocupam tudo. Formulários e configurações, no máximo 720–880px. Leitura, 680px.
- O shell é fixo e o conteúdo rola. A topbar ganha `backdrop-blur` + borda só depois que o conteúdo rolou (estado "stuck").

## Sidebar

- **Topo:** seletor de workspace (logo 20–24px + nome 14/600 + chevron), que abre um menu com os workspaces e "Criar workspace".
- **Busca/⌘K** logo abaixo (opcional se a topbar já tiver).
- **Itens:** altura 30–32px, padding-x 8px, gap 8–10px, ícone 16px, texto 13–14/500.
  - Repouso: ícone `fg-tertiary`, texto `fg-secondary`.
  - Hover: fundo `surface-hover`, texto `fg`.
  - Ativo: fundo `surface-active` (ou `surface` + `shadow-xs` no claro), texto e ícone `fg`. **Sem** fundo de cor forte e **sem** barra lateral colorida grossa.
  - Contador à direita: 12px, `fg-tertiary`, tabular.
- **Grupos:** rótulo 11px caixa-alta, tracking 0,06em, `fg-tertiary`, margem superior de 16–20px. Grupos colapsáveis com chevron no hover.
- **Rodapé:** convite/upgrade discreto, ajuda e usuário (avatar 24px + nome + e-mail truncado).
- **Colapsada:** 56px, só ícones, com tooltip à direita mostrando o nome e o atalho.

```html
<a class="group flex h-8 items-center gap-2.5 rounded-md px-2 text-sm font-medium text-fg-secondary hover:bg-surface-hover hover:text-fg aria-[current=page]:bg-surface-active aria-[current=page]:text-fg" aria-current="page" href="#">
  <svg class="size-4 text-fg-tertiary group-hover:text-fg group-aria-[current=page]:text-fg"><!-- lucide --></svg>
  <span class="truncate">Clientes</span>
  <span class="ml-auto text-xs tabular-nums text-fg-tertiary">128</span>
</a>
```

## Topbar

- Altura 48px, padding-x 16–24px, borda inferior de 1px.
- Esquerda: breadcrumb `Workspace / Seção / Item` em 13–14px. Os itens anteriores em `fg-secondary`, o atual em `fg` 500, separados por `/` ou chevron em `fg-tertiary`.
- Centro ou direita: gatilho de busca em formato de input falso (largura 240–320, altura 32) com "Buscar…" e `kbd ⌘K` à direita.
- Direita: ações contextuais, notificações (sino com ponto, não com número gigante) e avatar.

## Page header

- Título 20–24/600, tracking −0,02em. Descrição opcional em 14 `fg-secondary`, máximo de uma linha.
- Ações à direita, alinhadas ao título: no máximo uma primária + uma ou duas secundárias/ghost + menu `⋯`.
- Abaixo, tabs sublinhadas ou a barra de filtros. Distância título→conteúdo de 20–24px.
- Em dashboards, o header pode carregar o seletor de período ("Últimos 30 dias ▾") e "Comparar com período anterior".

## Botões

| Variante | Visual | Uso |
|---|---|---|
| Primary | `bg-accent text-accent-fg`, realce interno de 1px, `shadow-xs` | uma por tela/contexto |
| Secondary | `bg-surface border border-line text-fg shadow-xs`, hover `border-line-strong` | ações comuns |
| Ghost | transparente, `text-fg-secondary`, hover `bg-surface-hover text-fg` | toolbars, ações terciárias |
| Danger | `bg-danger text-white`, só em confirmações | excluir, revogar |
| Link | `text-accent-text`, sublinhado no hover | navegação inline |

Medidas: altura 32, padding-x 12 (10 com ícone à esquerda), gap 6, texto 13/500, ícone 16, raio `md`. Botão só com ícone: 32×32 com `aria-label` e tooltip.

```html
<button class="inline-flex h-8 items-center gap-1.5 rounded-md bg-accent px-3 text-sm font-medium text-accent-fg shadow-[inset_0_1px_0_rgba(255,255,255,0.14),0_1px_2px_rgba(0,0,0,0.2)] hover:bg-accent-hover">
  <svg class="size-4"><!-- plus --></svg> Novo cliente
  <kbd class="ml-1 bg-white/15 text-accent-fg/80 border-white/20">C</kbd>
</button>
```

- Estados: hover (cor/fundo, 120ms), active (desce 0,5px), focus-visible (anel), disabled (opacidade 0,5 + `cursor-not-allowed`), loading (spinner de 14px no lugar do ícone, texto mantido e largura fixa para não pular).
- O texto é sempre um verbo + objeto: "Criar projeto", "Convidar membro", "Exportar CSV". Nunca "Enviar", "Submit" ou "Clique aqui".
- Grupo de botões: a primária fica sempre na mesma posição (à direita em diálogos e no header).

## Inputs

- Altura 32–36, padding-x 10–12, texto 14 (13 em densidade alta), raio `md`.
- Claro: `bg-surface border-line-strong shadow-xs`. Escuro: `bg-white/[0.03] border-line`.
- Foco: borda `accent` + anel de 3px em `--ring` com baixa opacidade (`box-shadow: 0 0 0 3px var(--accent-subtle)`).
- Placeholder em `fg-tertiary`, com exemplo real ("ana@empresa.com.br"), e não com a repetição do rótulo.
- Rótulo acima, 13/500 `fg`, a 6px do campo. Ajuda abaixo em 12 `fg-secondary`. Erro abaixo em 12 `danger`, com ícone, junto com a borda `danger`.
- Prefixo e sufixo dentro do campo (R$, %, .com.br, ícone de busca) em `fg-tertiary`.
- Select, combobox, datepicker e switch seguem a mesma altura e raio. Switch: 32×18, trilho `border-strong` → `accent`, 150ms.
- Checkbox de 16px com raio de 4px, check desenhado (stroke 2), e estado indeterminado para "selecionar todos".

## Tabelas

A tabela é o coração da maioria dos SaaS. Ela merece mais cuidado que qualquer card.

- Container: `bg-surface`, borda de 1px, `rounded-lg`, overflow hidden. Ou sem container, direto no `bg`, em telas que são "só a tabela".
- Header: altura 36, `bg-subtle` (ou transparente com borda inferior), texto 12/500 `fg-secondary`, sticky. Indicador de ordenação discreto (seta de 12px que aparece no hover).
- Linhas: altura 40–44 (36 em densidade alta), divisor de 1px `border-line`, **sem zebra**, hover `bg-surface-hover`, linha selecionada `bg-accent-subtle`.
- Células: texto 13–14. A primeira coluna é a identidade (avatar/logo 20–24px + nome `fg` 500 + subtítulo `fg-tertiary` 12px). As demais ficam em `fg-secondary`.
- Números: alinhados à direita, tabulares, com a mesma quantidade de casas decimais. Datas em formato curto ("12 out") ou relativo, com o absoluto no tooltip.
- Status como ponto + texto, ou badge suave. Nunca uma coluna inteira de badges saturados.
- Ações da linha aparecem no hover (ícones ghost à direita + menu `⋯`). Clicar na linha abre o detalhe (sheet ou página).
- Coluna de checkbox (40px). Com seleção, uma barra de ações em massa aparece (flutuante embaixo ou substituindo o header): "3 selecionados · Atribuir · Exportar · Excluir".
- Barra acima da tabela: busca (240px) + filtros em chips ("Status: Ativo ×", "+ Filtro") + visualizações salvas + menu de colunas + densidade + exportar.
- Rodapé: "1–50 de 1.284" + paginação compacta, ou carregamento infinito com skeleton de 3 linhas.
- Em mobile, a primeira coluna fica sticky com rolagem horizontal, ou a tabela vira uma lista de cards com 2–3 campos-chave.

```html
<tr class="group h-11 border-b border-line hover:bg-surface-hover">
  <td class="pl-4"><input type="checkbox" class="size-4 rounded-[4px]" aria-label="Selecionar Mariana Couto"></td>
  <td class="pr-4">
    <div class="flex items-center gap-2.5">
      <span class="grid size-6 place-items-center rounded-full bg-[#E8DED3] text-[11px] font-semibold text-[#6B4E2E]">MC</span>
      <div class="min-w-0"><div class="truncate text-sm font-medium text-fg">Mariana Couto</div>
      <div class="truncate text-xs text-fg-tertiary">Lumen Odontologia</div></div>
    </div>
  </td>
  <td class="text-sm text-fg-secondary"><span class="inline-flex items-center gap-1.5"><span class="size-1.5 rounded-full bg-success"></span>Ativo</span></td>
  <td class="pr-4 text-right text-sm tabular-nums text-fg">R$ 12.480,00</td>
  <td class="w-10 pr-2 opacity-0 group-hover:opacity-100"><!-- botão ⋯ --></td>
</tr>
```

## Badges

- Altura 20–22, padding-x 6–8, texto 12/500, raio `sm` (ou pill para status).
- Badge suave: `bg-{cor}-subtle text-{cor}`. Badge neutro: `bg-surface-hover text-fg-secondary border border-line`.
- No máximo 4 cores semânticas por produto (sucesso, alerta, perigo, neutro/info). Categorias do usuário (tags) podem ter mais cores, mas dessaturadas.
- Status com ponto: ponto de 6px + texto `fg-secondary`. É mais elegante que badge em tabelas.
- **Avatares:** iniciais em 11–12/600 sobre fundo dessaturado derivado do nome (sempre a mesma cor para a mesma pessoa), tamanhos 20/24/32/40. Pilha com sobreposição de −6px e anel de 2px na cor do fundo, "+3" no final.

## Tabs

- Tabs sublinhadas (navegação de página): texto 13–14/500 `fg-secondary`, ativo `fg` com sublinhado de 2px em `fg` (ou `accent`) colado à borda inferior do container. Gap de 20–24px. Contador opcional em badge neutro.
- Segmented control (alternar visualização, período): container `bg-subtle` com padding de 2px e raio `md`. A opção ativa vira um "chip" `bg-surface shadow-xs`. Altura 28–32. O indicador desliza (transform) em 180ms.

## Menus

- Popover/dropdown: `bg-surface-raised shadow-lg rounded-lg`, padding 4, largura mínima 200.
- Item: altura 30–32, padding-x 8, raio `raio do menu − 4`, texto 13–14, ícone 16 `fg-tertiary`, atalho à direita em `kbd` ou `fg-tertiary`. Hover/teclado: `bg-surface-hover`.
- Separador de 1px com margem vertical de 4. Itens destrutivos em `danger` no fim, separados.
- Animação de entrada: opacidade 0→1 + `translateY(-4px)`→0 + `scale(.98)`→1, em 150ms ease-out, com origem no gatilho.
- Tooltip: `bg-fg text-bg` (invertido) ou `surface-raised`, texto 12, padding 4×8, raio `sm`, atraso de 400ms na primeira vez e instantâneo nas seguintes. Inclui atalho quando houver.

## Command palette

O detalhe que mais comunica "ferramenta profissional".

- Abre com ⌘K / Ctrl+K e pelo gatilho da topbar. Overlay `bg-black/40` (claro: `bg-black/20`) com `backdrop-blur-[2px]`.
- Painel: largura 560–640, a ~20vh do topo, `bg-surface-raised shadow-lg rounded-xl`, overflow hidden.
- Input de 48–52px sem borda, texto 15–16, ícone de busca à esquerda e `esc` à direita. Divisor abaixo.
- Resultados agrupados ("Navegação", "Ações", "Clientes recentes") com rótulo de grupo 11px caixa-alta. Item de 36–40px com ícone, título, contexto em `fg-tertiary` e atalho à direita.
- Navegação por setas, Enter executa e o item ativo fica `bg-surface-hover`. Rodapé opcional com dicas (`↑↓ navegar · ↵ abrir · esc fechar`) em 11–12px.

## Modais e sheets

- **Sheet lateral** (direita, 420–560px) para ver e editar detalhes sem perder o contexto da lista. É a escolha padrão para "abrir um item".
- **Modal** (440–560px) para tarefas focadas e curtas: criar algo simples, confirmar.
- Estrutura do modal: header (título 16/600 + descrição 13 `fg-secondary` + fechar), corpo com padding de 20–24, footer com borda superior e botões à direita (cancelar ghost/secondary + primária).
- Overlay `bg-black/50` com blur leve. Entrada: `scale(.97)` + opacidade em 200ms. Sheet: `translateX(16px)` + opacidade.
- Foco preso dentro, `esc` fecha e o foco volta ao gatilho.
- **Confirmação destrutiva:** título com o verbo e o objeto ("Excluir o projeto Atlas?"), consequência em uma frase ("Isso remove 128 tarefas e não pode ser desfeito."), botão "Excluir projeto" em danger. Digitar o nome do recurso só para coisas realmente irreversíveis (workspace, banco de dados).

## Toasts

- Canto inferior direito, largura 360, `bg-surface-raised shadow-lg rounded-lg`, padding 12×14.
- Ícone de 16 com a cor do estado + título 13–14/500 + descrição opcional 13 `fg-secondary` + ação ("Desfazer") à direita.
- Duração de 4–6s, pausa no hover, e empilhamento com leve deslocamento e escala.
- Prefira **desfazer** a "tem certeza?": "Cliente arquivado · Desfazer".

## Empty states

Empty state é um momento de marca e de ativação, não um "Nenhum dado encontrado".

- Centralizado na área vazia, largura máxima de 360–420.
- Visual: um ícone de 20–24 dentro de um quadrado de 40–48 (`bg-surface border shadow-xs rounded-lg`), **ou** um fragmento da UI que vai aparecer (2–3 linhas de skeleton estáticas e esmaecidas, ou um mini-card fantasma). Fundo opcional de grade pontilhada com fade radial.
- Título 15–16/600 que diz o que vai existir aqui ("Seus clientes aparecem aqui"). Uma linha `fg-secondary` sobre o valor ("Importe uma planilha ou cadastre o primeiro para acompanhar faturamento e status.").
- Ações: primária ("Adicionar cliente") + secundária ("Importar CSV"), e link "Ver exemplo" ou "Usar dados de exemplo".
- Diferencie os tipos de vazio: primeiro uso (educa e ativa), busca sem resultado ("Nenhum resultado para 'mariana' · Limpar filtros"), tudo concluído (celebra com sobriedade: "Tudo em dia ✓").

## Loading

| Duração esperada | Padrão |
|---|---|
| < 300ms | nada (evita piscar) |
| 300ms – 1s | spinner inline no botão ou na área |
| 1s – 10s | skeleton no formato exato do conteúdo |
| > 10s | barra de progresso com etapa ("Processando 3 de 12 arquivos…") e opção de sair e ser notificado |

- O skeleton imita o layout real (mesmas alturas, larguras variadas nas linhas de texto: 60%, 85%, 40%), usa `.skeleton` de `assets/base.css`, e entra com fade de 150ms.
- Updates otimistas: aplique a mudança na hora e reverta com toast de erro se falhar.

## Configurações

- Sub-navegação à esquerda (200px, itens de 30px) ou tabs no topo: Geral, Membros, Faturamento, Integrações, API, Segurança, Notificações.
- Layout em duas colunas por seção: à esquerda o título (14/600) + a descrição (13 `fg-secondary`, ~280px); à direita os controles. Seções separadas por divisor de 1px e 32px de respiro.
- Barra de salvar fixa que aparece só quando há mudanças ("Alterações não salvas · Descartar · Salvar"), ou autosave com "Salvo ✓" discreto.
- Zona de perigo no fim, num container com borda `danger` a 30% de opacidade, com ações explícitas.
- Chaves de API em mono, mascaradas (`sk_live_••••••••4f2a`), com copiar e revelar, e "Criada em 12 out por Ana".

## Auth

- Layout dividido: à esquerda o formulário (largura 360, centralizado verticalmente), à direita um painel de marca (`bg-subtle` ou escuro) com screenshot real do produto inclinado, uma citação de cliente, ou grade pontilhada + logo. Em mobile, só o formulário.
- Ordem: logo → título ("Entrar no Atlas") → SSO (Google, Microsoft) em secondary → divisor "ou" → e-mail → senha/link mágico → primária de largura total, altura 40.
- Erros inline e específicos ("Senha incorreta. Esqueceu a senha?"). Mostrar/ocultar senha. Lembrar o último método usado.
- Rodapé discreto: termos e privacidade em 12px `fg-tertiary`.

## Onboarding

- Objetivo: levar a pessoa ao **primeiro valor** (o "aha") o mais rápido possível, e não apresentar todas as funções.
- Fluxo inicial curto (2–4 passos, uma pergunta por tela, barra de progresso fina no topo) que coleta só o que personaliza a experiência (função, tamanho do time, objetivo).
- Depois, um checklist de ativação no dashboard (3–5 itens, com progresso "2 de 5", itens concluídos riscados com ✓ animado e um botão de ação em cada item). Dispensável.
- Dados de exemplo opcionais para a pessoa ver o produto "cheio" antes de ter dados próprios, com um aviso claro ("Você está vendo dados de exemplo · Limpar").
- Dicas contextuais (um tooltip/popover por vez, na hora em que a função é relevante) em vez de tours de dez passos.

## Billing

- Card do plano atual: nome do plano, preço/ciclo, próxima cobrança ("Renova em 12 nov · R$ 490,00"), botões "Alterar plano" e "Gerenciar pagamento".
- Medidores de uso: rótulo + "8.420 de 10.000 créditos" + barra fina (6px, raio pill) que muda de cor perto do limite (>80% warning, >95% danger), com projeção ("Na média atual, acaba em 6 dias").
- Tabela de faturas: data, valor, status (Pago/Pendente), baixar PDF.
- Comparativo de planos: 3 colunas, o recomendado destacado com borda `accent` e um selo pequeno, preço grande tabular e lista de diferenças (não de tudo).
- Upgrade contextual: quando a pessoa bate num limite, explique o que ela ganharia, no lugar onde ela está, sem modal agressivo.

## Lista-detalhe

- **Split view:** lista à esquerda (320–380px, itens de 56–64px com título, prévia e metadado), detalhe à direita. Navegação por J/K ou setas. Padrão de inbox, tickets e leads.
- **Página de detalhe:** header com identidade (avatar/logo 40, nome 20/600, metadados em linha separados por `·`) + ações; corpo em duas colunas, com o conteúdo principal (atividade/timeline, abas) à esquerda e as propriedades à direita (painel de 280–320px, rótulos de 12 `fg-tertiary` e valores de 13–14 `fg`, editáveis inline no clique).
- **Timeline de atividade:** linha vertical de 1px, ícones de 16 em círculos de 24, texto "**Ana** moveu para *Negociação*" + tempo relativo em `fg-tertiary`.
- **Kanban:** colunas de 280–300px em `bg-subtle` com raio `lg`, header com ponto de status + nome + contagem + "+". Cards `bg-surface shadow-xs rounded-md`, padding 10–12, título 13–14/500, metadados (avatar, data, prioridade) em 12px numa linha. Arrastar com elevação (`shadow-md`, leve rotação de 1–2°) e placeholder tracejado.

## IA

- **Caixa de prompt:** grande (min-h 96–120), `bg-surface rounded-xl shadow-sm`, textarea sem borda que cresce sozinha, barra inferior com anexos, seletor de modelo (chip), configurações e botão de enviar circular/quadrado de 32 à direita (desabilitado até haver texto). Na Aurora, é o único elemento com borda em gradiente.
- **Sugestões iniciais:** 3–4 chips ou cards pequenos com prompts reais e específicos (e não "Me ajude a escrever").
- **Resposta:** sem balão para a IA (texto corrido com largura de leitura de 680px), balão discreto `bg-surface-hover` para o usuário. Streaming com cursor, ações no hover (copiar, refazer, 👍/👎 como ícones), citações/fontes como chips numerados.
- **Geração demorada:** estado com etapa e progresso real ("Gerando cena 2 de 4 · ~40s"), prévia que vai se revelando e possibilidade de cancelar. Resultados numa grade com hover que revela as ações.
- **Transparência:** mostre qual modelo, quantos créditos consumiu ("−12 créditos") e permita editar e refazer.
