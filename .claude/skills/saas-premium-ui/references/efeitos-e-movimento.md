# Efeitos, movimento e elevação

Efeito é onde um produto premium vira template mais depressa. Vidro em tudo, sombra grande em todo card e conteúdo entrando em cascata são exatamente o que os geradores fazem por padrão. Os mesmos recursos, usados com critério, dizem o contrário: mostram quais camadas estão acima, de onde as coisas vieram e que o toque foi registrado. Este arquivo diz onde cada efeito merece entrar, traz as receitas que funcionaram em produção e as armadilhas técnicas que fazem o efeito quebrar sem dar erro nenhum.

A regra que vale para todos: **um efeito precisa responder a uma pergunta do usuário**. Por exemplo: "isso está acima do resto?", "de onde isso veio?", "meu toque foi registrado?". Se ele não responde a nada, é decoração e pode sair.

## Sumário
1. [Vidro: onde usar e onde não usar](#1-vidro-onde-usar-e-onde-não-usar)
2. [Receita do vidro](#2-receita-do-vidro)
3. [Scrim: o fundo atrás de modais e folhas](#3-scrim-o-fundo-atrás-de-modais-e-folhas)
4. [A armadilha do backdrop root](#4-a-armadilha-do-backdrop-root)
5. [Legibilidade sobre o vidro](#5-legibilidade-sobre-o-vidro)
6. [Fallbacks, acessibilidade e desempenho](#6-fallbacks-acessibilidade-e-desempenho)
7. [Aplicando no projeto](#7-aplicando-no-projeto)
8. [Movimento: durações, curvas e o que animar](#8-movimento-durações-curvas-e-o-que-animar)
9. [Entrada de tela e de conteúdo](#9-entrada-de-tela-e-de-conteúdo)
10. [Movimento no toque e no celular](#10-movimento-no-toque-e-no-celular)
11. [Elevação e sombras](#11-elevação-e-sombras)
12. [Véu de leitura sobre foto](#12-véu-de-leitura-sobre-foto)
13. [Conferência rápida](#13-conferência-rápida)

---

## 1. Vidro: onde usar e onde não usar

O vidro desfoca o que está atrás, como o Liquid Glass da Apple e as barras do iOS, e comunica uma ideia só: **esta camada flutua acima da página**. Por isso ele funciona em menus e barras e fica errado em cards, porque um card de conteúdo não está acima de nada.

| Use vidro em | Por quê |
|---|---|
| Menus suspensos, dropdowns, popovers | Flutuam sobre conteúdo variado. O desfoque separa o menu da página sem precisar de uma caixa pesada |
| Paleta de comandos (⌘K) | É a camada mais alta do app, e o vidro deixa o contexto visível atrás |
| Modais e folhas (bottom sheets) | A pessoa continua vendo de onde veio e não sente que saiu da tela |
| Barras fixas (topbar, tab bar inferior, barra de salvar) | O conteúdo rola por baixo. O desfoque mostra que existe mais conteúdo sem competir com ele |
| Controles sobre foto ou mapa (voltar, favoritar, legenda do mapa) | Precisam aparecer bem sobre qualquer imagem |

| Não use vidro em | Por quê |
|---|---|
| Cards, painéis, linhas de tabela, seções | Não flutuam. Vidro aqui é o "glassmorphism" de template e deixa a tela turva |
| Fundo da página | Não há nada atrás para desfocar |
| Tooltips curtos | São pequenos demais para o desfoque aparecer. Sólido lê melhor |
| Leitura longa ou formulário extenso | O que passa atrás compete com o texto. Use a variação forte (mais opaca) ou superfície sólida |

Sobre um fundo branco liso o vidro quase não aparece, e não tem problema nenhum nisso: quem separa a camada ali são a borda e a sombra. O vidro aparece quando passa sobre foto, mapa ou um título grande. Também não coloque blobs coloridos ou gradientes atrás só para o vidro aparecer, porque esse é justamente o visual de template que queremos evitar.

## 2. Receita do vidro

São quatro camadas, cada uma com uma função:

| Camada | Claro | Escuro | Função |
|---|---|---|---|
| Fundo translúcido | Branco a 74–86%: menus ~78%, modais e listas longas ~86%, barras ~72% | Superfície elevada a 68–82% | Mais opaco lê melhor, menos opaco parece mais vidro |
| Filtro | `saturate(1.8) blur(20–24px)` | `saturate(1.5) blur(24px)` | O blur transforma o fundo em manchas suaves. O saturate evita que as cores atrás fiquem acinzentadas pelo branco translúcido |
| Borda | Anel externo de 1px com o neutro escuro a ~8% + brilho interno branco de 1px, mais forte no topo | Anel branco a ~8% + realce interno no topo a ~8% | Recorta a camada contra qualquer fundo e dá a "espessura" do vidro |
| Sombra | Larga, suave, tingida com o neutro da marca, com spread negativo | Preta e mais densa | Eleva a camada. Sombra tingida parece mais cara que preto puro |

```css
.menu {
  background: rgb(255 255 255 / 0.78);
  -webkit-backdrop-filter: saturate(1.8) blur(24px);
  backdrop-filter: saturate(1.8) blur(24px);
  box-shadow:
    0 0 0 1px rgb(16 24 40 / 0.08),          /* anel externo: faz o papel da borda */
    inset 0 0 0 1px rgb(255 255 255 / 0.6),  /* brilho interno */
    inset 0 1px 0 rgb(255 255 255 / 0.9),    /* topo mais claro: luz vindo de cima */
    0 24px 56px -20px rgb(16 24 40 / 0.34),  /* sombra ambiente */
    0 6px 16px -8px rgb(16 24 40 / 0.14);    /* sombra de contato */
  border-radius: var(--radius-lg);
}
```

- Escreva sempre as duas formas, `-webkit-backdrop-filter` e `backdrop-filter`. Versões mais antigas do Safari, inclusive no iPhone, só entendem a prefixada.
- A borda feita com `box-shadow`, e não com `border`, é proposital. Ela não muda o tamanho do elemento e deixa combinar anel externo e brilho interno no mesmo elemento.
- Troque `16 24 40` pelo neutro escuro da sua marca (um marinho, um marrom quente). É ele que dá temperatura à sombra.

O arquivo `assets/vidro.css` traz isso tudo pronto, com tokens, tema escuro e fallbacks.

## 3. Scrim: o fundo atrás de modais e folhas

O scrim é a camada que cobre a página quando um modal, uma folha ou a paleta abre. A versão de template escurece muito (`bg-black/80`) e praticamente apaga a página. A versão premium escurece pouco e desfoca:

```css
.modal-backdrop {
  background: rgb(16 24 40 / 0.2);                    /* claro: 16–32% · escuro: 40–50% */
  -webkit-backdrop-filter: saturate(1.2) blur(10px);
  backdrop-filter: saturate(1.2) blur(10px);
}
```

O desfoque sozinho já tira a página de foco. Escurecer muito além disso deixa o produto pesado e esconde de onde a pessoa veio. Tinja o scrim com o neutro escuro da marca, e não com preto. Na paleta ⌘K, um blur menor (2–6px) já basta: ela abre e fecha rápido, e a pessoa quer continuar vendo a tela.

## 4. A armadilha do backdrop root

Este é o bug mais comum ao aplicar vidro, e engana porque nada dá erro. O menu fica translúcido, mas **sem desfoque**: a página aparece nítida atrás das opções e o menu parece sujo.

**Causa.** Um elemento só consegue desfocar o que foi pintado dentro do seu *backdrop root*, o ancestral mais próximo que isola a pintura. Se o cabeçalho tem `backdrop-filter` e o menu suspenso é filho dele, o cabeçalho vira o backdrop root do menu. O menu passa a desfocar só o cabeçalho. A parte dele que fica sobre a página não tem nada para desfocar e mostra a página nítida, só um pouco clareada pelo fundo translúcido.

Estas propriedades transformam um ancestral em backdrop root:

- `backdrop-filter`, o caso clássico da topbar de vidro com menu dentro
- `filter` com qualquer valor diferente de `none`
- `opacity` menor que 1, **inclusive durante uma animação de entrada** que começa em `opacity: 0`
- `mask`, `mask-image`, `clip-path`
- `mix-blend-mode` diferente de `normal`
- `will-change` com alguma das propriedades acima

**Correções, em ordem de preferência:**

1. **Passe o vidro do pai para um `::before`.** O cabeçalho fica transparente e sem filtro, e um pseudo-elemento absoluto, atrás do conteúdo, recebe o vidro. Como o `::before` é irmão do menu e não ancestral dele, o menu volta a desfocar a página.

   ```css
   .topbar {
     position: sticky; top: 0;   /* precisa estar posicionada: o ::before se ancora nela */
     isolation: isolate;          /* mantém o ::before atrás do conteúdo sem criar backdrop root */
     background: transparent;
     backdrop-filter: none;
   }
   .topbar::before {
     content: "";
     position: absolute; inset: 0; z-index: -1;
     background: rgb(255 255 255 / 0.72);
     -webkit-backdrop-filter: saturate(1.8) blur(20px);
     backdrop-filter: saturate(1.8) blur(20px);
     box-shadow: inset 0 -1px 0 var(--border);
     pointer-events: none;
   }
   ```

2. **Renderize o menu num portal**, direto no `body`. Radix/shadcn, Headless UI e a maioria das bibliotecas já fazem isso por padrão. Quem costuma quebrar são os menus feitos à mão dentro do cabeçalho. O portal também resolve menu cortado por `overflow: hidden`.

3. **Não anime `opacity` nem `filter` no contêiner que envolve o vidro.** Anime a própria camada de vidro. Numa transição de página que faz fade no invólucro inteiro, todos os vidros de dentro perdem o desfoque até a animação terminar, e a tela parece piscar.

**Para diagnosticar,** abra o menu sobre uma foto ou um título grande. Se o que está atrás aparece nítido, cole isto no console com o menu aberto (troque o seletor) para achar o culpado:

```js
for (let n = document.querySelector('.menu').parentElement; n; n = n.parentElement) {
  const s = getComputedStyle(n);
  const bf = s.backdropFilter || s.webkitBackdropFilter || 'none';
  const mask = s.maskImage || s.webkitMaskImage || 'none';
  if (bf !== 'none' || s.filter !== 'none' || Number(s.opacity) < 1 ||
      s.mixBlendMode !== 'normal' || s.clipPath !== 'none' || mask !== 'none') {
    console.log('backdrop root:', n);
  }
}
```

## 5. Legibilidade sobre o vidro

- **Texto no vidro só em `--text` e `--text-secondary`.** O terciário perde contraste quando passa algo escuro atrás.
- **Cuidado com títulos grandes e fotos.** Um título de 80–120px atrás de um menu a 78% vira um fantasma: uma mancha cinza que disputa atenção com as opções. Se o menu abre sobre uma área assim, use a variação forte (86–92%) e mantenha o blur em 20px ou mais. Blur baixo (4–8px) é o pior caso, porque o fundo continua legível o bastante para competir.
- **Saturação alta pode tingir o vidro.** Sobre foto colorida ela ajuda, mas sobre um bloco grande da cor da marca deixa o menu tingido. Se isso acontecer, baixe para `saturate(1.3)`.
- **Estados de dentro também são translúcidos.** No hover e na seleção use o neutro a ~6% (`--glass-hover`), não uma cor sólida, que parece um buraco no vidro. O item ativo com `--accent-subtle` continua valendo.
- **Divisores internos** usam o neutro a ~10%, e não cinza sólido.
- **Teste de verdade:** abra cada menu sobre a parte mais carregada da tela (foto, mapa, título) e leia as opções com o braço esticado.

## 6. Fallbacks, acessibilidade e desempenho

```css
/* navegador sem desfoque: superfície sólida */
@supports not ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))) {
  .glass, .glass-strong, .glass-bar { background: var(--surface-raised); }
}
/* a pessoa pediu menos transparência no sistema */
@media (prefers-reduced-transparency: reduce) {
  .glass, .glass-strong, .glass-bar {
    background: var(--surface-raised);
    -webkit-backdrop-filter: none;
    backdrop-filter: none;
  }
}
```

- **O fallback é sólido, e não "translúcido sem blur".** Translúcido sem desfoque mostra a página nítida atrás do texto, que é o mesmo sintoma da armadilha da seção 4.
- **`prefers-reduced-transparency`** hoje é reconhecido principalmente pelos navegadores baseados em Chromium. Onde não é, a regra é ignorada sem efeito colateral. Por isso ela complementa um contraste bem feito, mas não o substitui.
- **`prefers-contrast: more`**: troque por superfície sólida e reforce a borda.
- **`forced-colors`** (alto contraste do Windows): o navegador remove o `box-shadow` e a camada perde a borda. Adicione `outline: 1px solid CanvasText`.
- **Desempenho.** O `backdrop-filter` é recalculado a cada quadro em que algo muda atrás dele. Mantenha no máximo umas 3 camadas de vidro visíveis ao mesmo tempo. Nunca aplique em contêiner grande que rola nem anime o raio do blur (anime a opacidade e a posição da camada). Se o público usa celular, teste a rolagem num Android intermediário. Se travar, a barra fixa é a primeira a virar sólida.

## 7. Aplicando no projeto

- **Qualquer stack:** copie `assets/vidro.css`, ajuste os dois trios RGB (`--glass-tint` e `--glass-ink`), carregue o arquivo por último e ponha as utilidades no painel que flutua: `.glass` (menus, popovers, paleta), `.glass-strong` (modais, folhas), `.glass-bar` (barra fixa sem menus), `.glass-host` (barra fixa com menus) e `.glass-scrim` (fundo atrás do modal). Só elas vêm ligadas. Os seletores genéricos (`.menu`, `.popover`, `.topbar`…) estão num bloco comentado no fim do arquivo, porque em muitos projetos esses nomes são o invólucro, e não o painel: no Bootstrap, `.dropdown` e `.modal` são invólucros, e os painéis são `.dropdown-menu` e `.modal-content`. Vidro no invólucro cobre a página com um véu branco e ainda cria o backdrop root da seção 4. Descomente só depois de um `grep` e de abrir o elemento no DevTools.
- **Barra com `.glass-host`** precisa estar posicionada (sticky, fixed ou relative), porque o `::before` com o vidro se ancora nela. O arquivo já dá `position: relative` às barras sem posição, com especificidade zero (`:where`), então um sticky ou fixed que a barra já tenha continua valendo.
- **shadcn/ui (Radix):**

  ```tsx
  <DropdownMenuContent className="glass">…</DropdownMenuContent>
  <PopoverContent className="glass">…</PopoverContent>
  <DialogOverlay className="glass-scrim" />
  <DialogContent className="glass-strong">…</DialogContent>
  <SheetContent className="glass-strong">…</SheetContent>
  ```

  O Radix já anima a abertura com `data-state`. Nesse caso, apague o bloco de animação do `vidro.css` para não animar duas vezes.
- **Só Tailwind, sem o arquivo:**

  ```html
  <div class="bg-white/80 backdrop-blur-xl backdrop-saturate-[1.8] rounded-xl
              shadow-[0_0_0_1px_rgb(16_24_40/0.08),inset_0_1px_0_rgb(255_255_255/0.9),0_24px_56px_-20px_rgb(16_24_40/0.34)]">
  ```

- **Ordem do CSS no build de produção.** Vite e Next podem montar o CSS em outra ordem no build (por causa do code splitting). Uma regra que vence no modo dev pode perder em produção, então confira o vidro no build também (veja `references/verificacao.md`).

## 8. Movimento: durações, curvas e o que animar

| Token | Duração | Para quê |
|---|---|---|
| `--dur-1` | 120ms | hover, pressionar, toggle, checkbox, troca de cor |
| `--dur-2` | 180ms | menus, popovers, tooltips, abas, entrada de tela |
| `--dur-3` | 240–260ms | modais, folhas, reordenação, painéis laterais |

- **A duração acompanha a distância.** Um menu que aparece a 4px do gatilho leva 180ms. Uma folha que sobe a tela inteira pode chegar a ~280ms. Passando de ~300ms a interface parece lenta, porque a pessoa espera o movimento acabar para agir.
- **A saída é mais rápida que a entrada**, cerca de ⅔ do tempo. Quem fechou já decidiu, e fazer essa pessoa esperar irrita.
- **Curvas.** Use `--ease-out` (`cubic-bezier(0.16, 1, 0.3, 1)`) para entrar: começa rápido e assenta. Use `--ease-in-out` para o que vai de um ponto a outro da tela (reordenar, indicador de aba deslizando). Linear, só em progresso contínuo (barra de upload, spinner).
- **Sem bounce, overshoot ou mola exagerada.** Lembra brinquedo, e não ferramenta.
- **Sem `scale` no hover** (`hover:scale-105`). Faz o layout pular e é assinatura de template. No hover, mude fundo, borda ou sombra em 120ms.
- **Anime só `opacity` e transformações** (`transform`, `translate`, `scale`). São as propriedades que o navegador anima sem recalcular o layout. Animar `width`, `height`, `top`, `margin` ou uma sombra grande engasga no celular. A exceção aceitável é o acordeão com `grid-template-rows: 0fr → 1fr`.
- **Prefira as propriedades individuais `translate` e `scale` nas entradas.** Elas se somam ao `transform` que o componente já usa para se posicionar (modal centralizado com `translate(-50%, -50%)`, popover posicionado pelo Floating UI). Se a animação usar `transform`, ela sobrescreve esse posicionamento e o modal "voa" do canto da tela.
- **Nada em loop sem um estado contínuo de verdade** (ao vivo, processando, carregando). Pulse no botão de comprar transmite ansiedade.

## 9. Entrada de tela e de conteúdo

A regra é esta: **a entrada de tela dura até 200ms, usa só opacidade e um deslocamento de 4 a 8px, e nenhum conteúdo fica invisível se a animação não rodar.**

Os motivos:

- **Animação longa esconde conteúdo.** Uma cascata de 0,6s em escadinha obriga a pessoa a olhar para uma tela meio vazia a cada navegação. Na primeira vez parece elegante, na décima é só lentidão.
- **Em aba de fundo o navegador pausa animações.** Conteúdo que começa em `opacity: 0` fica invisível até a animação rodar. Em painéis de pré-visualização e em algumas ferramentas de captura a animação pode ficar congelada, e o print sai com a tela vazia ou meio apagada.
- **"Revelar ao rolar" com IntersectionObserver é arriscado num app.** Se o observer não dispara (aba de fundo, print de página inteira, erro de JS), a seção nunca aparece. Pode valer numa landing page de marketing, mas não no produto.

```css
@media (prefers-reduced-motion: no-preference) {
  .page-enter > * { animation: rise var(--dur-2) var(--ease-out) both; }
  .page-enter > :nth-child(2) { animation-delay: 30ms; }
  .page-enter > :nth-child(n + 3) { animation-delay: 60ms; }
}
@keyframes rise { from { opacity: 0.4; translate: 0 4px; } }
```

A opacidade começa em 0,4, e não em 0, de propósito: se a animação congelar (aba em segundo plano, painel de pré-visualização, captura de tela), o conteúdo continua legível. O olho ainda percebe a entrada. Camadas que abrem por um toque (menu, modal, folha) podem partir de 0, porque nascem de uma ação da pessoa e não existem antes dela.

Na escadinha, use no máximo 2 ou 3 degraus de 30ms, para que a entrada inteira termine em ~250ms.

O movimento vale mais nestes momentos:

- **Overlays**: abrir e fechar menu, modal e folha.
- **Item novo na lista**: entra e ganha destaque uma única vez.
- **Item removido**: some, e a lista fecha o espaço.
- **Troca de aba**: o indicador desliza.
- **Salvar**: o botão vira ✓ por um instante.

Uma transição entre lista e detalhe com View Transitions (`document.startViewTransition` ou `@view-transition`) é um bônus elegante, desde que seja curta (≤250ms) e que a navegação funcione igual sem ela.

## 10. Movimento no toque e no celular

- **Hover só onde existe hover:** `@media (hover: hover) { .card:hover { … } }`. No celular, o hover fica preso depois do toque e o item parece selecionado.
- **O feedback do toque é imediato.** Escureça o fundo no `:active` sem transição na entrada (`transition-duration: 0s` no `:active`) e deixe a transição normal para a volta. Assim a pessoa sente que o toque pegou.
- **Só remova o destaque nativo** (`-webkit-tap-highlight-color: transparent`) se você tiver um `:active` próprio. Sem isso, a pessoa fica sem feedback nenhum.
- **Folhas (bottom sheets)** sobem de baixo (`translate: 0 100%` → `0`) em ~240–280ms com ease-out, e o scrim aparece junto com um fade. Se a folha tiver arrasto, ela acompanha o dedo 1:1 e só anima quando a pessoa solta.
- **Movimento reduzido.** O `assets/base.css` zera as durações quando a pessoa pede menos movimento, e os estados finais aparecem na hora, que é o comportamento esperado. Teste com a emulação do DevTools (Rendering → Emulate CSS media feature → `prefers-reduced-motion: reduce`) e confirme que nada some e nenhum fluxo trava esperando uma animação.

## 11. Elevação e sombras

Separe as camadas com **uma técnica por vez**: borda fina, ou sombra suave, ou mudança de superfície. As três juntas no mesmo elemento dão o visual de template.

| Nível | O que fica nele | Claro | Escuro |
|---|---|---|---|
| 0 | Página e seções | Nada. A separação vem de espaço e hairlines | Igual |
| 1 | Card, painel, input | Borda de 1px **ou** `--shadow-xs` | Superfície um tom mais clara + realce interno de 1px no topo |
| 2 | Dropdown, popover, toast | `--shadow-md` (vidro opcional) | `--surface-raised` + borda forte + sombra preta |
| 3 | Modal, paleta, folha | `--shadow-lg` + scrim | Igual, com scrim mais escuro |

O vidro é a única exceção aparente a essa regra, porque combina anel, brilho e sombra. Faz sentido: uma camada que flutua sobre conteúdo imprevisível precisa de recorte em qualquer fundo. E todas as partes são suaves, então o olho lê um volume só.

Uma sombra de tema claro bem feita tem três camadas:

```css
--shadow-md:
  0 0 0 1px rgb(16 24 40 / 0.06),          /* anel: define a borda sem usar border */
  0 1px 2px rgb(16 24 40 / 0.04),          /* contato: encosta a camada no fundo */
  0 12px 32px -12px rgb(16 24 40 / 0.18);  /* ambiente: o spread negativo joga a sombra para baixo */
```

- **Tinja a sombra com o neutro escuro da marca.** Preto puro no tema claro deixa a sombra suja.
- **Use spread negativo.** Ele concentra a sombra embaixo, como luz vinda de cima. Sem ele aparece um halo cinza em volta de tudo, com cara de 2015.
- **No escuro, elevação é superfície mais clara + realce interno** (`inset 0 1px 0 rgb(255 255 255 / 0.05)`). Sombra preta só nos overlays.
- **Direção editorial ou fotográfica:** use hairlines (1px a ~10%) em vez de sombra, e sombra só nos overlays. Foto com raio ganha um anel interno de 1px a ~6% (`box-shadow: inset 0 0 0 1px rgb(16 24 40 / 0.06)`, num `::after`), para a foto clara não se misturar com o fundo branco.
- **Hover de card:** suba a sombra um nível (xs → sm) ou troque a borda (`--border` → `--border-strong`). Não levante o card com `translateY(-4px)` nem aumente a escala.
- **Defina uma escala de z-index em tokens**, para não ter `z-index: 9999` disputando com `99999`:

  ```css
  :root {
    --z-sticky: 10;    /* topbar, cabeçalho de tabela */
    --z-dropdown: 40;  /* menus, popovers */
    --z-overlay: 50;   /* scrim */
    --z-modal: 60;     /* modal, folha, paleta */
    --z-toast: 70;
    --z-tooltip: 80;
  }
  ```

## 12. Véu de leitura sobre foto

Em produto de consumidor a foto é protagonista e muitas vezes leva texto por cima (nome do lugar, cidade, preço). O véu deixa esse texto legível sem apagar a foto:

```css
.photo-card { position: relative; }
.photo-card::after {
  content: "";
  position: absolute; inset: 0;
  border-radius: inherit;
  background: linear-gradient(180deg,
    rgb(6 24 46 / 0) 30%,
    rgb(6 24 46 / 0.18) 55%,
    rgb(6 24 46 / 0.64) 100%);
  pointer-events: none;
}
```

- **Escureça só a parte onde fica o texto** (normalmente a base) e use três paradas, para não aparecer uma faixa marcada.
- **Tinja o véu com o tom escuro da marca**, e não com preto.
- **Em títulos grandes**, texto branco com um `text-shadow` bem sutil (`0 1px 24px rgb(6 24 46 / 0.18)`) segura as fotos claras.
- **Confira o pior caso:** a foto mais clara do acervo (céu estourado, areia branca, parede clara).

## 13. Conferência rápida

- [ ] Vidro só em camadas que flutuam, e nenhum card de vidro
- [ ] Menus abertos sobre foto ou título grande mostram o fundo desfocado, e não nítido
- [ ] Nenhum ancestral de uma camada de vidro tem `backdrop-filter`, `filter` ou `opacity` < 1
- [ ] Fallback sólido com `@supports` e `prefers-reduced-transparency`
- [ ] Entradas de até 200ms, só com opacidade e deslocamento, e nenhum conteúdo esperando animação para aparecer
- [ ] Sem scale nem bounce no hover, e hover só em `(hover: hover)`
- [ ] Movimento reduzido testado com a emulação do DevTools
- [ ] Uma técnica de separação por elemento, sombras tingidas, e no escuro elevação por superfície + realce
