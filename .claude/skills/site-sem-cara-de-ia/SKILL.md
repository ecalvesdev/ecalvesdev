---
name: site-sem-cara-de-ia
description: Cria, revisa e prepara para publicação sites e landing pages feitos com IA (vibe coding) para que pareçam feitos por um profissional, e não "feitos por IA". Cobre design sem os clichês de IA (gradiente roxo, travessões, emojis como ícone, frases genéricas, fonte padrão), textos naturais e regras de publicidade de cada profissão, versão de celular, imagens otimizadas e velocidade, SEO completo (título, meta descrição, prévia no WhatsApp, favicon, sitemap, robots, dados estruturados), configuração do Google (Search Console, Perfil da Empresa no Google, antigo Google Meu Negócio, Google Analytics 4 e PageSpeed), segurança, LGPD, acessibilidade e checklist de entrega. Inclui auditoria automática da página. Use quando pedirem para criar um site ou landing page, deixar um site profissional ou sem cara de IA, revisar ou auditar uma página, fazer o checklist antes de publicar, colocar o site no Google, configurar SEO, Search Console, sitemap, Google Meu Negócio ou Analytics, ou deixar um site mais rápido.
---

# Site sem cara de IA

Esta skill guia a criação e a revisão de sites e landing pages feitos com IA para que o resultado tenha acabamento de profissional: visual próprio, textos naturais, funcionando bem no celular, rápido, encontrado no Google, seguro e dentro da lei.

Quem usa normalmente **não é programador**. Fale em português simples, explique cada decisão em uma frase e traduza todo termo técnico na primeira vez que aparecer.

## As 12 regras de ouro (valem sempre)

1. **Nada inventado.** Nunca crie depoimentos, números ("+5.000 clientes"), prêmios, certificações, preços, endereços, CNPJ ou nomes de equipe. Pergunte. Se faltar, use dado de exemplo bem marcado (`(00) 0000-0000`, "Av. Exemplo, 100") e avise que precisa trocar antes de publicar.
2. **A marca manda no visual.** Cores, fontes e estilo vêm da logo, do Instagram e do nicho do cliente, nunca do padrão da IA. Sem gradiente roxo/violeta, sem fonte Inter por padrão, sem vidro fosco em tudo.
3. **Sem travessão (—) nos textos.** Use vírgula, ponto, dois-pontos ou parênteses. Sem emoji em título e sem emoji no lugar de ícone.
4. **Texto de gente, não de robô.** Nada de "eleve", "desbloqueie", "jornada", "próximo nível", "não é apenas X, é Y". Escreva como o dono do negócio fala, com fatos concretos.
5. **Celular primeiro.** Teste em 360px e 390px: sem rolagem lateral, texto legível (16px ou mais), botões com 44px de altura.
6. **Imagens leves.** WebP no tamanho em que aparecem (no máximo 2×), com `width`, `height`, `alt` e `loading="lazy"` abaixo do topo.
7. **Um botão principal por tela,** com verbo específico ("Agendar avaliação pelo WhatsApp"). Todos os links e botões funcionando.
8. **SEO em toda página:** título único, meta descrição, um H1, prévia do link (Open Graph com imagem), favicon com a logo, idioma `pt-BR`.
9. **Nenhuma chave secreta no código do site** (OpenAI, Stripe secreta, `service_role` do Supabase, senha de e-mail). Tudo que está no site, qualquer pessoa vê.
10. **Lei e conselhos:** política de privacidade, aviso de cookies quando houver rastreamento, CNPJ e contato para quem vende, e as regras de publicidade da profissão (CRM, CRO, OAB, CRECI…).
11. **Nada pisca, pula ou trava.** Página sem estilo aparecendo no primeiro segundo, elementos que surgem e somem, animação que atrapalha ler: corrigir.
12. **Conferir antes de entregar.** Rode `scripts/auditar_site.py`, corrija, confira no navegador e só então diga que está pronto.

## Modo 1: criar um site ou landing page do zero

### Passo 1: entender o negócio (briefing)

