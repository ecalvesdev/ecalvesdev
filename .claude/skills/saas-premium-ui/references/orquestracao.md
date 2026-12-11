# Orquestração: aplicar a direção num app grande

Leia este arquivo quando a direção visual já estiver escolhida (ver `references/redesign.md`) e precisar ser aplicada num codebase com muitas telas: React, Next, Vite, Vue, Svelte ou qualquer app com várias áreas (site público, área logada, painel de operação) e vários arquivos de estilo. Com poucas telas, siga a mesma ordem sozinho, sem dividir o trabalho.

**Por que orquestrar.** Num app grande, o redesign quebra de dois jeitos. O primeiro é a inconsistência: cada tela é refeita com uma interpretação um pouco diferente, e o produto termina com duas ou três linguagens convivendo. O segundo é a regressão: uma mudança feita para uma tela estraga outra que ninguém olhou. A ordem abaixo existe para evitar os dois, e funciona com ou sem subagentes. Ela vem de um redesign completo que deu certo, num guia de viagem com app do turista, site público, portal do parceiro e painel administrativo.

## Sumário
1. [As quatro fases](#1-as-quatro-fases)
2. [Fase 0: mapa do app](#2-fase-0-mapa-do-app)
3. [Fase 1: fundação (um agente só)](#3-fase-1-fundação-um-agente-só)
4. [Fase 2: telas em paralelo, por posse de arquivo](#4-fase-2-telas-em-paralelo-por-posse-de-arquivo)
5. [Namespacing: prefixo por área](#5-namespacing-prefixo-por-área)
6. [Fase 3: integração](#6-fase-3-integração)
7. [Fase 4: verificação](#7-fase-4-verificação)
8. [Prompts-modelo para subagentes](#8-prompts-modelo-para-subagentes)
9. [Sem subagentes](#9-sem-subagentes)
10. [Armadilhas comuns](#10-armadilhas-comuns)

---

## 1. As quatro fases

```
 Fase 0         Fase 1               Fase 2                       Fase 3          Fase 4
 Mapa     ──►   Fundação      ──►    Telas em paralelo     ──►    Integração ──►  Verificação
 (você)         (1 agente,           (1 agente por área,          (1 agente)      (1 agente
                sequencial)          cada um dono dos seus                         + a pessoa)
                                     arquivos)
                fontes, tokens,      público │ app │ operação     tipos, build,   fluxos por papel,
                base, shell/nav,     cada um no seu CSS de área   varredura de    390 e 1280,
                componentes base                                  restos          antes e depois
```

| Fase | Quem | Por que nessa ordem |
|---|---|---|
| 0. Mapa | Você | Só dá para dividir o trabalho depois de saber o que existe e quem usa o quê |
| 1. Fundação | Um agente | Tudo depende dela. Com dois agentes definindo tokens, nascem dois sistemas |
| 2. Telas | Um agente por área, em paralelo | As áreas são independentes quando cada agente só escreve nos próprios arquivos |
| 3. Integração | Um agente | Só quem vê tudo junto encontra colisão, resto de código antigo e inconsistência entre áreas |
| 4. Verificação | Um agente e a pessoa | O build passar não quer dizer que a tela funciona. É preciso percorrer os fluxos logado, em cada papel |

---

## 2. Fase 0: mapa do app

Antes de dividir o trabalho, monte uma tabela com o que existe. Leve de 10 a 20 minutos lendo rotas, páginas e imports de estilo:

| Área | Job da área | Telas (rotas) | Arquivos que a área usa | Prefixo |
|---|---|---|---|---|
| Público | Descobrir e comprar | `/`, `/cidade/:id`, `/busca`, `/checkout`, `/entrar` | `pages/public/*`, `styles/public.css` | `.pub-` |
| App logado | Usar o que comprou | `/app`, `/app/cupons`, `/app/mapa`, `/app/perfil` | `pages/app/*`, `styles/app.css` | `.app-` |
| Operação | Administrar e validar | `/admin/*`, `/parceiro/*` | `pages/admin/*`, `pages/partner/*`, `styles/ops.css` | `.ops-` |
| Compartilhado | (fundação) | — | `index.css`, `components/*` usados por 2 ou mais áreas | sem prefixo |

O que procurar enquanto monta o mapa:

- **Componentes compartilhados.** Tudo o que é usado por duas ou mais áreas pertence à fundação, e não a uma área. Se um agente de área mexer num componente compartilhado, quebra a área dos outros.
- **Onde o CSS mora hoje.** Se tudo está num `index.css` de 3 mil linhas, separar o CSS de cada área em arquivos próprios é a primeira tarefa da fundação (veja a [Fase 2](#4-fase-2-telas-em-paralelo-por-posse-de-arquivo)).
- **Papéis de usuário.** Visitante, cliente com compra, cliente sem compra, parceiro, admin. Cada papel vê telas e estados diferentes, e a verificação vai precisar de uma conta de teste para cada um.
- **Prints do antes.** Se ainda não existem, capture agora com `scripts/capturar.sh`, antes de qualquer agente começar.

---

## 3. Fase 1: fundação (um agente só)

A fundação é tudo o que mais de uma tela usa. Um agente só faz a fundação, e as telas esperam ela terminar. Se as telas começarem antes, cada agente inventa o próprio botão e o próprio tom de cinza.

**O que entra:**

1. **Fontes.** Carregue as novas (Google Fonts com `display=swap` no `index.html`, ou `next/font`) e **remova as antigas** do HTML, do CSS e do `tailwind.config`. Fonte antiga esquecida volta a aparecer em algum canto.
2. **Tokens.** Copie o `:root` da prancha escolhida, com os nomes do contrato de tokens (`references/direcoes-visuais.md`). Em Tailwind ou shadcn, mapeie no tema. No topo do arquivo, escreva o **vocabulário da direção** (6 a 10 linhas: tipografia, cor com papel, profundidade, escala, assinatura), porque é ele que os agentes de tela vão consultar.
3. **Aliases temporários.** Mapeie os nomes de token antigos para os novos (`--primary: var(--accent); --gray-500: var(--text-tertiary);`). Assim, as telas que ainda não foram refeitas não quebram durante a fase 2. Os aliases saem na integração.
4. **Base.** Aplique `assets/base.css` depois dos tokens (foco, seleção, scrollbar, números tabulares, reduced motion). Ele lê `--text-body`, então a escala de consumidor da direção sobrevive; confira o tamanho computado do corpo em 375px. Se a direção usar vidro, aplique `assets/vidro.css` com as utilidades `.glass*` nos painéis. Os seletores genéricos dele ficam comentados até um `grep` provar que, neste projeto, eles são o painel e não o invólucro (ver `references/efeitos-e-movimento.md`).
5. **Shell e navegação.** Topo, sidebar, barra de abas, folhas e o layout de cada "casca" (público, logado, operação). A navegação é o que o usuário vê em todas as telas: ela precisa ficar pronta e certa antes de tudo.
6. **Componentes base.** Botão, campo, select, chip, badge, linha de lista, cartão (se a direção usar), abas, modal, folha (bottom sheet), toast, estado vazio e skeleton. As receitas estão em `references/componentes.md`.
7. **Separação dos arquivos de área.** Crie `styles/public.css`, `styles/app.css`, `styles/ops.css` etc. (vazios ou com o CSS antigo de cada área movido para lá) e importe-os **depois** do global.

**Como a fundação termina:**

- O build passa.
- A tela principal da prancha está renderizada no app com o shell e os componentes novos, e o print bate com a prancha.
- Existe uma **nota de fundação** curta (no topo do CSS global ou em `design/fundacao.md`) com o vocabulário, a lista de componentes base com as classes de cada um, os prefixos de cada área e a regra "pedido para a fundação" (abaixo).

---

## 4. Fase 2: telas em paralelo, por posse de arquivo

A regra que torna o paralelo seguro: **cada agente é dono de um conjunto de arquivos, e só escreve neles.** Dois agentes editando o mesmo arquivo ao mesmo tempo fazem a última gravação apagar a anterior, sem aviso.

### Como dividir

- **Por área com job distinto** (público, app logado, operação, comunidade), e não por tipo de arquivo. A área já tem fronteira natural: telas, componentes próprios e CSS próprio.
- **Equilibre o tamanho.** Uma área enorme pode virar duas (por exemplo, "admin" e "portal do parceiro"), desde que os arquivos não se cruzem.
- **O que for compartilhado é da fundação**, mesmo que só uma área esteja sendo refeita agora.

### CSS de tela em arquivo próprio, importado depois do global

```ts
// main.tsx: a ordem dos imports é a ordem da cascata
import './index.css'          // fundação: tokens, base, shell, componentes base
import './styles/public.css'  // área pública (.pub-*)
import './styles/app.css'     // app logado (.app-*)
import './styles/ops.css'     // operação (.ops-*)
import './styles/vidro.css'   // camada de vidro: por último, vale sobre tudo
```

Cada arquivo de área começa com um cabeçalho que diz o que ele cobre, o prefixo e o que fica na fundação. Isso orienta o próximo agente e o próximo humano:

```css
/* ==========================================================================
   Área pública: home, cidade, busca, checkout, entrar.
   Tokens e componentes base em src/index.css (carregado antes).
   Prefixo .pub-* para não colidir com as outras áreas.
   ========================================================================== */
```

### Variações por stack

| Stack | Posse por | Atenção |
|---|---|---|
| CSS global + arquivos por área | Arquivo de CSS da área + páginas da área | Prefixo obrigatório (próxima seção) |
| CSS Modules / Vue `scoped` / Svelte | Componente | O escopo é automático, mas tokens e classes globais (`:global`) seguem as mesmas regras |
| Tailwind / shadcn | Componente da área | A fundação define o tema. Tela não usa valor arbitrário (`bg-[#0b2545]`, `text-[15px]`): se falta um valor, é pedido para a fundação |
| styled-components / CSS-in-JS | Componente | Tema único, criado pela fundação. Nada de cor literal no componente |

### "Pedido para a fundação"

Se o agente de tela precisar de um token novo, de uma variação de componente base ou de mudar algo compartilhado, **ele não edita a fundação.** Ele faz uma destas duas coisas:

- cria localmente, com o prefixo da área, e lista no relatório final como "candidato a promover para a fundação"; ou
- registra o pedido no relatório ("preciso de um botão `sm` de 36 px"), e a integração resolve.

Isso parece burocracia, mas evita o caso mais caro: um agente "melhora" o botão base para a área dele e muda o botão de todas as outras.

---

## 5. Namespacing: prefixo por área

Num CSS global, toda classe vale para o app inteiro. Dois agentes que criam `.card-title` em arquivos diferentes não sabem um do outro, e quem for importado por último vence nas duas áreas.

**As regras:**

1. **Classe nova de área leva o prefixo da área:** `.pub-hero`, `.app-coupon`, `.ops-table`. Classe sem prefixo é da fundação.
2. **Procure o nome antes de criar** uma classe nova:
   ```bash
   grep -rn "\.stat-value\b" src/
   ```
   Se já existe, use a existente (se for a mesma coisa) ou escolha outro nome. Não redefina.
3. **Não reestilize classe da fundação no arquivo de área** sem escopo. `.field { … }` em `public.css` muda o campo do painel admin também. Se a área precisa de um campo diferente, use `.pub-form .field { … }` ou uma classe própria.
4. **Nomes genéricos são os que mais colidem:** `.card`, `.title`, `.header`, `.badge`, `.item`, `.active`, `.hero`, `.grid`, `.container`, `.stat`, `.value`, `.label`. Use-os só na fundação, e com cuidado.

**Uma regressão real.** Durante um redesign, um agente criou uma classe nova `.stat-value { color: var(--ink) }` para os números de uma tela. Já existia uma classe com o mesmo nome, usada em preços sobre um painel azul-marinho. A nova regra, importada depois, pintou esses preços de marinho sobre marinho, e eles ficaram **invisíveis em produção**. O build passou, a tela que o agente estava refazendo ficou perfeita, e a quebra estava numa tela que ninguém abriu. Um `grep` de cinco segundos teria evitado isso, e a verificação de contraste nas telas antigas teria pegado o problema antes do deploy.

---

## 6. Fase 3: integração

Um agente só, com acesso a tudo, depois que todas as áreas terminaram. O trabalho é juntar, limpar e garantir que o produto parece um só.

### Tipos e build

```bash
npx tsc --noEmit          # ou o typecheck do projeto
npm run build             # o build de produção pega o que o servidor de dev deixa passar
npm run lint              # se o projeto tiver
```

### Varredura de restos

Rode na raiz do app. Os comandos funcionam no macOS e no Linux. Troque os nomes de fonte e os caminhos pelos do projeto.

```bash
# 1. Fontes antigas (nenhuma ocorrência deve sobrar)
grep -rniE "nome-da-fonte-antiga|outra-fonte-antiga" src index.html \
  --include='*.css' --include='*.ts' --include='*.tsx' --include='*.html'

# 2. Hex soltos fora do arquivo de tokens (cada um vira token ou é justificado)
grep -rnoE "#[0-9a-fA-F]{3,8}\b" src --include='*.css' --include='*.tsx' | grep -v "^src/index.css"

# 3. Classes usadas no JSX que não existem em nenhum CSS
#    (algumas são só ganchos sem estilo; olhe uma por uma)
grep -rhoE 'className="[^"]+"' src --include='*.tsx' \
  | sed -E 's/className="([^"]+)"/\1/' | tr ' ' '\n' | sort -u \
  | while read -r c; do
      [ -n "$c" ] && ! grep -rqE "\.${c}([^a-zA-Z0-9_-]|$)" src --include='*.css' && echo "$c"
    done

# 4. Seletores de classe definidos em mais de um arquivo
#    (intencional: camada de vidro, ajuste com escopo; colisão: mesmo nome, outro propósito)
for f in src/index.css src/styles/*.css; do
  grep -oE '^\.[a-zA-Z][a-zA-Z0-9_-]*' "$f" | sort -u | sed "s|\$| $f|"
done | awk '{n[$1]++; f[$1]=f[$1]" "$2} END {for (k in n) if (n[k]>1) print k":"f[k]}' | sort

# 5. Aliases temporários ainda em uso (troque pelo token novo e apague o alias)
grep -rnE "var\(--(primary|gray-[0-9]+|brand)\)" src
```

O item 3 não enxerga classes montadas em template string (``className={`a ${b}`}``) nem as feitas com `clsx`/`cn`. Para essas, procure pelo prefixo da área. No item 4, cada linha pede uma decisão: se é a mesma coisa refinada com escopo, tudo bem; se é o mesmo nome com outro propósito (o caso do `.stat-value`), renomeie com prefixo.

### Consistência entre áreas

- O mesmo componente tem a mesma cara em todas as áreas: altura do botão, raio, estado de foco.
- Os termos se repetem: "Entrar" e "Fazer login" não podem conviver, nem "Cupom" e "Voucher".
- Navegação e casca: quem está logado vê as mesmas abas em todas as páginas, inclusive nas públicas (ver `references/arquitetura-e-navegacao.md`).
- Candidatos a promover: os componentes que duas áreas criaram parecidos viram um só, na fundação.
- Aliases removidos, CSS morto apagado e nenhum `!important` novo sem motivo escrito do lado.

---

## 7. Fase 4: verificação

O protocolo completo está em `references/verificacao.md`. O mínimo, num app orquestrado:

- **Uma conta de teste por papel** (visitante, cliente com compra, cliente sem compra, parceiro, admin) e percorrer os fluxos principais de cada uma. Os prints logados saem com `scripts/capturar.sh <url> -S .auth/<papel>.json`, depois de salvar cada sessão com um login à mão (`references/verificacao.md`, passo 6).
- **Em 390 e em 1280+ px**, todas as telas da prancha e as telas mais usadas de cada área.
- **Contraste nas telas antigas,** e não só nas novas. A regressão do `.stat-value` estava numa tela que ninguém refez.
- **Console sem erros** e sem fonte antiga carregando (aba Network).
- **Antes e depois lado a lado** (`scripts/capturar.sh comparar …`) para o teste do leigo de `references/redesign.md`.
- **Screenshot no navegador real** quando houver vidro ou animação: painéis embutidos às vezes não renderizam `backdrop-filter` e congelam animações.

---

## 8. Prompts-modelo para subagentes

Prompts curtos, com tudo o que o agente precisa e nada que ele precise adivinhar. Troque o que está entre `< >`.

### Fundação

```
Você vai montar a fundação visual do app em <caminho do app>, aplicando a direção
"<nome>" (prancha: <caminho>/direcao-<x>.html; print: <caminho>.png).

Faça, nesta ordem: fontes novas (remova <fontes antigas> de todo o projeto), tokens do
:root da prancha em <src/index.css> com o vocabulário da direção no topo, aliases
temporários dos tokens antigos (<lista>), assets/base.css, shell e navegação
(<casca pública, logada, operação>), componentes base (<lista>), e crie
<styles/public.css, styles/app.css, styles/ops.css> importados depois do global.

Não refaça telas de área. Termine com: build passando, a tela <principal> igual à
prancha em 390 e 1280 (prints em <pasta>), e uma nota curta com vocabulário,
componentes base e suas classes, e prefixos por área.
```

### Tela (um por área)

```
Você é dono da área <nome> do app em <caminho>. Arquivos que você pode editar:
<lista de páginas e componentes da área> e <styles/area.css>. Não edite nenhum outro
arquivo; outros agentes estão trabalhando em paralelo.

Referência fiel: <prancha.html> e <print.png>. Leia o vocabulário da direção no topo de
<src/index.css> e use só os tokens e componentes base de lá. Classe nova leva o
prefixo <.pub-> e, antes de criar qualquer classe, procure o nome com grep em src/.
Precisou de token ou componente base novo? Crie localmente com prefixo e liste no
relatório como pedido para a fundação.

Telas: <lista de rotas>. Inclua os estados vazio, carregando, erro e sem permissão.
Termine com: typecheck passando, prints de cada tela em 390 e 1280 (<pasta>), e um
relatório com o que mudou, o que difere da prancha e por quê, e os pedidos para a fundação.
```

### Integração

```
As áreas <lista> foram refeitas em paralelo sobre a fundação de <src/index.css>.
Junte tudo em <caminho do app>: rode typecheck e build; faça a varredura de restos
(fontes <antigas>, hex soltos fora de <src/index.css>, classes usadas que não existem,
seletores definidos em mais de um arquivo, aliases <lista>); resolva colisões com
prefixo; promova para a fundação os componentes repetidos entre áreas; atenda os
pedidos para a fundação dos relatórios; remova aliases e CSS morto. Não mude a
direção visual. Termine com o build passando e a lista do que foi corrigido.
```

### Verificação

```
Verifique o app em <URL local> depois do redesign. Contas de teste: <papel: login,
de onde vêm as credenciais (arquivo de seed/fixture)>. Para cada papel, percorra
<fluxos> em 390 e 1280 px, capture as telas com scripts/capturar.sh (logadas com
-S <arquivo de sessão do papel>; se faltar a sessão, peça à pessoa que faça o login
com "scripts/capturar.sh sessao") e compare com os prints do antes em <pasta>
(scripts/capturar.sh comparar). Confira contraste
nas telas que não foram redesenhadas, erros no console e fonte antiga na rede.
Não corrija nada: devolva uma lista de problemas com tela, papel, tamanho, print e
gravidade (quebra uso / parece errado / acabamento).
```

A verificação devolve uma lista em vez de corrigir por um motivo: quem corrige precisa saber de quem é o arquivo. A correção volta para o dono da área, ou para a fundação.

---

## 9. Sem subagentes

A ordem vale do mesmo jeito. Ela não existe por causa do paralelo, e sim por causa das dependências:

1. Mapa, prints do antes.
2. Fundação inteira, com o build passando e a tela principal igual à prancha. **Faça um commit.**
3. Uma área de cada vez, mantendo a disciplina de arquivos: o CSS da área no arquivo da área, com prefixo e com `grep` antes de criar classe. Ao terminar cada área, rode a varredura de restos e **faça um commit.**
4. Integração e verificação no final, como se fossem de outra pessoa: com o mesmo checklist e as mesmas contas de teste.

Fazer sozinho tem uma armadilha: ao chegar na terceira área, a tentação é "ajustar rapidinho" o botão base. Trate a fundação como se fosse de outro agente e registre o pedido, mesmo que seja para você mesmo.

---

## 10. Armadilhas comuns

| Armadilha | O que acontece | Como evitar |
|---|---|---|
| Começar as telas antes da fundação | Cada área inventa os próprios cinzas e botões | Fundação termina, com o build passando, antes de qualquer tela |
| Dois agentes no mesmo arquivo | A última gravação apaga a outra, sem erro | Posse de arquivo explícita no prompt |
| Classe genérica nova | Colide com uma homônima em outra área (o `.stat-value`) | Prefixo de área e `grep` antes de criar |
| Reestilizar classe da fundação no arquivo de área | Muda o componente em todo o app | Escopo (`.pub-form .field`) ou classe própria |
| Valor arbitrário no Tailwind | Hex e tamanhos soltos que fogem do sistema | Pedido para a fundação |
| Fonte antiga esquecida | Aparece num modal, num e-mail ou no PDF | `grep` na integração e conferir a aba Network |
| Confiar no servidor de dev | Erro de tipo ou import quebrado só aparece no build | `tsc --noEmit` e `npm run build` na integração |
| Verificar só o que mudou | Regressão em tela antiga passa batido | Contraste e prints também das telas que ninguém refez |
| Verificar só deslogado | As telas logadas, que são o produto, ficam sem olhar | Uma conta de teste por papel |
| "Melhorar" a direção durante a aplicação | Cada área se afasta um pouco da prancha | A prancha é a especificação, e a diferença vai para o relatório |
