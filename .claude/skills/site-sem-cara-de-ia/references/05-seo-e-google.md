# SEO e Google: aparecer na busca e medir as visitas

SEO tem duas partes: o que vai **dentro do código** da página (feito na criação) e o que se configura **nas ferramentas do Google** depois de publicar. As duas são necessárias.

## Parte 1: dentro do código (toda página)

Modelo completo pronto para copiar: `assets/head-modelo.html`.

| Item | Como deve ser |
|---|---|
| `<title>` | Único por página, 50 a 60 caracteres: o que é + onde/para quem + marca. Ex.: "Implante Dentário em Fortaleza · Clínica Sorriso Pleno". Nunca "Vite App", "Home" ou "Document". |
| Meta descrição | 140 a 160 caracteres, com a promessa e um convite. É o texto cinza no Google. Ex.: "Implantes com avaliação gratuita e tomografia na clínica. Atendimento em até 7 dias. Agende pelo WhatsApp." |
| Um `<h1>` | Só um por página, com a promessa principal e, se fizer sentido, a palavra que as pessoas buscam. |
| H2 e H3 | Uma seção, um `<h2>`. Subtópicos em `<h3>`. Sem pular níveis. Título que só parece título mas está em `<div>` vira `<h2>` (mantendo o visual). |
| `<html lang="pt-BR">` | Em todas as páginas. |
| URL canônica | `<link rel="canonical" href="https://seudominio.com.br/">`: o endereço oficial da página (evita conteúdo duplicado entre www e sem www, com e sem barra). |
| Open Graph | `og:title`, `og:description`, `og:image` (1200×630, JPG/PNG, de preferência abaixo de 300 KB, **endereço completo com https**), `og:url`, `og:type`, `og:locale` (pt_BR). É o "cartãozinho" do link no WhatsApp, Instagram e Facebook. |
| Twitter/X | `twitter:card` = `summary_large_image`. |
| Favicon | `favicon.ico` (32×32) ou `icon.svg`, `apple-touch-icon.png` (180×180) e `site.webmanifest` com ícones 192 e 512. Com a logo do cliente. |
| `theme-color` | Cor da barra do navegador no celular (a cor de fundo da marca). |
| Imagens | `alt` descritivo, nomes de arquivo com palavras ("clareamento-dental.webp"). |
| Links internos | Texto do link que diz o destino ("ver tratamentos de implante"), não "clique aqui". |
| Dados estruturados | JSON-LD do tipo do negócio (LocalBusiness e subtipos: Dentist, BeautySalon, LegalService, RealEstateAgent, Restaurant, HealthClub, AccountingService…) com nome, endereço, telefone, horário, site e redes. Ajuda a aparecer com informações no Google. Teste em search.google.com/test/rich-results. |
| `robots.txt` | Na raiz do site, liberando o Google e apontando o sitemap. Cuidado com `Disallow: /`: bloqueia o site inteiro. |
| `sitemap.xml` | Lista de todas as páginas públicas. Gere com `python3 scripts/gerar_sitemap.py dist/ https://seudominio.com.br`. |
| Página 404 | Página de erro no visual do site, com botão para o início. |
| HTTPS | Obrigatório. Sem cadeado, o Google rebaixa e o navegador avisa "Não seguro". |
| www ou sem www | Escolha um endereço oficial e redirecione o outro para ele (modelo no `.htaccess` e na configuração da hospedagem). |
| Velocidade e celular | Contam para a posição no Google. Ver `04-imagens-e-velocidade.md` e `03-celular-e-acessibilidade.md`. |

### Sites em React, Vite, Lovable, Bolt (SPA)

Esses sites montam o conteúdo com JavaScript: o HTML que chega no Google e no WhatsApp vem quase vazio. Para SEO de verdade:
- Use pré-renderização ou geração estática (SSG): Astro, Next.js (export estático), vite-plugin-prerender ou `react-snap`.
- No mínimo, coloque título, meta descrição e Open Graph **direto no `index.html`** (o WhatsApp não executa JavaScript).
- Confira com "Inspecionar URL" no Search Console, depois em "Testar URL publicada" e "Ver página testada".

### Palavras-chave sem exagero

- Descubra como o cliente busca: "dentista implante Fortaleza", "salão de beleza Moema". Use a busca do Google (as sugestões ao digitar e "As pessoas também perguntam").
- Coloque a palavra principal no título da aba, no H1, na meta descrição, em um H2 e no texto, de forma natural.
- Para negócio local: cidade e bairro no texto, no título e nos dados estruturados.
- Nada de repetir palavra-chave à força: o Google penaliza.

## Parte 2: ferramentas do Google (depois de publicar)

Faça nesta ordem. Tudo é gratuito.

### 1. Google Search Console (o Google conhecer e indexar o site)

1. Acesse **search.google.com/search-console** com a conta Google do cliente (ou dê acesso a ela depois).
2. **Adicionar propriedade:**
   - **Domínio** (recomendado): vale para www, sem www, http e https. Pede um registro **TXT** no DNS (onde o domínio foi comprado ou na Cloudflare). Copie o TXT, crie no DNS, aguarde alguns minutos e clique em Verificar.
   - **Prefixo de URL** (mais fácil): vale só para aquele endereço exato. Verifique com a meta tag (`<meta name="google-site-verification" content="…">` no `<head>`), com um arquivo HTML na raiz ou pelo Google Analytics.