Antes de escrever código, descubra (em no máximo duas rodadas de perguntas; se a pessoa já mandou algo, não pergunte de novo):
- **Negócio:** o que faz, cidade/bairro (ou se é online), diferenciais reais, tempo de mercado.
- **Público:** quem é o cliente ideal e o que ele quer resolver.
- **Objetivo da página:** a única ação principal (chamar no WhatsApp, agendar, comprar, preencher formulário, ligar).
- **Profissão regulamentada?** Saúde, advocacia, imóveis, nutrição, psicologia, educação física… (muda o que pode ser dito).
- **Identidade:** logo (de preferência em SVG ou PNG transparente), cores, fontes, Instagram, sites de referência de que gosta.
- **Conteúdo real:** fotos do local, da equipe e dos trabalhos; depoimentos com autorização; números verdadeiros; serviços e preços (se for mostrar).
- **Contatos:** WhatsApp, telefone, e-mail, endereço, horário, redes, CNPJ.
- **Publicação:** já tem domínio e hospedagem? Qual (Vercel, Netlify, Hostinger…)?

Se a pessoa não tiver tudo, siga com dados de exemplo marcados e liste no fim o que falta.

### Passo 2: direção visual

- Tire a paleta da logo: cor principal, cor de apoio e fundo. Regra 60-30-10 (60% fundo, 30% apoio, 10% destaque).
- Escolha um par de fontes com a cara do nicho (ideias em `references/01-design-sem-cara-de-ia.md`). No máximo 2 famílias.
- Defina o clima pelo nicho: saúde e beleza pedem claro e acolhedor; advocacia e contabilidade, sóbrio e com cantos retos; academia, contraste e energia; tecnologia, pode ser escuro.
- Varie a composição das seções (texto e imagem lado a lado, faixa cheia, lista numerada, grade de tamanhos diferentes). Nada de tudo centralizado com a mesma grade de 3 cartões.
- Fotos reais ou geradas por IA bem dirigidas, com a mesma luz e o mesmo tratamento, integradas ao fundo (recorte, máscara, sangria), nunca coladas num retângulo sem relação com o layout.
- Ícones de uma família só (Lucide, Phosphor, Tabler).
- Antes de construir, leia `references/01-design-sem-cara-de-ia.md`.

### Passo 3: textos

- Estrutura de landing page que funciona: promessa (H1) → frase de apoio → botão → prova (números reais, avaliações, fotos) → como funciona → serviços/oferta → dúvidas reais (FAQ) → chamada final → rodapé completo.
- H1 concreto: o quê, para quem, onde. "Implantes dentários em Fortaleza com avaliação gratuita" vence "Seu sorriso merece o melhor".
- Verbos específicos nos botões. Nada de "Saiba mais" e "Clique aqui".
- Profissões regulamentadas: sem promessa de resultado, registro profissional visível, cuidado com preço e "antes e depois".
- Detalhes, lista de clichês e regras por conselho: `references/02-textos-e-conteudo.md`.

### Passo 4: construir

Parta do modelo `assets/pagina-modelo.html` (head completo e estrutura do corpo). Padrões obrigatórios:

**Estrutura e SEO**
- `<html lang="pt-BR">`, `<meta charset="utf-8">`, viewport sem bloquear zoom.
- `<title>` de 50 a 60 caracteres e meta descrição de 140 a 160, únicos por página.
- Open Graph completo com `og:image` 1200×630 (endereço completo com https), `twitter:card`, link canônico, `theme-color`.
- Favicon com a logo (`favicon.ico`/`icon.svg`, `apple-touch-icon` 180×180, `site.webmanifest`).
- Dados estruturados JSON-LD do tipo do negócio, com nome, endereço, telefone e horário iguais aos do rodapé e do Perfil da Empresa no Google.
- `<header>`, `<nav>`, `<main>`, `<footer>`; um único `<h1>`; `<h2>` por seção; `<h3>` dentro delas.
- `robots.txt` e `sitemap.xml` (gere com `scripts/gerar_sitemap.py`), página `404.html` no visual do site (`assets/404-modelo.html`).
- Site em React/Vite/Lovable/Bolt: título, descrição e Open Graph direto no `index.html` e, se o SEO importa, pré-renderização (ver `references/05-seo-e-google.md`).

