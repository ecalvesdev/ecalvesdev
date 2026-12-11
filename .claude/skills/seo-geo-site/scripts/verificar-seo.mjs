#!/usr/bin/env node
// verificar-seo.mjs — diagnóstico de SEO e GEO de páginas publicadas (só lê, como o Google; não instala nada).
//
//   node <pasta desta skill>/scripts/verificar-seo.mjs https://dominio.com.br/ [https://dominio.com.br/outra-pagina …]
//
// Por página: status, noindex (meta e cabeçalho), bloqueio no robots.txt, título, descrição, canonical, H1, idioma,
// Open Graph, dados estruturados (JSON-LD), imagens sem alt e se o texto existe sem JavaScript (o que os robôs de IA
// veem). Por site: https, www, robots.txt (inclusive robôs de IA bloqueados), sitemap.xml, llms.txt e Cloudflare.
// Se o HTML vem vazio, pede a versão em Markdown que algumas hospedagens entregam (o Lovable, nos projetos React +
// Vite): se ela tem texto, a página é pré-renderizada para os robôs verificados e o aviso vira ⚠️, não ❌.
// Precisa de Node 20 ou mais novo (no 18 funciona, com um aviso "ExperimentalWarning" que pode ser ignorado).

const UA = 'Mozilla/5.0 (compatible; verificar-seo/1.2; +skill seo-geo-site)';
const ROBOS_IA = [
  ['OAI-SearchBot', 'busca do ChatGPT', true],
  ['Claude-SearchBot', 'busca do Claude', true],
  ['PerplexityBot', 'busca do Perplexity', true],
  ['GPTBot', 'treino da OpenAI', false],
  ['ClaudeBot', 'treino da Anthropic', false],
  ['CCBot', 'Common Crawl, usado em treino', false],
  ['Google-Extended', 'uso no Gemini', false],
  ['Applebot-Extended', 'treino da Apple', false],
];
const HOSPEDAGENS = /\.(vercel\.app|lovable\.app|netlify\.app|pages\.dev|github\.io|web\.app|firebaseapp\.com|onrender\.com|bolt\.host|framer\.website|webflow\.io)$/i;

const urls = process.argv.slice(2).filter((a) => /^https?:\/\//.test(a)).map((a) => new URL(a).href);
if (!urls.length) {
  console.log('Uso: node scripts/verificar-seo.mjs https://dominio.com.br/ [https://dominio.com.br/outra-pagina …]');
  process.exit(1);
}

const OK = '✅', AT = '⚠️ ', NO = '❌';
const total = { [OK]: 0, [AT]: 0, [NO]: 0 };
const linha = (icone, item, detalhe = '') => {
  total[icone]++;
  console.log(`  ${icone} ${item}${detalhe ? ` — ${detalhe}` : ''}`);
};

function erroLegivel(e) {
  const c = e?.cause?.code || e?.code || '', m = String(e?.cause?.message || e?.message || e);
  if (c === 'ENOTFOUND' || c === 'EAI_AGAIN') return 'domínio não encontrado (DNS)';
  if (/CERT|SSL|TLS/i.test(c + m)) return 'certificado https com problema';
  if (e?.name === 'TimeoutError' || /timeout/i.test(m)) return 'demorou mais de 20 s para responder';
  if (/redirect/i.test(m)) return 'redireciona em laço';
  if (c === 'ECONNREFUSED') return 'conexão recusada';
  return `não respondeu (${c || m.slice(0, 60)})`;
}
async function buscar(url, opcoes = {}) {
  try {
    const r = await fetch(url, { redirect: opcoes.seguir === false ? 'manual' : 'follow', headers: { 'user-agent': UA, accept: 'text/html,application/xhtml+xml,*/*' }, signal: AbortSignal.timeout(20000) });
    const texto = opcoes.corpo === false ? '' : await r.text();
    return { ok: true, status: r.status, url: r.url, headers: r.headers, texto };
  } catch (e) {
    return { ok: false, erro: erroLegivel(e) };
  }
}

// A página em Markdown, para quem pede (Accept: text/markdown). O Lovable entrega assim os projetos React + Vite,
// que ele pré-renderiza só para os robôs verificados. Sem essa versão, ou com menos palavras que o mínimo: null.
async function versaoMarkdown(url, minimo) {
  try {
    const r = await fetch(url, { headers: { 'user-agent': UA, accept: 'text/markdown' }, signal: AbortSignal.timeout(20000) });
    if (!r.ok || !/markdown/i.test(r.headers.get('content-type') || '')) return null;
    const corpo = (await r.text()).replace(/^\uFEFF?---\r?\n[\s\S]*?\r?\n---\r?\n/, '');
    const palavras = corpo.replace(/!?\[([^\]]*)\]\([^)]*\)/g, ' $1 ').split(/\s+/).filter((p) => /[\p{L}\p{N}]/u.test(p)).length;
    return palavras >= minimo ? { corpo, palavras } : null;
  } catch {
    return null;
  }
}

