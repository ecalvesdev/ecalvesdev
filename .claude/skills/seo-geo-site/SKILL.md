---
name: seo-geo-site
description: Faz uma página ou site aparecer no Google (SEO) e ser recomendado por ChatGPT, Gemini, Claude e Perplexity (GEO, também chamado de AEO). Escolhe as palavras-chave pelo jeito que o cliente busca e corrige o que impede a página de ser lida — noindex, página que só aparece com JavaScript, título e descrição, canonical, dados estruturados (empresa, pessoa, curso, produto, negócio local, perguntas frequentes), robots.txt bloqueando as IAs, sitemap, llms.txt. Faz pelo navegador, ou guia passo a passo, o cadastro no Google Search Console e no Bing, e orienta o conteúdo e as menções que fazem a IA recomendar a marca. Tem partes extras de SEO local (Perfil da Empresa, avaliações), conteúdo e palavras-chave, loja virtual, backlinks e auditoria de SEO para vender a um cliente. Use quando pedirem SEO, "aparecer no Google", "ranquear", "o ChatGPT recomendar meu curso/negócio", GEO, AEO, llms.txt, SEO local, Google Meu Negócio, artigo para blog, backlinks, SEO de loja virtual ou auditoria de SEO.
---

# SEO e GEO: aparecer no Google e nas respostas das IAs

Você vai deixar uma página (ou site) pronta para ser **encontrada no Google** e **lida, entendida e recomendada pelas
IAs** (ChatGPT, Gemini, Claude, Perplexity, o resumo de IA do Google). Quem pede, provavelmente, não programa: fale em
português simples e explique cada item em uma frase.

- **SEO** (otimização para buscadores): o Google conseguir ler, entender e mostrar a página quando alguém pesquisa.
- **GEO** (otimização para IAs generativas; também chamado de AEO): a IA ler a página, entender **quem é a marca, o
  que vende e para quem**, e citar ou recomendar quando alguém pergunta "qual o melhor curso de…", "quem faz… em
  Fortaleza?".

Seja honesto com o dono desde o começo: **a parte técnica é a base, não a garantia.** Sem ela, nada acontece; com
ela, o Google leva de dias a semanas para mostrar a página, e a IA só passa a recomendar a marca quando encontra
conteúdo útil e **outras fontes falando dela** (parte 6). Ninguém pode prometer primeira posição.

## Regras (leia antes de mexer em qualquer coisa)

1. **Não mude o visual, os textos visíveis nem a ordem da página.** O que esta skill mexe fica, quase tudo, no
   cabeçalho (`<head>`) — o visitante não vê. Exceções, sempre com o **OK do dono**: texto alternativo das imagens,
   uma página "Sobre" ou de perguntas frequentes, e o H1 quando ele não existir.
2. **Título, descrição e qualquer texto novo que você escrever: mostre ao dono e espere o OK** antes de publicar.
   Use as palavras que o cliente dele usaria para buscar ("curso de web design com IA", "dentista em Recife").
3. **Não quebre o rastreio** (Pixel da Meta, Google Analytics/Tag Manager, Clarity, TikTok): não remova nem troque o
   código deles. Antes e depois, compare: os mesmos scripts de rastreio têm que continuar na página.
4. **Nunca invente dado** nos dados estruturados: nada de nota, número de avaliações, preço, carga horária ou
   endereço que não sejam reais. Dado estruturado falso pode tirar a página do Google.
5. **Garanta uma cópia antes** (commit no Git ou cópia da pasta) e **peça confirmação antes de publicar.**
6. **O que depende de painel** (Search Console, Bing, domínio/DNS, Cloudflare, hospedagem, Perfil da Empresa) fica
   fora do código. Pergunte ao dono como ele prefere:
   - **Você faz pelo navegador:** só se esta conversa tiver uma ferramenta que controla um navegador (por exemplo,
     o Claude no Chrome, o `/browser` do Antigravity ou o modo agente do ChatGPT). Faça um passo por vez, dizendo o
     que vai fazer, e espere o OK antes de salvar, enviar ou mudar qualquer coisa. **Login, senha e código de
     verificação são sempre do dono:** quando aparecer a tela de entrar, pare e espere ele entrar; nunca digite
     senha nem código, e conta nova quem cria é ele.
   - **Você guia:** diga exatamente onde clicar, um passo por vez, e espere ele avisar que fez.

   Mudar DNS pode derrubar site e e-mail: confira todos os registros antes (parte 4) e só acrescente o que foi
   pedido (ex.: o TXT do Google), sem apagar nem trocar os outros.