**Navegação e links**
- Logo do topo sempre clicável, levando ao início (`<a href="/" aria-label="Nome, voltar ao início">`).
- Todo link com destino real; âncoras (`#servicos`) apontando para ids que existem.
- WhatsApp: `https://wa.me/55DDDNUMERO?text=Mensagem%20codificada` (só dígitos, com 55 e DDD).
- Links externos em nova aba com `rel="noopener noreferrer"`.

**Celular e acessibilidade**
- Comece pelo celular e acrescente regras para telas maiores. `clamp()` nas fontes, `max-width` nos containers, nada de largura fixa grande nem `100vw`.
- Seções de tela cheia com `100svh` (e `100vh` antes, como reserva).
- Botão flutuante de WhatsApp sem cobrir conteúdo, sumindo no rodapé e na área de agendamento.
- Contraste 4,5:1, foco visível, `alt` em toda imagem, `<label>` em todo campo, `aria-label` em botão de ícone, link "Pular para o conteúdo", respeito a "reduzir movimento".
- Detalhes: `references/03-celular-e-acessibilidade.md`.

**Imagens, fontes e velocidade**
- Fotos em WebP com `srcset` (800, 1200, 1920), `width`/`height`, `loading="lazy"` abaixo do topo; a imagem do topo com `fetchpriority="high"` e sem lazy. Converta com `scripts/otimizar_imagens.py`.
- Vídeo de fundo comprimido (até ~5 MB), `muted playsinline loop autoplay` e `poster`. YouTube só carrega no clique.
- Fontes em WOFF2, `font-display: swap`, só os pesos usados.
- Scripts com `defer`; nada de biblioteca carregada sem uso; animar só `transform` e `opacity`.
- Evitar a "piscada" de entrada: o estilo carrega antes do conteúdo aparecer (CSS no `<head>` ou o corpo escondido até o estilo estar aplicado).
- Detalhes: `references/04-imagens-e-velocidade.md`.

**Segurança e LGPD**
- Nenhuma chave secreta no código; `.env` no `.gitignore` e fora da pasta publicada.
- Formulário com validação, proteção contra spam (Cloudflare Turnstile ou campo isca) e envio por serviço confiável.
- Rodapé com política de privacidade (`assets/politica-de-privacidade-modelo.md`), termos (quando vende), CNPJ, endereço e contato.
- Analytics, Pixel e Clarity só depois do aceite no aviso de cookies (`assets/cookies-e-analytics.html`).
- Cabeçalhos de segurança na hospedagem (`assets/htaccess-modelo.txt`, `assets/vercel-modelo.json`, `assets/_headers`).
- Detalhes: `references/06-seguranca-e-lgpd.md`.

Construa por partes e mostre cedo: topo primeiro, aprovação, depois o resto.

### Passo 5: conferir

1. Rode a auditoria automática na pasta do site (de preferência na pasta gerada pelo build):
   ```bash
   python3 scripts/auditar_site.py caminho/da/pasta
   ```
   Corrija todos os ❌ e o máximo de ⚠️. Rode de novo até ficar limpo.
2. Confira no navegador o que a auditoria não vê (a lista sai no fim do relatório): 360px e 390px sem rolagem lateral, primeiro segundo sem piscar, todos os botões clicados, console sem erros vermelhos, prévia do link no WhatsApp.
3. PageSpeed (pagespeed.web.dev) na aba celular: LCP até 2,5 s, nota 80+.
4. Use `references/08-checklist-completo.md` como lista final.

### Passo 6: publicar e configurar o Google

