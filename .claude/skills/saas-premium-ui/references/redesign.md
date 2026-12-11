# Redesign: mudar de verdade sem perder o que é do dono

Leia este arquivo quando o usuário trouxer um produto que já existe (código, URL ou print) e pedir para "melhorar o design", "deixar premium", "mudar o visual", "fazer um redesign", ou disser que está "feio", "com cara de template" ou "com cara de IA". Para um ajuste pontual ("arruma o espaçamento dessa tabela", "troca a cor do botão") ou quando já existe um design system aprovado para aplicar, pule as direções e vá direto à [aplicação](#8-aplicar-a-direção-escolhida).

**Por que este processo existe.** O redesign feito com cautela demais é o modo de falha mais comum. O agente preserva a fonte, a navegação, os cartões e os botões, e só reorganiza blocos: muda a ordem das seções, troca quatro cartões por uma faixa, ajusta o respiro. Essas mudanças melhoram a hierarquia de verdade, mas um leigo não vê nenhuma delas. Num caso real (um guia de viagem para turistas, usado no celular), três rodadas de "melhorar o design" terminaram com o dono dizendo "basicamente não mudou nada". O que destravou o projeto foram quatro passos: descobrir o que era realmente intocável, mostrar três direções radicalmente diferentes como protótipos, deixar o dono escolher pela imagem e aplicar a escolhida tendo o protótipo como referência fiel. A escolha levou poucos minutos.

## Sumário
1. [O fluxo em uma tabela](#1-o-fluxo-em-uma-tabela)
2. [O contrato do redesign](#2-o-contrato-do-redesign)
3. [Sinais de que o redesign está tímido](#3-sinais-de-que-o-redesign-está-tímido)
4. [Montar 2 ou 3 direções radicalmente diferentes](#4-montar-2-ou-3-direções-radicalmente-diferentes)
5. [Prototipar rápido, em HTML de alta fidelidade](#5-prototipar-rápido-em-html-de-alta-fidelidade)
6. [Apresentar: prints, uma recomendação e uma pergunta](#6-apresentar-prints-uma-recomendação-e-uma-pergunta)
7. [Quando pedem mistura ou recusam todas](#7-quando-pedem-mistura-ou-recusam-todas)
8. [Aplicar a direção escolhida](#8-aplicar-a-direção-escolhida)
9. [O teste do leigo](#9-o-teste-do-leigo)
10. [Ordem de aplicação (resumo)](#10-ordem-de-aplicação-resumo)
11. [Como entregar](#11-como-entregar)

---

## 1. O fluxo em uma tabela

| Etapa | O que sai dela | Por que existe |
|---|---|---|
| 1. Contrato | 5 linhas: o que é intocável, o que é negociável e o que o dono quer sentir | Evita preservar demais (redesign tímido) e de menos (perder a marca ou quebrar função) |
| 2. Prints do "antes" | Capturas das telas principais em 390 e 1280 px, deslogado e logado | Sem o "antes" não existe teste do leigo, e ele some no primeiro commit |
| 3. Arquitetura | Mapa de áreas (job, telas, abas) | A prancha desenha as abas e áreas propostas: elas precisam existir antes |
| 4. Direções | 2 ou 3 pranchas HTML com o conteúdo real | Gosto se decide com imagem. Texto ("serifa elegante, muito branco") cada um imagina de um jeito |
| 5. Escolha | Uma direção, ou uma mistura já prototipada | Uma decisão por vez, a mais cara primeiro |
| 6. Aplicação | Fundação, depois telas, depois estados | O protótipo vira especificação, e não inspiração |
| 7. Teste do leigo | Antes e depois lado a lado | Prova que mudou, para você e para o dono |
| 8. Verificação | Fluxos percorridos, papéis de usuário, contraste | Redesign que quebra função não vale nada. Ver `references/verificacao.md` |

Faça a auditoria de arquitetura antes das direções (`references/arquitetura-e-navegacao.md`), porque cada prancha já mostra as abas e as áreas propostas. Se a estrutura do produto mudar (áreas que se confundem, navegação diferente entre partes do app, página pública sem estado logado), ela vira uma **segunda decisão, separada**, com esboço próprio. Pergunte primeiro a direção visual, que o dono decide em segundos olhando e que destrava o resto, e depois o mapa de áreas. A exceção é a queixa principal ser de estrutura ("tá confuso", "não acho o que comprei"): aí o mapa vem primeiro. Misturar "qual visual?" com "quais áreas?" na mesma pergunta trava quem não é designer.

---

## 2. O contrato do redesign

O redesign falha de dois jeitos opostos: preservando demais (fica tímido) ou preservando de menos (a pessoa não reconhece mais a própria marca, ou alguma função some). O contrato traça essa linha antes do primeiro pixel. Na prática, quase sempre sobra muito menos coisa intocável do que o agente supõe.

### O que costuma ser intocável e o que é negociável

| Elemento | Costuma ser | Como tratar |
|---|---|---|
| Logo e símbolo | Intocável | Use como está. O jeito de aplicar pode mudar: tamanho, posição, versão monocromática, wordmark em outra fonte se o dono topar |
| Tons das cores da marca | Intocável no matiz | Ajuste a luminosidade para passar contraste (um azul 4% mais escuro para o branco sobre ele chegar a AA). **O papel de cada cor pode mudar**: o marinho que pintava a sidebar inteira pode virar só a cor do texto |
| Fonte do manual | Negociável | Se ela for genérica ou ruim em tela, proponha outra em pelo menos uma direção (veja abaixo) |
| Layout, navegação, superfícies, componentes, ícones, raios, sombras | Negociável | É aqui que o redesign acontece |
| Funcionalidades, dados, rotas, regras de negócio, textos legais, fluxo de pagamento | Intocável | Redesign não reescreve o produto. Se um fluxo precisar mudar, isso vira proposta separada |
| Conteúdo (textos, fotos, nomes) | Negociável na forma | Microcopy pode melhorar e fotos podem ganhar outro corte, mas o que o produto oferece continua igual |

**Sobre a fonte "da marca".** É a mudança que o leigo percebe mais rápido, porque está em todas as telas ao mesmo tempo. Quando o manual traz uma fonte genérica (a padrão do sistema, Poppins, Montserrat ou Open Sans escolhidas como "personalidade", grotescas sem bom desenho em tamanhos pequenos), mantê-la por respeito ao manual garante que o resultado vai parecer o de antes. Proponha uma alternativa em pelo menos uma direção e deixe o dono ver a diferença. No caso real, o dono disse depois: "principalmente trocar essa fonte, que tá horrível". Ele só não tinha falado antes porque ninguém perguntou. O catálogo de pares de fontes está em `references/direcoes-visuais.md`.

### As perguntas

Faça todas numa mensagem curta, em linguagem de leigo e já com a resposta padrão sugerida. Assim, a pessoa só confirma ou corrige:

1. **"O que da identidade atual não pode mudar de jeito nenhum?** Normalmente é o logo e as cores. A fonte, o layout e o estilo de botões e cartões podem mudar?"
2. **"Tem alguma coisa no visual de hoje de que você não gosta?"** Esta pergunta revela o que incomoda e ninguém tinha dito ("essa fonte", "esse azul pesado do menu", "parece sistema de banco").
3. **"Como você quer que a pessoa se sinta usando? Escolha 2 ou 3 palavras."** Ofereça exemplos: confiável, leve, sofisticado, rápido, acolhedor, técnico, divertido.
4. **"Tem um app ou site que você acha bonito, de qualquer área? E um com que você não quer parecer?"** A anti-referência vale tanto quanto a referência.
5. **"Quem usa, e onde?"** Pergunte só se o código não deixar claro. Celular na rua e computador no escritório levam a escolhas opostas (ver `references/produto-consumidor.md`).

Se a pessoa não responder ou disser "faz aí", assuma o padrão: **intocáveis são o logo, o matiz das cores e todas as funcionalidades; o resto é negociável.** Declare essa suposição em uma linha e siga em frente. Esperar a resposta trava o trabalho, e as próprias direções acabam funcionando como pergunta.

### Registre o contrato

Escreva o contrato em 5 linhas no topo da conversa ou num `design/contrato.md`. Ele guia as direções, a aplicação e os subagentes, se houver:

```
Contrato do redesign
Intocável: logo e símbolo · tons de marinho, azul e amarelo (luminosidade ajustável) · todas as rotas e funções
Negociável: fonte (a atual é genérica) · navegação · superfícies · componentes · ícones · raios
Sentir: confiável, leve, "de férias"
Referência: app de hospedagem que separa Descobrir / Viagens / Perfil · Anti-referência: painel de banco
Uso: celular, na rua, no sol, com pressa
```

---

## 3. Sinais de que o redesign está tímido

Pare e revise se você notar dois ou mais destes sinais:

- A fonte é a mesma de antes.
- A navegação está no mesmo lugar e com a mesma cara: a mesma sidebar colorida, o mesmo header.
- As superfícies são as mesmas. Quem era cartão branco com sombra continua cartão branco com sombra.
- Botões e campos têm a mesma forma: a mesma pílula, o mesmo raio, o mesmo preenchimento.
- O diff de CSS mexe principalmente em `margin`, `padding`, `gap`, `order` e em 1 ou 2 px de `font-size`.
- O seu resumo fala de "hierarquia", "respiro", "alinhamento" e "ritmo", e nunca de "fonte", "navegação", "superfície" ou "foto".
- Com o antes e o depois abertos em abas, você precisa procurar a diferença.

**Por que isso acontece e por que importa.** Melhorar a hierarquia é trabalho real, mas o olho de quem não é designer registra outras coisas primeiro. Quando o pedido é "mudar o visual", entregar só hierarquia parece, para o dono, que nada foi feito. E ele vai pedir de novo.

| O leigo percebe em 3 segundos | Só o designer percebe |
|---|---|
| A família da fonte e o tamanho dos títulos | Tracking, peso 500 contra 600 |
| A cor dos grandes blocos (sidebar, header, fundo) | O tom exato do cinza |
| A forma da navegação (barra lateral, abas embaixo, topo) | O espaço entre os itens do menu |
| Como o conteúdo se agrupa (cartões com sombra, linhas finas, foto sangrada, painel tingido) | Raio de 8 contra 10 px |
| Presença e tamanho das fotos | Alinhamento de linha de base |
| A densidade geral (lotado ou arejado) | 4 px a mais de padding |

Um redesign muda **pelo menos três itens da coluna da esquerda**, e a fonte quase sempre é um deles. A coluna da direita continua importando: é ela que separa o premium do apenas diferente. Mas ela vem depois.

---

## 4. Montar 2 ou 3 direções radicalmente diferentes

**Quantas.** Três é o ideal, duas é o mínimo, e quatro ou mais confundem. Com três, a pessoa compara extremos e consegue dizer "a do meio, mas…".

**Por que radicalmente diferentes.** Se as direções forem parecidas, a escolha não ensina nada: a pessoa escolhe "a mais próxima do que já tem" e você volta ao redesign tímido. Diferentes quer dizer que elas divergem nos eixos que o leigo enxerga, e não em detalhes.

### O cartão de cada direção

| Campo | O que definir | Exemplo |
|---|---|---|
| Nome | Uma palavra fácil de lembrar e de falar | Maré, Precisão, Brisa |
| Conceito | Uma frase que diga o que conduz a tela | "A paisagem conduz e a tipografia faz o resto" |
| Par de fontes | **Diferente em cada direção**, de preferência de categorias diferentes | Serifa editorial + sans · grotesca técnica + mono · sans calorosa com peso alto |
| Superfície | Como o conteúdo se agrupa | Linhas finas sem sombra · cartões com borda fina · superfícies tingidas com raios generosos |
| Navegação | Posição e forma, no celular e no desktop | Abas embaixo e menu no topo no desktop · sidebar clara de 240 px · topo com pílula ativa |
| Papel da cor | Os mesmos tons do contrato, com papéis diferentes | Accent só na ação · accent como fundo de seções · cor de marca só no texto |
| Papel da imagem | Quanto espaço a foto ganha | Protagonista e sangrada · contida em moldura · substituída por dados |
| Objeto-assinatura | O componente que só esse produto tem, desenhado de um jeito memorável | Cupom como bilhete de embarque · fatura como recibo · lead como ficha |

### Exemplo: as três direções do guia de viagem

| Eixo | A · Maré (editorial) | B · Precisão (ferramenta) | C · Brisa (consumidor caloroso) |
|---|---|---|---|
| Conceito | A paisagem conduz e a tipografia faz o resto | Nítido e calmo, para usar com pressa | Leve como um dia de praia, preciso como um ingresso |
| Fontes | Instrument Serif + Inter Tight | Geist + Geist Mono | Plus Jakarta Sans (800 nos títulos) |
| Superfície | Linhas finas, muito branco | Bordas finas, cartões discretos | Fundos em tom gelo, raios de 16 a 20 px |
| Navegação no desktop | Topo com sublinhado no ativo | Sidebar clara de 240 px | Topo com pílula no ativo |
| Imagem | Foto grande e sangrada | Foto contida no cartão | Fotos em mosaico arredondado |
| Assinatura | Cupom como bilhete de embarque | Código em mono, QR seco | Cupom amarelo com picote |

O dono escolheu a A na hora. As outras duas não foram desperdício: foram elas que deixaram claro o que a A era.

### Teste de divergência

Cubra os nomes das pranchas. Se você não souber qual é qual em um segundo, elas não são diferentes o bastante. Cada par de direções precisa divergir em pelo menos 4 dos 7 eixos do cartão, e **sempre na fonte**.

### Como escolher as três

- **Varie no eixo que importa para a decisão:** sóbrio ↔ expressivo, denso ↔ arejado, frio ↔ quente, técnico ↔ editorial. Uma combinação que funciona bem para começar é uma direção "convenção bem feita" (a linguagem esperada da categoria, executada no nível de Linear ou Stripe), uma "editorial ou expressiva" e uma "calorosa ou de consumidor".
- **Nenhuma delas é "o app atual arrumado".** Essa já é a versão tímida, e foi ela que falhou.
- **O contrato vale para todas.** O logo e os tons aparecem nas três, para que a comparação seja sobre linguagem, e não sobre marca.
- **Use o que já existe.** `references/direcoes-visuais.md` tem as direções de produto (Obsidian, Graphite, Porcelain, Ledger, Aurora), as de consumidor e o catálogo de pares de fontes. Para B2C no celular, leia também `references/produto-consumidor.md`.

---

## 5. Prototipar rápido, em HTML de alta fidelidade

**Por que HTML, e não descrição nem Figma.** O agente já escreve HTML e CSS. O protótipo sai com fontes reais e conteúdo real, renderizado no navegador de verdade, e os tokens do `:root` viram a fundação do app sem nenhuma tradução. Uma descrição em texto não serve para decidir gosto: "serifa elegante com muito branco" quer dizer uma coisa diferente para cada pessoa.

### Passo a passo

1. **Copie o modelo.** Duplique `assets/prancha-direcoes.html` em `design/direcoes/direcao-a.html`, `direcao-b.html` e `direcao-c.html`, numa pasta do projeto fora de `src/`. O modelo já vem com o cabeçalho da prancha (nome, conceito, fontes, paleta com papéis, linguagem), 3 celulares de 390 × 844 e 1 desktop de 1280 × 800, e marca com `TROQUE` tudo o que deve mudar. Os tokens do `:root` já usam os nomes do contrato da skill: troque os valores e mantenha os nomes, para o bloco ir direto para o app depois.
2. **Escolha as telas, as mesmas em todas as direções:** (1) a tela de entrada, (2) a tela mais usada, (3) o objeto-assinatura e (4) a tela principal no desktop. Se o produto é uma ferramenta B2B usada no computador, inverta: 2 desktops e 1 celular. O modelo explica como fazer isso.
3. **Use conteúdo real.** Leia o seed, o banco, as fixtures e os textos do projeto: nomes reais, preços reais, datas reais. As fotos devem ser do próprio produto ou, se não houver, de bancos de licença livre (Wikimedia Commons, Unsplash) que combinem com o assunto. Isso importa porque lorem e placeholders deixam todas as direções igualmente "falsas", e o dono julga melhor quando vê o que é dele. Os gradientes do modelo existem só para a estrutura aparecer: troque por fotos antes de mostrar.
4. **Monte tokens completos no `:root`:** cores com papel, fontes, raios, espaço e movimento, sem nenhum hex solto nos componentes. O `:root` da direção escolhida vai ser copiado para o app.
5. **Busque fidelidade suficiente para a pessoa se imaginar usando:** barra de status, barra de abas, um chip selecionado, uma aba ativa, números com `tabular-nums`. Interatividade não é necessária. Limite o esforço a uma prancha por direção, com as 4 telas. Ela não pode virar um projeto.
6. **Com subagentes, faça uma direção por agente, em paralelo,** todos com o mesmo briefing (contrato, conteúdo, lista de telas) e cartões de direção diferentes. Sem subagentes, faça uma de cada vez, com o mesmo briefing.
7. **Capture e confira.** Rode:
   ```bash
   scripts/capturar.sh design/direcoes/direcao-a.html -s desktop -a 3000
   ```
   Abra o PNG e olhe antes de mostrar a alguém. A fonte carregou? Se o texto parece Times ou Arial, não carregou. As fotos apareceram? Algo ficou cortado? O texto sobre foto tem véu suficiente? Corrija e capture de novo.

A prancha tem `min-width: 1376px` de propósito: ela é uma prancha de apresentação, e não uma página responsiva.

---

## 6. Apresentar: prints, uma recomendação e uma pergunta

Quem não é designer decide rápido quando vê imagens e trava diante de listas de tokens. Mostre as três pranchas, descreva cada uma com uma frase de sensação, recomende uma e faça uma única pergunta:

```
Fiz 3 direções para o novo visual, todas com o seu logo e as suas cores.

A · Maré: editorial e fotográfica. Fotos grandes, títulos com serifa, muito branco.   [print]
B · Precisão: nítida e técnica, como uma ferramenta. Tudo alinhado, números em destaque.   [print]
C · Brisa: leve e calorosa. Cantos arredondados, fundos em tom gelo, cupons em amarelo.   [print]

Minha recomendação é a A. Quem usa está na rua, com pressa e no sol: a foto grande vende
o lugar, e o título grande se lê de relance.

Qual dessas tem mais a cara do seu produto? Pode ser algo como "a A, mas com o cupom da C".
```

- **Mostre as imagens.** Se o ambiente permitir anexar ou publicar, mostre os PNGs. Se não, passe os caminhos e abra no navegador.
- **Ligue a recomendação ao usuário e ao contexto,** e não ao gosto. "Porque quem usa está no sol" convence; "porque é a mais bonita" não.
- **Faça uma pergunta só.** Decisões de estrutura (áreas, navegação, abas) vão em outra mensagem, depois desta. A exceção, de novo, é quando a queixa principal do dono é de estrutura: aí o mapa de áreas foi a primeira pergunta, e esta é a segunda.

---

## 7. Quando pedem mistura ou recusam todas

### "Gostei da A, mas com a fonte da B"

Pedir mistura é legítimo e acontece muito. Faça assim:

1. **Identifique os eixos misturados:** fonte, superfície, navegação, papel da cor, imagem ou assinatura.
2. **Veja se o resultado ainda cabe em uma frase de conceito.** Misturas em eixos independentes (a fonte de uma com a navegação de outra) costumam funcionar. Misturas no mesmo eixo (metade linhas finas, metade cartões com sombra) viram colcha de retalhos.
3. **Prototipe a mistura antes de codar.** É rápido: copie a direção-base e troque só o eixo pedido. Peças que ficam bonitas separadas podem brigar juntas. Um título com serifa sobre uma grade técnica em mono, por exemplo, pode parecer um jornal dentro de uma planilha.
4. **Se a mistura não funcionar,** diga isso em uma linha, mostre o print e ofereça a alternativa coerente mais próxima.

"Um pouco de cada" se trata do mesmo jeito: a direção de que a pessoa mais gostou vira a base, e você lista um ou dois elementos das outras e prototipa.

### Recusou as três

A recusa também é informação. Pergunte o que incomodou em cada uma ("o que te incomodou na A? E na C?"). As respostas costumam apontar um eixo: escura demais, séria demais, infantil, parecida com um concorrente. Faça duas direções novas mais longe nesse eixo. Não volte para o app atual arrumado: essa versão já foi recusada antes de existir.

---

## 8. Aplicar a direção escolhida

A prancha escolhida é a especificação. Daqui em diante o trabalho é traduzir, e não reinterpretar. Pequenos "melhoramentos" feitos durante a aplicação somam até virar outra direção, e o dono não reconhece o que aprovou.

1. **Congele a referência.** Guarde a prancha e o PNG em `design/direcoes/`. Escreva o **vocabulário da direção** em 6 a 10 linhas, no topo do CSS global. Toda tela que não está na prancha, e todo subagente, consulta essas regras. Exemplo:
   ```css
   /* Direção "Maré": editorial e fotográfica.
      Tipografia  serifa de display (cidades, títulos, números de destaque) + sans de interface.
      Cor         marinho = texto · azul = ação primária e item ativo · amarelo = só desconto.
      Profundidade linhas finas (1px a 10%) no lugar de sombra. Sombra só em camada flutuante.
      Escala      4px. Corpo de 16px, metadados de 13 a 14px no celular.
      Assinatura  cupom como bilhete: papel gelo, picote, código em destaque. */
   ```
2. **Faça a fundação primeiro:** carregue as fontes novas e remova as antigas, copie o `:root` da prancha como está (os nomes já seguem o contrato de tokens de `references/direcoes-visuais.md`), aplique `assets/base.css` por cima (ele lê `--text-body` e mantém o corpo de 16px do consumidor) e depois o shell, a navegação e os componentes base (botão, campo, chip, linha de lista, badge, modal, folha, toast, estado vazio). Num projeto existente, crie **aliases temporários** dos tokens antigos para os novos (`--primary: var(--accent);`). Assim, as telas ainda não refeitas continuam funcionando, e os aliases saem no final.
3. **Refaça as telas por ordem de impacto.** Comece pelas telas que estão na prancha e compare cada uma, lado a lado, com o PNG até as duas ficarem indistinguíveis. Depois siga para o resto, em ordem de frequência de uso. Para uma tela que não está na prancha, pergunte qual elemento da prancha é o parente mais próximo dela. Uma lista de pedidos usa a mesma linha do cardápio. Um formulário usa os mesmos campos da busca.
4. **Desenhe os estados:** vazio, carregando, erro, sem permissão, deslogado e logado (`references/ux-saas.md`).
5. **Faça a varredura de consistência:** o mesmo componente com a mesma cara em todas as áreas, nenhum vestígio da fonte antiga e nenhum hex fora dos tokens.

**Se o app é grande** (muitas telas, vários arquivos de CSS, áreas distintas como público, logado e administração), leia `references/orquestracao.md`. Ali está como dividir o trabalho em fundação, telas em paralelo por posse de arquivo, integração e verificação.

**Quando o protótipo não cabe na realidade** (o campo não existe, o texto real é três vezes maior, o dado não está disponível), adapte mantendo o vocabulário e avise na entrega: "no protótipo era X; no app ficou Y porque Z".

**Confira a fidelidade.** Para cada tela da prancha, capture o app em 390 e em 1280 px e ponha ao lado do quadro correspondente. Diferenças de fonte, de ordem dos blocos ou de cor são defeito, e não variação aceitável.

---

## 9. O teste do leigo

**A regra:** ponha os prints do antes e do depois lado a lado, com a mesma tela, o mesmo estado e o mesmo tamanho. **Se um não designer, olhando por 3 segundos, não perceber a mudança, o que você fez não é redesign.** Volte para a tipografia, as superfícies e a navegação, e não para o espaçamento.

### Como fazer

1. **Capture o "antes" antes de tocar em qualquer coisa.** É fácil esquecer, e depois do primeiro commit ele some. Se você já mexeu, use `git stash` ou outra branch para voltar e capturar. Capture as 3 a 5 telas mais usadas, em 390 e em 1280 px, e nos estados deslogado e logado quando o produto tiver os dois:
   ```bash
   scripts/capturar.sh http://localhost:5173/ -o prints/antes-inicio
   # telas logadas: salve a sessão de cada papel uma vez (login à mão) e capture com -S
   scripts/capturar.sh sessao http://localhost:5173/entrar .auth/cliente.json
   scripts/capturar.sh http://localhost:5173/meus-pedidos -S .auth/cliente.json -o prints/antes-pedidos
   ```
2. **Capture o "depois"** com o mesmo comando, trocando o prefixo para `prints/depois-inicio`.
3. **Monte as duas imagens lado a lado:**
   ```bash
   scripts/capturar.sh comparar prints/antes-inicio-mobile.png prints/depois-inicio-mobile.png
   ```
4. **Olhe por 3 segundos,** literalmente, e responda: mudou a fonte? Mudou a navegação? Mudou a forma como os blocos se agrupam? Mudou o papel da foto? Com um "sim" ou nenhum, o redesign está tímido. Volte aos eixos nesta ordem: (1) tipografia, com família e escala dos títulos, (2) superfícies, ou seja, como o conteúdo se agrupa, e (3) navegação, com posição e forma.
5. **Mostre a comparação ao dono** junto com a entrega. É o jeito mais claro de mostrar o valor do trabalho.

### O que o teste mede, e o que não mede

- O teste mede **mudança percebida**, e não qualidade. Uma mudança pode ser grande e ruim, e é por isso que a direção foi escolhida antes, com protótipo.
- Se o pedido foi só refinamento ("só dá uma ajeitada", "mantém o visual"), o teste não se aplica. O que vale aí é a pergunta inversa: nada quebrou e nada ficou estranho?
- Se o leigo percebe a mudança mas diz que "ficou estranho", procure telas que ficaram na linguagem antiga. Duas linguagens convivendo no mesmo produto são lidas como defeito, e não como novidade.

---

## 10. Ordem de aplicação (resumo)

1. Contrato em 5 linhas (intocável, negociável, sentir, referências, uso).
2. Prints do antes (390 e 1280, telas principais, deslogado e logado).
3. Auditoria de arquitetura: mapa de áreas, abas e estado logado (`references/arquitetura-e-navegacao.md`).
4. Duas ou três direções com cartão completo, que passem no teste de divergência.
5. Pranchas em HTML com conteúdo real, capturadas e conferidas.
6. Apresentação: prints, recomendação ligada ao contexto e uma pergunta. Depois, o mapa de áreas, se a estrutura mudar.
7. Mistura prototipada, se pedida.
8. Vocabulário da direção no topo do CSS global.
9. Fundação: fontes, tokens, base, shell e navegação, componentes base e aliases temporários.
10. Telas da prancha, comparadas com o PNG, e depois o resto por frequência de uso.
11. Estados, varredura de consistência e remoção dos aliases.
12. Teste do leigo com antes e depois lado a lado.
13. Verificação funcional (`references/verificacao.md`) e checklist (`references/checklist.md`).

---

## 11. Como entregar

Escreva para quem não é designer, em poucas linhas:

- **A comparação** antes e depois das telas principais (imagem).
- **A direção e o porquê,** em uma frase ligada a quem usa.
- **As 3 a 5 decisões que mais mudaram a percepção:** fonte, navegação, superfícies, foto, objeto-assinatura.
- **O que ficou diferente do protótipo** e por quê.
- **O que ficou pendente** ou não foi verificado.

A nota da rubrica de `references/checklist.md` (antes e depois) é um complemento útil, mas não substitui as imagens: a nota mede acabamento, e o dono avalia o que vê.