7. No fim, **sempre** entregue o relatório (modelo no final).

## 1. Entenda o projeto

Descubra pelo código e pergunte só o que não der para descobrir:
- **Tipo:** HTML/CSS/JS puro · React/Vite (Bolt e os projetos antigos do Lovable) · TanStack Start (os projetos
  novos do Lovable) · Next.js · Astro · WordPress/Elementor (use Yoast ou Rank Math para quase tudo desta skill).
- **Se o site é do Lovable:**
  - **Base:** os projetos criados desde maio de 2026 usam TanStack Start, que monta a página no servidor; os
    anteriores, e os copiados de um modelo ou projeto antigo, usam React + Vite. Na dúvida, pergunte no chat do
    Lovable: "What stack is this project on?".
  - **Título e descrição:** "Lovable App" e "Lovable Generated Project" são os do modelo: troque. Eles começam
    valendo para o site inteiro, e cada página pode ter os seus.
  - **Endereço:** o `nome.lovable.app` pode aparecer no Google, mas o endereço com o nome do workspace
    (`nome.workspace.lovable.app`) nunca aparece. Para a marca, publique em domínio próprio.
  - **Página vazia no Ctrl+U** e **Search Console:** veja as partes 3.1 e 5.
- **Domínio e endereços:** qual é o domínio principal e o que ele mostra hoje; onde ficam as páginas de venda
  (mesmo domínio, subdomínio como `lp.`, pasta); se existe `www`.
- **Quais páginas devem aparecer no Google** (página principal, páginas de curso/produto/serviço, blog, sobre) e
  **quais NÃO devem** (obrigado, checkout, propostas para clientes, área de membros, testes, cópias antigas).
- **O negócio, em uma frase:** o que vende, para quem, onde (se for local), e as 3 a 5 buscas que o cliente faria.
- **O que é real e pode entrar nos dados estruturados:** nome da empresa, CNPJ e endereço (se aparecem no site),
  nome de quem ensina/atende, preço atual, número de aulas, avaliações reais (de onde vêm).

**Partes extras (9):** se o negócio atende numa cidade/região, se o dono quer conteúdo/blog, se é loja virtual,
se a pergunta é sobre links, ou se o pedido é **só analisar o site de um cliente** (auditoria para vender), use
também a parte extra correspondente. Aplique só o que fizer sentido para o projeto.

## 2. Diagnóstico

Rode o verificador no site publicado (precisa de Node 20 ou mais novo; não instala nada; só lê, como o Google). O
caminho é o da pasta desta skill, não a do projeto:

```
node <pasta desta skill>/scripts/verificar-seo.mjs https://dominio.com.br/ [https://dominio.com.br/outra-pagina …]
```

Ele confere cada página (noindex, canonical, título, descrição, H1, idioma, Open Graph, dados estruturados, imagens
sem descrição, se o texto existe sem JavaScript — e reconhece a página que o Lovable pré-renderiza só para os robôs)
e o site (HTTPS, `www`, `robots.txt` — inclusive se bloqueia os robôs das IAs —, `sitemap.xml`, `llms.txt`). Depois
revise o **código do projeto**: o verificador não vê o que não foi publicado.

**Se você não consegue rodar o verificador** (sem terminal ou sem internet), confira à mão:
Para ver o que o Google e as IAs recebem, abra a página e use "Ver código-fonte" (Ctrl+U no Windows,
Cmd+Option+U no Mac) e procure ali o título, o texto principal, `noindex`, `canonical` e `application/ld+json` (no
Lovable, a página vazia aqui pode ser normal: parte 3.1). Abra também `https://dominio/robots.txt`,
`https://dominio/sitemap.xml` e `https://dominio/llms.txt`. Teste rápido do Google: pesquise
`site:dominio.com.br` — nada aparece = nada indexado.