const ENT = { amp: '&', quot: '"', apos: "'", lt: '<', gt: '>', nbsp: ' ', ccedil: 'ç', Ccedil: 'Ç', atilde: 'ã', otilde: 'õ', aacute: 'á', eacute: 'é', iacute: 'í', oacute: 'ó', uacute: 'ú', acirc: 'â', ecirc: 'ê', ocirc: 'ô', agrave: 'à', ndash: '–', mdash: '—', middot: '·', rsquo: '’', lsquo: '‘', ldquo: '“', rdquo: '”', hellip: '…', raquo: '»', laquo: '«', bull: '•', copy: '©', reg: '®' };
const decodificar = (s) => s
  .replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n))
  .replace(/&#x([0-9a-f]+);/gi, (_, h) => String.fromCodePoint(parseInt(h, 16)))
  .replace(/&([a-z]+);/gi, (m, n) => ENT[n] ?? m);

// atributos de uma tag, com ou sem aspas
function atributos(tag) {
  const a = {};
  for (const m of tag.matchAll(/([a-z:_-]+)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+))/gi)) a[m[1].toLowerCase()] = decodificar(m[2] ?? m[3] ?? m[4] ?? '');
  return a;
}
const tags = (html, nome) => (html.match(new RegExp(`<${nome}\\b[^>]*>`, 'gi')) || []).map(atributos);
const meta = (html, chave, valor) => tags(html, 'meta').find((a) => (a[chave] || '').toLowerCase() === valor)?.content ?? null;