1. Publique a pasta gerada pelo build (nunca a pasta com `node_modules` ou `.env`). Hospedagem, domínio, www e HTTPS: `references/07-publicacao-e-entrega.md`.
2. Gere o sitemap com o domínio final: `python3 scripts/gerar_sitemap.py dist/ https://dominio.com.br`.
3. Rode a auditoria pela URL publicada: `python3 scripts/auditar_site.py https://dominio.com.br` (confere HTTPS, cabeçalhos, robots, sitemap, 404 e arquivos expostos).
4. Configure, nesta ordem (passo a passo em `references/05-seo-e-google.md`):
   - **Google Search Console:** verificar o domínio, enviar o sitemap, solicitar indexação da página inicial.
   - **Bing Webmaster Tools:** importar do Search Console.
   - **Perfil da Empresa no Google** (antigo Google Meu Negócio), para negócio local: categoria, endereço, horário, fotos, link do site, avaliações.
   - **Google Analytics 4:** instalar com o aviso de cookies e marcar os cliques no WhatsApp e os formulários como eventos principais.
   - **PageSpeed Insights:** medir e guardar o resultado.
5. Entregue ao cliente os acessos e um resumo do que foi configurado (`references/07-publicacao-e-entrega.md`).

Não publique nem altere configurações de domínio, Google ou hospedagem sem a pessoa pedir; quando for preciso, explique o passo a passo para ela fazer ou faça só com o ok dela.

## Modo 2: revisar ou consertar um site que já existe

1. **Guarde uma cópia** antes de mexer (commit no Git ou pasta `site-backup-AAAA-MM-DD`).
2. **Descubra o tipo de projeto:** HTML puro, Vite/React, Next.js, Lovable/Bolt (código no repositório) ou WordPress/Elementor (aí oriente o caminho no painel em vez de editar arquivos).
3. **Rode a auditoria** na pasta (ou na URL, se só houver o site no ar) e abra a página no navegador em celular e computador.
4. **Mostre o relatório** com o que encontrou, em ordem de importância, antes de corrigir. Se a pessoa já pediu "corrige tudo", corrija e mostre o relatório no fim.
5. **Corrija nesta ordem:** o que quebra (celular, links, botões, chaves expostas) → SEO e prévia do link → velocidade e imagens → textos (travessões, clichês, dados de exemplo) → acabamento.
6. **Regras da revisão:**
   - Não redesenhe sem pedir. Os sinais visuais de IA (gradiente roxo, emojis como ícone, fonte padrão) entram como **sugestão** no relatório, a menos que a pessoa tenha pedido para tirar a cara de IA.
   - Não mexa em scripts de rastreamento (Pixel do Meta, gtag/GTM, Clarity), em links de checkout, preços nem ofertas sem pedir. Conte quantas vezes `fbq`, `gtag`, `clarity` e `gtm` aparecem antes e depois: os números precisam bater.
   - Depois de cada grupo de correções, confira que a página abre e funciona e rode a auditoria de novo.

## Sinais de site feito por IA (consulta rápida)

**Visual:** gradiente roxo/violeta · fundo escuro com neon em qualquer nicho · vidro fosco em tudo · tudo centralizado · grade de 3 cartões iguais com ícone em cima · emojis como ícone · ícones misturados · só fonte Inter ou do sistema · todo título com gradiente · botão pílula com gradiente e brilho · cantos muito redondos em tudo · sombra cinza pesada · foto de banco genérica ou colada num retângulo · ilustração 3D e "blobs" · animação igual em todos os blocos · favicon e título padrão ("Vite App") · "© 2024 Company".

**Texto:** travessões · "eleve", "desbloqueie", "potencialize", "jornada", "próximo nível", "sem esforço", "não é apenas…" · trios de adjetivos · perguntas retóricas em série · exclamações demais · emoji em título · inglês esquecido ("Get started") · números e depoimentos inventados · lorem ipsum e "[Seu Nome]".

**Técnico:** sem favicon · sem meta descrição e sem prévia no WhatsApp · vários H1 · rolagem lateral no celular · imagens de vários MB · links `href="#"` · logo que não leva ao início · WhatsApp com número de exemplo · sem política de privacidade · chave de API no JavaScript · página que pisca na entrada · HTML vazio em site React (o Google não vê nada).

## Ferramentas desta skill