Monte a tabela (✅ ok · ⚠️ atenção · ❌ problema), **mostre ao dono antes de corrigir** e comece pelos ❌: um único
`noindex` esquecido anula todo o resto.

## 3. A página (o que o Google e as IAs leem)

### 3.1 Bloqueios — o que impede de aparecer
- **`noindex`:** `<meta name="robots" content="noindex">` ou o cabeçalho `X-Robots-Tag: noindex` dizem ao Google
  para não mostrar a página. Muita IA e muito construtor de página deixam isso ligado ("modo rascunho", "não
  indexar", "Discourage search engines" no WordPress). **Tirar nas páginas que devem aparecer; deixar** nas de
  obrigado, checkout, propostas, área de membros e testes. Página que deve aparecer:
  `<meta name="robots" content="index, follow, max-image-preview:large">`.
- **Site React/Vite com várias páginas (Bolt, Lovable antigo) — cuidado dobrado:** todas as páginas usam o mesmo
  `index.html`, então **tudo o que vai nele vale para o site inteiro.** Nunca coloque ali canonical, og:url,
  `noindex` nem dados de um curso/produto específico: um canonical para a home faz o Google descartar as outras
  páginas, e um `noindex` posto para esconder o "obrigado" esconde o site todo. Esses itens precisam ser **por
  página** (pré-renderização, ou o `<head>` de cada rota gerado no build); sem isso, deixe o canonical de fora. No
  Lovable antigo, o que cada página põe no `<head>` pelo JavaScript chega aos robôs pela pré-renderização dele. No
  **TanStack Start** (Lovable novo), cada rota tem o próprio `head()`: título, descrição, canonical e Open Graph
  vão ali.
- **`robots.txt` com `Disallow: /`** bloqueia o site inteiro.
- **Cloudflare:** se o site passa pelo Cloudflare, confira em *Security → Settings → (filtro "Bot traffic") → AI
  Crawler and Agent access policies*: **Search** e **Agent** têm que estar em *Allow* para a marca aparecer nas
  respostas das IAs. **Training** (treino) é escolha do dono. Esse bloqueio por firewall **não aparece no
  robots.txt.** Já o "robots.txt gerenciado" do Cloudflare só proíbe os robôs de **treino** (GPTBot, ClaudeBot,
  Google-Extended, CCBot…) e acrescenta `Content-Signal: search=yes,ai-train=no` — os de busca continuam liberados.
- **Página que só aparece com JavaScript** (o problema mais comum em sites React/Vite, como os do Bolt): o HTML
  chega quase vazio e o texto é montado no navegador. O Google até roda o código depois, mas indexa pior e mais
  tarde; **os robôs das IAs (ChatGPT, Claude, Perplexity) em geral não rodam JavaScript — veem a página em
  branco.** É o problema mais grave para GEO.
  - **Conferir:** Ctrl+U → o título e o texto principal têm que estar no código.
  - **Resolver:** HTML puro e Astro já vêm prontos · Next.js: páginas estáticas ou do servidor (evite a página
    inteira com `"use client"`) · Vite + React: pré-renderizar no build (ex.: vite-react-ssg ou
    vite-prerender-plugin — confira a documentação atual) ou, para landing page, gerar a versão em HTML estático ·
    sem acesso ao código: serviço de pré-renderização (ex.: Prerender.io).
  - **Lovable publicado pelo próprio Lovable não precisa de nada disso.** O projeto novo (TanStack Start) já monta
    a página no servidor. O antigo (React + Vite) é pré-renderizado pelo Lovable só para os robôs verificados
    (Google, Bing, as IAs e as prévias de link): por isso o Ctrl+U e os verificadores comuns mostram a página
    vazia, **sem ser problema.** Confira o que o Google recebe no Search Console → Inspeção de URL → Testar URL
    publicada → Ver página testada. Para todo visitante e ferramenta receber a página pronta, migre para TanStack
    Start: no chat do Lovable, `/` → *Migrate to TanStack Start* (custa de 10 a 35 créditos; o site no ar só muda
    quando publicar de novo; dá para desfazer pelo histórico). Exportado para outra hospedagem (Vercel, Netlify…),
    o projeto antigo perde essa pré-renderização: resolva como acima.
- **Cópias da mesma página** (`/v1`, `/teste`, `/promo` igual à `/`, `index-old.html`): o Google não sabe qual
  mostrar e divide a força entre elas. Esconda as cópias (`noindex`) ou aponte o canonical (3.3) para a oficial.

### 3.2 Palavras-chave, título e descrição
**Antes do título: descubra como o cliente busca.** O Google mostra a página para a busca que ela responde. Por
isso, o título e a descrição usam as palavras que o cliente digita, e não o slogan da marca.
1. Pergunte ao dono qual é o serviço principal e, se ele atende numa região, a cidade ou o bairro.
2. Digite o serviço no Google e anote o que o autocompletar sugere e as "Pesquisas relacionadas" no fim da página
   (ex.: "dentista em boa viagem", "implante dentário preço recife").
3. Escolha **uma busca principal por página** e 2 ou 3 parecidas.
4. A principal vai no título, na descrição, no H1 e no texto, de forma natural. As parecidas entram nos subtítulos
   e nas perguntas frequentes. Repetir a palavra à força piora.
5. Depois de 2 a 4 semanas, o Search Console (Desempenho → Consultas) mostra as buscas reais que já trazem a
   página. Ajuste o texto com base nelas.

Não invente volume de busca nem prometa posição no Google.

- **Título (`<title>`), até ~60 caracteres:** o que é + para quem/onde + marca. Ex.:
  `Web Designer do Futuro · Curso de web design com IA | Upward Academy` ·
  `Clínica Sorriso · Dentista em Recife (Boa Viagem) | Implante e clareamento`.
  Um título diferente por página. É o que aparece no Google e na aba do navegador — o visitante não vê na página.
- **Descrição (`<meta name="description">`), ~140 a 160 caracteres:** a promessa em linguagem de gente, com a
  busca principal. O Google pode trocar, mas usa muito.
- **Um único `<h1>` visível** com o assunto da página (pode ser a headline). Sem H1, ou com vários H1, a página
  fica mais confusa para o Google e para a IA.
- **Idioma:** `<html lang="pt-BR">`.

### 3.3 Endereço oficial (canonical) e redirecionamentos
- Cada página tem **um** endereço oficial: `<link rel="canonical" href="https://dominio.com.br/pagina/">` — com
  `https`, sem parâmetros (`?utm_…`, `?fbclid=…`), sempre igual (com ou sem barra no fim, mas igual).
- **`www` e sem `www`:** um redireciona para o outro (301/308). **`http`** redireciona para **`https`**.
- Anúncio com `?utm_source=…` não cria página nova se o canonical estiver certo.

### 3.4 Prévia do link (Open Graph)
`og:title`, `og:description`, `og:image` (1200×630, endereço completo com https), `og:url` e `og:type`. É a prévia no
WhatsApp, Instagram, LinkedIn — e mais um sinal claro do que é a página.

Modelo pronto: `assets/head-seo.html` (copie e ajuste).

### 3.5 Dados estruturados (o "RG" da página para o Google e as IAs)
Um bloco `<script type="application/ld+json">` no `<head>` que diz, em formato de máquina, **quem é a empresa, quem é
a pessoa, o que está à venda e as perguntas frequentes**. É o que mais ajuda a IA a entender a marca sem ambiguidade.
- Use o tipo certo: **Organization** (ou EducationalOrganization para escola) + **Person** (fundador, professor,
  profissional) em todo o site · **Course** (curso) · **Product** (produto físico ou digital com preço) ·
  **LocalBusiness** ou o tipo específico (Dentist, BeautySalon, LegalService…) para negócio com endereço ·
  **Service** para prestação de serviço · **FAQPage** com as perguntas **que aparecem na página**.
- **Ligue tudo com `@id`:** a empresa e a pessoa têm um `@id` fixo (ex.: `https://dominio.com.br/#org`) e as
  outras páginas apontam para ele. Assim a IA entende que o curso, a página de vendas e o Instagram são da mesma
  marca.
- **`sameAs`:** links oficiais da marca (Instagram, YouTube, LinkedIn, Google Meu Negócio). Liga a empresa às
  outras fontes que falam dela.
- **Só dado real (regra 4)** e só o que está visível na página. Nos modelos, tudo em MAIÚSCULAS (inclusive
  preço, telefone e horário) é para trocar pelo dado real ou apagar — nunca publique o modelo como está.
- **Nota e avaliações (`aggregateRating`):** nunca na empresa/negócio local do próprio site (o Google não mostra
  estrela de avaliação que o site publica sobre si mesmo e pode punir como marcação enganosa); só em curso ou
  produto com avaliações reais visíveis na página.
- **Não gera mais "destaque visual":** o Google deixou de mostrar o resultado especial de curso (2025) e as
  perguntas em sanfona do FAQ (maio de 2026), para todos os sites. Mesmo assim vale pôr Course e FAQPage: é texto
  pronto, em formato de pergunta e resposta, que ajuda o Google e as IAs a entender e citar a marca.
- **Validar:** cole a página em https://validator.schema.org e no Teste de Pesquisa Aprimorada do Google
  (https://search.google.com/test/rich-results).

Modelo pronto: `assets/schema-organizacao-pessoa.html` (copie e ajuste).
Modelo pronto: `assets/schema-curso.html` (copie e ajuste).
Modelo pronto: `assets/schema-produto.html` (copie e ajuste).
Modelo pronto: `assets/schema-negocio-local.html` (copie e ajuste).
Modelo pronto: `assets/schema-servico.html` (copie e ajuste).
Modelo pronto: `assets/schema-faq.html` (copie e ajuste).

### 3.6 Imagens
- Texto alternativo (`alt`) que descreve a imagem nas imagens que **contam algo** (foto do professor, print do
  produto, antes e depois). Imagem decorativa: `alt=""`. **Isso aparece para leitores de tela: peça o OK do dono.**
- Nome de arquivo com palavras (`curso-web-design-ia.webp`, não `IMG_2034.png`), tamanho e formato leves (WebP),
  `width` e `height` no `<img>`.

### 3.7 Velocidade e celular
O Google mede a experiência (Core Web Vitals). Página lenta perde posição e visitante. Se estiver lenta (teste em
https://pagespeed.web.dev), trate com a skill de otimização de páginas — sem mexer no visual nem no rastreio.

## 4. O site (os arquivos que todo buscador e IA procura)

### 4.1 `robots.txt` (na raiz do domínio)
Libera os buscadores e as IAs e aponta o sitemap.
- **Para tirar uma página do Google, use `noindex` e NÃO bloqueie no robots.txt:** bloqueada, o Google não enxerga o
  `noindex` e a página pode aparecer assim mesmo ("indexada, mas bloqueada pelo robots.txt"). `Disallow` só para o
  que não precisa ser lido de jeito nenhum (área de membros com login, `/api`).
- **Cada robô segue só o grupo com o nome dele** (ou o `*`, se não houver): se criar um grupo para um robô, repita
  nele os `Disallow` do `*`.
- Os robôs que importam para IA: **OAI-SearchBot** (busca do ChatGPT), **Claude-SearchBot** (busca do Claude),
  **PerplexityBot** (busca do Perplexity) — esses precisam estar liberados; **GPTBot**, **ClaudeBot**, **CCBot** e
  **Applebot-Extended** são de **treino** (escolha do dono — mas a marca que nunca foi lida não entra no que a IA
  "sabe"). **ChatGPT-User**, **Claude-User** e **Perplexity-User** abrem a página quando alguém pede, e podem não
  seguir o robots.txt.
- **Google:** o resumo de IA e o Modo IA do Google usam o mesmo Googlebot da busca — estar bem no Google já é o
  GEO do Google. **Google-Extended** controla só o uso no Gemini (treino e respostas do app Gemini); bloquear pode
  tirar a marca das respostas do app Gemini.

Modelo pronto: `assets/robots.txt` (copie e ajuste).

### 4.2 `sitemap.xml`
A lista das páginas que devem aparecer (só elas — nada de obrigado, checkout, teste). Aponte no `robots.txt` e
envie no Search Console.

Modelo pronto: `assets/sitemap.xml` (copie e ajuste).

### 4.3 `llms.txt`
Um resumo da marca em texto simples, feito para as IAs lerem: quem é, o que vende, para quem, links das páginas
principais e perguntas frequentes. **Seja honesto com o dono:** é uma proposta recente (llmstxt.org), ainda não é
padrão oficial, o Google já disse que não usa na Busca e nenhuma IA garante que lê — mas custa 10 minutos, não atrapalha nada e já é usado por várias
empresas. Use os mesmos textos aprovados da página (nada de prometer o que a página não promete).

Modelo pronto: `assets/llms.txt` (copie e ajuste).

### 4.4 Domínio principal e estrutura
- **O domínio principal precisa ter uma página de verdade** sobre a marca (quem é, o que vende, quem está por trás,
  perguntas frequentes) — não redirecionar para link da bio, Linktree ou página de vendas temporária. É a página
  que o Google e as IAs usam como "fonte oficial" da marca. A bio pode ficar em `dominio.com.br/bio`.
- Páginas de venda podem ficar num subdomínio (`lp.dominio.com.br`) ou em pastas — o importante é ter canonical
  certo e estar no sitemap.
- **Antes de mudar DNS** (para apontar o domínio para outra hospedagem): liste **todos** os registros. Os de e-mail
  (MX, SPF, DKIM) não podem mudar, e registros como `mail.` ou `ftp.` que apontam para o domínio principal precisam
  continuar indo para o servidor antigo. Anote os valores antigos para poder voltar.

## 5. Cadastro nos buscadores (sem isso, demora muito mais)

Antes, pergunte (regra 6): **"Quer que eu faça esses cadastros pelo navegador? Você só entra nas contas e aprova
cada passo. Ou prefere que eu te guie?"** Sem uma ferramenta de navegador nesta conversa, guie.

**No Lovable**, o item 1 sai pelo próprio Lovable: publique, ligue o domínio próprio e, em *More → Analytics →
SEO & AI*, conecte o Search Console no cartão *Google searches* (ou peça no chat). Ele verifica o site e envia o
sitemap.

1. **Google Search Console** (https://search.google.com/search-console): adicionar a propriedade do tipo
   **Domínio** (cobre `www`, subdomínios e `http/https` de uma vez). Ele pede um registro TXT no DNS, que vai no
   painel do domínio (pelo navegador ou pelo dono, regra 6). Depois: **Sitemaps → enviar**
   `https://dominio.com.br/sitemap.xml` e **Inspeção de URL → Solicitar indexação** nas páginas principais.
2. **Bing Webmaster Tools** (https://www.bing.com/webmasters): dá para **importar do Search Console** em um clique.
   Importa para GEO: **o ChatGPT usa o próprio robô e também resultados de outros buscadores, como o Bing,** e o
   Copilot é do Bing. Em *AI Performance* o Bing mostra quantas vezes o site foi citado no Copilot. Na importação,
   os sitemaps do Search Console vêm junto: confira em *Sitemaps* e, se não veio, envie o mesmo endereço.
3. **Negócio local:** **Perfil da Empresa no Google** (Google Meu Negócio) com o mesmo nome, endereço e telefone do
   site — é o que aparece no Maps e em "perto de mim". A verificação que o Google pede é sempre do dono.
4. **Google Analytics (opcional):** não ajuda a aparecer no Google. Ele serve para medir de onde vêm as visitas.
   Se o site ainda não tem e o dono quiser, ele cria a propriedade e te passa o ID (G-…). Você coloca a tag no
   `<head>` sem mexer no rastreio que já existe.
5. Depois de 1 a 2 semanas: confira no Search Console (pelo navegador, se o dono quiser) se as páginas
   foram indexadas e quais buscas já trazem visitas.

## 6. GEO além do código (o que faz a IA recomendar a marca)

A IA recomenda quem ela **entende** e quem ela **vê sendo citado** em vários lugares. O código abre a porta; isto
faz ela entrar:
- **Mesma identidade em todo lugar:** o mesmo nome, a mesma descrição de uma frase e os mesmos links no site,
  Instagram, YouTube, LinkedIn, Google Meu Negócio e plataformas. A IA junta as peças pelo nome.
- **Responda as perguntas que as pessoas fazem para a IA,** com texto de verdade na página (não só imagem):
  "Qual o melhor curso de X para iniciante?", "Quanto custa?", "Precisa saber Y?", "X ou Z, qual escolher?",
  "Quem faz X em [cidade]?". Uma pergunta = um título + uma resposta direta de 2 a 4 frases.
- **Página "Sobre"** e **uma página por produto/curso/serviço** (além das páginas de anúncio), com o que é, para
  quem é, o que inclui, preço e perguntas frequentes.
- **Conteúdo que vira referência:** artigos e vídeos ("como fazer X", "X vs Y", "quanto ganha um…"), estudos de
  caso com números reais. YouTube conta muito (o Google e as IAs leem títulos, descrições e legendas).
- **Ser citado fora do site:** avaliações reais (Google, Reclame Aqui, plataforma do curso), entrevistas, podcasts,
  parcerias, listas de "melhores" do nicho, perguntas respondidas em fóruns e grupos. **Sem comprar avaliação nem
  fazer spam** — isso derruba a marca nas buscas e nas IAs.
- **Medir:** uma vez por mês, faça as mesmas perguntas no ChatGPT, Gemini, Perplexity e Claude e anote quem
  aparece. No Analytics, visitas vindas de `chatgpt.com` (ou `utm_source=chatgpt.com`), `perplexity.ai`,
  `gemini.google.com`, `copilot.microsoft.com` e `claude.ai` mostram que a IA já está mandando gente. No Bing
  Webmaster Tools, *AI Performance* mostra as citações no Copilot.

Modelo pronto: `assets/perguntas-teste-ia.md` (copie e ajuste).

## 7. Depois de corrigir

1. Rode o diagnóstico de novo e confira que os ❌ viraram ✅.
2. **Compare o rastreio:** os mesmos scripts (Pixel, Analytics, Tag Manager, Clarity) continuam lá, iguais.
3. Abra a página no computador e no celular: nada mudou para o visitante.
4. Publique **com o OK do dono** e confira de novo no endereço publicado (cache pode atrasar alguns minutos).

## 8. Relatório final (sempre)

Entregue ao dono, em linguagem simples:

```
SEO e GEO — [domínio] — [data]

O que estava impedindo (antes → agora)
- [ex.: página de vendas com noindex → liberada]
- …

O que foi feito
- Título / descrição / canonical: [páginas]
- Dados estruturados: [tipos, por página]
- robots.txt / sitemap.xml / llms.txt: [criado/ajustado]
- Rastreio conferido: [igual / o que foi checado]

Feito pelo navegador (se você escolheu assim)
- [x] [ex.: Google Search Console: propriedade Domínio, sitemap enviado, indexação pedida]
- [x] [ex.: Bing Webmaster Tools: importado do Search Console]

O que ainda depende de você (com o caminho exato)
- [ ] Google Search Console (propriedade Domínio + sitemap), se não foi feito acima
- [ ] Bing Webmaster Tools (importar do Search Console), se não foi feito acima
- [ ] [Cloudflare: liberar robôs de IA / verificar o Perfil da Empresa no Google / …]

Próximos passos de conteúdo (GEO)
- [3 a 5 ações concretas para este negócio]

Expectativa: o Google costuma levar de dias a semanas para mostrar as páginas; a IA passa a recomendar quando
encontra conteúdo útil e outras fontes citando a marca. Repetir o teste das perguntas em 30 dias.
```

## 9. Partes extras (use só quando o caso pedir)

Cada parte vale para um tipo de projeto. Leia a que se aplica e ignore as outras: uma landing page de anúncio quase
nunca precisa de nenhuma; um dentista precisa da A; uma loja, da C; e um pedido de "analisar o site do meu cliente"
segue a E (que só lê, não corrige).

- **A · SEO local:** abra `referencias/seo-local.md`.
- **B · Conteúdo e palavras-chave:** abra `referencias/conteudo-e-palavras-chave.md`.
- **C · Loja virtual:** abra `referencias/loja-virtual.md`.
- **D · Links e menções:** abra `referencias/links-e-mencoes.md`.
- **E · Auditoria para vender:** abra `referencias/auditoria-para-cliente.md`.
