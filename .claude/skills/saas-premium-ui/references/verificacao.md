# Verificação antes de entregar

Código que parece pronto ainda não é tela pronta. As falhas que mais custam a confiança do usuário são as que ele encontra antes de você: o preço que ficou invisível numa tela que ninguém abriu, a busca que não funciona no celular, o menu translúcido sem desfoque, a fonte nova que não carregou (e aí "não mudou nada"). Todas aparecem em poucos minutos quando alguém **olha e clica**, e nenhuma aparece num typecheck.

Este protocolo é o que separa a entrega que o usuário aprova da que volta para refazer. Rode tudo em redesign e em mudança de fundação (tokens, fontes, shell, vidro). Em mudança pequena, use a versão curta da tabela abaixo.

## Sumário
1. [Quanto verificar](#quanto-verificar)
2. [Passo 1: checagem técnica](#passo-1-checagem-técnica)
3. [Passo 2: contas de teste por papel](#passo-2-contas-de-teste-por-papel)
4. [Passo 3: a matriz do que olhar](#passo-3-a-matriz-do-que-olhar)
5. [Passo 4: percorra os fluxos clicando](#passo-4-percorra-os-fluxos-clicando)
6. [Passo 5: larguras 375 e 1280+](#passo-5-larguras-375-e-1280)
7. [Passo 6: prints antes e depois](#passo-6-prints-antes-e-depois) (inclui prints de telas logadas)
8. [Passo 7: regressões nas telas que já existiam](#passo-7-regressões-nas-telas-que-já-existiam)
9. [Passo 8: console, rede, fontes e cache](#passo-8-console-rede-fontes-e-cache)
10. [Passo 9: efeitos e movimento](#passo-9-efeitos-e-movimento)
11. [Armadilhas de captura](#armadilhas-de-captura)
12. [O que reportar ao usuário](#o-que-reportar-ao-usuário)
13. [Apêndice: snippets de console](#apêndice-snippets-de-console)

---

## Quanto verificar

| Mudança | Mínimo |
|---|---|
| Ajuste numa tela (espaçamento, cor de um componente) | Passos 1, 5 (só essa tela, em 375 e 1280) e 8 |
| Tela nova ou fluxo novo | Passos 1 a 5, 8 e 9 |
| Fundação (tokens, fontes, `base.css`, shell, navegação, vidro) | Todos, porque token e classe global mudam telas que você nem abriu |
| Redesign completo | Todos, com prints de antes e depois de todas as rotas principais |

## Passo 1: checagem técnica

- **Descubra os comandos do projeto** no `package.json` (scripts), no `Makefile` ou no README. Rode o typecheck (`npm run typecheck` ou `npx tsc --noEmit`), o lint, os testes e o build de produção.
- **Rode a mesma checagem antes de começar.** Assim você sabe o que já estava quebrado e não leva a culpa por isso, nem esconde algo que você mesmo quebrou.
- **Por que o build importa:** no modo dev o Vite não checa tipos. Além disso, o build de produção pode montar o CSS em outra ordem (code splitting), e uma regra que vencia no dev pode perder em produção. Depois de mexer em CSS global, abra as telas pelo build pelo menos uma vez (`npm run build && npm run preview`, ou o equivalente da stack).
- **Corrija os erros que você introduziu.** Os que já existiam ficam como estão, mas não os esconda com `@ts-ignore`, `any` ou regra de lint desligada. Anote e reporte.

## Passo 2: contas de teste por papel

A maioria das telas de um produto só aparece para quem está logado, e cada papel vê uma coisa diferente. Um redesign verificado só como visitante deixa de fora exatamente as telas que o cliente pagante usa todo dia.

| Papel | O que ele revela |
|---|---|
| Visitante (sem login) | Vitrine, preços, prévia pública, cadastro e login, páginas de erro |
| Usuário novo, sem compra ou assinatura | Estados vazios, onboarding, paywall, chamadas para comprar |
| Cliente com compra ou plano ativo | A área de uso diário ("meus pedidos", "meus guias"), o conteúdo pago e o estado logado das páginas públicas |
| Admin ou operação | Painéis, tabelas densas, formulários longos, permissões |
| Parceiro, lojista ou outro papel do domínio | O painel dele, que costuma ser o mais esquecido |

**Como descobrir os papéis:** procure a coluna ou o enum de papel (`role`, `plan`, `is_admin`), os middlewares e guards de rota, as políticas de acesso do banco (RLS, por exemplo) e os arquivos de seed.

**Como conseguir as contas, nesta ordem:**

1. Seeds e fixtures do projeto (`seed.sql`, `fixtures/`, `.env.example`, README).
2. Criar no ambiente local ou de teste (staging): pelo cadastro do próprio app, pelo seed ou pelo banco local. Compras só no modo de teste do provedor de pagamento, com os cartões de teste que ele publica.
3. Se só existir produção, não crie nada lá por conta própria. Peça ao usuário que crie as contas ou que autorize explicitamente.

**Regras para as contas:**

- **Anote as credenciais num arquivo do projeto, e não no chat.** Por exemplo `docs/contas-de-teste.md` listado no `.gitignore`, ou o próprio seed. O chat fica no histórico, em prints e em gravações de aula.
- **Use senhas geradas só para o teste.** Nunca a senha real de alguém, nunca contas de clientes reais.
- **Admin temporário tem nome óbvio** (`admin.teste@…`). No fim, retire o privilégio ou avise o usuário de que a conta existe.
- **Dados de teste com cara de verdade:** nomes, preços quebrados, textos de tamanhos diferentes. Uma tela verificada com "Teste 1, Teste 2" não mostra como o layout aguenta um nome longo.
- **Senha nunca vai em URL nem em linha de comando de captura**, porque fica no histórico. Para prints logados, salve a sessão de cada papel com um login à mão (`scripts/capturar.sh sessao`, que grava o `storageState` do Playwright) e capture com `-S`. Detalhes no passo 6.

## Passo 3: a matriz do que olhar

Liste as rotas a partir do arquivo de rotas do projeto, e não da memória, e marque o que você viu. A matriz serve para você e vira prova no relatório.

| Tela ou fluxo | Visitante | Novo | Cliente | Admin | Parceiro | 375 | 1280 |
|---|---|---|---|---|---|---|---|
| Início / descobrir | ✓ | ✓ | ✓ | n/a | n/a | ✓ | ✓ |
| Busca → resultados → detalhe | ✓ | | ✓ | n/a | n/a | ✓ | ✓ |
| Compra / assinatura (modo de teste) | n/a | ✓ | n/a | n/a | n/a | ✓ | |
| Área "meus …" | n/a | ✓ (vazio) | ✓ | n/a | n/a | ✓ | ✓ |
| Perfil / conta | n/a | | ✓ | | | ✓ | ✓ |
| Painel admin | n/a | n/a | n/a | ✓ | n/a | | ✓ |

Inclua sempre o **estado logado das páginas públicas**: a home vista por quem já comprou costuma ser a tela que ninguém conferiu.

## Passo 4: percorra os fluxos clicando

Olhar um print não testa nada que seja interativo. Para cada fluxo principal:

- **Caminho feliz, do começo ao fim.** Por exemplo: buscar → resultado → detalhe → comprar em modo de teste → usar o que comprou.
- **Cada controle que você mexeu:** abre, fecha, `Esc` fecha, clicar fora fecha, o foco volta para quem abriu, `Tab` percorre na ordem certa, Enter e Espaço ativam.
- **Fluxos em passos:** avançam sozinhos quando devem (escolheu a cidade, vai para as datas), "Voltar" e "Pular" funcionam e o botão principal continua visível, inclusive com o teclado do celular aberto.
- **Formulários:** envie vazio, com erro e certo. A mensagem diz a causa e o que fazer?
- **Estados:**
  - vazio: com a conta nova;
  - carregando: DevTools → Network → Slow 4G;
  - erro: desligue a rede ou bloqueie a requisição (DevTools → Network → Block request URL);
  - sem permissão: abra uma rota de admin logado como cliente.
- **Navegação:** botão voltar do navegador, recarregar numa rota profunda (SPA mal configurada devolve 404) e link direto para um detalhe.
- **Shell:** as abas e a navegação são iguais em todas as áreas logadas, e o item ativo bate com a área em que a pessoa está.

## Passo 5: larguras 375 e 1280+

Confira sempre em **375px** (celular pequeno ou médio, onde mais coisa quebra) e em **1280–1440px** (notebook e desktop). Se der tempo, passe também por 320 (o limite), 768 (tablet, onde os layouts "do meio" quebram) e 1920 (onde as linhas de texto ficam longas demais).

**Em 375, confira:**
- Rolagem horizontal (snippet no apêndice).
- Alvos de toque com 44px ou mais (snippet).
- Em produto de consumidor, texto base de 15–16px e metadados de 13px ou mais.
- A tab bar não cobre o último item (`padding-bottom` + `env(safe-area-inset-bottom)`).
- Modais e folhas cabem em `100dvh`, inclusive com o teclado aberto.
- Nada encosta na borda (margem lateral de 16–20px).
- Títulos longos quebram bem.

**Em 1280+, confira:**
- Linhas de texto com até ~75 caracteres.
- Conteúdo com largura máxima, sem esticar de ponta a ponta.
- A navegação de desktop (topbar ou sidebar) correta.
- Os estados de hover.

A emulação do navegador cobre o layout. Ela não mede o desempenho de um Android de verdade nem mostra as diferenças do Safari. Se você não testou num aparelho, diga isso no relatório.

## Passo 6: prints antes e depois

- **Tire o "antes" antes de mexer em qualquer coisa:** mesmas rotas, mesmas larguras, mesma conta, mesmos dados. Depois que o código mudou é tarde (dá para voltar com `git stash`, mas custa).
- **Dê nomes que formem pares:** `design/verificacao/antes/descobrir-mobile.png` ↔ `design/verificacao/depois/descobrir-mobile.png`.
- **Mostre os dois lado a lado.** Para quem não é designer, imagem decide e descrição em texto não decide. O `scripts/capturar.sh` monta o par:

  ```bash
  scripts/capturar.sh http://localhost:5173/ -w 375 -o design/verificacao/antes/inicio
  # … faz as mudanças …
  scripts/capturar.sh http://localhost:5173/ -w 375 -o design/verificacao/depois/inicio
  scripts/capturar.sh comparar design/verificacao/antes/inicio-mobile.png design/verificacao/depois/inicio-mobile.png
  ```

  Para telas logadas, veja a próxima seção.
- **Use os pares no teste do leigo** (`references/redesign.md`): se uma pessoa leiga não aponta a diferença em 3 segundos, o redesign foi tímido.

### Prints de telas logadas

O modo normal do `capturar.sh` abre um perfil de navegador vazio a cada execução, então só enxerga páginas públicas. E o iframe que ele usa no celular também não serviria com sessão: a página moldurada (`file://` → `localhost`) é de outro site, o navegador não manda cookies `SameSite=Lax` e particiona o `localStorage`, que é onde Supabase, Firebase e muitos apps guardam a sessão. O caminho que funciona é o Playwright com a sessão salva, que define o viewport de verdade (375px é 375px, sem iframe):

```bash
# 1. Uma vez por papel: abre uma janela do navegador; quem está no computador faz o login À MÃO e fecha a janela
scripts/capturar.sh sessao http://localhost:5173/entrar .auth/cliente.json
# 2. Quantas vezes quiser: desktop e celular logados
scripts/capturar.sh http://localhost:5173/meus-pedidos -S .auth/cliente.json -o design/verificacao/depois/pedidos
```

- **Um arquivo de sessão por papel** (`cliente.json`, `parceiro.json`, `admin.json`), feito com as contas de teste do passo 2.
- **Ponha `.auth/` no `.gitignore`.** O arquivo é uma sessão válida: quem tem o arquivo entra na conta.
- **A senha nunca vai na linha de comando** nem na URL: o login é feito na janela, à mão. Se você é um agente sem acesso a essa janela, peça à pessoa que rode o passo 1 e siga com o passo 2.
- Precisa de Node: o `npx` baixa o Playwright na primeira vez e o script usa o Chrome instalado. Sem o script, o equivalente direto é `npx playwright open --save-storage=.auth/cliente.json <url>` e depois `npx playwright screenshot --channel chrome --load-storage=.auth/cliente.json --viewport-size=375,812 --wait-for-timeout=3000 <url> pedidos-mobile.png`.
- Se a sessão expirar, o print sai com a tela de login. Refaça o passo 1.

## Passo 7: regressões nas telas que já existiam

Mudança de fundação quebra telas que você nem abriu. É aqui que mora o bug mais caro, porque ninguém está olhando.

- **Classes com o mesmo nome.** Antes de criar uma classe, procure o nome no projeto (`grep -rn "stat-value" src/`) e prefira um prefixo por área (`.acc-`, `.ops-`, `.pub-`). Caso real: uma classe nova `.stat-value { color: var(--text) }` sobrescreveu outra de mesmo nome usada sobre fundo escuro, e os preços ficaram invisíveis numa tela que ninguém tinha aberto.
- **Tokens com valor ou significado novo.** Ao mudar um token global, procure todos os usos (`grep -rn "var(--accent" src/`) e visite as telas onde ele aparece.
- **Contraste.** Rode o snippet de contraste em cada tela antiga: ele pega texto escuro sobre fundo escuro e casos parecidos. Texto sobre foto ou gradiente o snippet pula, então confira esses no print.
- **Valores fixos antigos** (hex solto, `!important`, estilo inline) que agora brigam com os tokens.
- **Tema escuro, se existir.** Telas antigas costumam ter uma cor clara fixa em algum lugar.
- **Componentes compartilhados.** Se você mudou o botão, todas as telas com botão mudaram. Passe por elas.

## Passo 8: console, rede, fontes e cache

- **Console sem erro** em todas as telas visitadas. Erro vermelho no console impede a entrega. Entre os avisos, os que importam são chave duplicada em lista (React), erro de hidratação (Next, comum com datas relativas como "há 3 min" calculadas no servidor e de novo no cliente) e imagem sem dimensão.
- **Rede sem 404 ou 500** em fontes, imagens e CSS. Uma requisição que falha em silêncio deixa a tela num estado vazio que parece intencional.
- **A fonte nova carregou de verdade?** Confira com o snippet. Se ela não carrega, o navegador usa a do sistema, e para o usuário o redesign "não mudou nada".
- **Cache.** Num PWA, o service worker pode continuar servindo a versão antiga. Teste em janela anônima ou com "Update on reload" ligado (DevTools → Application → Service Workers). Se o usuário for conferir, explique como forçar a atualização.

## Passo 9: efeitos e movimento

- Abra cada menu, modal e folha sobre a área mais carregada da tela (foto, mapa, título grande). O fundo atrás aparece desfocado? Se aparece nítido, é a armadilha do backdrop root (`references/efeitos-e-movimento.md`, seção 4).
- Ligue "reduzir movimento" e "reduzir transparência" na emulação do DevTools (Rendering → Emulate CSS media feature). Nada pode sumir e tudo continua legível.
- Recarregue cada tela e veja se o conteúdo aparece sem espera (entrada de até 200ms).
- Em 375, role a página com a topbar de vidro e confira que não engasga.

## Armadilhas de captura

Print é evidência, e não a verdade. Quando o print e o navegador real discordam, vale o navegador real, e a diferença entra no relatório.

| Sintoma | Causa | Como contornar |
|---|---|---|
| O print "de celular" sai com ~500px de largura, ou com o layout de desktop cortado | O Chrome headless não estreita a janela abaixo de ~500px, e as media queries de celular não disparam | `scripts/capturar.sh` (põe a página num iframe da largura do celular) ou emulação de viewport (Playwright `viewport`, modo dispositivo do DevTools) |
| No iframe a largura está certa, mas falta o comportamento de toque | O iframe muda só a largura: `(hover)`, `(pointer)` e o user agent continuam de desktop | Conferir o toque na emulação de dispositivo, e não no iframe |
| O vidro aparece sem desfoque | Alguns painéis embutidos de pré-visualização não renderizam `backdrop-filter` | Conferir no Chrome real antes de "consertar". Se lá também estiver nítido, é backdrop root |
| Conteúdo meio apagado ou faltando | A animação de entrada ficou congelada (aba ou painel em segundo plano) | Conferir no Chrome real, com a aba em primeiro plano. Se o produto depende dessa animação para mostrar conteúdo, encurte para até 200ms |
| O print sai com a fonte do sistema | A captura aconteceu antes de a webfont carregar | Esperar `document.fonts.ready`, ou dar tempo virtual (`-t` no `capturar.sh`) |
| Fotos em branco no print de página inteira | Imagens com `loading="lazy"` fora da tela não carregaram | Rolar até o fim antes de capturar, ou capturar por seções |
| O print logado mostra a tela de login | O navegador headless não tem a sua sessão, ou a sessão salva expirou | `capturar.sh sessao` (login à mão) e depois `-S` (seção "Prints de telas logadas"). Nunca senha na URL |
| O print de celular logado sai deslogado, mas o de desktop não | O iframe do modo normal bloqueia cookies e `localStorage` de outro site | Use `-S`: o Playwright captura o celular com viewport real, sem iframe |
| A mudança "não aparece" | Cache do service worker, ou HMR travado | Recarregar sem cache, janela anônima, build de produção |
| O iframe fica em branco | O servidor proíbe ser emoldurado (`X-Frame-Options` ou CSP `frame-ancestors`) | Emulação de viewport em vez de iframe |

## O que reportar ao usuário

**Os princípios:**

- Separe o que você **viu** do que você **supõe**.
- Não arredonde para cima.
- Mostre imagens.
- Use linguagem simples.
- Peça uma decisão por vez.

Quem não é designer decide olhando prints, e não lendo uma lista de classes CSS.

**Modelo:**

```
**O que mudou**
Duas ou três frases, em linguagem de usuário, com os prints de antes e depois anexados.

**Verificado**
- Typecheck e build sem erros (`npm run typecheck`, `npm run build`).
- Início, busca, detalhe e "Meus pedidos" em 375 e 1280, logado como cliente com compra
  e como visitante. Prints em design/verificacao/depois/.
- Busca no celular: tocar em "Quando" abre a folha no passo certo, e escolher as datas
  leva sozinho para "Quem".
- Contraste conferido nas telas antigas: 0 textos abaixo do mínimo.

**Não verificado**
- Safari e iPhone de verdade (testei só com emulação no Chrome).
- Painel do parceiro (não havia conta de parceiro no ambiente de teste).

**Atenção**
- Criei um admin temporário (credenciais em docs/contas-de-teste.md). Remova quando terminar.
- Se você não vir a mudança no celular, feche e abra o app de novo: é o cache.
```

**Evite** "tudo testado", "funciona em todos os dispositivos", "100% responsivo" e "pixel perfect", a não ser que seja literalmente verdade. Se você achou um problema e não corrigiu, diga qual é, em que tela, e por que ficou para depois. Uma lista curta e honesta de "não verificado" passa mais confiança do que um relatório perfeito que o usuário desmente no primeiro clique.

---

## Apêndice: snippets de console

Cole no console do navegador, com a tela aberta na largura que você quer conferir.

**Contraste de todo o texto da tela** (WCAG AA: 4,5:1 para texto normal, 3:1 para texto grande). Pula texto sobre foto ou gradiente, que você confere no print. Não considera a `opacity` dos ancestrais.

```js
(() => {
  const ctx = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
  const rgba = (c) => { ctx.clearRect(0, 0, 1, 1); ctx.fillStyle = c; ctx.fillRect(0, 0, 1, 1);
    const d = ctx.getImageData(0, 0, 1, 1).data; return [d[0], d[1], d[2], d[3] / 255]; };
  const sobre = (cima, base) => base.map((v, i) => cima[i] * cima[3] + v * (1 - cima[3]));
  const lum = (rgb) => rgb.map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; })
    .reduce((s, v, i) => s + v * [0.2126, 0.7152, 0.0722][i], 0);
  const razao = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
  const achados = [];
  for (const el of document.querySelectorAll('body *')) {
    const temTexto = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
    const caixa = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    if (!temTexto || !caixa.width || !caixa.height || s.visibility === 'hidden') continue;
    const cadeia = [];
    for (let n = el; n; n = n.parentElement) cadeia.unshift(n);
    let fundo = [255, 255, 255], imagem = false;
    for (const n of cadeia) {
      const cs = getComputedStyle(n);
      if (cs.backgroundImage !== 'none') imagem = true;
      fundo = sobre(rgba(cs.backgroundColor), fundo);
    }
    if (imagem) continue;
    const tam = parseFloat(s.fontSize);
    const grande = tam >= 24 || (tam >= 18.66 && Number(s.fontWeight) >= 700);
    const c = razao(sobre(rgba(s.color), fundo), fundo);
    if (c < (grande ? 3 : 4.5)) achados.push({ contraste: +c.toFixed(2), texto: el.textContent.trim().slice(0, 40),
      classe: el.getAttribute('class') || el.tagName.toLowerCase() });
  }
  console.table(achados);
  return `${achados.length} texto(s) abaixo do mínimo`;
})();
```

**Rolagem horizontal e quem está causando.** Ignora elementos dentro de carrosséis e contêineres com rolagem própria. Gavetas fechadas posicionadas fora da tela podem aparecer na lista: confira antes de mexer.

```js
(() => {
  const largura = document.documentElement.clientWidth;
  const fora = [...document.querySelectorAll('body *')].filter((el) => {
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.right <= largura + 1) return false;
    for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
      if (getComputedStyle(p).overflowX !== 'visible') return false;
    }
    return true;
  });
  console.log('página rola na horizontal:', document.documentElement.scrollWidth > largura);
  console.log(fora);
})();
```

**Alvos de toque menores que 44px.** Links dentro de parágrafo não entram. Um checkbox dentro de um label clicável conta pelo tamanho do label.

```js
(() => {
  const alvos = [...document.querySelectorAll('a[href], button, [role="button"], [role="tab"], input:not([type="hidden"]), select, textarea, summary, [tabindex]:not([tabindex="-1"])')]
    .filter((el) => {
      const r = el.getBoundingClientRect();
      if (!r.width || !r.height) return false;
      const noTexto = el.tagName === 'A' && getComputedStyle(el).display === 'inline' && el.closest('p, li');
      return !noTexto && (r.width < 44 || r.height < 44);
    })
    .map((el) => ({ alvo: (el.innerText || el.getAttribute('aria-label') || el.tagName).trim().slice(0, 30),
      largura: Math.round(el.getBoundingClientRect().width), altura: Math.round(el.getBoundingClientRect().height) }));
  console.table(alvos);
})();
```

**Fontes que carregaram de fato.** Se a família escolhida não está na lista, a tela está usando a fonte reserva.

```js
await document.fonts.ready;
[...new Set([...document.fonts].filter((f) => f.status === 'loaded').map((f) => `${f.family} ${f.weight}`))];
```

**Ancestral que tira o desfoque do vidro (backdrop root):** veja o snippet em `references/efeitos-e-movimento.md`, seção 4.
