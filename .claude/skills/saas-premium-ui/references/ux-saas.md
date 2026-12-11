# UX de produto SaaS

Visual premium com UX ruim vira decepção no segundo clique. Este arquivo cobre o que faz o produto parecer **fácil**, que é a outra metade do valor percebido.

Ele foi escrito pensando em SaaS de trabalho (B2B, uso no desktop), mas os padrões de fluxo valem para qualquer produto. Leia junto:
- **`arquitetura-e-navegacao.md`** antes de desenhar telas, para decidir quais áreas o produto tem, qual o job de cada uma e como a navegação conecta tudo (inclusive o estado logado das páginas públicas).
- **`produto-consumidor.md`** se o uso principal é no celular ou o público é consumidor final. Ele muda a escala do texto, os alvos de toque, a navegação (barra de abas) e o papel da foto, e vence as orientações de densidade daqui quando as duas conflitam.

## Sumário
1. [Princípios que guiam decisões](#principios)
2. [Navegação e arquitetura](#navegacao)
3. [Estados de tela](#estados)
4. [Feedback e tempo de resposta](#feedback)
5. [Formulários](#formularios)
6. [Listas, busca e filtros](#listas)
7. [Padrões de fluxo](#fluxos): folha em passos com avanço automático · formulário em etapas · prévia pública de conteúdo pago · continue de onde parou
8. [Ações destrutivas e erros](#erros)
9. [Onboarding e ativação](#onboarding)
10. [Permissões, planos e limites](#permissoes)
11. [Teclado e power users](#teclado)
12. [Acessibilidade](#acessibilidade)
13. [Responsivo](#responsivo)
14. [Microcopy em português](#microcopy)

---

## Principios

Use estas leis como argumento para decidir, e não como enfeite:

- **Jakob:** as pessoas passam a maior parte do tempo em outros produtos. Use os padrões que elas já conhecem (sidebar à esquerda, busca no topo, ⌘K, avatar no canto, barra de abas no celular) e inove no acabamento.
- **Hick:** mais opções, decisão mais lenta. Esconda o raro atrás de `⋯` e mostre o frequente. Esconder o frequente é o erro oposto e igualmente caro (ver R6 em `anti-padroes.md`).
- **Fitts:** alvos importantes são grandes e estão perto. Ação primária no lugar previsível, alvos de no mínimo 24px no mouse (32 é melhor) e 44px no toque.
- **Doherty:** abaixo de ~400ms de resposta a pessoa mantém o fluxo. Feedback imediato, mesmo quando o trabalho real demora (otimismo, skeleton).
- **Tesler:** a complexidade não some, só muda de lugar. Absorva-a no sistema (defaults inteligentes, autocompletar, detectar formatos, avançar sozinho quando a escolha já é a resposta) em vez de empurrá-la para o usuário.
- **Von Restorff:** o diferente é lembrado. Por isso o accent é raro: o que ele marca precisa ser a coisa mais importante da tela.
- **Pico-final:** as pessoas lembram do pico e do fim. Capriche no momento de sucesso (primeiro projeto criado, pagamento aprovado) e no fim dos fluxos.
- **Divulgação progressiva:** mostre o essencial e revele o avançado sob demanda ("Mais opções", seções colapsáveis, configurações avançadas).

## Navegacao

- **Três níveis, no máximo:** global (sidebar ou barra de abas: as grandes áreas, de 5 a 9 itens no desktop e de 3 a 5 no celular), local (tabs dentro da área) e contextual (ações do objeto).
- **Nomes concretos:** "Clientes", "Faturas", "Relatórios", "Meus guias". Evite "Hub", "Central", "Gestão" e outros nomes que não dizem o que tem dentro.
- **O usuário sempre sabe onde está:** item ativo na navegação + breadcrumb + título da página, todos coerentes.
- **URLs que refletem o estado:** filtros, abas, buscas e item aberto na URL, para poder compartilhar e voltar.
- **Multi-tenant:** seletor de workspace/organização no topo da sidebar, com troca rápida (⌘ + número) e a organização atual sempre visível.
- **Favoritos e recentes** na sidebar ou no ⌘K para quem tem muitos itens.
- **Áreas com jobs distintos.** Antes de navegação, decida as áreas. A divisão que funciona na maioria dos produtos é **Descobrir** (encontrar algo novo, igual para todos), **Usar o que é meu** (o que comprei, criei ou assinei) e **Conta** (dados, compras, segurança, ajuda). Cada uma com layout próprio, para que a pessoa saiba onde está sem ler o título. A página pública vista por quem está logado ganha só o pessoal (avatar, uma faixa "continue de onde parou"), e não vira uma segunda home. Detalhes, shells e exemplos em `arquitetura-e-navegacao.md`.

## Estados

Toda tela tem pelo menos estes estados. Desenhe todos, não só o "feliz":

| Estado | O que mostrar |
|---|---|
| Primeiro uso (vazio) | O que vai existir aqui + valor + ação para começar + opção de dados de exemplo |
| Carregando | Skeleton no formato final (nunca spinner central em tela inteira) |
| Ideal | O conteúdo, com dados realistas e de tamanhos variados |
| Parcial | Poucos itens (1–2): a tela continua bonita? Sugira o próximo passo |
| Excesso | Textos longos truncados com tooltip, listas paginadas, números grandes compactos |
| Busca/filtro sem resultado | O que foi buscado + como ampliar ("Limpar filtros") |
| Sem acesso ao conteúdo (ainda não comprou) | Prévia pública do que existe + o que a compra libera + ação para obter (ver "Prévia pública de conteúdo pago" em [Padrões de fluxo](#fluxos)) |
| Erro | O que aconteceu em linguagem humana + o que fazer + tentar de novo. Mantém o que já carregou |
| Sem permissão | O que é, por que não pode, e quem pode liberar ("Peça acesso a um administrador") |
| Offline/sincronizando | Aviso discreto e não bloqueante, com fila de ações pendentes |
| Sucesso | Confirmação proporcional: toast para ações pequenas, tela de sucesso para marcos |

## Feedback

- Toda ação tem resposta visível em < 100ms (pressionar, hover, mudança de estado).
- **Otimismo:** aplique a mudança na interface na hora (mover card, marcar como lido, alternar) e sincronize em segundo plano. Se falhar, reverta e avise.
- **Salvar:** prefira autosave com indicador sutil ("Salvando…" → "Salvo") em edição de conteúdo. Em configurações críticas, uma barra de salvar explícita.
- **Processos longos:** progresso com etapa real, tempo estimado e a possibilidade de sair e ser notificado.
- **Toasts** para confirmar ações sem tirar a pessoa do contexto. Nunca para erros que exigem decisão (esses ficam inline ou em diálogo).

## Formularios

- Uma coluna. Rótulos acima. Campos agrupados por assunto com subtítulo.
- Peça só o necessário. Cada campo a mais custa conversão. Campos opcionais marcados como "(opcional)", e não os obrigatórios com asterisco.
- **Defaults inteligentes:** país Brasil, moeda BRL, fuso de São Paulo, data de hoje, o usuário atual como responsável.
- **Máscaras e formatos** brasileiros: CPF/CNPJ, CEP (com preenchimento automático do endereço), telefone com DDD, moeda com vírgula.
- **Validação:** no blur (ao sair do campo), não a cada tecla. Mensagens específicas ("CNPJ precisa ter 14 dígitos") e posicionadas no campo. Ao enviar com erro, role e foque o primeiro erro.
- **Largura do campo indica o conteúdo esperado:** CEP curto, e-mail médio, descrição larga.
- **Botão de envio** com verbo específico, desabilitado só enquanto envia (não enquanto o formulário é inválido: mostre o erro ao clicar).
- **Edição inline** (clicar no valor para editar) para propriedades de um objeto, em vez de abrir um formulário inteiro.
- **Formulário longo** (mais de 7 ou 8 campos com grupos naturais) vira formulário em etapas. Ver [padrões de fluxo](#fluxos).

## Listas

- Busca no topo com foco por `/`, resultados enquanto digita (debounce de 150–250ms) e o termo destacado nos resultados.
- **Filtros como chips** removíveis, com "+ Filtro" abrindo um menu de campos. Mostre a contagem de resultados.
- **Visualizações salvas** ("Meus leads quentes", "Vencendo esta semana") como tabs ou na sidebar.
- **Ordenação** pelo header da coluna, com o padrão sendo o mais útil (mais recente, maior valor, prioridade) e não o alfabético.
- **Ações em massa** com seleção por checkbox, shift+clique para intervalo e barra de ações contextual.
- Densidade ajustável (confortável/compacta) e colunas configuráveis em produtos de dados.
- Preserve a posição de rolagem e os filtros ao voltar de um detalhe.
- **Busca com vários campos** (onde, quando, quem; serviço, profissional, horário) no celular: os campos continuam visíveis lado a lado e cada um abre a folha em passos. Ver abaixo.

## Fluxos

Quatro padrões que resolvem problemas recorrentes de produto. Cada um diz quando usar, como montar e onde costuma dar errado.

### Folha em passos com avanço automático

**Quando usar:** busca ou configuração com 2 a 4 perguntas curtas, em que só a primeira importa de verdade e as outras são opcionais. Exemplos: Onde / Quando / Quem num guia de viagem; Serviço / Profissional / Horário num agendamento; Origem / Destino / Data num app de transporte.

**Por que não empilhar tudo numa folha só:** com as três perguntas uma embaixo da outra, a primeira (uma lista de cidades, por exemplo) ocupa a tela e a pessoa nem vê que existem as outras. Num caso real, o dono do produto achou que a busca só tinha "onde".

**Anatomia:**

```
Gatilho (visível na página, também no celular)
┌──────────────┬──────────────┬──────────────┬─────┐
│ Onde         │ Quando       │ Quem         │  Q  │  ← Q = botão Buscar (ícone de lupa)
│ Cidade       │ Datas        │ Perfil       │     │
└──────────────┴──────────────┴──────────────┴─────┘

Folha (tela cheia no celular; painel sob a barra no desktop)
  ✕                Planeje sua viagem
  [✓ Onde · Gramado]   [2 Quando · Datas]   [3 Quem · Perfil]   ← abas de passo, clicáveis
  Quando você vai?                                              ← um passo por vez, título-pergunta
  (calendário de ida e volta)
  ──────────────────────────────────────────────
  [ Pular ]                         [ Buscar ]                  ← rodapé fixo
```

- **Gatilho:** os campos ficam visíveis lado a lado também no celular, cada um com rótulo pequeno e valor (ou placeholder). Tocar em um abre a folha **já naquele passo**.
- **Abas de passo** no topo da folha mostram número (ou ✓ quando preenchido), rótulo e valor escolhido. São clicáveis, porque a pessoa pode querer ir direto ao terceiro passo.
- **Um passo por vez** no corpo, com o título em forma de pergunta. A pergunta orienta melhor que um rótulo seco.
- **Rodapé fixo** com "Pular" ou "Próximo" (secundário) e **"Buscar" sempre visível e ativo**. Perguntas opcionais nunca bloqueiam a busca.
- **Avanço automático** quando a escolha já é a confirmação:

| Tipo de escolha | Avança? | Por quê |
|---|---|---|
| Valor único (cidade, perfil, profissional) | Sim, na hora | Tocar "Próximo" depois de escolher dobra os toques sem ganho |
| Intervalo (ida e volta, início e fim) | Só depois da segunda data, com ~250ms de atraso | A primeira data não é a resposta completa. O atraso deixa a pessoa ver o período marcado antes da troca, senão parece que "pulou sozinho" |
| Seleção múltipla (comodidades, categorias) | Não. Precisa de "Próximo" | Só a pessoa sabe quando terminou de escolher |
| Último passo | Não troca de passo; deixa "Buscar" em evidência | Avançar para fora da folha sem ação explícita surpreende |

```ts
const proximo = { onde: 'quando', quando: 'quem', quem: null } as const

function escolher(passo: Passo, valor: Valor) {
  atualizar(passo, valor)
  if (passo === 'quando' && !valor.volta) return       // intervalo: espera a segunda data
  const prox = proximo[passo]
  if (prox) setTimeout(() => irPara(prox), passo === 'quando' ? 250 : 0)
}
```

- **No desktop** a mesma lógica vale com um painel suspenso sob a barra: escolheu a cidade, o painel de datas abre sozinho.
- **Estado:** ao buscar, os valores vão para a URL (para compartilhar e voltar). Reabrir a folha mostra o que já foi escolhido, com "Limpar" no último passo.
- **Acessibilidade:** `role="dialog"` com rótulo, `aria-current="step"` na aba ativa, `Esc` fecha, o foco vai para o título do passo novo quando ele troca, e o calendário é navegável pelo teclado.

### Formulário em etapas

**Quando usar:** mais de 7 ou 8 campos com grupos naturais (cadastro de empresa ou parceiro, checkout, criação de anúncio, onboarding), ou quando as etapas seguintes dependem das respostas anteriores. **Quando não usar:** formulário curto (dividir 4 campos em 2 passos só acrescenta cliques) e edição de dados que já existem (aí é uma página com seções, porque a pessoa quer mudar um campo, não percorrer tudo).

- **Progresso com nomes**, e não só "Passo 2 de 5": "Empresa · Endereço · Plano · Revisão". De 3 a 5 etapas. Nomes dizem quanto falta e o que vem.
- **Uma ideia por etapa**, com o título como tarefa ou pergunta ("Onde fica o seu estabelecimento?").
- **O fácil primeiro.** Comece pelo que a pessoa sabe de cabeça e deixe documentos e uploads para o fim, com opção "enviar depois". Quem já investiu esforço tende a concluir.
- **Valide ao avançar cada etapa**, e não só no fim. Foque o primeiro erro.
- **"Voltar" nunca perde dados.** Salve o rascunho a cada etapa (no servidor quando a pessoa pode trocar de aparelho, localmente nos outros casos) e ofereça retomar: "Continue seu cadastro: faltam 2 etapas".
- **Uma URL por etapa** (`/cadastro/endereco`), para o botão voltar do navegador funcionar como a pessoa espera.
- **Revisão final** com "Editar" em cada bloco, que leva à etapa e volta direto para a revisão.
- **Rodapé fixo no celular** com "Voltar" (secundário) e "Continuar" (primário). Na última etapa o verbo fica específico: "Enviar cadastro", "Pagar R$ 49,90".
- **Fim que conta o que acontece agora** (pico-final): "Recebemos seu cadastro. Analisamos em até 2 dias úteis e avisamos por e-mail."

### Prévia pública de conteúdo pago

**O problema:** o conteúdo pago está protegido no banco, então a busca e as listagens de quem ainda não comprou mostram pouco ou nada. Justamente quem precisa ser convencido vê um produto vazio (ver R5 em `anti-padroes.md`).

**O princípio:** mostre que o conteúdo existe e quanto ele vale. Guarde o que é o valor em si.

| Tipo de produto | Público (prévia) | Só para quem tem acesso |
|---|---|---|
| Guia de viagem | nome, categoria, foto, bairro, "tem cupom" | endereço, horários, código do cupom, dicas, roteiro dia a dia |
| Curso | títulos e duração das aulas, 1 aula aberta | vídeos, materiais, certificado |
| Relatório ou base de dados | sumário, contagens, 1 gráfico de amostra | dados completos, exportação |
| Templates | miniatura, descrição, formatos | o arquivo editável |

- **Implementação segura:** uma rota, view ou função dedicada que devolve **só** os campos da prévia (no Postgres/Supabase, uma função `security definer` ou uma view com colunas escolhidas; numa API, um DTO próprio). Não afrouxe a permissão da tabela inteira: um `select *` esquecido vaza tudo o que é pago.
- **Mesma cara do item completo:** mesma foto, mesmo título, mesmo cartão. Só os campos fechados ganham um cadeado pequeno ou o texto "Disponível no guia". A pessoa precisa enxergar o produto, e não uma versão de segunda classe.
- **Números concretos vendem:** "128 lugares, 41 com cupom" convence mais que "Muitos lugares incríveis".
- **Ação no contexto**, sem modal de venda agressivo ao tocar: o item abre um detalhe de prévia com o que a compra libera e um botão com verbo e preço ("Desbloquear o guia · R$ 29,90").
- **Evite blur sobre texto falso.** Parece truque, e o texto embaralhado às vezes aparece no leitor de tela ou no código-fonte.
- **Quem já tem acesso** vê a mesma listagem, completa, sem nenhum selo de venda.

### Continue de onde parou

**O que é:** um atalho para a última coisa útil que a pessoa estava fazendo: o guia que estava lendo, o dia 2 do roteiro, a aula 7 do curso, o rascunho do cadastro, a última busca.

**Por que importa:** reduz o tempo até o valor na segunda visita e é o que diferencia a página de descoberta para quem está logado sem criar uma segunda home (ver R4 em `anti-padroes.md`).

- **Onde fica:** numa faixa fina no topo de Descobrir para quem está logado, como primeiro cartão de "Meus itens" e, em SaaS B2B, como "Recentes" na home e no ⌘K.
- **Específico:** nome do item + onde parou + progresso. "Curso de vendas · Aula 7 de 12 · 58%", "Roteiro em família · Dia 2", "Busca: 12 a 15 jan · casal".
- **Um toque leva direto ao ponto** (deep link para a aula, o dia, a etapa), e não para a página inicial do item.
- **Pouco:** 1 item em destaque e no máximo 2 ou 3 secundários. Mais que isso vira outra vitrine.
- **Some quando não ajuda:** dispensável com um "✕", desaparece quando o item é concluído e não aparece para quem não tem histórico (nada de faixa vazia "Você ainda não começou nada").
- **Dados:** guarde o último ponto no servidor quando o valor atravessa aparelhos (comprou no computador, usa no celular). Buscas recentes podem ficar no `localStorage`.

## Erros

- **Desfazer é melhor que confirmar.** Arquivar, mover, marcar e até excluir itens comuns: execute e ofereça "Desfazer" por alguns segundos (soft delete).
- **Confirmação só para o irreversível**, com o nome do objeto e a consequência explícita, e o botão repetindo o verbo ("Excluir 12 faturas").
- **Mensagem de erro = o que aconteceu + por quê (se ajudar) + o que fazer.** "Não foi possível enviar o convite: o e-mail ana@empresa já faz parte do workspace." Nunca "Erro 500", "Algo deu errado" sozinho, ou culpa no usuário.
- **Nunca perca o trabalho do usuário:** rascunho salvo localmente, aviso ao sair com alterações não salvas, dados do formulário mantidos após um erro.

## Onboarding

- Meça e otimize o **tempo até o primeiro valor**. Tudo que não leva até ele pode esperar.
- Cadastro mínimo (e-mail + senha ou SSO). Perguntas de perfil depois, poucas, e só se mudarem a experiência.
- Checklist de ativação com 3–5 passos que levam ao "aha", visível no dashboard até ser concluído ou dispensado.
- Templates e dados de exemplo para não começar do zero.
- Empty states que ensinam, e convites para o time no momento em que colaborar faz sentido (não no primeiro minuto).
- Comemore os marcos com sobriedade: um ✓ animado, uma mensagem curta e o próximo passo. Nada de confete em tela cheia em ferramenta B2B.
- Em produto de consumidor, o onboarding é ainda mais curto: deixe a pessoa ver o conteúdo antes de pedir cadastro. Ver `produto-consumidor.md`.

## Permissoes

- **Desabilitar ou esconder?** Esconda o que a pessoa nunca vai ter acesso (área de admin para um membro comum). Desabilite com explicação (tooltip "Só administradores podem exportar") o que ela pode vir a ter, porque isso ensina que existe.
- **Limites de plano:** mostre o uso antes de bater no limite (medidor, aviso aos 80%). No limite, explique no contexto o que acontece e o que o upgrade libera. Nunca bloqueie a pessoa de ver e exportar os próprios dados.
- **Recursos de planos superiores:** um selo pequeno ("Pro") + uma prévia do valor, em vez de um cadeado com modal de venda agressivo. O mesmo raciocínio vale para conteúdo pago (ver "Prévia pública de conteúdo pago" em [Padrões de fluxo](#fluxos)).
- **Trial:** dias restantes visíveis mas discretos (na sidebar), com destaque crescente perto do fim.

## Teclado

Atalhos são um dos maiores sinais de produto de alto nível, e custam pouco:

- `⌘K` / `Ctrl+K` abre a command palette. `/` foca a busca. `Esc` fecha e volta.
- `C` cria (o item principal da tela atual), `E` edita, `J`/`K` ou setas navegam, `Enter` abre, `X` seleciona.
- `?` mostra a folha de atalhos.
- Mostre os atalhos onde eles se aplicam: em tooltips, nos itens de menu e no ⌘K. É assim que as pessoas aprendem.
- Foco gerenciado: ao abrir modal, o foco vai para o primeiro campo; ao fechar, volta ao gatilho. Ordem de tab lógica.

## Acessibilidade

Acessibilidade é qualidade percebida: interface acessível é mais clara para todo mundo.

- Contraste AA: texto ≥ 4,5:1, texto grande (≥ 18px ou 14px bold) e componentes de UI ≥ 3:1. Os tokens das direções já respeitam isso. O cuidado está em não colocar `--text-tertiary` em texto importante, e em reconferir as telas antigas quando um token ou classe global muda.
- Cor nunca é o único sinal: status com ícone ou texto além da cor, erros com ícone e mensagem, gráficos com rótulos.
- Foco visível em tudo que é interativo (`:focus-visible` de `assets/base.css`).
- Elementos nativos (`button`, `a`, `input`, `label`) em vez de `div` clicável. `aria-label` em botões só com ícone.
- Alvos de no mínimo 24×24px (WCAG 2.2), com 32px ou mais como padrão no mouse e 44px no toque.
- `prefers-reduced-motion` respeitado. `prefers-color-scheme` como tema inicial quando houver claro e escuro. `prefers-reduced-transparency` respeitado quando houver vidro.
- Textos redimensionáveis até 200% sem quebrar o layout. Nada de altura fixa em container de texto.

## Responsivo

- **Desktop é o principal** na maioria dos SaaS B2B, mas o mobile precisa funcionar para consultas e ações rápidas. Quando o uso principal é no celular (consumidor, trabalho de campo, uso na rua), o mobile **é** o produto: desenhe-o primeiro e siga `produto-consumidor.md`.
- Breakpoints de referência: 640, 768, 1024, 1280, 1536.
- Sidebar vira drawer (botão de menu na topbar) abaixo de 1024px. Em apps de uso mobile frequente, use uma barra de abas inferior com 3 a 5 destinos, igual em todas as páginas de quem está logado.
- Tabelas: primeira coluna fixa + rolagem horizontal, ou conversão em lista de cards com os 2–3 campos mais importantes.
- Faixa de KPIs: de 4 colunas para 2×2 e depois rolagem horizontal com snap.
- Modais viram sheets de baixo para cima em telas pequenas. Alvos de toque de 44px.
- Nunca dependa de hover para informação essencial no mobile.
- **Não esconda opções para economizar altura.** O que tem campos no desktop continua com campos (compactos) no celular. Um botão único que esconde três opções faz a pessoa achar que só existe uma (ver R6 em `anti-padroes.md`).
- Teste em 375px tocando nos fluxos, e não só olhando o print. Ver `verificacao.md`.

## Microcopy

O texto é metade da interface. Português natural e preciso vale tanto quanto um bom espaçamento.

- **Sentence case** em títulos, botões e menus ("Criar novo projeto", e não "Criar Novo Projeto").
- **Verbos específicos** nos botões: "Salvar alterações", "Convidar 3 pessoas", "Exportar relatório". O rótulo diz o que acontece ao clicar.
- **Fale com a pessoa** (você) e assuma a responsabilidade pelos erros do sistema ("Não conseguimos carregar…").
- **Seja breve:** corte "por favor", "com sucesso", "clique aqui". "Cliente criado" basta.
- **Sem jargão técnico** para usuários não técnicos ("Falha na sincronização" em vez de "Webhook timeout 504").
- **Sem marketing dentro do app:** "Desbloqueie todo o seu potencial" não tem lugar numa tela de configurações.
- **Números e datas** localizados (ver `dados-e-graficos.md`).
- **Consistência de termos:** se é "cliente" num lugar, não vira "conta" em outro.
- **Placeholders com exemplo real**, e não com a repetição do rótulo.
- **Perguntas como título de passo** em fluxos guiados ("Para onde você vai?", "Quem vai com você?"): orientam melhor que rótulos secos.
- **Empty states e erros** com tom humano e útil, sem piadinha forçada.