function textoVisivel(html) {
  const corpo = (html.match(/<body[\s\S]*<\/body>/i) || [html])[0];
  return decodificar(corpo.replace(/<(script|style|noscript|template|svg)[\s\S]*?<\/\1>/gi, ' ').replace(/<[^>]+>/g, ' '))
    .split(/\s+/).filter((p) => /[\p{L}\p{N}]/u.test(p));
}
const SO_DADOS = ['ListItem', 'Answer', 'Question', 'Offer', 'AggregateOffer', 'PostalAddress', 'GeoCoordinates', 'OpeningHoursSpecification', 'CourseInstance', 'Brand', 'AggregateRating', 'Rating', 'Review', 'Country', 'ImageObject', 'SearchAction', 'EntryPoint'];
const NAO_MARCA = ['WebSite', 'WebPage', 'FAQPage', 'Course', 'Product', 'BreadcrumbList', 'ItemList', 'Article', 'BlogPosting', 'VideoObject', 'Event', ...SO_DADOS];
function tiposJsonLd(html) {
  const blocos = [...html.matchAll(/<script\b[^>]*type\s*=\s*["']?application\/ld\+json["']?[^>]*>([\s\S]*?)<\/script>/gi)].map((m) => m[1]);
  const tipos = new Set(), erros = [];
  let notasNaMarca = false, notas = false;
  const andar = (n, pai) => {
    if (Array.isArray(n)) return n.forEach((x) => andar(x, pai));
    if (!n || typeof n !== 'object') return;
    const t = [].concat(n['@type'] || []);
    t.forEach((x) => tipos.add(x));
    if (n.aggregateRating || n.review) {
      notas = true;
      if (t.some((x) => !NAO_MARCA.includes(x))) notasNaMarca = true;
    }
    Object.values(n).forEach((v) => andar(v, t));
  };
  blocos.forEach((b, i) => {
    try { andar(JSON.parse(b)); } catch { erros.push(`bloco ${i + 1} com JSON inválido`); }
  });
  return { blocos: blocos.length, tipos: [...tipos].filter((t) => !SO_DADOS.includes(t)), erros, notas, notasNaMarca };
}

// robots.txt → grupos { agentes: [], regras: [[tipo, caminho]] } (RFC 9309, simplificado)
function lerRobots(texto) {
  const grupos = [];
  let atual = null, ultimaFoiAgente = false;
  for (const bruto of texto.split(/\r?\n/)) {
    const l = bruto.replace(/#.*/, '').trim();
    if (!l) continue;
    const i = l.indexOf(':');
    if (i < 0) continue;
    const chave = l.slice(0, i).trim().toLowerCase(), valor = l.slice(i + 1).trim();
    if (chave === 'user-agent') {
      if (!ultimaFoiAgente) { atual = { agentes: [], regras: [] }; grupos.push(atual); }
      atual.agentes.push(valor.toLowerCase());
      ultimaFoiAgente = true;
    } else {
      if (atual && (chave === 'allow' || chave === 'disallow')) atual.regras.push([chave, valor]);
      ultimaFoiAgente = false;
    }
  }
  return grupos;
}
function regrasDo(grupos, robo) {
  const proprios = grupos.filter((g) => g.agentes.includes(robo.toLowerCase()));
  return (proprios.length ? proprios : grupos.filter((g) => g.agentes.includes('*'))).flatMap((g) => g.regras);
}
function casa(padrao, caminho) {
  if (!padrao) return -1;
  const ancora = padrao.endsWith('$');
  const re = new RegExp('^' + padrao.replace(/\$$/, '').replace(/[.+?^{}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*') + (ancora ? '$' : ''));
  return re.test(caminho) ? padrao.length : -1;
}
// regra de maior prefixo; Allow vence no empate
function permitido(grupos, robo, caminho) {
  let melhor = { tam: -1, permite: true };
  for (const [tipo, padrao] of regrasDo(grupos, robo)) {
    const tam = casa(padrao, caminho);
    if (tam < 0) continue;
    const permite = tipo === 'allow';
    if (tam > melhor.tam || (tam === melhor.tam && permite)) melhor = { tam, permite };
  }
  return melhor.permite;
}

const robotsPorSite = new Map();

async function verificarSite(origem) {
  const u = new URL(origem);
  console.log(`\n■ Site ${u.host}`);

  const principal = await buscar(`${u.origin}/`, { corpo: false });
  if (!principal.ok) { linha(NO, 'o site não abre', principal.erro); return; }
  if (principal.status >= 500 || principal.status === 404) { linha(NO, 'o site não abre', `a página inicial responde ${principal.status}`); return; }
  if (principal.headers.get('server') === 'cloudflare' || principal.headers.get('cf-ray')) {
    linha(AT, 'site no Cloudflare', 'confira em Security → Settings → (filtro Bot traffic) → AI Crawler and Agent access policies: Search e Agent em Allow (esse bloqueio não aparece no robots.txt)');
  }

  // https
  if (u.protocol === 'http:') linha(NO, 'sem https', `${u.origin} — o site precisa abrir com https`);
  const http = u.protocol === 'http:' ? { ok: false, erro: 'pulado (endereço http)' } : await buscar(`http://${u.host}/`, { seguir: false, corpo: false });
  if (!http.ok) { if (u.protocol === 'https:') linha(AT, 'http://', http.erro); }
  else if ([301, 302, 307, 308].includes(http.status) && (http.headers.get('location') || '').startsWith('https://')) linha(OK, 'http → https', `redireciona (${http.status})`);
  else linha(NO, 'http → https', `http://${u.host} não redireciona para https (status ${http.status})`);

  // www (só no domínio registrado, não em subdomínios nem em endereços de hospedagem)
  const semWww = u.host.replace(/^www\./, '');
  const ehRaiz = !HOSPEDAGENS.test(semWww) && /^[^.]+\.(?:com|net|org|edu|art|app|dev|blog|adv|med|eng|arq|tec|ind|inf)\.br$|^[^.]+\.[a-z]{2,}$/i.test(semWww);
  if (ehRaiz) {
    const outro = u.host.startsWith('www.') ? semWww : `www.${semWww}`;
    const b = await buscar(`https://${outro}/`, { corpo: false });
    if (!b.ok) linha(AT, outro, `${b.erro} — quem digitar com/sem www cai em erro`);
    else {
      const ha = new URL(principal.url).host, hb = new URL(b.url).host;
      if (ha === hb) linha(OK, 'www e sem www', `os dois terminam em ${ha}`);
      else linha(AT, 'www e sem www', `${u.host} → ${ha} e ${outro} → ${hb}: escolha um e redirecione o outro`);
    }
  }

  // robots.txt
  const rob = await buscar(`${u.origin}/robots.txt`);
  let sitemaps = [];
  if (!rob.ok) linha(AT, 'robots.txt', rob.erro);
  else if (rob.status >= 500) linha(NO, 'robots.txt com erro de servidor', `status ${rob.status} — o Google para de rastrear o site enquanto isso durar`);
  else if (rob.status >= 400 || /<html/i.test(rob.texto.slice(0, 300))) linha(AT, 'robots.txt', `não existe (status ${rob.status}) — o site fica liberado, mas sem apontar o sitemap`);
  else {
    const grupos = lerRobots(rob.texto);
    robotsPorSite.set(u.origin, grupos);
    sitemaps = [...rob.texto.matchAll(/^\s*sitemap\s*:\s*(\S+)/gim)].map((m) => m[1]);
    const busc = ['Googlebot', 'Bingbot'].filter((r) => !permitido(grupos, r, '/'));
    if (busc.length) linha(NO, 'robots.txt bloqueia o site', `${busc.join(' e ')} ${busc.length > 1 ? 'não podem' : 'não pode'} ler a página inicial`);
    else linha(OK, 'robots.txt', 'buscadores liberados');
    const bloq = ROBOS_IA.filter(([r]) => !permitido(grupos, r, '/'));
    const busca = bloq.filter(([, , b]) => b), treino = bloq.filter(([, , b]) => !b);
    if (busca.length) linha(NO, 'robôs de BUSCA das IAs bloqueados', busca.map(([r, o]) => `${r} (${o})`).join(', ') + ' — a marca não aparece nessas respostas');
    if (treino.length) linha(AT, 'robôs de TREINO das IAs bloqueados', treino.map(([r, o]) => `${r} (${o})`).join(', ') + (/content-signal/i.test(rob.texto) ? ' — parece o robots.txt gerenciado do Cloudflare' : '') + ' (escolha do dono; a busca continua liberada)');
    if (!bloq.length) linha(OK, 'robôs de IA', 'liberados');
    if (!sitemaps.length) linha(AT, 'robots.txt sem linha "Sitemap:"', `acrescente: Sitemap: ${u.origin}/sitemap.xml`);
  }

  // sitemap.xml
  const lista = sitemaps.length ? sitemaps : [`${u.origin}/sitemap.xml`];
  let achou = false;
  for (const smUrl of lista) {
    const sm = await buscar(smUrl);
    if (!(sm.ok && sm.status < 400)) continue;
    const locs = [...sm.texto.matchAll(/<loc>\s*([^<]+?)\s*<\/loc>/gi)].length;
    if (/<sitemapindex/i.test(sm.texto)) { linha(OK, 'sitemap', `índice com ${locs} sitemap(s) em ${smUrl}`); achou = true; }
    else if (/<urlset/i.test(sm.texto)) { linha(OK, 'sitemap', `${locs} endereço(s) em ${smUrl}`); achou = true; }
  }
  if (!achou) linha(AT, 'sitemap.xml', `não encontrado em ${lista.join(', ')} (página única aparece sem ele, mas o sitemap acelera)`);

  // llms.txt
  const llms = await buscar(`${u.origin}/llms.txt`);
  if (llms.ok && llms.status < 400 && !/<html/i.test(llms.texto.slice(0, 300)) && llms.texto.trim().length > 50) linha(OK, 'llms.txt', 'existe');
  else linha(AT, 'llms.txt', 'não existe (opcional, mas ajuda as IAs a entender a marca)');
}

async function verificarPagina(url) {
  console.log(`\n■ Página ${url}`);
  const r = await buscar(url);
  if (!r.ok) return linha(NO, 'não abriu', r.erro);
  if ([401, 403, 429].includes(r.status)) return linha(AT, `status ${r.status}`, 'o servidor bloqueou este verificador (pode ser proteção contra robôs). Confira no Google Search Console → Inspeção de URL → Testar URL publicada; se o site usa Cloudflare, veja o aviso do site');
  if (r.status >= 400) return linha(NO, `status ${r.status}`, 'a página não abre');
  if (r.url !== url) linha(AT, 'redireciona', `${url} → ${r.url} (use o endereço final no canonical e no sitemap)`);
  const html = r.texto.replace(/<!--[\s\S]*?-->/g, '');

  // bloqueios
  const xr = (r.headers.get('x-robots-tag') || '').split(',').map((s) => s.trim());
  const xrGoogle = xr.filter((p) => !/^[a-z-]+bot\s*:/i.test(p) || /^googlebot\s*:/i.test(p)).join(', ');
  const robots = meta(html, 'name', 'robots') || '', gbot = meta(html, 'name', 'googlebot') || '';
  const NI = /noindex|\bnone\b/i;
  let bloqueada = false;
  if (NI.test(xrGoogle)) { bloqueada = true; linha(NO, 'noindex no cabeçalho', `X-Robots-Tag: ${xrGoogle} (configuração da hospedagem)`); }
  if (NI.test(robots) || NI.test(gbot)) { bloqueada = true; linha(NO, 'noindex na página', `${NI.test(robots) ? `robots="${robots}"` : `googlebot="${gbot}"`} — o Google não mostra esta página (ok só para obrigado, checkout, propostas, testes)`); }
  const grupos = robotsPorSite.get(new URL(r.url).origin);
  const caminho = new URL(r.url).pathname;
  if (grupos) {
    const fora = ['Googlebot', 'OAI-SearchBot'].filter((b) => !permitido(grupos, b, caminho));
    if (fora.length) { bloqueada = true; linha(NO, 'bloqueada no robots.txt', `${fora.join(' e ')} ${fora.length > 1 ? 'não podem' : 'não pode'} ler ${caminho}`); }
  }
  if (!bloqueada) linha(OK, 'liberada para o Google', robots ? `robots="${robots}"` : 'sem noindex');

  // texto sem JavaScript
  const palavras = textoVisivel(html).length;
  const raiz = /<div[^>]+id=["']?(root|app|__next|__nuxt)["']?[^>]*>\s*<\/div>/i.test(html);
  // montada por JavaScript: a caixa vazia onde o app entra, ou um corpo quase sem texto e sem elementos. Sem isso, a
  // página já chega pronta e só tem pouco texto (ex.: Lovable novo com pouco conteúdo): não é caso de pré-renderizar.
  const corpo = (html.match(/<body[\s\S]*<\/body>/i) || [html])[0].replace(/<(script|style|noscript|template|svg)[\s\S]*?<\/\1>/gi, ' ');
  const porJs = raiz || (palavras < 20 && (corpo.match(/<[a-z][a-z0-9-]*\b/gi) || []).length < 6);
  // a versão em Markdown só conta se tiver bem mais texto que o HTML (não é a mesma página convertida)
  const md = palavras < 80 ? await versaoMarkdown(r.url, Math.max(20, 2 * palavras)) : null;
  if (md) linha(AT, 'texto sem JavaScript', `só ${palavras} palavras no HTML, mas a hospedagem entrega a página pronta aos robôs (${md.palavras} palavras na versão em Markdown${md.palavras < 250 ? ' — pouco texto para o Google e as IAs entenderem' : ''}). É o que o Lovable faz nos projetos React + Vite: o Google, o Bing e as IAs recebem a página montada. O H1 e as imagens abaixo vêm dessa versão; canonical e dados estruturados postos por JavaScript não aparecem aqui. Confira no Search Console → Inspeção de URL → Testar URL publicada → Ver página testada. Para todo visitante receber a página pronta: no Lovable, migre para TanStack Start`);
  else if (palavras < 80 && porJs) linha(NO, 'texto sem JavaScript', `só ${palavras} palavras no HTML (página montada por JavaScript) — os robôs do ChatGPT, Claude e Perplexity veem a página quase em branco; pré-renderize`);
  else if (palavras < 250) linha(AT, 'texto sem JavaScript', `${palavras} palavras no HTML — pouco texto para o Google e as IAs entenderem`);
  else linha(OK, 'texto sem JavaScript', `${palavras} palavras no HTML`);

  // título e descrição (só do <head>)
  const head = (html.match(/<head[\s\S]*?<\/head>/i) || [html])[0];
  const titulo = decodificar((head.match(/<title[^>]*>([\s\S]*?)<\/title>/i) || [])[1] || '').replace(/\s+/g, ' ').trim();
  if (!titulo) linha(NO, 'título', 'sem <title>');
  else linha(titulo.length > 65 || titulo.length < 15 ? AT : OK, 'título', `"${titulo}" (${titulo.length} caracteres; ideal até ~60)`);
  const desc = meta(head, 'name', 'description');
  if (!desc) linha(AT, 'descrição', 'sem <meta name="description">');
  else linha(desc.length < 70 || desc.length > 170 ? AT : OK, 'descrição', `${desc.length} caracteres (ideal ~140 a 160)`);

  // canonical
  const can = tags(head, 'link').find((a) => (a.rel || '').toLowerCase() === 'canonical')?.href;
  if (!can) linha(AT, 'canonical', 'sem endereço oficial (<link rel="canonical">)');
  else if (!/^https:\/\//i.test(can)) linha(AT, 'canonical', `"${can}" — use o endereço completo com https`);
  else if (/[?&](utm_|fbclid|gclid)/i.test(can)) linha(NO, 'canonical', `"${can}" — tem parâmetros de anúncio`);
  else {
    const norm = (x) => x.split(/[?#]/)[0].replace(/\/$/, '');
    const mesma = norm(can) === norm(r.url);
    linha(mesma ? OK : AT, 'canonical', mesma ? can : `aponta para ${can} (ok se esta página for cópia daquela; senão, corrija — em site React/Vite é o erro do index.html único)`);
  }

  // estrutura
  const h1 = md ? (md.corpo.match(/^#[ \t]+\S/gm) || []).length : (html.match(/<h1[\s>]/gi) || []).length;
  linha(h1 === 1 ? OK : AT, 'H1', (h1 === 1 ? 'um título principal' : `${h1} títulos <h1> (o ideal é exatamente 1)`) + (md ? ' (na versão em Markdown)' : ''));
  const lang = (html.match(/<html[^>]+lang\s*=\s*["']?([^"'\s>]+)/i) || [])[1];
  linha(lang ? OK : AT, 'idioma', lang ? `lang="${lang}"` : 'sem <html lang="pt-BR">');

  // Open Graph
  const falta = ['og:title', 'og:description', 'og:image', 'og:url'].filter((p) => meta(head, 'property', p) === null);
  const ogImg = meta(head, 'property', 'og:image');
  if (falta.length) linha(AT, 'prévia do link (Open Graph)', `falta ${falta.join(', ')}`);
  else if (ogImg && !/^https:\/\//i.test(ogImg)) linha(AT, 'prévia do link (Open Graph)', 'og:image sem endereço completo (https://…)');
  else linha(OK, 'prévia do link (Open Graph)', 'completa');

  // dados estruturados
  const ld = tiposJsonLd(r.texto);
  if (!ld.blocos) linha(AT, 'dados estruturados', 'nenhum (empresa, pessoa, curso/produto/serviço, perguntas frequentes)');
  else {
    if (ld.erros.length) linha(NO, 'dados estruturados', ld.erros.join('; ') + ' — o Google ignora o bloco inteiro');
    const temMarca = ld.tipos.some((t) => !NAO_MARCA.includes(t));
    linha(temMarca ? OK : AT, 'dados estruturados', `tipos: ${ld.tipos.join(', ') || '—'}${temMarca ? '' : ' (falta a empresa/pessoa: Organization e Person, ou o tipo do negócio)'}`);
    if (ld.notasNaMarca) linha(AT, 'avaliações na própria empresa', 'o Google não mostra e pode punir nota que o site publica sobre si mesmo; deixe só em curso/produto com avaliações reais na página');
    else if (ld.notas) linha(AT, 'nota/avaliações nos dados estruturados', 'confira se são reais e aparecem na página');
  }

  // imagens
  if (md) {
    const imgsMd = [...md.corpo.matchAll(/!\[([^\]]*)\]\([^)]*\)/g)];
    const semDescricao = imgsMd.filter((m) => !m[1].trim()).length;
    if (!imgsMd.length) linha(OK, 'imagens', 'nenhuma imagem na versão em Markdown');
    else linha(semDescricao ? AT : OK, 'imagens', semDescricao ? `${semDescricao} de ${imgsMd.length} sem descrição na versão em Markdown (as decorativas podem ficar sem)` : `${imgsMd.length} com descrição (versão em Markdown)`);
    return;
  }
  const imgs = html.match(/<img\b[^>]*>/gi) || [];
  const semAlt = imgs.filter((t) => !/\salt\s*=/i.test(t)).length;
  if (!imgs.length) linha(OK, 'imagens', 'nenhuma <img> no HTML');
  else linha(semAlt ? AT : OK, 'imagens', semAlt ? `${semAlt} de ${imgs.length} sem alt (descreva as que contam algo; decorativa: alt="")` : `${imgs.length} com alt`);
}

const sites = [...new Set(urls.map((x) => new URL(x).origin))];
console.log('Diagnóstico de SEO e GEO (✅ ok · ⚠️  atenção · ❌ problema)');
for (const s of sites) await verificarSite(s);
for (const u of urls) await verificarPagina(u);
console.log(`\nResumo: ${total[OK]} ✅ · ${total[AT]} ⚠️  · ${total[NO]} ❌`);
console.log('Comece pelos ❌. Este verificador lê o site publicado: confira também o código do projeto, o Google Search Console e o Bing Webmaster Tools.');
