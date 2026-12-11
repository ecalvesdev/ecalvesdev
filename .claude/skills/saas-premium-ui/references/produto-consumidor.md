# Produto de consumidor e mobile (modo consumidor)

O resto da skill nasceu olhando ferramentas de trabalho (Linear, Stripe, Attio): texto de 13–14px, densidade alta, sidebar, atalhos de teclado. Isso está certo para quem passa o dia numa mesa. Aplicado a um app que a pessoa abre no celular, na rua, no sol, com uma mão e pressa, o mesmo receituário produz letras pequenas demais, alvos difíceis de tocar e telas que parecem planilha. Este arquivo cobre o **modo consumidor**: o que muda, quanto muda e por quê.

Os trechos de CSS usam os nomes de tokens do contrato de `direcoes-visuais.md` (`--bg`, `--surface`, `--border`, `--text-tertiary`, `--accent`…). Para as direções de consumidor e os pares de fontes, veja o mesmo arquivo. As receitas de `componentes.md` servem aqui pela estrutura (estados, anatomia), com as medidas trocadas pela tabela de conversão do topo daquele arquivo. E confira o corpo computado em 375px: um CSS base carregado depois dos tokens pode reimpor 14px (o `assets/base.css` da skill lê `--text-body` justamente para evitar isso).

