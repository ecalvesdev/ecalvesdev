# Direções visuais

Sete pontos de partida completos: cinco para **produto de trabalho** (B2B, uso diário, quase sempre no desktop) e dois para **produto de consumidor** (B2C, celular primeiro, uso na rua). Cada um é um sistema coerente, e não uma paleta solta: misturar pedaços de direções diferentes costuma dar exatamente a sensação de "colcha de retalhos" que queremos evitar. Escolha uma, aplique inteira e ajuste o accent para a marca se precisar.

## Sumário
1. [Como escolher a direção](#como-escolher-a-direção): tabela de decisão das sete
2. [Como apresentar direções](#como-apresentar-direções): em redesign, mostre três antes de codar
3. [Contrato de tokens](#contrato-de-tokens): os nomes que todas as direções usam (+ extensões de consumidor)
4. [Obsidian](#obsidian): escuro técnico
5. [Graphite](#graphite): neutro monocromático (claro + escuro)
6. [Porcelain](#porcelain): claro quente editorial
7. [Ledger](#ledger): sóbrio e exato (fintech)
8. [Aurora](#aurora): escuro com luz controlada (IA)
9. [Editorial](#editorial): consumidor, fotográfica e luminosa (serifa + sans, hairlines, ingresso)
10. [Caloroso](#caloroso): consumidor premium acolhedor (superfícies tonais, raios generosos)
11. [Catálogo de pares de fontes](#catálogo-de-pares-de-fontes): pares do Google Fonts que parecem caros, por personalidade
12. [Fontes que envelhecem e a fonte "da marca"](#fontes-que-envelhecem-e-a-fonte-da-marca): o que evitar e como decidir trocar
13. [Aplicando no Tailwind, no shadcn e em HTML único](#aplicando)
14. [Trocando o accent pela cor da marca](#trocando-o-accent)

Os contrastes de texto já foram conferidos. Nas cinco direções de trabalho, `--text` e `--text-secondary` passam AA (≥ 4,5:1) sobre `--bg` e `--surface`, e `--text-tertiary` fica entre 3,3 e 4,0:1. Por isso o terciário é **só** para metadados, placeholders, rótulos de eixo e estados desabilitados, nunca para texto que a pessoa precisa ler. Nas duas direções de consumidor, **os três níveis passam AA**, inclusive sobre as superfícies tonais: ali o metadado (horário, distância, validade) é informação de decisão lida em pé, no sol, numa tela com brilho automático, e 3,5:1 simplesmente some.

---

## Como escolher a direção

| Direção | Modo | Personalidade | Use para | Fontes |
|---|---|---|---|---|
| **Obsidian** | trabalho | escuro, técnico, preciso | dev tools, IA técnica, automação, infra, power users | Inter + JetBrains Mono |
| **Graphite** | trabalho | neutro, monocromático, denso | B2B, analytics, admin, CRM, operações | Geist + Geist Mono |
| **Porcelain** | trabalho | claro, quente, editorial, calmo | produtividade, conteúdo, educação, saúde, criadores (B2C no desktop) | Instrument Serif + Instrument Sans |
| **Ledger** | trabalho | sóbrio, exato, confiável | fintech, contabilidade, jurídico, seguros, ERP | Hanken Grotesk + IBM Plex Mono |
| **Aurora** | trabalho | escuro com luz controlada | IA generativa, ferramentas criativas | Geist + Instrument Serif |
| **Editorial** | consumidor | fotográfica, luminosa, de revista | viagem, guias, gastronomia, imóveis, eventos, cultura, marketplace em que a foto vende | Instrument Serif + Inter Tight |
| **Caloroso** | consumidor | acolhedor, macio, encorpado | público amplo, saúde e bem-estar, finanças pessoais, fidelidade, serviços locais, educação | Plus Jakarta Sans |

Três perguntas resolvem quase todos os casos:

1. **Onde a pessoa usa?** Sentada, horas por dia, no desktop: uma das cinco de trabalho. No celular, em pé, poucos minutos por vez: Editorial ou Caloroso. A diferença não é estética: a escala tipográfica (13–14px contra 15–16px), a densidade e a navegação (sidebar contra tab bar) mudam. Detalhes do modo consumidor em `references/produto-consumidor.md`.
2. **O que vende o produto?** Se é a foto ou o lugar (um quarto, um prato, uma praia), Editorial: a interface recua e a foto vira protagonista. Se é a confiança e a facilidade (um extrato, uma consulta, um benefício), Caloroso: blocos tonais e títulos encorpados passam segurança sem frieza.
3. **Qual é o temperamento da marca?** Técnico e frio puxa para Obsidian/Graphite; quente e humano, para Porcelain/Caloroso; exato e conservador, para Ledger.

Se ainda houver dúvida entre duas, não escolha no texto: mostre as duas (veja a próxima seção).

---

## Como apresentar direções

Em redesign, ou quando o dono do produto não é designer, gosto se decide com imagem, não com descrição. "Editorial com serifa" não significa nada para um leigo; uma prancha com três telas do app dele significa. O processo completo (contrato do que é intocável, prancha, teste do leigo, ordem de aplicação) está em `references/redesign.md`, e o modelo de prancha em `assets/prancha-direcoes.html`. O essencial, do ponto de vista das direções:

- **Mostre três direções que um leigo distinga de longe.** Elas precisam diferir no que se vê sem esforço: família tipográfica, linguagem de superfície (hairline × superfície tonal × borda e sombra), padrão de navegação e tratamento de foto. Duas direções que só trocam o accent contam como uma.
- **Monte o trio por contraste.** Uma que nasce da leitura do produto (a "óbvia"), uma de temperamento oposto e uma mais ousada. Para um app de consumidor com fotos, por exemplo: Editorial × Caloroso × uma variante de precisão com Geist (estilo Graphite levado ao celular). Para um B2B: Graphite × Obsidian × Porcelain.
- **Use o conteúdo e as fotos reais** do produto, as mesmas telas nas três (três de celular e uma de desktop resolvem), nome de uma palavra e um conceito de uma frase em cada. A fonte e a paleta ficam visíveis na própria prancha, com o papel de cada cor.
- **Peça uma decisão só.** Se a pessoa quiser misturar, pegue a base de uma e **um** elemento nomeado da outra ("a base da A com o cupom da C"). Mistura sem base vira colcha de retalhos.
- **Depois da escolha, o protótipo vira a referência fiel** da aplicação no app inteiro. Os tokens desta página são o ponto de partida do protótipo, e o protótipo aprovado passa a valer mais que eles.

---

## Contrato de tokens

Todas as direções definem as mesmas variáveis. Isso permite trocar de direção, ou alternar claro/escuro, sem tocar nos componentes. O modelo de prancha (`assets/prancha-direcoes.html`) e o `assets/base.css` usam estes mesmos nomes: o `:root` da prancha aprovada vai direto para o app. Nome novo só entra como extensão com nome de papel (`--ticket`, `--highlight`), nunca como apelido de um nome que já existe (`--text-2` no lugar de `--text-secondary` quebra o `base.css` em silêncio).

| Token | Papel |
|---|---|
| `--bg` | fundo do app (área de conteúdo) |
| `--bg-subtle` | sidebar, cabeçalho de tabela, áreas secundárias |
| `--surface` | painéis, cards, tabelas |
| `--surface-raised` | popovers, menus, modais, tooltips |
| `--surface-hover` / `--surface-active` | hover e pressionado/selecionado de linhas e itens (translúcidos) |
| `--border` / `--border-strong` | divisores e bordas de controles / bordas em hover e inputs |
| `--text` / `--text-secondary` / `--text-tertiary` | conteúdo / apoio / metadados |
| `--accent` | fundo da ação primária, item ativo, indicadores |
| `--accent-hover` | hover da ação primária |
| `--accent-fg` | texto/ícone sobre `--accent` |
| `--accent-text` | accent usado como cor de texto/ícone sobre o fundo (links, ícone ativo) |
| `--accent-subtle` | fundo tingido (seleção, badge do accent, linha selecionada) |
| `--ring` | anel de foco |
| `--success` `--warning` `--danger` `--info` (+ `-subtle`) | estados semânticos |
| `--chart-1` … `--chart-5` | paleta de gráficos (a 1 é a série protagonista) |
| `--font-sans` `--font-mono` `--font-display` | famílias |
| `--radius-sm` `--radius-md` `--radius-lg` `--radius-xl` | badges/inputs pequenos · botões/inputs · cards/painéis · modais |
| `--shadow-xs` `--shadow-sm` `--shadow-md` `--shadow-lg` | botão secundário · card elevado · dropdown · modal/palette |
| `--ease-out` `--ease-in-out` `--dur-1` `--dur-2` `--dur-3` | movimento |

Tokens de movimento (iguais em todas as direções, inclua sempre):

```css
:root {
  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);
  --dur-1: 120ms;  /* hover, press, toggles */
  --dur-2: 180ms;  /* menus, tooltips, tabs */
  --dur-3: 260ms;  /* modais, sheets, reordenação */
}
```

### Extensões de consumidor

As direções Editorial e Caloroso definem o contrato inteiro **e** algumas variáveis a mais. Componentes que não as conhecem continuam funcionando; os componentes de consumidor (capa com foto, cupom, tab bar, bloco tonal) as usam. Prefira estender o contrato a inventar hex soltos dentro de um componente: é o que mantém a troca de direção barata.

| Token | Papel |
|---|---|
| `--on-photo` / `--on-photo-secondary` | texto e ícones sobre foto |
| `--scrim` / `--scrim-top` | véus de leitura sobre foto (tingidos com a cor do texto, não preto puro) |
| `--highlight` / `--highlight-text` / `--highlight-subtle` | uma segunda cor com **um único significado de negócio** (desconto, economia, novidade). Não é um segundo accent |
| `--ticket` / `--perf` | papel e furos de perfuração do ingresso (Editorial) |
| `--surface-tint` / `--surface-tint-hover` | superfície tonal que agrupa sem sombra (Caloroso) |
| `--text-meta` `--text-small` `--text-ui` `--text-body` | escala de consumidor: 13 · 14 · 15 · 16px. O `assets/base.css` lê `--text-body` para o corpo; sem ele, cai nos 14px de ferramenta |
| `--h-sm` `--h-md` `--h-lg` | alturas de controle: 36 · 44 · 52–56px (alvo de toque ≥ 44px) |
| `--gutter` `--nav-h` `--top-h` | margem lateral do celular, altura da tab bar, altura da navegação do topo no desktop |

---

## Obsidian

**Personalidade:** escuro, técnico, silencioso e muito preciso. Parece ferramenta de profissional.
**Use para:** dev tools, automação, infraestrutura, IA técnica, produtos para power users que passam o dia na ferramenta.
**Inspiração:** Linear, Raycast, Vercel (dark).
**Densidade:** alta. Texto base 13px, linhas de tabela 36px, controles 28–32px.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400..700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
```

```css
:root {
  color-scheme: dark;
  --bg: #08090A;
  --bg-subtle: #0C0D0F;
  --surface: #111214;
  --surface-raised: #17181B;
  --surface-hover: rgba(255, 255, 255, 0.045);
  --surface-active: rgba(255, 255, 255, 0.075);
  --border: rgba(255, 255, 255, 0.075);
  --border-strong: rgba(255, 255, 255, 0.13);

  --text: #EDEEF0;
  --text-secondary: #9A9EA7;
  --text-tertiary: #6C707A;

  --accent: #3B6CF0;            /* azul elétrico: branco passa AA */
  --accent-hover: #4F7CF5;
  --accent-fg: #FFFFFF;
  --accent-text: #6E93FF;
  --accent-subtle: rgba(91, 135, 255, 0.14);
  --ring: rgba(110, 147, 255, 0.6);

  --success: #3FCF8E;  --success-subtle: rgba(63, 207, 142, 0.12);
  --warning: #F2B544;  --warning-subtle: rgba(242, 181, 68, 0.12);
  --danger:  #F2555A;  --danger-subtle:  rgba(242, 85, 90, 0.12);
  --info:    #6E93FF;  --info-subtle:    rgba(110, 147, 255, 0.12);

  --chart-1: #6E93FF; --chart-2: #3FCF8E; --chart-3: #F2B544; --chart-4: #E58AC1; --chart-5: #8B90A0;

  --font-sans: "Inter", ui-sans-serif, system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
  --font-display: var(--font-sans);

  --radius-sm: 6px; --radius-md: 8px; --radius-lg: 12px; --radius-xl: 16px;

  /* no escuro, a "sombra" é borda + realce interno; a sombra preta só aparece em overlays */
  --shadow-xs: 0 0 0 1px var(--border), inset 0 1px 0 rgba(255, 255, 255, 0.04);
  --shadow-sm: 0 0 0 1px var(--border), inset 0 1px 0 rgba(255, 255, 255, 0.05), 0 2px 6px rgba(0, 0, 0, 0.35);
  --shadow-md: 0 0 0 1px var(--border-strong), inset 0 1px 0 rgba(255, 255, 255, 0.06), 0 12px 28px -8px rgba(0, 0, 0, 0.6);
  --shadow-lg: 0 0 0 1px var(--border-strong), inset 0 1px 0 rgba(255, 255, 255, 0.06), 0 24px 64px -16px rgba(0, 0, 0, 0.75);
}
body { font-feature-settings: "cv11", "ss01", "ss03"; } /* Inter: 'a' de um andar, dígitos abertos */
```

**Accents alternativos** (troque o bloco do accent): Lima `#C6F24E` (com `--accent-fg: #0B0C0E`), Laranja sinal `#F2683C` (fg `#FFFFFF`), Menta `#34D399` (fg `#05130D`). Fuja do roxo-índigo saturado, que virou a cor "padrão de IA".

**Detalhes-assinatura:**
- Realce interno de 1px (`inset 0 1px 0 rgba(255,255,255,.05)`) em botões, cards e menus. É o que faz o escuro parecer "usinado" em vez de chapado.
- Um spotlight radial muito sutil no topo da área de conteúdo: `radial-gradient(600px 300px at 50% -10%, rgba(110,147,255,0.07), transparent)`. Um só por tela.
- Ícones monocromáticos em `--text-tertiary`, que viram `--text` no hover e no ativo. O accent só aparece no estado ativo e na ação primária.
- Atalhos de teclado em todo menu e tooltip (`kbd`). ⌘K sempre disponível.
- Status com ícones próprios (círculo vazio, meio cheio, check) em vez de badges coloridos.

---

## Graphite

**Personalidade:** neutro, monocromático e confiante. A cor fica reservada para dados e estados, e o botão primário é "tinta" (preto no claro, branco no escuro).
**Use para:** SaaS B2B, analytics, CRM, painéis administrativos, operações, qualquer produto onde os dados são a estrela.
**Inspiração:** Vercel, Attio, Stripe (dashboard).
**Densidade:** média-alta. Texto base 14px, tabelas em 13px, linhas de 40px.

```html
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400..700&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
```

```css
:root {
  color-scheme: light;
  --bg: #F7F8F9;
  --bg-subtle: #F0F2F4;
  --surface: #FFFFFF;
  --surface-raised: #FFFFFF;
  --surface-hover: rgba(15, 23, 42, 0.04);
  --surface-active: rgba(15, 23, 42, 0.07);
  --border: #E3E6EA;
  --border-strong: #CED3DA;

  --text: #0E1116;
  --text-secondary: #59616C;
  --text-tertiary: #7B838F;

  --accent: #0E1116;            /* primário monocromático */
  --accent-hover: #2A2F37;
  --accent-fg: #FFFFFF;
  --accent-text: #2F6FEB;       /* links e dados */
  --accent-subtle: rgba(47, 111, 235, 0.09);
  --ring: rgba(47, 111, 235, 0.45);

  --success: #12805C;  --success-subtle: rgba(18, 128, 92, 0.09);
  --warning: #B25E09;  --warning-subtle: rgba(178, 94, 9, 0.09);
  --danger:  #D1293D;  --danger-subtle:  rgba(209, 41, 61, 0.08);
  --info:    #2F6FEB;  --info-subtle:    rgba(47, 111, 235, 0.09);

  --chart-1: #2F6FEB; --chart-2: #0F9F8F; --chart-3: #D99A2B; --chart-4: #7C5CD6; --chart-5: #A3ABB6;

  --font-sans: "Geist", ui-sans-serif, system-ui, sans-serif;
  --font-mono: "Geist Mono", ui-monospace, monospace;
  --font-display: var(--font-sans);

  --radius-sm: 6px; --radius-md: 8px; --radius-lg: 10px; --radius-xl: 14px;

  --shadow-xs: 0 1px 2px rgba(16, 24, 40, 0.05);
  --shadow-sm: 0 1px 2px rgba(16, 24, 40, 0.04), 0 1px 3px rgba(16, 24, 40, 0.06);
  --shadow-md: 0 0 0 1px rgba(16, 24, 40, 0.06), 0 4px 12px -2px rgba(16, 24, 40, 0.08), 0 2px 4px -2px rgba(16, 24, 40, 0.04);
  --shadow-lg: 0 0 0 1px rgba(16, 24, 40, 0.06), 0 16px 40px -8px rgba(16, 24, 40, 0.16), 0 4px 10px -4px rgba(16, 24, 40, 0.06);
}

[data-theme="dark"], .dark {
  color-scheme: dark;
  --bg: #0A0B0D;
  --bg-subtle: #0E0F12;
  --surface: #131418;
  --surface-raised: #1A1B20;
  --surface-hover: rgba(255, 255, 255, 0.045);
  --surface-active: rgba(255, 255, 255, 0.075);
  --border: rgba(255, 255, 255, 0.08);
  --border-strong: rgba(255, 255, 255, 0.14);
  --text: #EEF0F3;
  --text-secondary: #9BA1AB;
  --text-tertiary: #6D737D;
  --accent: #EEF0F3;
  --accent-hover: #FFFFFF;
  --accent-fg: #0A0B0D;
  --accent-text: #7AA2FF;
  --accent-subtle: rgba(122, 162, 255, 0.13);
  --ring: rgba(122, 162, 255, 0.55);
  --success: #3CCB8F; --success-subtle: rgba(60, 203, 143, 0.12);
  --warning: #EBB04B; --warning-subtle: rgba(235, 176, 75, 0.12);
  --danger:  #F2616B; --danger-subtle:  rgba(242, 97, 107, 0.12);
  --info:    #7AA2FF; --info-subtle:    rgba(122, 162, 255, 0.12);
  --chart-1: #7AA2FF; --chart-2: #3CCB8F; --chart-3: #EBB04B; --chart-4: #A98BF0; --chart-5: #6D737D;
  --shadow-xs: 0 0 0 1px var(--border);
  --shadow-sm: 0 0 0 1px var(--border), inset 0 1px 0 rgba(255, 255, 255, 0.04);
  --shadow-md: 0 0 0 1px var(--border-strong), 0 12px 28px -8px rgba(0, 0, 0, 0.6);
  --shadow-lg: 0 0 0 1px var(--border-strong), 0 24px 64px -16px rgba(0, 0, 0, 0.7);
}
```

**Detalhes-assinatura:**
- Botão primário em tinta (preto/branco). A cor é guardada para gráficos, links e status, o que faz os dados saltarem.
- Fonte mono para IDs, hashes, chaves de API, timestamps e valores técnicos.
- Fundo de grade pontilhada (`radial-gradient(var(--border) 1px, transparent 1px) 0 0/16px 16px`) em empty states e no painel lateral do login. Só nesses lugares.
- Tabelas de 1px impecáveis: header em `--bg-subtle`, sem zebra, hover sutil, números à direita.
- Títulos de página em 600 com tracking −0,02em.

---

## Porcelain

**Personalidade:** claro, quente, calmo, com um toque editorial. Parece produto bem cuidado, quase um objeto.
**Use para:** produtividade, documentos, conteúdo, educação, saúde e bem-estar, ferramentas para criadores, produtos B2C premium.
**Inspiração:** Notion, Arc, Craft, Cron.
**Densidade:** média-baixa. Texto base 14–15px, linhas de 44–48px, mais respiro.

```html
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400..700&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
```

```css
:root {
  color-scheme: light;
  --bg: #FAF9F7;
  --bg-subtle: #F3F2EE;
  --surface: #FFFFFF;
  --surface-raised: #FFFFFF;
  --surface-hover: rgba(28, 25, 20, 0.04);
  --surface-active: rgba(28, 25, 20, 0.07);
  --border: #E9E6E0;
  --border-strong: #D8D4CC;

  --text: #1D1B18;
  --text-secondary: #67635C;
  --text-tertiary: #857F76;

  --accent: #B84A21;            /* terracota */
  --accent-hover: #A33F1A;
  --accent-fg: #FFFFFF;
  --accent-text: #B84A21;
  --accent-subtle: rgba(184, 74, 33, 0.09);
  --ring: rgba(184, 74, 33, 0.4);

  --success: #2F7D4F;  --success-subtle: rgba(47, 125, 79, 0.09);
  --warning: #A8650D;  --warning-subtle: rgba(168, 101, 13, 0.09);
  --danger:  #C23B32;  --danger-subtle:  rgba(194, 59, 50, 0.08);
  --info:    #2846C4;  --info-subtle:    rgba(40, 70, 196, 0.08);

  --chart-1: #B84A21; --chart-2: #6F8F6A; --chart-3: #C9973B; --chart-4: #3D4C7A; --chart-5: #B5AFA4;

  --font-sans: "Instrument Sans", ui-sans-serif, system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
  --font-display: "Instrument Serif", Georgia, serif;

  --radius-sm: 8px; --radius-md: 10px; --radius-lg: 14px; --radius-xl: 20px;

  --shadow-xs: 0 1px 2px rgba(40, 30, 20, 0.05);
  --shadow-sm: 0 1px 2px rgba(40, 30, 20, 0.04), 0 2px 6px rgba(40, 30, 20, 0.05);
  --shadow-md: 0 0 0 1px rgba(40, 30, 20, 0.05), 0 8px 24px -6px rgba(40, 30, 20, 0.12);
  --shadow-lg: 0 0 0 1px rgba(40, 30, 20, 0.05), 0 24px 56px -12px rgba(40, 30, 20, 0.2);
}
```

**Accents alternativos:** Tinta `#2846C4`, Musgo `#4D6B2E`, Ameixa `#8A3B66` (todos com fg branco).

**Detalhes-assinatura:**
- Serifa de display (`--font-display`, 400, tamanho 28–40px, tracking −0,01em) **só** em títulos de página, saudações e empty states. Todo o resto em sans. Esse contraste é a assinatura.
- Fundo papel quente com cards brancos puros: a elevação vem da diferença sutil de tom, não de sombra.
- Sombras grandes e macias apenas em elementos que flutuam (menus, modais, a barra de comando).
- Ilustrações, quando houver, em traço fino monocromático na cor `--text-tertiary`. Nada de 3D ou de bonecos genéricos.
- Mais espaço entre seções (40–56px), raios mais generosos.

---

## Ledger

**Personalidade:** sóbrio, exato e confiável. Transmite "seu dinheiro está seguro aqui". Precisão de livro-caixa.
**Use para:** fintech, banking, contabilidade, cobrança, ERP, jurídico, seguros, saúde corporativa.
**Inspiração:** Mercury, Ramp, Brex.
**Densidade:** média-alta. Texto base 14px, linhas de 40px, tudo alinhado numa grade rígida.

```html
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400..700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
```

```css
:root {
  color-scheme: light;
  --bg: #F5F4EF;
  --bg-subtle: #EDECE5;
  --surface: #FFFFFF;
  --surface-raised: #FFFFFF;
  --surface-hover: rgba(17, 24, 39, 0.035);
  --surface-active: rgba(17, 24, 39, 0.065);
  --border: #E2E0D7;
  --border-strong: #CBC8BC;

  --text: #111827;
  --text-secondary: #4F5666;
  --text-tertiary: #767C8B;

  --accent: #0F5C4A;            /* verde banco */
  --accent-hover: #0B4D3E;
  --accent-fg: #FFFFFF;
  --accent-text: #0F5C4A;
  --accent-subtle: rgba(15, 92, 74, 0.08);
  --ring: rgba(15, 92, 74, 0.4);

  --success: #13795B;  --success-subtle: rgba(19, 121, 91, 0.08);   /* entradas */
  --warning: #A15C07;  --warning-subtle: rgba(161, 92, 7, 0.08);
  --danger:  #B42318;  --danger-subtle:  rgba(180, 35, 24, 0.07);   /* saídas, vencidos */
  --info:    #1C2D52;  --info-subtle:    rgba(28, 45, 82, 0.07);

  --chart-1: #0F5C4A; --chart-2: #1C2D52; --chart-3: #B8892E; --chart-4: #7FA58F; --chart-5: #A8ACB6;

  --font-sans: "Hanken Grotesk", ui-sans-serif, system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, monospace;
  --font-display: var(--font-sans);

  --radius-sm: 4px; --radius-md: 6px; --radius-lg: 8px; --radius-xl: 12px;

  --shadow-xs: 0 1px 1px rgba(17, 24, 39, 0.04);
  --shadow-sm: 0 1px 2px rgba(17, 24, 39, 0.05);
  --shadow-md: 0 0 0 1px rgba(17, 24, 39, 0.06), 0 6px 16px -4px rgba(17, 24, 39, 0.1);
  --shadow-lg: 0 0 0 1px rgba(17, 24, 39, 0.06), 0 20px 48px -12px rgba(17, 24, 39, 0.18);
}
```

**Accent alternativo:** Marinho `#1C2D52` (fg branco). Para dark, use a variante escura da Graphite com o accent `#3FB68B`.

**Detalhes-assinatura:**
- Valores monetários sempre tabulares, alinhados à direita, com a moeda em `--text-tertiary` e menor: <span>R$</span> 48.392,17. Centavos podem ir em `--text-secondary`.
- Tabelas "pautadas": linhas de 1px, e o total com borda dupla no topo (`border-top: 3px double var(--border-strong)`).
- Rótulos em versalete: 11px, caixa-alta, tracking 0,08em, `--text-tertiary`.
- Sinais de confiança discretos: cadeado em dados sensíveis, "Última sincronização há 2 min", trilha de auditoria, dados mascarados (•••• 4821).
- Quase nenhuma sombra e raios pequenos. A solidez vem do alinhamento.
- Entradas e saídas diferenciadas por sinal e cor sutil (+ em `--success`, − em `--text`), nunca por vermelho gritante em tudo.

---

## Aurora

**Personalidade:** escuro e contido, com **um** elemento luminoso por tela. A luz é rara, e por isso impressiona.
**Use para:** produtos de IA generativa (texto, imagem, vídeo, agentes), ferramentas criativas, copilotos.
**Inspiração:** v0, Runway, Perplexity, ElevenLabs.
**Densidade:** média. Texto base 14px, áreas de criação amplas.

```html
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400..700&family=Geist+Mono:wght@400;500&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
```

```css
:root {
  color-scheme: dark;
  --bg: #09090B;
  --bg-subtle: #0D0D10;
  --surface: #121215;
  --surface-raised: #1A1A1E;
  --surface-hover: rgba(255, 255, 255, 0.045);
  --surface-active: rgba(255, 255, 255, 0.08);
  --border: rgba(255, 255, 255, 0.08);
  --border-strong: rgba(255, 255, 255, 0.14);

  --text: #F4F4F6;
  --text-secondary: #A3A3AE;
  --text-tertiary: #6F6F7B;

  --accent: #6EE7F9;            /* ciano luminoso, com texto escuro por cima */
  --accent-hover: #93EEFB;
  --accent-fg: #04141A;
  --accent-text: #6EE7F9;
  --accent-subtle: rgba(110, 231, 249, 0.1);
  --accent-gradient: linear-gradient(120deg, #6EE7F9 0%, #A7F3D0 50%, #FDE68A 100%);
  --accent-glow: 0 0 0 1px rgba(110, 231, 249, 0.35), 0 0 32px -6px rgba(110, 231, 249, 0.45);
  --ring: rgba(110, 231, 249, 0.55);

  --success: #4ADE80;  --success-subtle: rgba(74, 222, 128, 0.12);
  --warning: #FBBF24;  --warning-subtle: rgba(251, 191, 36, 0.12);
  --danger:  #F87171;  --danger-subtle:  rgba(248, 113, 113, 0.12);
  --info:    #6EE7F9;  --info-subtle:    rgba(110, 231, 249, 0.1);

  --chart-1: #6EE7F9; --chart-2: #86EFAC; --chart-3: #FDE68A; --chart-4: #C4B5FD; --chart-5: #6F6F7B;

  --font-sans: "Geist", ui-sans-serif, system-ui, sans-serif;
  --font-mono: "Geist Mono", ui-monospace, monospace;
  --font-display: "Instrument Serif", Georgia, serif;

  --radius-sm: 8px; --radius-md: 10px; --radius-lg: 14px; --radius-xl: 20px;

  --shadow-xs: 0 0 0 1px var(--border), inset 0 1px 0 rgba(255, 255, 255, 0.04);
  --shadow-sm: 0 0 0 1px var(--border), inset 0 1px 0 rgba(255, 255, 255, 0.05), 0 2px 8px rgba(0, 0, 0, 0.4);
  --shadow-md: 0 0 0 1px var(--border-strong), inset 0 1px 0 rgba(255, 255, 255, 0.06), 0 16px 32px -8px rgba(0, 0, 0, 0.65);
  --shadow-lg: 0 0 0 1px var(--border-strong), inset 0 1px 0 rgba(255, 255, 255, 0.06), 0 28px 72px -16px rgba(0, 0, 0, 0.8);
}
```

**Accent alternativo:** Âmbar→coral (`#FBBF24 → #FB7185`, fg `#1A0A05`). Evite o clássico roxo→rosa.

**Detalhes-assinatura:**
- **Um** elemento luminoso por tela: a caixa de prompt com borda em gradiente, ou o botão "Gerar" com `--accent-glow`. Nunca os dois.
- Borda em gradiente feita com máscara (padding-box/border-box), não com imagem:
  ```css
  .glow-border { border: 1px solid transparent;
    background: linear-gradient(var(--surface), var(--surface)) padding-box, var(--accent-gradient) border-box; }
  ```
- Grão de ruído a 3–4% sobre o `--bg` (SVG `feTurbulence` em `body::before`, `pointer-events: none`).
- Texto gerado em streaming com cursor piscando; resultados carregando com shimmer.
- Micro-rótulos em mono, caixa-alta, 11px, tracking 0,06em (`MODELO · 4K · 24 FPS`).
- Uma palavra em serifa itálica (`--font-display`) no título de boas-vindas ou do empty state ("O que vamos *criar* hoje?").

---

## Editorial

**Modo:** consumidor, celular primeiro, com desktop de verdade (não um celular esticado).
**Personalidade:** fotográfica, luminosa e calma, como uma revista de viagem bem editada. A foto é a protagonista; a interface fica em branco, tinta e linhas finíssimas, e por isso parece cara.
**Use para:** guias e viagens, turismo, gastronomia, imóveis e hospedagem, eventos e ingressos, cultura, curadoria de conteúdo, qualquer marketplace em que a foto vende.
**Inspiração:** Airbnb (arquitetura e navegação), revistas como Kinfolk e Cereal, cartões de embarque e o Apple Wallet.
**Escala:** corpo 16px, interface 15px, metadados 13–14px (nunca menos no celular). Alvos de toque ≥ 44px, botão principal de 52px. Display serifado de 40–56px no celular, 80px numa capa com foto e 96–100px no desktop.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@400..700&display=swap" rel="stylesheet">
```

```css
:root {
  color-scheme: light;
  --bg: #FFFFFF;                 /* branco de verdade: é o "papel" das fotos */
  --bg-subtle: #F4F6F8;          /* campo de busca, área pressionada, faixas */
  --surface: #FFFFFF;
  --surface-raised: #FFFFFF;
  --surface-hover: rgba(17, 23, 34, 0.04);
  --surface-active: rgba(17, 23, 34, 0.07);
  --border: rgba(17, 23, 34, 0.10);         /* hairline: separa sem pesar */
  --border-strong: rgba(17, 23, 34, 0.22);  /* contorno do botão secundário, sublinhados */

  --text: #111722;               /* 18:1 no branco */
  --text-secondary: #475163;     /* 8,0:1 */
  --text-tertiary: #626C7D;      /* 5,3:1 no branco e 4,8:1 no papel do ingresso: legível ao sol */

  --accent: #0A6BB0;             /* azul-mar: branco sobre ele = 5,6:1 */
  --accent-hover: #095E9C;
  --accent-fg: #FFFFFF;
  --accent-text: #085A94;        /* 7,2:1 */
  --accent-subtle: rgba(10, 107, 176, 0.08);
  --ring: rgba(10, 107, 176, 0.45);

  --success: #13753F;  --success-subtle: #E9F5EE;
  --warning: #8A5A00;  --warning-subtle: #FDF3DC;
  --danger:  #B42318;  --danger-subtle:  #FCEDEB;
  --info:    #0A6BB0;  --info-subtle:    #E8F1F9;

  --chart-1: #0A6BB0; --chart-2: #D99A1E; --chart-3: #2E8B6E; --chart-4: #8E5B8A; --chart-5: #A7AFBA;

  --font-display: "Instrument Serif", Georgia, "Times New Roman", serif;
  --font-sans: "Inter Tight", ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif;
  --font-mono: ui-monospace, "SF Mono", Menlo, monospace; /* app de consumidor quase não usa mono: não vale um download */

  --radius-sm: 10px;  /* campos, miniaturas */
  --radius-md: 14px;  /* fotos, botões (retângulo arredondado, não pílula) */
  --radius-lg: 20px;  /* ingresso, folhas */
  --radius-xl: 24px;  /* modais */

  /* quase sem sombra: hairline no lugar; sombra só no que flutua */
  --shadow-xs: 0 0 0 1px var(--border);
  --shadow-sm: 0 0 0 1px var(--border);
  --shadow-md: 0 0 0 1px var(--border), 0 16px 40px -20px rgba(17, 23, 34, 0.32);
  --shadow-lg: 0 0 0 1px var(--border), 0 28px 64px -24px rgba(17, 23, 34, 0.38);

  /* extensões de consumidor */
  --on-photo: #FFFFFF;
  --on-photo-secondary: rgba(255, 255, 255, 0.88);
  --scrim: linear-gradient(180deg, rgba(10, 16, 28, 0) 28%, rgba(10, 16, 28, 0.18) 52%, rgba(10, 16, 28, 0.64) 100%);
  --scrim-top: linear-gradient(180deg, rgba(10, 16, 28, 0.42) 0%, rgba(10, 16, 28, 0) 100%);
  --highlight: #F2A900;          /* âmbar: só desconto/economia (ponto, marca) */
  --highlight-text: #8A5A00;     /* âmbar como texto: 5,9:1 no branco */
  --highlight-subtle: #FDF3DC;
  --ticket: #EEF3F8;             /* papel do ingresso */
  --perf: rgba(17, 23, 34, 0.30);/* furos da perfuração */
  --text-meta: 13px; --text-small: 14px; --text-ui: 15px; --text-body: 16px;
  --h-sm: 36px; --h-md: 44px; --h-lg: 52px;
  --gutter: 20px; --nav-h: 60px; --top-h: 72px;
}
body { font: 400 var(--text-body)/1.5 var(--font-sans); letter-spacing: -0.006em; }
```

**Accents alternativos:** Terracota `#B4471F`, Verde-mata `#1E6B4F`, ou Tinta `#111722` (botão primário preto, de revista; aí o item ativo também fica em tinta). Todos com fg branco e ≥ 5:1. Mantenha o âmbar como highlight se o produto tiver desconto; se não tiver, apague as três variáveis `--highlight*` em vez de achar outro uso para elas.

**Sem tema escuro por padrão.** Produto fotográfico usado de dia vende melhor no claro, e a serifa fina perde presença no escuro. Se for obrigatório, parta do bloco escuro da Graphite, mantenha as fontes e clareie o accent até passar 4,5:1 com texto escuro por cima.

**Detalhes-assinatura:**
- **A foto é a capa.** Foto real do conteúdo, grande e sangrada (de borda a borda no celular), com o título em serifa por cima e um véu (`--scrim`) tingido com a cor do texto, nunca preto puro, que só escurece a parte de baixo. Sem banco de imagens genérico: uma foto ruim do lugar certo vende mais que uma bonita do lugar errado.
- **Serifa só para nomes e números de destaque.** Título de página, nome de lugar ou cidade, valor economizado, numerais de passos em itálico (*1*, *2*, *3*). Tudo que é interface (botões, abas, rótulos, listas, formulários) fica na sans. Esse contraste entre a voz da revista e a ferramenta é a assinatura; serifa num botão a desfaz. Display em 400, `line-height` 0,86–0,94 e tracking −0,025 a −0,035em; na sans, títulos de seção em 600 com −0,012em.
- **Hairlines no lugar de cards.** Listas sem caixa, separadas por linha de 1px a 10% que começa depois da miniatura (alinhada ao texto, não à borda). Fotos com raio 14 e um contorno interno quase invisível (`inset 0 0 0 1px rgba(17,23,34,.06)`) para não "vazar" no branco. Sombra só no que flutua.
- **Cada cor com um papel fixo.** Accent só na ação principal e no item ativo; âmbar só em desconto ou economia; links de seção ("Ver todos") em tinta sublinhada (`text-decoration-color: var(--border-strong)`, que escurece no hover), não em accent. Quando a cor aparece, a pessoa já sabe o que ela quer dizer.
- **Ingresso como componente-assinatura.** O que a pessoa "tem" (cupom, reserva, entrada, passe) vira um bilhete: papel `--ticket`, recortes semicirculares na dobra, perfuração em furos e o valor em serifa no canhoto. É o objeto que a pessoa mostra no balcão, então merece ser o mais bonito da tela. Receita abaixo.
- **Navegação de consumidor.** No desktop, navegação no topo de 72px (marca, 4–5 links, busca, avatar), com o ativo em accent e um traço de 2px embaixo. No celular, tab bar de 5 itens (ícone de 24px + rótulo de 13px, ativo em accent com um traço de 2px no topo) em vidro sobre o conteúdo (receita em `references/efeitos-e-movimento.md`). Mesmas abas em todas as páginas para quem está logado; arquitetura em `references/arquitetura-e-navegacao.md`.
- **Trilhos que espiam pela foto.** Em trilhos horizontais, dimensione a largura do item para que o próximo apareça pela foto ou pelo canhoto, nunca por um texto cortado no meio. Abas roláveis terminam numa máscara que dissolve (`mask-image: linear-gradient(90deg, #000 calc(100% - 56px), transparent)`) em vez de cortar a palavra.
- **Botões retangulares de raio 14px**, 52px de altura, peso 600. O secundário é só contorno de 1px (`box-shadow: inset 0 0 0 1px var(--border-strong)`). Pílula fica para chips e etiquetas sobre foto.
- **Toque e hover sem zoom.** Foto pressionada ganha um véu de 6% da cor do texto; item de lista pressionado vai para `--bg-subtle`. Ícones Phosphor regular, com a versão *fill* só no item ativo.

**Receita do ingresso.** Os recortes são círculos da cor do fundo pintados nos cantos da dobra, por isso `--notch-bg` precisa ser a cor de onde o ingresso está. Sobre foto ou fundo variável, use a versão com `mask` da direção Caloroso, que recorta de verdade.

```css
.ticket { --notch: 13px; --notch-bg: var(--bg); }
.ticket-top, .ticket-bottom { padding: 18px 20px; }
.ticket-top {
  border-radius: var(--radius-lg) var(--radius-lg) 0 0;
  background:
    radial-gradient(circle at 0 100%,   var(--notch-bg) var(--notch), transparent calc(var(--notch) + .5px)),
    radial-gradient(circle at 100% 100%, var(--notch-bg) var(--notch), transparent calc(var(--notch) + .5px)),
    var(--ticket);
}
.ticket-bottom {
  position: relative; text-align: center;
  border-radius: 0 0 var(--radius-lg) var(--radius-lg);
  background:
    radial-gradient(circle at 0 0,   var(--notch-bg) var(--notch), transparent calc(var(--notch) + .5px)),
    radial-gradient(circle at 100% 0, var(--notch-bg) var(--notch), transparent calc(var(--notch) + .5px)),
    var(--ticket);
}
.ticket-bottom::before { /* perfuração: furos, não tracejado */
  content: ""; position: absolute; top: -1.5px; height: 3px;
  left: calc(var(--notch) + 10px); right: calc(var(--notch) + 10px);
  background: radial-gradient(circle, var(--perf) 1.1px, transparent 1.7px) 0 0 / 8px 3px repeat-x;
}
.ticket-label { font: 500 var(--text-meta)/16px var(--font-sans); letter-spacing: .08em; text-transform: uppercase; color: var(--text-secondary); }
.ticket-title { font: 400 42px/1 var(--font-display); letter-spacing: -.025em; }
.ticket-value { font: 400 36px/1 var(--font-display); letter-spacing: -.022em; font-variant-numeric: lining-nums; }
.ticket-code  { font: 600 21px/24px var(--font-sans); letter-spacing: .07em; font-variant-numeric: tabular-nums slashed-zero; }
```

A versão compacta, para listas e trilhos, é um retângulo de 68px de altura com um canhoto de 80px à esquerda (valor em serifa, cor `--highlight-text`), dois recortes de 6px no topo e na base da linha do canhoto e a mesma perfuração na vertical (`repeat-y`, `3px 6px`).

---

## Caloroso

**Modo:** consumidor, celular primeiro.
**Personalidade:** acolhedor, macio e confiante. Parece um banco digital bem-feito ou uma carteira no celular: blocos tonais, cantos generosos, títulos encorpados, nada frio. Passa "isso é fácil e é para você" sem cair no infantil.
**Use para:** apps para público amplo (inclusive gente mais velha ou pouco digital), saúde e bem-estar, finanças pessoais, clube de vantagens e fidelidade, educação, serviços locais, família, pets, delivery.
**Inspiração:** Airbnb (app), Apple Wallet, os cartões tonais dos bancos digitais.
**Escala:** corpo 15–16px, títulos em 700–800. Alvos ≥ 44px, chips de 44px, botão principal de 56px.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400..800&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
```

```css
:root {
  color-scheme: light;
  --bg: #FFFFFF;
  --bg-subtle: #F6F1EA;          /* areia: a superfície tonal que agrupa */
  --surface: #FFFFFF;
  --surface-raised: #FFFFFF;
  --surface-hover: rgba(60, 40, 20, 0.04);
  --surface-active: rgba(60, 40, 20, 0.07);
  --border: #EDE6DC;
  --border-strong: #DCD2C4;

  --text: #1F1A15;               /* quase-preto quente: 17:1 */
  --text-secondary: #574E45;     /* 8,1:1 no branco, 7,2:1 na areia */
  --text-tertiary: #6E6357;      /* 5,9:1 no branco, 5,2:1 na areia */

  --accent: #B02E5B;             /* framboesa: branco sobre ela = 6,2:1 */
  --accent-hover: #9A2650;
  --accent-fg: #FFFFFF;
  --accent-text: #9E2952;        /* 7,3:1 no branco, 6,2:1 no tint */
  --accent-subtle: #FBE9EF;      /* sólido: chip ativo, pílula da aba ativa */
  --ring: rgba(176, 46, 91, 0.45);

  --success: #1F7A45;  --success-subtle: #E8F4EC;
  --warning: #855700;  --warning-subtle: #FFF4DA;
  --danger:  #C23A12;  --danger-subtle:  #FCEDE8;   /* puxado para o laranja para não confundir com o accent */
  --info:    #2F5DA8;  --info-subtle:    #EAF0FA;

  --chart-1: #B02E5B; --chart-2: #2E7D6B; --chart-3: #D99A1E; --chart-4: #3F5BA9; --chart-5: #B7AEA2;

  --font-sans: "Plus Jakarta Sans", ui-sans-serif, system-ui, sans-serif;
  --font-display: var(--font-sans);                  /* uma família só; o peso faz o display */
  --font-mono: "JetBrains Mono", ui-monospace, monospace; /* só códigos de cupom e pedidos */

  --radius-sm: 12px;  /* miniaturas, campos */
  --radius-md: 16px;  /* botões, controles */
  --radius-lg: 24px;  /* cartões, fotos grandes */
  --radius-xl: 28px;  /* blocos tonais, folhas, modais */

  /* agrupe com superfície tonal; sombra só na pílula selecionada e no que flutua */
  --shadow-xs: 0 1px 2px rgba(45, 30, 15, 0.06);
  --shadow-sm: 0 1px 2px rgba(45, 30, 15, 0.08), 0 4px 12px -4px rgba(45, 30, 15, 0.12);
  --shadow-md: 0 0 0 1px rgba(45, 30, 15, 0.05), 0 16px 40px -16px rgba(45, 30, 15, 0.22);
  --shadow-lg: 0 0 0 1px rgba(45, 30, 15, 0.05), 0 28px 64px -20px rgba(45, 30, 15, 0.28);

  /* extensões de consumidor */
  --surface-tint: #F6F1EA;
  --surface-tint-soft: #FAF7F2;
  --surface-tint-hover: #EFE8DE;
  --on-photo: #FFFFFF;
  --on-photo-secondary: rgba(255, 255, 255, 0.9);
  --scrim: linear-gradient(180deg, rgba(31, 26, 21, 0) 34%, rgba(31, 26, 21, 0.62) 100%);
  --scrim-top: linear-gradient(180deg, rgba(31, 26, 21, 0.38) 0%, rgba(31, 26, 21, 0) 100%);
  --highlight: #F2A20C;          /* âmbar: só economia/desconto */
  --highlight-text: #855700;     /* 5,7:1 no tint âmbar */
  --highlight-subtle: #FFF4DA;
  --highlight-hover: #FFEDC4;
  --highlight-line: #E9C46A;     /* tracejado do cupom */
  --text-meta: 13px; --text-small: 14px; --text-ui: 15px; --text-body: 16px;
  --h-sm: 36px; --h-md: 44px; --h-lg: 56px;
  --gutter: 16px; --nav-h: 60px; --top-h: 72px;
}
body { font: 400 var(--text-body)/1.5 var(--font-sans); }
```

**Accents alternativos** (troque o tint junto, para a superfície conversar com a ação): Oceano `#0B6FB8` com tint gelo `#EAF4FC`; Jade `#0F7A5C` com tint menta `#ECF6F1` (aí use ícone + texto no sucesso, que também é verde); Tangerina `#C2410C` com tint pêssego `#FDF0E8` (e puxe o perigo para um vermelho mais frio). Todos com fg branco e ≥ 5:1. A areia neutra funciona com qualquer um deles quando a marca não tem uma cor clara própria.

**Detalhes-assinatura:**
- **Agrupar por superfície, não por caixa.** O bloco que importa (o passe, o saldo, a reserva) é uma superfície `--surface-tint` com 8px de respiro e peças internas brancas ou com foto. Uma coisa por vez: tint **ou** borda **ou** sombra, nunca as três. É isso que deixa a tela macia sem ficar borrada.
- **Raios concêntricos.** Raio interno = raio externo − respiro. Bloco de 28px com 8px de respiro → peças de 20px; cartão de 24px com 12px → miniatura de 12px. Raios iguais aninhados criam "cantos gordos" que denunciam amadorismo.
- **Peso faz o display.** Uma família só: títulos em 800 com tracking −0,04em (seção, 22px) a −0,055em (números grandes, 40px ou mais); nomes de item em 700 com −0,025em; corpo em 400–500. Números de destaque (economia, saldo) em 800 grande, com a unidade em 500 e `--text-secondary` ao lado.
- **Controle segmentado** com trilho em tint (48px, raio 16, 4px de respiro) e a opção ativa numa pílula branca com `--shadow-sm`. É o único lugar onde a sombra pequena aparece em repouso, porque ela comunica "isto está por cima, selecionado".
- **Chips de 44px** em pílula com borda interna de 1px; o ativo vira `--accent-subtle` com texto `--accent-text`, sem borda. Botão principal de 56px em 700 com realce interno (`inset 0 1px 0 rgba(255,255,255,.18)`); o secundário é "quieto": fundo branco e borda de 1,5px.
- **Tab bar com pílula.** Ícone de 24px dentro de uma pílula de 60×32px que ganha `--accent-subtle` no ativo, rótulo de 13px embaixo. Mais legível no sol que só a troca de cor do ícone.
- **Cupom recortado de verdade** com `mask`, em `--highlight-subtle` e tracejado `--highlight-line` (receita abaixo). Barra de progresso de 8px em `--highlight` para "quanto já economizou".
- **Passos numerados** em círculos tonais de 36px, ligados por uma linha vertical de 1px.
- **Fotos com raio 20–24px** e hover `filter: saturate(1.08) brightness(1.04)`, nunca `scale`. Véu quente (`--scrim`) só quando há texto por cima.

**Receita do cupom recortado com máscara.** Recorta o próprio elemento, então funciona sobre qualquer fundo, inclusive foto e vidro.

```css
.coupon {
  --stub: 104px; --n: 9px;
  display: grid; grid-template-columns: var(--stub) 1fr; height: 80px;
  border-radius: var(--radius-lg); background: var(--highlight-subtle);
  -webkit-mask:
    radial-gradient(circle var(--n) at var(--stub) 0,    #0000 97%, #000) top    / 100% 51% no-repeat,
    radial-gradient(circle var(--n) at var(--stub) 100%, #0000 97%, #000) bottom / 100% 51% no-repeat;
          mask:
    radial-gradient(circle var(--n) at var(--stub) 0,    #0000 97%, #000) top    / 100% 51% no-repeat,
    radial-gradient(circle var(--n) at var(--stub) 100%, #0000 97%, #000) bottom / 100% 51% no-repeat;
  transition: background-color var(--dur-1) var(--ease-out);
}
.coupon:hover { background: var(--highlight-hover); }
.coupon-value { display: grid; place-items: center; font: 800 22px/1 var(--font-sans); letter-spacing: -.045em; color: var(--highlight-text); }
.coupon-info  { position: relative; display: flex; flex-direction: column; justify-content: center; padding: 0 16px; min-width: 0; }
.coupon-info::before { content: ""; position: absolute; left: 0; top: 16px; bottom: 16px; border-left: 1.5px dashed var(--highlight-line); }
```

---

## Catálogo de pares de fontes

A fonte é a decisão de maior efeito visível por linha de código: troca a voz do produto inteiro de uma vez, e é a primeira coisa que um leigo percebe num antes/depois. Todos os pares abaixo estão no Google Fonts, têm acentos completos do português e pesos suficientes para hierarquia de interface.

**Duas regras antes da tabela:**
- **No máximo duas famílias** (+ uma mono se o produto mostrar códigos). Contraste de verdade vem de serifa × sans, ou de uma família só com pesos bem separados. Duas sans parecidas juntas parecem engano.
- **Serifa de display só em tamanho de display.** As serifas de display deste catálogo (Instrument Serif, DM Serif Display) só têm o peso 400 e foram desenhadas para ≥ 28px: em botão, rótulo ou parágrafo, os traços finos somem. Fraunces e Newsreader, que têm eixo óptico, aguentam tamanhos menores.

| Personalidade | Par | Use quando | Cuidados |
|---|---|---|---|
| **Editorial fotográfico** | Instrument Serif + Inter Tight | foto e lugar vendem: viagem, gastronomia, imóveis, cultura (direção Editorial) | Inter Tight é a Inter mais justa: cabe mais em 15–16px no celular. Serifa em 400, nunca em negrito falso |
| **Editorial calmo** | Instrument Serif + Instrument Sans | produtividade, documentos, conteúdo (direção Porcelain) | irmãs: combinam sem esforço, mas a Instrument Sans é mais larga que a Inter Tight |
| **Editorial caloroso** | Fraunces + Inter | comida, educação, lifestyle, marcas artesanais, newsletters | Fraunces tem eixo óptico: o navegador ajusta o desenho ao tamanho sozinho (`font-optical-sizing: auto`, o padrão). Títulos em 400–600 |
| **Clássico de alto contraste** | DM Serif Display + DM Sans | hotelaria, beleza, eventos, convites, moda | o contraste alto é lindo grande e frágil pequeno: só ≥ 32px, e evite sobre foto movimentada |
| **Leitura longa** | Newsreader + Schibsted Grotesk | notícias, blogs, cursos com muito texto, newsletters | Newsreader funciona em corpo de texto (eixo óptico 6–72); a Schibsted dá a voz de jornal na interface |
| **Precisão técnica** | Geist + Geist Mono | B2B, dev tools, IA, fintech moderna (Graphite, Aurora) | a combinação mais segura para "parece Vercel/Linear"; no celular, suba o corpo para 15–16px |
| **Padrão seguro, com ajuste** | Inter + JetBrains Mono | densidade alta, power users (Obsidian) | sem ajuste é a cara do shadcn padrão: ligue `opsz`, `cv11`, `ss01`, `ss03` e tracking negativo nos títulos |
| **Corporativo com personalidade** | IBM Plex Sans + IBM Plex Mono | enterprise, dados, governo, saúde corporativa | tem Plex Serif para documentos; fica "IBM" se usada em caixa-alta grande |
| **Sóbrio e confiável** | Hanken Grotesk + IBM Plex Mono | fintech, ERP, jurídico (Ledger) | neutra e elegante; precisa de alinhamento rígido para brilhar |
| **Consumidor acolhedor** | Plus Jakarta Sans (+ JetBrains Mono nos códigos) | público amplo, finanças pessoais, saúde, fidelidade (direção Caloroso) | brilha em 700–800 com tracking bem negativo; em 400 no corpo fica comum, e tudo bem |
| **Amigável e moderna** | Manrope | fintech de consumo, SaaS amigável, apps de serviço | números com personalidade forte: teste numa coluna de valores antes de decidir |
| **Neutra e calorosa** | Onest | consumidor quando a Plus Jakarta parecer "fofa" demais; alternativa à Inter | muito legível em 13–15px; sozinha é discreta, então a cor e a foto fazem a marca |
| **Expressivo e jovem** | Bricolage Grotesque + Inter (ou Inter Tight) | comunidades, eventos, ferramentas criativas, marcas jovens | Bricolage só em títulos (eixo óptico 12–96 deixa o grande mais dramático); corpo na Inter |
| **Tecnológico amigável** | Sora + Inter | IA para consumidor, fintech jovem, apps de produtividade pessoal | Sora é larga: ótima em títulos e números grandes, gasta espaço em rótulos e tabelas |
| **Legibilidade máxima** | Atkinson Hyperlegible (ou a versão Next, com mais pesos) | público idoso ou com baixa visão, saúde, serviço público | feita para não confundir I/l/1 e 0/O; menos "elegante": se precisar de charme, combine com uma serifa de display nos títulos |

Trechos `family=` para a URL `https://fonts.googleapis.com/css2?…&display=swap` (sempre com os dois `preconnect`):

```
Instrument Serif + Inter Tight     family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@400..700
Instrument Serif + Instrument Sans family=Instrument+Serif:ital@0;1&family=Instrument+Sans:wght@400..700
Fraunces + Inter                   family=Fraunces:opsz,wght@9..144,400..700&family=Inter:opsz,wght@14..32,400..700
DM Serif Display + DM Sans         family=DM+Serif+Display:ital@0;1&family=DM+Sans:opsz,wght@9..40,400..700
Newsreader + Schibsted Grotesk     family=Newsreader:opsz,wght@6..72,400..600&family=Schibsted+Grotesk:wght@400..700
Geist + Geist Mono                 family=Geist:wght@400..700&family=Geist+Mono:wght@400;500
Inter + JetBrains Mono             family=Inter:opsz,wght@14..32,400..700&family=JetBrains+Mono:wght@400;500
IBM Plex Sans + IBM Plex Mono      family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500
Hanken Grotesk + IBM Plex Mono     family=Hanken+Grotesk:wght@400..700&family=IBM+Plex+Mono:wght@400;500
Plus Jakarta Sans (+ mono)         family=Plus+Jakarta+Sans:wght@400..800&family=JetBrains+Mono:wght@500
Manrope                            family=Manrope:wght@400..800
Onest                              family=Onest:wght@400..700
Bricolage Grotesque + Inter        family=Bricolage+Grotesque:opsz,wght@12..96,400..800&family=Inter:opsz,wght@14..32,400..700
Sora + Inter                       family=Sora:wght@400..700&family=Inter:opsz,wght@14..32,400..700
Atkinson Hyperlegible              family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400
```

**Como usar um par serifa + sans:** a serifa entra em 400, de 28px para cima, com `line-height` 0,86–1,05 e tracking −0,02 a −0,035em; a sans cuida de tudo até ~22px, em 400 (corpo), 500 (rótulos) e 600 (títulos de seção e botões). Um itálico da serifa numa palavra só ("o seu *verão*") é tempero, não molho.

**Como usar uma família só:** a hierarquia vem do peso e do tracking. Display em 700–800 com −0,04 a −0,055em; títulos de item em 600–700 com −0,02em; corpo em 400 com tracking neutro. Pule pelo menos dois degraus de peso entre níveis vizinhos (400 → 600, 600 → 800), senão a diferença não aparece no celular.

---

## Fontes que envelhecem e a fonte "da marca"

Nenhuma fonte é proibida. O problema é que algumas viraram o padrão de templates, de temas prontos ou de uma época, e o olho as lê como "ninguém escolheu isto". Outras simplesmente não foram desenhadas para interface em 15px.

| Padrão | Por que parece genérico, datado ou atrapalha | Faça em vez disso |
|---|---|---|
| **Poppins ou Montserrat em tudo** (título, corpo, botão) | geométricas de círculo perfeito viraram a cara de template de agência e de Canva. Em 14–15px são largas, gastam espaço, e o texto corrido cansa | deixe-as no logotipo ou num título de campanha, se a marca gosta; interface em Plus Jakarta Sans, Manrope ou Onest, que têm o mesmo calor com desenho de interface |
| **Roboto, Open Sans, Lato ou Arial por omissão** | não são ruins: são invisíveis. Lêem como Android de 2015 ou tema de Bootstrap | escolha deliberada no catálogo acima |
| **Inter sem nenhum ajuste** | é a fonte padrão do shadcn e de quase todo app gerado por IA | Inter Tight, Geist, ou Inter com `opsz` + `cv11`/`ss01`/`ss03` + tracking negativo nos títulos |
| **Space Grotesk, Syne, Outfit ou Urbanist como fonte da interface** | marcaram a estética cripto/IA de 2021–2023 e uma leva de templates; algumas letras peculiares cansam em lista e tabela | se quer técnico, Geist; se quer expressivo, Bricolage só nos títulos |
| **Grotescas condensadas** (Bebas Neue, Oswald, Anton, Barlow Condensed) em caixa-alta com tracking apertado | cara de cartaz de academia ou de promoção. Em frase ficam ilegíveis, e no celular as letras grudam | só em números grandes ou rótulos de 1–2 palavras, com tracking **positivo** (+0,02 a +0,06em); nunca em parágrafo ou botão |
| **Playfair Display, Cormorant, scripts** (Pacifico, Great Vibes) | "luxo de template": o contraste altíssimo some em tela pequena e no sol; script em interface é ilegível | Instrument Serif, Fraunces ou DM Serif Display, em tamanho de display |
| **Pesos finos (100–300) em texto** | somem em Android de entrada, em tela com brilho baixo e ao sol | 400 no corpo, 500–600 em rótulos; o fino fica para números gigantes, se ficar |
| **Fonte do manual de marca sem pesos nem ajustes** | manuais costumam escolher a fonte pelo logotipo, pelo impresso ou pela licença, não pelo uso em tela: vêm com 1–2 pesos, sem números tabulares, com acentos mal desenhados e espaçamento de papel | faça o teste abaixo; se reprovar, troque na interface e mantenha a da marca no logotipo |

### Como decidir trocar a fonte "da marca"

Separe duas coisas que costumam vir misturadas: o **logotipo** é um desenho e fica intocável; a **fonte da interface** é uma ferramenta de leitura e pode mudar sem a marca deixar de ser ela. Num projeto real (um guia de viagem para turistas), o redesign só saiu do lugar quando a fonte do manual deixou de ser tratada como sagrada: o dono queria manter os tons das cores e trocar justamente a fonte. Pergunte o que é intocável (`references/redesign.md`) em vez de presumir que "a marca" inclui a tipografia.

Monte uma página de teste com a fonte atual e a candidata lado a lado, renderizadas a 375px de largura, com este texto:

```html
<div class="prova">
  <p class="num">R$ 1.234,56 · R$ 89,90 · 12,5% · 08:30 · 0O 1lI · 3 de março</p>
  <p>Ação, coração, São Paulo, você, à vista, Ícaro, Ônibus, Útil, ÇÃO</p>
  <p>Explorar · Meus pedidos · Cupons · Perfil</p>
  <p>Uma descrição real do produto, com três linhas, do tamanho que aparece numa lista no celular, seguida de um metadado.</p>
  <small>Válido até 31/12 · a 1,2 km · aberto agora</small>
</div>
<style>.prova p{font-size:15px;line-height:1.45} .prova small{font-size:13px} .num{font-variant-numeric:tabular-nums}</style>
```

| Critério | Como olhar | Reprova se |
|---|---|---|
| **Números** | uma coluna de preços com `tabular-nums`; 0 × O, 1 × l × I | os números "dançam" na coluna (a fonte não tem `tnum`), ou 1, l e I se confundem |
| **Acentos do português** | maiúsculas acentuadas (Á Ê Í Õ Ú Ç) com `line-height` 1,1; til e cedilha | o acento colide com a linha de cima, o til parece um traço, ou algum glifo vem de outra fonte (fallback) |
| **Pesos** | precisa de 400, 500 e 600 (e 700–800 no consumidor) | só tem 400 e 700: a hierarquia fica grosseira |
| **Aparência em 15px** | o parágrafo e o metadado de 13px, no celular, com brilho alto | parece apertada, a altura-x é baixa, cansa ao fim da terceira linha |
| **Largura** | rótulos da tab bar em 13px, botão de largura total, o nome mais longo do conteúdo | trunca o que a candidata não trunca |
| **Disponibilidade** | arquivo web (Google Fonts ou `woff2` com licença para web) | só existe para desktop ou PDF, ou a licença web não foi comprada |

Reprovou em números ou acentos (críticos para um produto brasileiro), ou em dois critérios quaisquer: proponha a troca **mostrando** o antes/depois com o conteúdo real, não argumentando. Para quem não é designer, a comparação lado a lado decide em segundos, e uma frase ajuda: "o logo e as cores continuam; a letra da interface muda para ficar mais fácil de ler no celular".

---

## Aplicando

### HTML único (Tailwind via CDN)
Cole o bloco `:root` da direção num `<style>`, inclua `assets/base.css` e mapeie os tokens no Tailwind:

```html
<script src="https://cdn.tailwindcss.com"></script>
<script>
tailwind.config = {
  darkMode: ['class', '[data-theme="dark"]'],
  theme: { extend: {
    colors: {
      bg: 'var(--bg)', 'bg-subtle': 'var(--bg-subtle)',
      surface: 'var(--surface)', 'surface-raised': 'var(--surface-raised)',
      'surface-hover': 'var(--surface-hover)', 'surface-active': 'var(--surface-active)',
      line: 'var(--border)', 'line-strong': 'var(--border-strong)',
      fg: 'var(--text)', 'fg-secondary': 'var(--text-secondary)', 'fg-tertiary': 'var(--text-tertiary)',
      accent: 'var(--accent)', 'accent-hover': 'var(--accent-hover)', 'accent-fg': 'var(--accent-fg)',
      'accent-text': 'var(--accent-text)', 'accent-subtle': 'var(--accent-subtle)',
      success: 'var(--success)', 'success-subtle': 'var(--success-subtle)',
      warning: 'var(--warning)', 'warning-subtle': 'var(--warning-subtle)',
      danger: 'var(--danger)', 'danger-subtle': 'var(--danger-subtle)',
      info: 'var(--info)', 'info-subtle': 'var(--info-subtle)',
    },
    fontFamily: { sans: 'var(--font-sans)', mono: 'var(--font-mono)', display: 'var(--font-display)' },
    borderRadius: { sm: 'var(--radius-sm)', md: 'var(--radius-md)', lg: 'var(--radius-lg)', xl: 'var(--radius-xl)' },
    boxShadow: { xs: 'var(--shadow-xs)', sm: 'var(--shadow-sm)', md: 'var(--shadow-md)', lg: 'var(--shadow-lg)' },
    fontSize: {
      '2xs': ['11px', '16px'], xs: ['12px', '16px'], sm: ['13px', '20px'], base: ['14px', '22px'],
      md: ['16px', '24px'], lg: ['20px', '28px'], xl: ['24px', '32px'], '2xl': ['32px', '40px'], '3xl': ['40px', '48px'],
    },
  } }
}
</script>
```

Classes resultantes: `bg-surface`, `text-fg-secondary`, `border-line`, `shadow-md`, `rounded-lg`. Como as cores são variáveis, o modificador de opacidade (`bg-accent/10`) não funciona. É para isso que existem os tokens `-subtle`.

**Nas direções de consumidor**, troque a escala de `fontSize` (a de cima é de ferramenta, com base de 14px) e acrescente as extensões:

```js
fontSize: {
  meta: ['13px', '18px'], small: ['14px', '20px'], ui: ['15px', '22px'], base: ['16px', '24px'],
  lg: ['18px', '26px'], xl: ['22px', '28px'], '2xl': ['28px', '34px'], '3xl': ['40px', '44px'], display: ['56px', '56px'],
},
// em colors:
'on-photo': 'var(--on-photo)', highlight: 'var(--highlight)', 'highlight-text': 'var(--highlight-text)',
'highlight-subtle': 'var(--highlight-subtle)', tint: 'var(--surface-tint)', ticket: 'var(--ticket)',
```

### Tailwind v4 (projetos reais)
```css
@import "tailwindcss";
/* cole aqui o :root da direção */
@theme inline {
  --color-bg: var(--bg); --color-bg-subtle: var(--bg-subtle);
  --color-surface: var(--surface); --color-surface-raised: var(--surface-raised);
  --color-surface-hover: var(--surface-hover); --color-surface-active: var(--surface-active);
  --color-line: var(--border); --color-line-strong: var(--border-strong);
  --color-fg: var(--text); --color-fg-secondary: var(--text-secondary); --color-fg-tertiary: var(--text-tertiary);
  --color-accent: var(--accent); --color-accent-fg: var(--accent-fg); --color-accent-text: var(--accent-text);
  --color-accent-subtle: var(--accent-subtle);
  --color-success: var(--success); --color-warning: var(--warning); --color-danger: var(--danger);
  --font-sans: var(--font-sans); --font-mono: var(--font-mono);
  --radius-lg: var(--radius-lg);
}
```

### shadcn/ui
Preencha as variáveis do shadcn com os valores da direção:

| shadcn | token da direção |
|---|---|
| `--background` | `--bg` |
| `--foreground` | `--text` |
| `--card` / `--card-foreground` | `--surface` / `--text` |
| `--popover` / `--popover-foreground` | `--surface-raised` / `--text` |
| `--primary` / `--primary-foreground` | `--accent` / `--accent-fg` |
| `--secondary` / `--secondary-foreground` | `--bg-subtle` / `--text` |
| `--muted` / `--muted-foreground` | `--bg-subtle` / `--text-secondary` |
| `--accent` / `--accent-foreground` | `--surface-hover` (sólido) / `--text` |
| `--destructive` | `--danger` |
| `--border` / `--input` | `--border` / `--border-strong` |
| `--ring` | `--ring` |
| `--radius` | `--radius-md` |
| `--sidebar*` | `--bg-subtle`, `--text-secondary`, `--surface-active` |

**Atenção:**
- No shadcn, `--accent` é a cor de **hover** de menus, e não a cor da marca. A cor da marca vai em `--primary`.
- O shadcn com Tailwind 3 usa canais HSL sem `hsl()` (ex.: `222 47% 11%`). Converta os valores e troque as cores translúcidas por equivalentes sólidos. Com Tailwind 4 (oklch/hex), use os valores direto.

Depois do tema, ajuste os defaults dos componentes que mais denunciam o shadcn padrão: altura do botão (h-8 em app denso), peso da fonte do botão (500), tamanho do texto de tabela (13px) e borda do card (troque `shadow-sm` + borda por só borda, ou só sombra). Nas direções de consumidor o ajuste é o oposto: controles de 44px (`h-11`), botão principal de 52–56px (`h-[52px]` ou `h-14`), texto de 15–16px e botões em 600–700.

---

## Trocando o accent

Quando o projeto já tem cor de marca:

1. **Mantenha os neutros da direção.** A marca entra só no accent.
2. **Teste o contraste do texto sobre o accent.** Branco precisa de ≥ 4,5:1. Se não passar, escureça o accent 5–10% de luminosidade ou use texto escuro (`--accent-fg: #0B0C0E`) quando o accent for claro (lima, amarelo, ciano).
3. **Derive os tokens:** `--accent-hover` (±6% de luminosidade: mais claro no escuro, mais escuro no claro), `--accent-subtle` (a cor a 8–14% de opacidade), `--ring` (a 40–60%), e `--accent-text` (uma versão que passe 4,5:1 sobre `--bg`).
4. **Marca muito saturada ou neon** fica só em superfícies pequenas (botão primário, item ativo, um gráfico). Nunca em fundos grandes.
5. **Ajuste `--chart-1`** para a cor da marca e mantenha as demais séries mais neutras.
6. **Marca com várias cores: dê um papel fixo a cada uma**, em vez de espalhar todas em todo lugar. Um mapa que costuma funcionar:

   | Cor da marca | Papel |
   |---|---|
   | a mais escura (marinho, vinho, verde-garrafa) | `--text`, no lugar do quase-preto neutro, com os níveis secundário e terciário derivados dela |
   | a principal | `--accent`: ação primária e item ativo, mais nada |
   | a mais clara (gelo, creme) | `--surface-tint` ou `--ticket`: papel e agrupamento |
   | a vibrante (amarelo, laranja) | `--highlight`, com **um** significado de negócio (desconto, novidade) |
   | a que sobrar | detalhe do logotipo e, no máximo, um momento de marca por tela |

   Num guia de viagem, por exemplo: marinho virou o texto, azul-oceano a ação, azul-claro só o detalhe do logo, amarelo só o desconto e o gelo o papel do cupom. A paleta da marca continuou inteira, só que cada cor passou a significar alguma coisa.
7. **Ajuste o tom e anote a conta.** Se a cor da marca não passa 4,5:1 com texto branco, use uma versão um passo mais funda só no preenchimento do botão e deixe o comentário no token (`/* oceano 4% mais fundo: branco sobre ele = 4,8:1 */`). Ninguém percebe a diferença de tom, e o próximo que mexer não desfaz o ajuste por engano.
8. **Em redesign, "manter a marca" quase sempre significa manter os tons e o logotipo**, não a fonte, os degradês, as sombras ou o formato dos botões. Confirme o que é intocável antes de começar (`references/redesign.md`): tratar tudo como intocável é o caminho mais curto para um redesign que ninguém percebe.