3. **Sitemaps:** no menu, envie `sitemap.xml` (o endereço completo é https://seudominio.com.br/sitemap.xml). Status precisa ficar "Sucesso".
4. **Inspeção de URL:** cole o endereço da página inicial → "Solicitar indexação". Repita para as páginas principais.
5. **Acompanhe:**
   - **Páginas** (indexação): quais páginas estão no Google e por que alguma ficou de fora.
   - **Desempenho:** cliques, impressões, posição média e as buscas que trazem gente.
   - **Experiência / Core Web Vitals:** velocidade real dos visitantes.
   - **HTTPS** e **Segurança e ações manuais:** precisam estar sem problemas.
6. Leva de alguns dias a algumas semanas para aparecer. Indexar não garante posição: conteúdo bom, velocidade e Perfil da Empresa ajudam.

**Bing:** em **bing.com/webmasters**, use "Importar do Google Search Console". Leva um minuto e coloca o site também no Bing e no Yahoo.

### 2. Perfil da Empresa no Google (antigo Google Meu Negócio)

Para negócio com endereço ou que atende numa região, é o que faz aparecer no **Google Maps** e no quadro da direita da busca. Muitas vezes traz mais cliente que o próprio site.

1. Acesse **business.google.com** (ou pesquise o nome da empresa no Google/Maps e clique em "Adicionar sua empresa").
2. Preencha:
   - **Nome:** o nome real da empresa, exatamente como na fachada. Não acrescente palavras-chave ao nome (é contra as regras e pode suspender o perfil).
   - **Categoria principal:** a mais específica possível ("Dentista", "Salão de beleza", "Escritório de advocacia"). Depois, categorias secundárias.
   - **Endereço** (ou área de atendimento, se atende na casa do cliente).
   - **Telefone/WhatsApp, site e horários** (inclusive feriados).
   - **Serviços, produtos, descrição** (750 caracteres, sem link e sem promoção).
3. **Verificação:** o Google pede por telefone, e-mail, vídeo mostrando o local ou carta. Siga o que ele oferecer.
4. **Fotos:** fachada, interior, equipe, trabalhos (pelo menos 10, reais, boas).
5. **Avaliações:** peça aos clientes satisfeitos (gere o link em "Pedir avaliações") e **responda todas**, inclusive as negativas, com educação.
6. **Mantenha igual em todo lugar:** nome, endereço e telefone idênticos no site (rodapé e dados estruturados), no perfil e nas redes. O Google confia mais quando bate.
7. Publique novidades e fotos de tempos em tempos.

### 3. Google Analytics 4 (medir quantas pessoas visitam e o que fazem)

1. Acesse **analytics.google.com** → Administrador → Criar → Propriedade (fuso de São Paulo, moeda Real).
2. Crie um **fluxo de dados da Web** com o endereço do site. Copie o **ID de medição** (começa com `G-`).
3. Instale no `<head>` de todas as páginas (modelo com aviso de cookies em `assets/cookies-e-analytics.html`). Alternativa: Google Tag Manager (contêiner `GTM-…`), útil quando há vários pixels.
4. **Teste:** abra o site e veja em Relatórios → **Tempo real** se você aparece.
5. **Eventos importantes:** marque como "evento principal" o que é conversão: clique no WhatsApp, clique no telefone, envio de formulário, clique no botão de compra. O modelo em `assets/cookies-e-analytics.html` já envia `clique_whatsapp`, `clique_telefone` e `envio_formulario`.
6. Ligue o Analytics ao Search Console (Administrador → Links do produto) para ver as buscas dentro do Analytics.
7. **LGPD:** Analytics usa cookies. Tenha política de privacidade e aviso de cookies, e carregue o Analytics só depois do aceite (o modelo já faz isso).

**Microsoft Clarity** (clarity.microsoft.com, gratuito): mapas de calor e gravações de sessão, ótimo para ver onde as pessoas travam. Também precisa estar na política de privacidade e no aviso de cookies.

**Pixel do Meta / Google Ads:** só se o cliente anuncia. Instale pelo gerenciador de anúncios ou pelo Tag Manager e **não mexa** em pixel já instalado sem pedir.

### 4. PageSpeed Insights (velocidade)

1. Acesse **pagespeed.web.dev**, cole o endereço e analise.
2. Olhe primeiro a aba **Celular**.
3. **Dados de usuários reais** (no topo) só aparecem quando o site tem visitas suficientes. Abaixo, o **diagnóstico** do laboratório.
4. Metas: LCP até 2,5 s, CLS até 0,1, INP até 200 ms; nota 80+ (verde a partir de 90).
5. As sugestões da lista ("Exibir imagens em formatos modernos", "Reduzir JavaScript não usado", "Elementos que bloqueiam a renderização") se resolvem com o guia `04-imagens-e-velocidade.md`.

Outras ferramentas úteis: **Lighthouse** (no Chrome: DevTools → Lighthouse), **Teste de pesquisa aprimorada** (search.google.com/test/rich-results), **validator.schema.org**, e o **depurador de compartilhamento do Facebook** (developers.facebook.com/tools/debug) para atualizar a prévia do link.

## Depois de alguns dias

- Search Console: as páginas foram indexadas? Alguma com erro?
- Analytics: as visitas e os eventos (cliques no WhatsApp) estão aparecendo?
- Perfil da Empresa: verificado? Com fotos e as primeiras avaliações?
- PageSpeed: a nota real (de usuários) apareceu? Está verde?