## Sumário
1. [Modo ferramenta ou modo consumidor](#modo-ferramenta-ou-modo-consumidor)
2. [Escala tipográfica de consumidor](#escala-tipográfica-de-consumidor)
3. [Toque e área do polegar](#toque-e-área-do-polegar)
4. [Layout no celular](#layout-no-celular)
5. [Barra de abas inferior](#barra-de-abas-inferior)
6. [Folhas inferiores (bottom sheets)](#folhas-inferiores-bottom-sheets)
7. [Fotografia protagonista](#fotografia-protagonista)
8. [Cartões de valor: bilhete, ingresso, cupom](#cartões-de-valor-bilhete-ingresso-cupom)
9. [Estados vazios que vendem](#estados-vazios-que-vendem)
10. [Onboarding curto e dispensável](#onboarding-curto-e-dispensável)
11. [Offline e conexão ruim](#offline-e-conexão-ruim)
12. [Desempenho percebido](#desempenho-percebido)
13. [Linguagem e microcopy de consumidor](#linguagem-e-microcopy-de-consumidor)
14. [O desktop de um produto de consumidor](#o-desktop-de-um-produto-de-consumidor)
15. [Checklist do modo consumidor](#checklist-do-modo-consumidor)

---

## Modo ferramenta ou modo consumidor

Decida o modo **por shell, não por produto**. Um mesmo sistema costuma ter os dois: o app do cliente (consumidor) e o portal do parceiro ou o admin (ferramenta). Aplicar um modo único ao produto inteiro é o erro mais comum.

**Sinais para decidir:**

| Sinal | Modo ferramenta (B2B) | Modo consumidor (B2C) |
|---|---|---|
| Quem usa | Profissional, no trabalho | Pessoa comum, no tempo livre ou numa tarefa da vida |
| Onde e como | Desktop, mesa, mouse e teclado | Celular, na rua, uma mão, sol, conexão instável |
| Frequência | Horas por dia, todo dia | Momentos curtos e episódicos (viagem, pedido, aula, show) |
| Conteúdo principal | Dados, tabelas, registros, texto | Lugares, produtos, pratos, eventos: coisas que se mostram com foto |
| Objetivo da pessoa | Produzir, controlar, decidir rápido | Escolher, usar o que comprou, sentir que valeu a pena |
| Quem paga | A empresa | A própria pessoa, que precisa sentir o valor a cada uso |

Se três ou mais sinais caem na coluna da direita, use o modo consumidor naquele shell.

**O que muda:**

| Decisão | Modo ferramenta | Modo consumidor | Por quê |
|---|---|---|---|
| Texto base | 13–14px | 15–17px (16 como padrão) | Leitura a um braço de distância, no sol, por gente de todas as idades |
| Metadados | 11–12px | 13–14px, nunca menos que 13 | Metadado de consumidor é informação de decisão (preço, validade, distância) |
| Altura de controle | 28–36px | 44–52px | Dedo, não cursor |
| Navegação | Sidebar de ~240px | Barra de abas inferior no celular, navegação no topo no desktop | O polegar está embaixo |
| Densidade | Alta: linhas de 36–44px | Média: linhas de 56–72px, cartões com foto | Uma decisão por vez, com o dedo |
| Imagem | Rara, quase decorativa | Protagonista: a foto é o conteúdo | Ninguém escolhe praia ou prato lendo |
| Títulos | 20–24px, peso 600 | Display de 28–56px, muitas vezes serifado | A emoção da escolha mora no título e na foto |
| Interações | Atalhos, ⌘K, hover revela ações | Toque, folhas, gestos com alternativa visível | Não existe hover no celular |
| Cor | Neutros + accent | Neutros + accent, e a foto traz o resto da cor | Accent espalhado briga com a fotografia |
| Tema | Escuro comum e desejado | Claro como padrão (seguindo o sistema se houver escuro) | Tela escura some no sol |
| Elogio que você quer ouvir | "É rápido" | "É fácil e bonito" | Diz o que otimizar quando dois critérios brigam |

Os princípios de fundo do `SKILL.md` (cor como significado, neutros com temperatura, profundidade sutil, restrição) continuam valendo nos dois modos. Muda a escala, não a disciplina.

---

## Escala tipográfica de consumidor

Medidas para um celular de 390px de largura e para o desktop do mesmo produto:

| Papel | Celular | Desktop | Peso | Tracking | Uso |
|---|---|---|---|---|---|
| Display | 40–56 / 1,0 | 56–88 / 0,95 | 400 serifada ou 600 sans | −0,02 a −0,035em | Nome da cidade, título de capa sobre foto, número-herói ("R$ 184,30 economizados") |
| Título de página | 28–34 / 1,1 | 32–44 / 1,05 | 400 serifada ou 600 sans | −0,02em | "Cupons", "Meus ingressos" |
| Título de seção | 20–22 / 1,2 | 22–26 / 1,2 | 600 (ou 400 serifada) | −0,015em | "Roteiros prontos", "Perto de você" |
| Título de cartão | 17 / 22 | 17–18 / 24 | 600 | −0,01em | Nome do lugar, do prato, do evento |
| Corpo | 16 / 24 | 16–17 / 26 | 400 | 0 a −0,006em | Descrições, parágrafos |
| Interface | 15–16 / 20 | 15 / 20 | 500–600 | −0,01em | Botões, linhas de lista, campos |
| Metadado | 13–14 / 18 | 13–14 / 20 | 400–500 | 0 | "2 dias · Família", "a 1,2 km", "Válido até 26 out" |
| Micro-rótulo | 11–12 / 16, caixa-alta | 12 / 16 | 600 | +0,06em | Só rótulos curtos de campo ("ONDE", "VÁLIDO ATÉ"), nunca frases |
| Rótulo da barra de abas | 11–13 / 16 | — | 500 (600 no ativo) | −0,01em | Uma ou duas palavras |

**Detalhes que importam:**

- **Campos de formulário com 16px ou mais.** O Safari do iPhone dá zoom na página quando o campo focado tem fonte menor que 16px, e a pessoa fica com a tela ampliada e torta.
- **Use `clamp()` no display** para ele crescer com a tela sem breakpoints: `font-size: clamp(2.5rem, 1.6rem + 4vw, 5.5rem)`.
- **O texto terciário precisa de 4,5:1**, não 3:1. No sol, o cinza-claro elegante desaparece. Teste o `--text-tertiary` sobre todas as superfícies, inclusive as tingidas (papel de cupom, `--bg-subtle`).
- **Preço e números de destaque** podem usar a fonte display com algarismos alinhados (`font-variant-numeric: lining-nums`) e o símbolo da moeda menor: `R$` em ~0,55em ao lado de `1.400`. Em listas e tabelas, `tabular-nums` continua valendo.
- **Par de fontes:** display com personalidade (uma serifada editorial ou uma sans de display) + uma sans de interface com bom desenho em 13–16px. O catálogo de pares está em `direcoes-visuais.md`. Evite usar a display em texto corrido ou em botões.

---

## Toque e área do polegar

**Alvos de no mínimo 44×44px** (a recomendação da Apple; o Android pede 48dp), com pelo menos 8px entre alvos vizinhos. O desenho pode ser menor que a área de toque: um ícone de 20px ganha um alvo de 44 com padding ou com um pseudo-elemento:

```css
.icone-btn { position: relative; }
.icone-btn::after { content: ""; position: absolute; inset: -12px; } /* amplia o toque, não o desenho */
```

**Área do polegar.** Com o celular numa mão, o terço inferior da tela é fácil de alcançar, o meio é razoável e os cantos de cima são difíceis. Por isso:

- **A ação principal de uma tela de detalhe vai num rodapé fixo**: "R$ 29,90 · Comprar guia", "Mostrar ao atendente", "Reservar aula". Ela fica sempre ao alcance, sem rolar.
- **Navegação entre áreas embaixo** (barra de abas). Busca e filtros podem ficar no topo, porque são usados uma vez por sessão, mas o botão "Buscar" da folha fica no rodapé.
- **Ações raras ou destrutivas vão para cima ou para dentro de um menu** (compartilhar, denunciar, excluir), longe do toque acidental.

**Gestos nunca são o único caminho.** Arrastar para excluir, puxar para atualizar e deslizar entre fotos precisam de uma alternativa visível (botão, setas, pontos). Evite gestos que brigam com os do sistema: os primeiros ~20px da borda esquerda são o "voltar" do iPhone.

**Feedback de toque em menos de 100ms.** Sem hover, o estado `:active` é a única confirmação de que o toque pegou. Desligue o realce cinza padrão (`-webkit-tap-highlight-color: transparent`) e desenhe o seu: fundo `--surface-active` em linhas e cartões, `scale(.92–.97)` em ícones, escurecimento no botão primário.

**Teclado certo para cada campo:** `type="email"`, `type="tel"`, `inputmode="numeric"`, `autocomplete="one-time-code"` em códigos de verificação, `enterkeyhint="search"` na busca. Cada um poupa a pessoa de trocar de teclado.

---

## Layout no celular

- **Projete em 390px e teste em 360px** (Android comum) e 375px (iPhone menor). Nada pode estourar a 360.
- **Margem lateral de 16–20px.** Fotos de capa podem ignorar a margem de propósito (sangradas, de borda a borda), o que dá a sensação editorial.
- **Áreas seguras:** `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">` e `env(safe-area-inset-*)` em tudo que encosta nas bordas (barra de abas, folhas, rodapés fixos, capa sob a barra de status).
- **Altura com `dvh`/`svh`, não `vh`.** No celular, `100vh` inclui a barra de endereço e corta o rodapé; `100dvh` acompanha a barra aparecendo e sumindo.
- **Uma coluna, com trilhos horizontais** para coleções secundárias ("Roteiros prontos", "Perto de você"). Mostre ~1,2 cartão na largura para o corte avisar que há mais, use `scroll-snap-type: x mandatory` e `overscroll-behavior-x: contain` para o trilho não arrastar a página.
- **Folga para o que é fixo:** o `main` ganha `padding-bottom` igual à altura da barra de abas + área segura + 24px. O bug clássico é o último item da lista escondido atrás da barra.
- **Cabeçalho do celular de 56px**, com o título da tela ou a marca, e no máximo duas ações à direita.

---

## Barra de abas inferior

É a navegação global do celular. Cada aba é uma área do produto (ver `arquitetura-e-navegacao.md`), não um atalho para uma tela qualquer.

- **3 a 5 abas.** Com 6, os rótulos deixam de caber em 360px e cada escolha fica mais lenta. Se sobrar uma, mova-a para dentro de outra área ou do Perfil.
- **Ícone + rótulo sempre visível.** Ícone sozinho é ambíguo (o que é aquele losango?). Ícone de 24px, rótulo de 11–13px.
- **Ativo inconfundível:** cor do accent, peso 600 e um indicador pequeno (um traço de 20×2px no topo ou uma pílula atrás do ícone), e se o set de ícones tiver, a variante preenchida do ícone. Inativos em `--text-tertiary` com contraste de 4,5:1.
- **Altura de 49–56px + área segura** (no iPhone com barra de gestos, ~83–90px no total).
- **Fundo claro translúcido com desfoque e uma linha fina no topo**, sem sombra. A receita de vidro e os fallbacks estão em `efeitos-e-movimento.md` e em `assets/vidro.css`.
- **A aba de origem fica acesa nas telas filhas**; tocar na aba ativa volta à raiz e ao topo.
- **Esconda a barra em tarefas de tela cheia** (pagamento, folha de busca, QR em tela cheia, câmera), onde ela seria uma saída acidental. Nas telas de navegação, deixe-a fixa: esconder ao rolar mais confunde do que ajuda.
- **Selo na aba só para o que pede ação** (mensagem nova, cupom vencendo hoje). Ponto de 8px ou contagem; nunca para promoção.
- **No desktop ela vira navegação no topo**, com os mesmos itens e na mesma ordem, e o Perfil vai para o avatar.

```css
.tabbar {
  position: fixed; inset: auto 0 0 0; z-index: 30;
  display: grid; grid-auto-flow: column; grid-auto-columns: minmax(0, 1fr);
  height: calc(56px + env(safe-area-inset-bottom));
  padding-bottom: env(safe-area-inset-bottom);
  background: color-mix(in srgb, var(--surface) 92%, transparent);
  -webkit-backdrop-filter: saturate(1.6) blur(18px);
  backdrop-filter: saturate(1.6) blur(18px);
  box-shadow: inset 0 1px 0 var(--border);          /* linha fina no topo, sem sombra */
}
.tabbar a {
  position: relative; display: flex; flex-direction: column; align-items: center; gap: 4px;
  padding-top: 8px; font: 500 12px/16px var(--font-sans); color: var(--text-tertiary);
}
.tabbar a:active svg { transform: scale(.92); }
.tabbar a[aria-current="page"] { color: var(--accent); font-weight: 600; }
.tabbar a[aria-current="page"]::before {             /* indicador: traço de 20×2 no topo */
  content: ""; position: absolute; top: 0; left: 50%; width: 20px; height: 2px;
  margin-left: -10px; border-radius: 0 0 2px 2px; background: var(--accent);
}
main { padding-bottom: calc(56px + env(safe-area-inset-bottom) + 24px); }
@media (min-width: 860px) { .tabbar { display: none; } main { padding-bottom: 0; } }
@media (prefers-reduced-transparency: reduce) {
  .tabbar { background: var(--surface); -webkit-backdrop-filter: none; backdrop-filter: none; }
}
```

---

## Folhas inferiores (bottom sheets)

A folha é o modal do celular: sobe de baixo, fica ao alcance do polegar e mantém o contexto visível atrás.

**Dois tipos:**

| Tipo | Altura | Use para | Fecha com |
|---|---|---|---|
| **Folha parcial** | Até ~50% ou ~90% da tela (com "pegador" para expandir) | Escolha curta, filtros, ações de um item, prévia de um ponto no mapa | Arrastar para baixo, tocar no fundo, "✕" |
| **Folha cheia** | Tela inteira | Tarefa em passos (busca Onde/Quando/Quem, pagamento, cadastro) | "✕" no cabeçalho; fundo não fecha |

**Anatomia:**

- **Pegador** de 36×5px no topo, só se a folha pode ser arrastada.
- **Cabeçalho**: título (17/600) centralizado ou à esquerda e "✕" com alvo de 44px. Na folha cheia, o cabeçalho tem a linha fina embaixo.
- **Corpo** que rola sozinho (`overflow: auto; overscroll-behavior: contain`), para a página atrás não rolar junto.
- **Rodapé fixo** com a ação principal à direita e larga ("Buscar", "Aplicar 3 filtros", "Pagar R$ 29,90") e a secundária à esquerda ("Limpar", "Pular"), com `padding-bottom` da área segura.

**Comportamento:**

- **Fundo escurecido** (o tom escuro da marca a ~30%, com desfoque leve opcional) que fecha a folha parcial ao toque. Se a pessoa já digitou algo, não feche sem perguntar.
- **Trave a rolagem da página** atrás, prenda o foco dentro da folha e devolva o foco ao gatilho ao fechar. `Esc` fecha no desktop.
- **Entrada**: desliza de baixo em ~200–250ms com ease-out, sem quique. O conteúdo já está pronto quando a folha chega; nada de itens entrando em cascata dentro dela (ver `efeitos-e-movimento.md`).
- **Teclado virtual**: numa folha com campo de texto, o campo fica no topo do corpo (a folha cheia resolve isso melhor que a parcial, que o teclado cobre).
- **Uma folha por vez.** Folha sobre folha vira labirinto. Se a tarefa tem etapas, use passos dentro da mesma folha (ver a busca em passos em `arquitetura-e-navegacao.md`).
- **No desktop, a folha vira popover ancorado** (escolhas curtas), **modal centralizado** de até 560px (tarefas) ou **painel lateral** (detalhes). Uma folha subindo de baixo numa tela de 1440px atravessa o monitor sem motivo.

```css
.folha {
  position: fixed; inset: auto 0 0 0; z-index: 90; max-height: 92dvh;
  display: flex; flex-direction: column;
  border-radius: 20px 20px 0 0; background: var(--surface);
}
.folha-pegador { width: 36px; height: 5px; margin: 8px auto 0; border-radius: 3px; background: var(--border-strong); }
.folha-cabeca { display: flex; align-items: center; justify-content: space-between; min-height: 56px; padding: 0 8px 0 20px; }
.folha-corpo { flex: 1; overflow: auto; overscroll-behavior: contain; padding: 0 20px 20px; }
.folha-rodape {
  display: flex; gap: 8px; padding: 12px 20px max(12px, env(safe-area-inset-bottom));
  background: var(--surface); box-shadow: inset 0 1px 0 var(--border);
}
.folha-rodape .primaria { flex: 1; }               /* a ação principal ocupa o resto */
.folha--cheia { inset: 0; max-height: none; border-radius: 0; padding-top: env(safe-area-inset-top); }
```

---

## Fotografia protagonista

Num produto de consumidor, a foto **é** o conteúdo: ninguém escolhe uma praia, um prato ou um show lendo. Uma boa foto grande faz mais pelo valor percebido do que qualquer efeito, e os redesigns que mais impressionam leigos costumam ser os que deixam a fotografia respirar: fotos grandes e sangradas, títulos fortes, muito branco e cor só onde significa algo.

**Proporções por uso:**

| Uso | Celular | Desktop |
|---|---|---|
| Capa de uma página (cidade, evento, restaurante) | 4:5 ou ~60–70% da altura da tela, sangrada | 16:9 a 21:9, ou dividida em duas fotos lado a lado |
| Cartão em trilho horizontal | 4:5 ou 3:4, com ~75% da largura da tela | 4:5 ou 1:1, em grade de 3–4 colunas |
| Linha de lista | Miniatura 1:1 de 56–72px, raio de 10–12px | Igual, ou 4:3 de 120px |
| Galeria do detalhe | 4:3 ou 3:2, com contador "1/12" | Mosaico de 1 grande + 4 pequenas |

**Técnica:**

- Reserve o espaço com `aspect-ratio` para nada pular quando a imagem carrega. Use `object-fit: cover` e ajuste `object-position` quando o assunto não está no centro.
- `loading="lazy"` e `decoding="async"` em tudo, exceto a capa, que ganha `fetchpriority="high"`. Sirva tamanhos certos com `srcset`/`sizes`; foto de 4000px num cartão de 300px é o maior desperdício de dados móveis.
- Enquanto carrega, mostre a cor dominante ou uma versão minúscula desfocada, nunca um retângulo cinza com ícone de imagem quebrada.
- Raio de 12–16px em cartões; capa sangrada sem raio.

**Texto sobre foto precisa de véu (scrim).** Foto tem pontos claros (céu, areia, toalha branca) que matam o contraste do texto branco. Aplique um gradiente do **tom escuro da marca** (não preto puro, que suja azuis e verdes), transparente em cima e ~65% embaixo, e coloque o texto no canto inferior esquerdo. Para botões e barra de status sobre a foto, um véu curto no topo. Teste com a foto mais clara do acervo, não com a mais bonita.

```css
.capa { position: relative; aspect-ratio: 4 / 5; overflow: hidden; background: var(--bg-subtle); }
.capa img { width: 100%; height: 100%; object-fit: cover; }
.capa::before, .capa::after { content: ""; position: absolute; inset: 0; pointer-events: none; }
.capa::before { background: linear-gradient(180deg, rgb(6 24 46 / .42), rgb(6 24 46 / 0) 22%); }   /* topo: status e voltar */
.capa::after  { background: linear-gradient(180deg, rgb(6 24 46 / 0) 30%, rgb(6 24 46 / .18) 55%, rgb(6 24 46 / .66)); }
.capa-texto { position: absolute; inset: auto 20px 24px; z-index: 1; color: #fff; }
.capa-acao {                                          /* botão redondo sobre a foto */
  width: 40px; height: 40px; border-radius: 50%; display: grid; place-items: center;
  background: rgb(255 255 255 / .9); -webkit-backdrop-filter: blur(12px); backdrop-filter: blur(12px);
}
```

(Troque `6 24 46` pelo RGB do tom mais escuro da sua paleta.)

**Sem foto:** mantenha a mesma proporção para não quebrar a grade e preencha com a superfície tingida da marca + o ícone da categoria (32px, `--text-tertiary`) + o nome. Fica intencional, em vez de parecer erro.

**Ilustração por item: ou é do item, ou não finja.** Quando você desenha cada produto (SVG, ícone ilustrado), o desenho precisa ser daquele item: banana parece banana, morango parece morango. Um desenho genérico por categoria repetido em itens diferentes (a banana vira "fruta amarela", morango e maçã viram a mesma fruta vermelha) é lido como "gerado automaticamente" e derruba a confiança no produto inteiro, mais do que um quadrado neutro. Se não dá para desenhar cada item bem, use o fallback neutro acima (superfície tingida + ícone da categoria + o nome em texto), que assume que é um marcador, ou foto real. Em teste cego, duas entregas quase iguais foram decididas por esse detalhe.

**De onde vêm as fotos:** as do próprio produto (lugar, prato, evento reais) sempre que possível. Para protótipos, bancos com licença aberta (Unsplash, Wikimedia Commons) com o mesmo tratamento de cor entre elas. Evite banco de imagem com gente sorrindo para a câmera e fotos geradas por IA de lugares reais: parecem falsas e enganam quem vai visitar.

---

## Cartões de valor: bilhete, ingresso, cupom

Coisas que valem dinheiro (cupom, ingresso, reserva, voucher, passe, cartão de embarque) merecem um objeto que lembre a coisa física. Isso aumenta o valor percebido ("isso vale algo") e resolve o uso real: a pessoa vai mostrar a tela para um atendente, que precisa achar o código em um segundo.

```
┌──────────────────────────────────────────┐
│ PARATY · PASSEIOS                    (◆) │  ← emissor e categoria (micro-rótulo)
│ Passeio de escuna                        │  ← título na fonte display
│ DE                                  POR  │
│ R$ 180 ○‧‧‧‧‧‧‧‧ (ícone) ‧‧‧‧‧‧‧‧● R$ 140│  ← "rota" do valor: de → por
│ DESCONTO     CIDADE       VÁLIDO ATÉ     │
│ • −R$ 40     Paraty       26/10/2027     │
◖ ‧ ‧ ‧ ‧ ‧ ‧ ‧ ‧ ‧ ‧ ‧ ‧ ‧ ‧ ‧ ‧ ‧ ‧ ‧ ‧ ◗  ← perfuração com recortes laterais
│              [ QR code ]                 │  ← canhoto: o que o atendente usa
│           ESC-140-B7K2  ⧉                │  ← código em mono, com copiar
│   Válido no seu CPF. Uso único.          │
└──────────────────────────────────────────┘
[        Mostrar ao atendente        ]        ← ação principal, abre tela cheia
```

**Anatomia:** cabeçalho com emissor e categoria em micro-rótulo e o título na fonte display; o valor como "rota" (de R$ 180 por R$ 140) ou, num ingresso, data, horário, setor e assento; uma grade de 3 informações com micro-rótulos; a linha de perfuração com os dois recortes laterais; o canhoto com QR, código em fonte mono (com espaçamento largo e botão de copiar) e a regra de uso em uma linha.

**Acabamento:** papel numa superfície tingida clara (o accent ou o gelo da marca a ~5–8%), raio de 20px, **sem sombra** e sem textura de papel ou borda rasgada. Os recortes e a perfuração já contam a história; mais que isso vira fantasia.

**Estados:** disponível; usado (valor riscado, "Usado em 12 jan, 14h32", cores dessaturadas, sem QR); vencido (com "Renovar" se fizer sentido); bloqueado na prévia (código como "••••••", ver `arquitetura-e-navegacao.md`).

**Modo "mostrar ao atendente":** tela cheia, QR grande, código legível de longe, nome da pessoa, e um elemento vivo (relógio com segundos ou uma faixa animada lenta) para o atendente distinguir a tela real de um print. Mantenha a tela acesa com a Wake Lock API quando o navegador permitir, e mostre "Aumente o brilho da tela" como dica, já que o brilho não é controlável pela web.

**Variação em lista:** bilhete compacto horizontal, com o canhoto à esquerda mostrando o valor ("−R$ 40" ou "2x") e o corpo à direita com nome e validade, separados por uma perfuração vertical.

```css
.bilhete {
  --recorte: 12px;
  --papel: color-mix(in srgb, var(--accent) 6%, var(--surface)); /* superfície tingida clara */
  --fundo: var(--bg);                /* cor de onde o bilhete está: pinta os "furos" */
  position: relative; overflow: hidden; border-radius: 20px; background: var(--papel);
}
.bilhete-corte {                     /* perfuração pontilhada */
  position: relative; height: 3px; margin: 0 calc(var(--recorte) + 10px);
  background: radial-gradient(circle, var(--border-strong) 1.1px, transparent 1.7px) 0 0 / 8px 3px repeat-x;
}
.bilhete-corte::before, .bilhete-corte::after {   /* recortes laterais: círculos da cor do fundo */
  content: ""; position: absolute; top: 50%;
  width: calc(var(--recorte) * 2); height: calc(var(--recorte) * 2); margin-top: calc(var(--recorte) * -1);
  border-radius: 50%; background: var(--fundo);
}
.bilhete-corte::before { left: calc((var(--recorte) * 2 + 10px) * -1); }
.bilhete-corte::after  { right: calc((var(--recorte) * 2 + 10px) * -1); }
.bilhete-codigo { font: 600 20px/1 var(--font-mono); letter-spacing: .08em; }
```

O "furo" é um círculo pintado com a cor do fundo. Se o bilhete for colocado sobre outra superfície (uma folha cinza, um trilho), atualize `--fundo` ali, senão aparece uma bolinha branca. Para um furo realmente transparente, use `mask` com `radial-gradient`.

---

## Estados vazios que vendem

No modo ferramenta, o vazio ensina a começar. No modo consumidor, ele também **vende e orienta**: é o momento em que a pessoa ainda não comprou, não salvou ou não encontrou, e decide se continua.

| Vazio | O que mostrar | Exemplo |
|---|---|---|
| Primeiro uso (nada comprado) | O que ela vai ter, com conteúdo real (fotos e números), e um CTA | "Você ainda não tem guias. Paraty tem 36 lugares e 20 cupons esperando." + 3 cartões com foto + "Ver guias" |
| Lista pessoal vazia (favoritos, salvos) | Como encher, mostrando o gesto, e sugestões | "Toque no ♡ de um lugar para guardar aqui." + "Mais salvos em Paraty" |
| Busca sem resultado | O que foi buscado + como ampliar + populares | "Nada para 'mergulho' em julho. Sem as datas há 4 opções." |
| Tudo usado ou vencido | Celebrar o que ela ganhou + renovar | "Você usou 12 cupons e economizou R$ 184,30. Renovar por mais 1 ano?" |
| Sem conexão | O que continua disponível | "Sem internet. Seus 3 ingressos estão salvos neste celular." |

Prefira conteúdo real a ilustração: três fotos do que ela pode ter convencem mais que um desenho simpático. Um CTA só, texto na segunda pessoa, e nunca "Nenhum item encontrado" sozinho.

---

## Onboarding curto e dispensável

Consumidor não lê tutorial. Ele quer usar, e aprende usando.

- **De zero a três telas**, cada uma com "Pular" no canto superior direito. Fale do benefício ("Cupons que pagam o guia no primeiro passeio"), não da funcionalidade ("Acesse a aba Cupons").
- **Deixe explorar antes de criar conta.** Peça a conta no momento de valor: comprar, salvar um favorito, reservar. Pedir cadastro na primeira tela troca curiosidade por formulário.
- **Cadastro sem atrito:** link mágico, código por e-mail ou entrar com Google/Apple. Senha pode ser opcional e ficar para depois, em "Senha e segurança".
- **Permissões no contexto, com o motivo:** localização ao abrir o mapa ("Para mostrar o que está perto de você"), notificações depois da primeira compra ("Avisar quando um cupom estiver para vencer?"). Pedir tudo na abertura gera "Não permitir" em série, e o sistema não deixa perguntar de novo.
- **Dicas no lugar, uma por vez**, dispensáveis e que não voltam depois de dispensadas. O tutorial completo mora em Ajuda, para quem quiser.
- **Instalar como app (PWA):** ofereça depois de um momento de valor (a primeira compra, a segunda visita), com sua própria explicação do benefício ("Abre mais rápido e funciona sem internet") e o passo a passo do iPhone (Compartilhar → Adicionar à Tela de Início), que não tem botão de instalar.

---

## Offline e conexão ruim

Quem usa o app na rua está em praia, estádio, metrô, estrada. Sinal ruim é o caso normal, não a exceção.

- **Decida o que precisa funcionar sem internet:** quase sempre é **o que a pessoa já comprou** (ingressos, cupons com QR, guias salvos, o mapa da cidade). Guarde isso no aparelho no momento da compra e a cada abertura.
- **Aviso discreto e que não bloqueia:** uma faixa fina "Sem conexão · mostrando o que está salvo", nunca uma tela de erro cheia que esconde o ingresso que já estava carregado.
- **Marque o que está disponível offline** ("Salvo neste celular") nos itens da pessoa, para ela confiar antes de sair de casa.
- **Ações sem rede entram numa fila** com indicador ("Será enviado quando a conexão voltar") ou ficam desabilitadas com o motivo.
- **Num PWA,** o service worker guarda a moldura do app e o conteúdo da pessoa; a vitrine pode exigir rede.

---

## Desempenho percebido

A sensação de rapidez vale tanto quanto a rapidez medida, e é mais barata de conseguir.

- **Skeleton com a forma final:** mesma proporção das fotos, mesmo número de linhas, larguras variadas, só na área que está carregando (`.skeleton` de `assets/base.css`). Spinner no meio da tela não diz quanto falta nem o que vem.
- **Mostre o que já está guardado e atualize por baixo** (stale-while-revalidate). A segunda abertura do app tem que ser instantânea.
- **Otimismo:** favoritar, marcar como usado e entrar na lista de espera mudam a tela na hora; se o servidor falhar, desfaça e avise.
- **Animação de entrada não pode esconder conteúdo.** Entradas longas (0,6s com escadinha) fazem a tela parecer lenta e, em aba em segundo plano, podem ficar congeladas com o conteúdo invisível. Entrada de até ~200ms, só opacidade e um deslocamento pequeno, e o conteúdo visível mesmo se a animação não rodar (ver `efeitos-e-movimento.md`).
- **Reserve espaço** para imagens, anúncios internos e faixas que chegam depois. Conteúdo que pula de lugar faz a pessoa tocar no item errado.
- **Adiante o próximo passo:** carregue o detalhe quando o dedo encosta no cartão (`pointerdown`), e os dados do passo seguinte enquanto a pessoa ainda está no atual.
- **Metas de referência:** primeiro conteúdo útil em menos de 2,5s em 4G; resposta ao toque em menos de 100ms; nenhum salto de layout perceptível.

---

## Linguagem e microcopy de consumidor

No modo ferramenta o texto é preciso e seco. No consumidor ele continua preciso, mas fala como gente, porque a pessoa está no tempo livre dela e não numa tarefa do trabalho. As regras de `ux-saas.md` (sentence case, verbos específicos, erros úteis) continuam valendo.

| Evite | Prefira | Por quê |
|---|---|---|
| "Selecione o destino" | "Para onde você vai?" | Pergunta de pessoa, não de formulário |
| "Acesso a cupons de desconto" | "Economize nos passeios e restaurantes" | Benefício antes da funcionalidade |
| "Entitlement ativo até 2027-10-26" | "Seu guia vale até 26 de outubro de 2027" | Sem jargão nem formato técnico |
| "Checkout" | "Pagamento" | Português comum |
| "Comprar" | "Comprar guia · R$ 29,90" | O botão diz o que e quanto |
| "Transação concluída com sucesso" | "Pronto! Seu guia de Paraty já está liberado" + o próximo passo | Pico-final: capriche no fim do fluxo |
| "Você tem 12 cupons" | "Você economizou R$ 184,30" | Valor concreto reforça a compra |
| "Erro ao processar" | "O pagamento não passou. Confira os dados do cartão ou use Pix" | O que houve + o que fazer |

- **Tranquilize perto do pagamento:** "Pagamento único, sem renovação automática", "Reembolso em até 7 dias", "Pix ou cartão". Dúvida não respondida no checkout vira abandono.
- **Datas e tempo humanos:** "Hoje, 19h", "Amanhã", "Faltam 3 dias", "Válido até 26 out". A data completa vai no detalhe.
- **Distância e duração em vez de coordenadas:** "a 1,2 km · 15 min a pé".
- **Um substantivo por conceito** em todo o produto (se é "guia", não vira "passe" nem "plano" em outra tela).
- **Calor sem exagero:** um "Pronto!" no sucesso é bem-vindo; piadinha em mensagem de erro e emoji como ícone, não.

---

## O desktop de um produto de consumidor

Muitas pessoas descobrem e compram no computador e usam no celular. O desktop é a mesma hierarquia com mais largura, não outro produto.

- **Mesmas áreas, navegação no topo** (logo · abas · busca · avatar) e a barra inferior some a partir de ~860–1024px.
- **A largura extra vai para a fotografia:** capas divididas em duas fotos, grades de 3–4 colunas, mapa ao lado da lista. Contêiner de 1200–1280px.
- **Folhas viram popovers e modais**, e o rodapé fixo de compra vira um **cartão fixo na coluna lateral** (o padrão do cartão de reserva do Airbnb).
- **Hover pode enriquecer** (trocar foto do cartão, mostrar ação secundária), mas nada essencial depende dele.
- **Não estique o layout do celular** numa coluna de 390px centralizada no monitor (parece inacabado) e não crie um segundo design que a pessoa não reconhece ao trocar de aparelho.

---

## Checklist do modo consumidor

- [ ] O modo foi decidido por shell: cliente no modo consumidor, parceiro e admin no modo ferramenta
- [ ] Corpo de 15–17px, metadados de 13px ou mais, campos de formulário com 16px ou mais
- [ ] Texto terciário com contraste de 4,5:1 em todas as superfícies, inclusive tingidas e sobre foto
- [ ] Alvos de toque de 44px ou mais, com 8px entre vizinhos; ação principal ao alcance do polegar
- [ ] Barra de abas com 3–5 itens, ícone + rótulo, ativo inconfundível, área segura respeitada, conteúdo com folga embaixo
- [ ] Folhas com anatomia completa (cabeçalho, corpo que rola, rodapé fixo), uma por vez, e popover/modal no desktop
- [ ] Fotos grandes com proporção reservada, véu no tom da marca sob texto, fallback sem foto desenhado
- [ ] Nenhuma ilustração genérica repetida em itens diferentes (cada desenho é do item, ou use o fallback neutro)
- [ ] Itens de valor (cupom, ingresso, reserva) como bilhete, com modo "mostrar ao atendente"
- [ ] Vazios com conteúdo real e um CTA; nenhum "Nenhum item encontrado" sozinho
- [ ] Onboarding pulável, conta pedida no momento de valor, permissões no contexto
- [ ] O que a pessoa comprou funciona sem internet, com aviso discreto de offline
- [ ] Skeleton com a forma final; animações de entrada de até ~200ms que não escondem conteúdo
- [ ] Microcopy humana, com benefício, preço no botão e datas relativas
- [ ] Testado em 360/375/390px e em 1280px+, tocando de verdade nos fluxos (ver `verificacao.md`)