| Arquivo | Para quê |
|---|---|
| `scripts/auditar_site.py` | Auditoria automática (pasta, arquivo .html ou URL). Só usa Python padrão. Mostra erros, atenção, sugestões e o que está ok, mais a lista do que conferir no navegador. `--saida relatorio.md` salva; `--json` para máquina. |
| `scripts/gerar_sitemap.py` | Cria `sitemap.xml` e `robots.txt` a partir da pasta publicada e do domínio final. |
| `scripts/otimizar_imagens.py` | Converte JPG/PNG para WebP no tamanho certo (precisa do Pillow: `python3 -m pip install --user pillow`). `--atualizar-referencias` troca os nomes no código. |
| `assets/pagina-modelo.html` | Página com o `<head>` completo (SEO, prévia, ícones, fontes, JSON-LD) e a estrutura certa do corpo. |
| `assets/cookies-e-analytics.html` | Aviso de cookies + Google Analytics 4 só depois do aceite + eventos de clique no WhatsApp, telefone e formulário. |
| `assets/404-modelo.html` | Página 404 no visual do site. |
| `assets/politica-de-privacidade-modelo.md` | Política de privacidade (LGPD) para adaptar. |
| `assets/robots.txt`, `assets/site.webmanifest` | Modelos. |
| `assets/htaccess-modelo.txt`, `assets/vercel-modelo.json`, `assets/_headers` | HTTPS, segurança, cache e 404 para Hostinger/Apache, Vercel e Netlify/Cloudflare. |
| `references/01-design-sem-cara-de-ia.md` | Sinais visuais de IA e como trocar; fundamentos; pares de fontes por nicho. |
| `references/02-textos-e-conteudo.md` | Pontuação, clichês, estrutura de textos, regras dos conselhos profissionais, CDC. |
| `references/03-celular-e-acessibilidade.md` | Responsividade, tamanhos de teste, acessibilidade. |
| `references/04-imagens-e-velocidade.md` | Imagens, vídeo, fontes, scripts, terceiros, cache, metas de velocidade. |
| `references/05-seo-e-google.md` | SEO no código e passo a passo de Search Console, Bing, Perfil da Empresa no Google, Analytics 4, Clarity e PageSpeed. |
| `references/06-seguranca-e-lgpd.md` | Chaves, banco, formulários, cabeçalhos, contas, LGPD. |
| `references/07-publicacao-e-entrega.md` | Hospedagem, domínio, testes depois de publicar, entrega ao cliente, manutenção. |
| `references/08-checklist-completo.md` | Checklist final completo (marca o que a auditoria já confere). |

Leia a referência da etapa antes de executá-la; não é preciso carregar todas de uma vez. Os scripts ficam na pasta desta skill: rode-os com o caminho completo (por exemplo `python3 ~/.claude/skills/site-sem-cara-de-ia/scripts/auditar_site.py pasta/`) ou a partir da pasta da skill.

No Windows o comando costuma ser `python` ou `py` no lugar de `python3`. Se a máquina não tiver Python, não trave: faça a conferência pelo `references/08-checklist-completo.md` (os itens com 🤖 são os que o script confere) e avise que a auditoria automática ficou de fora.

## Relatório final (modelo)

Ao terminar (criação ou revisão), entregue um resumo curto:

```
Página: <nome ou domínio>

✅ Feito
1. Versão de celular: a imagem do topo tinha 1200px fixos e fazia a página andar para o lado; agora se ajusta à tela.
2. Prévia no WhatsApp: título, descrição e imagem configurados.
3. ...

⚠️ Precisa de você
- Trocar o WhatsApp de exemplo (5500000000000) pelo número real.
- Enviar 3 depoimentos reais com autorização.

💡 Sugestões
- O gradiente roxo do topo é o padrão de sites feitos por IA; sugiro usar o vinho da logo.

📊 Auditoria: 0 erros · 2 atenção · 4 sugestões
⚡ PageSpeed (celular): nota 52 → 88 · LCP 5,1 s → 2,2 s
```

Para cada item: o que estava errado e o que mudou, em uma frase, sem jargão.

---
Skill criada pela **Upward Academy** · https://app.upwardacademy.com.br/app/templates · © 2026 Upward Academy. Uso permitido para criar sites próprios e de clientes; proibido revender ou redistribuir esta skill.
