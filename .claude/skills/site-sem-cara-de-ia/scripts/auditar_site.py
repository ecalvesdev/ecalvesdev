#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
auditar_site.py · auditoria automática de site ou landing page
Skill "site-sem-cara-de-ia" · Upward Academy

Uso:
  python3 auditar_site.py ALVO [--saida relatorio.md] [--json] [--max-paginas 60]

ALVO pode ser:
  - a pasta do site (de preferência a pasta publicada: dist/, build/, out/
    ou a pasta onde está o index.html). Se for a raiz de um projeto com
    package.json e já existir dist/ (ou build/, out/), a auditoria do HTML
    é feita nessa pasta gerada; a busca por chaves secretas varre o
    projeto inteiro (menos node_modules).
  - um arquivo .html
  - o endereço do site no ar (https://...). Nesse modo também confere
    HTTPS, cabeçalhos de segurança, robots.txt, sitemap.xml, página 404 e
    arquivos sensíveis expostos (.env, .git).

Só usa a biblioteca padrão do Python 3.8+. Não altera nenhum arquivo.
Erros (❌) quebram algo ou expõem o site; atenção (⚠️) denuncia amadorismo
ou "cara de IA"; sugestões (💡) são acabamento.
"""
import argparse
import base64
import colorsys
import datetime
import json
import os
import re
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

# ---------------------------------------------------------------- constantes
IGNORAR_PASTAS = {
    'node_modules', '.git', '.next', '.nuxt', '.output', '.vercel', '.netlify',
    '.svelte-kit', '.astro', '.cache', 'coverage', '__pycache__', '.idea',
    '.vscode', '.turbo', '.parcel-cache', '.tmp-shots', '_originais',
}
PASTAS_BUILD = ('dist', 'build', 'out')
EXT_TEXTO = {'.html', '.htm', '.css', '.js', '.mjs', '.cjs', '.jsx', '.ts', '.tsx',
             '.vue', '.svelte', '.astro', '.json', '.env', '.php', '.txt', '.md', '.toml', '.yml', '.yaml'}
EXT_CODIGO_TEXTO = {'.jsx', '.tsx', '.vue', '.svelte', '.astro'}
EXT_IMAGEM = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.avif', '.svg', '.bmp', '.tif', '.tiff'}
EXT_VIDEO = {'.mp4', '.webm', '.mov', '.m4v', '.ogv'}
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta',
        'param', 'source', 'track', 'wbr'}
INVISIVEIS = {'script', 'style', 'noscript', 'template', 'svg', 'title'}
UA = 'Mozilla/5.0 (Macintosh) auditoria-site-sem-cara-de-ia/1.0'

TITULOS_GENERICOS = {
    'vite app', 'react app', 'vite + react', 'vite + react + ts', 'document', 'home',
    'untitled', 'sem título', 'nova página', 'index', 'my app', 'next.js', 'create next app',
    'landing page', 'título', 'title', 'página', 'site', 'lovable app', 'bolt',
}

# Frases e palavras típicas de texto gerado por IA (pt-BR e inglês).
CLICHES = [
    'eleve', 'elevar', 'eleva o', 'desbloqueie', 'desbloquear', 'potencialize',
    'potencializar', 'transforme sua', 'transforme seu', 'transforme a sua', 'revolucione',
    'revolucionar', 'sua jornada', 'nessa jornada', 'nesta jornada', 'no mundo de hoje',
    'em um mundo cada vez', 'não é apenas', 'mais do que um', 'mais do que uma',
    'experiência única', 'experiência incomparável', 'solução completa', 'soluções inovadoras',
    'de ponta', 'de forma eficiente', 'alavancar', 'alavanque', 'sinergia', 'próximo nível',
    'outro nível', 'imersiva', 'imersivo', 'descubra o poder', 'o segredo para', 'sem esforço',
    'liberte', 'mergulhe', 'embarque', 'holístic', 'robusta', 'robusto', 'inigualável',
    'unlock', 'elevate', 'empower', 'seamless', 'game changer', 'game-changer',
    'cutting-edge', 'next level', 'supercharge',
]
PLACEHOLDERS = [
    (r'(?i)lorem ipsum', 'texto "lorem ipsum"'),
    (r'\bTODO\b', '"TODO" esquecido'),
    (r'\bXXX+\b', '"XXX" esquecido'),
    (r'(?i)\[\s*(nome|seu nome|empresa|cidade|telefone|link)[^\]]*\]', 'campo entre colchetes ([Nome], [Empresa]…)'),
    (r'(?i)seu nome aqui|sua empresa aqui|seu texto aqui', 'texto "… aqui" de modelo'),
    (r'(?i)example\.com|exemplo\.com', 'e-mail ou site de exemplo'),
    (r'\(00\)\s*0000|0000-0000|5500000000000', 'telefone de exemplo'),
    (r'(?i)\b(rua|av\.?|avenida) exemplo', 'endereço de exemplo'),
]
SEGREDOS = [
    (r'sk-ant-[A-Za-z0-9_\-]{20,}', 'chave da Anthropic (Claude)', 'erro'),
    (r'sk-(?:proj-)?[A-Za-z0-9_\-]{20,}', 'chave da OpenAI', 'erro'),
    (r'(?:sk|rk)_live_[0-9a-zA-Z]{16,}', 'chave secreta do Stripe', 'erro'),
    (r'AKIA[0-9A-Z]{16}', 'chave da AWS', 'erro'),
    (r'gh[pousr]_[A-Za-z0-9]{36,}', 'token do GitHub', 'erro'),
    (r'APP_USR-\d{6,}-\d{6}-[a-f0-9]{32}-\d{6,}', 'token do Mercado Pago', 'erro'),
    (r'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----', 'chave privada', 'erro'),
    (r'AIza[0-9A-Za-z_\-]{35}', 'chave do Google (Maps/Firebase)', 'atencao'),
    (r'(?i)\b(?:senha|password|passwd|secret|api[_-]?key|token)\b\s*[:=]\s*["\'][^"\'\s]{8,}["\']',
     'possível senha/chave escrita no código', 'atencao'),
]
JWT = re.compile(r'eyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}')
NOMES_ROXOS = {
    'purple', 'violet', 'indigo', 'magenta', 'fuchsia', 'blueviolet', 'darkviolet',
    'mediumpurple', 'rebeccapurple', 'darkorchid', 'orchid', 'plum', 'mediumorchid',
    'darkmagenta', 'slateblue', 'mediumslateblue', 'darkslateblue',
}
TAILWIND_ROXO = re.compile(r'(?:^|[\s"\'`:])(?:[a-z]+:)*(?:from|via|to)-(?:purple|violet|indigo|fuchsia)-\d{2,3}\b')
GRADIENTE = re.compile(r'(?:repeating-)?(?:linear|radial|conic)-gradient\(')
EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿⭐⬆↔-↪]')
RASTREIO = {
    'Google Analytics / Tag Manager': re.compile(r'googletagmanager\.com|gtag\(|G-[A-Z0-9]{6,}|GTM-[A-Z0-9]{4,}'),
    'Pixel do Meta': re.compile(r'connect\.facebook\.net|fbq\('),
    'Microsoft Clarity': re.compile(r'clarity\.ms|clarity\('),
    'Hotjar': re.compile(r'hotjar'),
    'TikTok Pixel': re.compile(r'analytics\.tiktok\.com|ttq\.'),
}
NIVEIS = ('erro', 'atencao', 'sugestao', 'ok')
ICONES = {'erro': '❌', 'atencao': '⚠️', 'sugestao': '💡', 'ok': '✅'}
TITULOS_NIVEL = {
    'erro': 'Erros (corrigir antes de publicar)',
    'atencao': 'Atenção (amadorismo, "cara de IA" ou risco)',
    'sugestao': 'Sugestões (acabamento)',
    'ok': 'Em ordem',
}
CATEGORIAS = ['Cara de IA', 'SEO e compartilhamento', 'Celular e acessibilidade',
              'Imagens e desempenho', 'Links e botões', 'Segurança e LGPD', 'Arquivos do site']


# ---------------------------------------------------------------- relatório
class Relatorio:
    def __init__(self):
        self.itens = {}

    def add(self, nivel, categoria, mensagem, onde=None, detalhe=None):
        chave = (nivel, categoria, mensagem)
        item = self.itens.setdefault(chave, {'onde': [], 'detalhes': []})
        if onde and onde not in item['onde']:
            item['onde'].append(onde)
        if detalhe and detalhe not in item['detalhes'] and len(item['detalhes']) < 12:
            item['detalhes'].append(detalhe)

    def conta(self, nivel):
        return sum(1 for (n, _, _) in self.itens if n == nivel)

    def markdown(self, alvo, info):
        linhas = [f'# Auditoria · {alvo}', '']
        linhas.append(f'Data: {datetime.date.today().strftime("%d/%m/%Y")} · ' + ' · '.join(info))
        linhas.append('')
        linhas.append('Resumo: ' + ' · '.join(
            f'{ICONES[n]} {self.conta(n)} {nome}' for n, nome in
            (('erro', 'erros'), ('atencao', 'atenção'), ('sugestao', 'sugestões'), ('ok', 'em ordem'))))
        for nivel in NIVEIS:
            grupo = [(k, v) for k, v in self.itens.items() if k[0] == nivel]
            if not grupo:
                continue
            linhas += ['', f'## {ICONES[nivel]} {TITULOS_NIVEL[nivel]}', '']
            grupo.sort(key=lambda kv: (CATEGORIAS.index(kv[0][1]) if kv[0][1] in CATEGORIAS else 99, kv[0][2]))
            for (_, cat, msg), v in grupo:
                onde = ''
                if v['onde']:
                    mostra = v['onde'][:4]
                    resto = len(v['onde']) - len(mostra)
                    onde = ' (' + ', '.join(mostra) + (f' e mais {resto}' if resto > 0 else '') + ')'
                linhas.append(f'- **[{cat}]** {msg}{onde}')
                for d in v['detalhes']:
                    linhas.append(f'  - {d}')
        linhas += ['', '## 🔎 Para conferir no navegador (a auditoria automática não vê)', '',
                   '- Abra a página no celular (ou no modo celular do navegador, 360px e 390px de largura) e role até o fim: nada cortado, sobreposto ou saindo da tela.',
                   '- Rolagem lateral: no console do navegador, `document.documentElement.scrollWidth > innerWidth` tem que dar `false`.',
                   '- Recarregue a página algumas vezes e observe o primeiro segundo: nada piscando, pulando ou aparecendo e sumindo.',
                   '- Clique em todos os botões: WhatsApp abre com a mensagem certa, formulário envia e mostra confirmação, menu abre e fecha no celular.',
                   '- Console do navegador sem erros vermelhos.',
                   '- Velocidade: teste em https://pagespeed.web.dev (versão celular). Meta: LCP abaixo de 2,5 s.',
                   '- Prévia do link: cole o endereço numa conversa do WhatsApp e confira título, descrição e imagem.']
        return '\n'.join(linhas) + '\n'

    def dados(self):
        saida = []
        for (nivel, cat, msg), v in self.itens.items():
            saida.append({'nivel': nivel, 'categoria': cat, 'mensagem': msg, 'onde': v['onde'], 'detalhes': v['detalhes']})
        return saida


# ---------------------------------------------------------------- leitura do HTML
class Pagina(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pilha = []
        self.lang = None
        self.metas = []
        self.titulo = ''
        self.links = []
        self.scripts = []
        self.estilos = []
        self.estilos_inline = []
        self.titulos = []
        self.imagens = []
        self.ancoras = []
        self.botoes = []
        self.campos = []
        self.labels_for = set()
        self.ids = set()
        self.videos = []
        self.forms = 0
        self.texto = []
        self.textos_attr = []
        self.logos = []
        self.marcos = set()
        self.classes = []
        self.raiz_vazia = False
        self._abertos = []  # elementos que acumulam texto: a, button, h1-h6, label, title
        self._script = None
        self._style = None
        self._em_head = False

    # utilidades
    def _ancestral(self, *tags):
        return any(t in tags for t, _ in self.pilha)

    def _visivel(self):
        return not any(t in INVISIVEIS for t, _ in self.pilha)

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v if v is not None else '') for k, v in attrs}
        dentro_link = self._ancestral('a')
        if a.get('id'):
            self.ids.add(a['id'])
        if a.get('name') and tag == 'a':
            self.ids.add(a['name'])
        if a.get('class'):
            self.classes.append(a['class'])
        if a.get('style'):
            self.estilos_inline.append(a['style'])
        for k in ('alt', 'title', 'aria-label', 'placeholder'):
            if a.get(k):
                self.textos_attr.append(a[k])
        fichas = re.split(r'[\s_]+|-{2,}', (a.get('class', '') + ' ' + a.get('id', '')).lower())
        eh_logo = any(re.search(r'(^|-)(logo|brand|marca|logotipo)(-|$)', f) for f in fichas) \
            or 'logo' in (a.get('alt', '') + ' ' + os.path.basename(a.get('src', ''))).lower()
        if eh_logo and tag in ('img', 'svg', 'a', 'div', 'span', 'picture', 'figure'):
            self.logos.append({'tag': tag, 'link': dentro_link or (tag == 'a' and bool(a.get('href'))),
                               'header': self._ancestral('header', 'nav') or tag == 'a' and not self.ancoras})
        if tag in ('header', 'main', 'footer', 'nav'):
            self.marcos.add(tag)
        if a.get('role') in ('banner', 'main', 'contentinfo', 'navigation'):
            self.marcos.add({'banner': 'header', 'main': 'main', 'contentinfo': 'footer', 'navigation': 'nav'}[a['role']])

        if tag == 'html':
            self.lang = a.get('lang', '')
        elif tag == 'head':
            self._em_head = True
        elif tag == 'body':
            self._em_head = False
        elif tag == 'meta':
            self.metas.append(a)
        elif tag == 'link':
            self.links.append(a)
        elif tag == 'script':
            self._script = dict(a, _texto='', _head=self._em_head)
        elif tag == 'style':
            self._style = ''
        elif tag == 'img':
            self.imagens.append(dict(a, _link=dentro_link, _ordem=len(self.imagens)))
        elif tag in ('video', 'source') and (tag == 'video' or self._ancestral('video')):
            if tag == 'video':
                self.videos.append(dict(a, _fontes=[]))
            elif self.videos:
                self.videos[-1]['_fontes'].append(a.get('src', ''))
        elif tag == 'form':
            self.forms += 1
        elif tag in ('input', 'select', 'textarea'):
            self.campos.append(dict(a, _tag=tag, _label=self._ancestral('label')))
        elif tag == 'label' and a.get('for'):
            self.labels_for.add(a['for'])
        elif tag == 'div' and a.get('id') in ('root', 'app', '__next', '__nuxt', 'svelte'):
            self.raiz_vazia = True

        if tag in ('a', 'button', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'title'):
            reg = {'tag': tag, 'attrs': a, 'texto': '', 'img_alt': False}
            self._abertos.append(reg)
        if tag == 'img' and a.get('alt', '').strip():
            for reg in self._abertos:
                if reg['tag'] in ('a', 'button'):
                    reg['img_alt'] = True
        if tag == 'svg' and (a.get('aria-label') or a.get('role') == 'img'):
            for reg in self._abertos:
                if reg['tag'] in ('a', 'button') and a.get('aria-label'):
                    reg['img_alt'] = True
        if tag not in VOID:
            self.pilha.append((tag, a))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == 'script' and self._script is not None:
            self.scripts.append(self._script)
            self._script = None
        elif tag == 'style' and self._style is not None:
            self.estilos.append(self._style)
            self._style = None
        elif tag == 'head':
            self._em_head = False
        for i in range(len(self._abertos) - 1, -1, -1):
            if self._abertos[i]['tag'] == tag:
                reg = self._abertos.pop(i)
                texto = ' '.join(reg['texto'].split())
                if tag == 'a':
                    self.ancoras.append(dict(reg['attrs'], _texto=texto, _img_alt=reg['img_alt']))
                elif tag == 'button':
                    self.botoes.append(dict(reg['attrs'], _texto=texto, _img_alt=reg['img_alt']))
                elif tag == 'title':
                    if not self._ancestral('svg'):
                        self.titulo = texto
                else:
                    self.titulos.append((int(tag[1]), texto))
                break
        for i in range(len(self.pilha) - 1, -1, -1):
            if self.pilha[i][0] == tag:
                del self.pilha[i:]
                break

    def handle_data(self, dado):
        if self._script is not None:
            self._script['_texto'] += dado
            return
        if self._style is not None:
            self._style += dado
            return
        for reg in self._abertos:
            reg['texto'] += ' ' + dado
        if dado.strip() and self._visivel():
            self.texto.append(dado.strip())

    def meta(self, nome):
        nome = nome.lower()
        for m in self.metas:
            if m.get('name', '').lower() == nome or m.get('property', '').lower() == nome:
                return m.get('content', '')
        return None


# ---------------------------------------------------------------- utilidades
def ler(caminho, limite=4_000_000):
    try:
        if os.path.getsize(caminho) > limite:
            return None
        with open(caminho, 'r', encoding='utf-8', errors='replace') as f:
            return f.read()
    except OSError:
        return None


def kb(n):
    return f'{n / 1024:.0f} KB' if n < 1024 * 1024 else f'{n / 1024 / 1024:.1f} MB'


def trecho(texto, pos, raio=40):
    ini = max(0, pos - raio)
    fim = min(len(texto), pos + raio)
    return ('…' if ini > 0 else '') + ' '.join(texto[ini:fim].split()) + ('…' if fim < len(texto) else '')


def mascarar(valor):
    return valor[:6] + '…' + f' ({len(valor)} caracteres)'


def hex_rgb(h):
    h = h.lstrip('#')
    if len(h) in (3, 4):
        h = ''.join(c * 2 for c in h[:3])
    try:
        return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    except ValueError:
        return None


def eh_roxo(r, g, b, alfa=1.0):
    """Roxo/violeta "de verdade": tom entre 245° e 320°, saturado, nem quase preto
    nem quase branco, e visível (alfa >= 0.35). Brilhos lilás bem fracos não contam."""
    if alfa < 0.35:
        return False
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    return 245 <= h * 360 <= 320 and s >= 0.35 and 0.18 <= l <= 0.78


def cores_roxas(texto, variaveis):
    """Quantas cores roxas/violeta aparecem no trecho (resolve var(--x) um nível)."""
    achou = 0
    for m in re.finditer(r'var\(\s*(--[\w-]+)', texto):
        for valor in variaveis.get(m.group(1), []):
            achou += cores_roxas_simples(valor)
    return achou + cores_roxas_simples(texto)


def cores_roxas_simples(texto):
    achou = 0
    for m in re.finditer(r'#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b', texto):
        cor = m.group(0)[1:]
        rgb = hex_rgb(cor)
        alfa = int(cor[6:8], 16) / 255 if len(cor) == 8 else (int(cor[3] * 2, 16) / 255 if len(cor) == 4 else 1.0)
        if rgb and eh_roxo(*rgb, alfa):
            achou += 1
    for m in re.finditer(r'rgba?\(\s*([\d.]+)[,\s]+([\d.]+)[,\s]+([\d.]+)(?:\s*[,/]\s*([\d.]+)(%?))?', texto):
        try:
            alfa = float(m.group(4)) / (100 if m.group(5) else 1) if m.group(4) else 1.0
            if eh_roxo(float(m.group(1)), float(m.group(2)), float(m.group(3)), alfa):
                achou += 1
        except ValueError:
            pass
    for m in re.finditer(r'hsla?\(\s*([\d.]+)(?:deg)?[,\s]+([\d.]+)%[,\s]+([\d.]+)%(?:\s*[,/]\s*([\d.]+)(%?))?', texto):
        h, s, l = float(m.group(1)), float(m.group(2)), float(m.group(3))
        alfa = float(m.group(4)) / (100 if m.group(5) else 1) if m.group(4) else 1.0
        if 245 <= h <= 320 and s >= 35 and 18 <= l <= 78 and alfa >= 0.35:
            achou += 1
    for nome in re.findall(r'\b[a-z]+\b', texto.lower()):
        if nome in NOMES_ROXOS:
            achou += 1
    return achou


def gradientes(css):
    """Devolve o texto de cada linear/radial/conic-gradient(...) do CSS."""
    saida = []
    for m in GRADIENTE.finditer(css):
        i = m.end()
        nivel = 1
        while i < len(css) and nivel:
            if css[i] == '(':
                nivel += 1
            elif css[i] == ')':
                nivel -= 1
            i += 1
        saida.append(css[m.start():i])
    return saida


def variaveis_css(css):
    mapa = {}
    for nome, valor in re.findall(r'(--[\w-]+)\s*:\s*([^;{}]+)', css):
        mapa.setdefault(nome, []).append(valor)
    return mapa


# ---------------------------------------------------------------- acesso à web
_CTX = ssl.create_default_context()


def baixar(url, metodo='GET', limite=6_000_000, seguir=True):
    """Devolve (status, url_final, cabeçalhos, corpo_bytes) ou (None, url, {}, erro).
    Segue redirecionamentos, inclusive 308 (o urllib antigo não segue sozinho)."""
    for _ in range(6):
        req = urllib.request.Request(url, method=metodo, headers={'User-Agent': UA, 'Accept': '*/*'})
        try:
            resp = urllib.request.urlopen(req, timeout=20, context=_CTX)
            corpo = resp.read(limite) if metodo == 'GET' else b''
            return resp.status, resp.geturl(), {k.lower(): v for k, v in resp.headers.items()}, corpo
        except urllib.error.HTTPError as e:
            cab = {k.lower(): v for k, v in (e.headers or {}).items()}
            if seguir and e.code in (301, 302, 303, 307, 308) and cab.get('location'):
                url = urllib.parse.urljoin(url, cab['location'])
                continue
            return e.code, url, cab, b''
        except Exception as e:  # noqa: BLE001
            return None, url, {}, str(e).encode()
    return None, url, {}, b'redirecionamentos demais'


def decodificar(corpo, cabecalhos):
    m = re.search(r'charset=([\w-]+)', cabecalhos.get('content-type', ''))
    try:
        return corpo.decode(m.group(1) if m else 'utf-8', errors='replace')
    except LookupError:
        return corpo.decode('utf-8', errors='replace')


# ---------------------------------------------------------------- verificações por página
def checar_pagina(rel, p, nome, ctx):
    texto = ' '.join(p.texto)
    eh_404 = '404' in nome or 'nao-encontrada' in nome
    eh_obrigado = any(t in nome.lower() for t in ('obrigado', 'thank', 'sucesso'))

    # ----- SPA (React/Vite/Next sem pré-renderização)
    if p.raiz_vazia and len(texto) < 200:
        if ctx['modo'] == 'url':
            rel.add('atencao', 'SEO e compartilhamento',
                    'O HTML chega vazio: o conteúdo é montado pelo JavaScript. Use pré-renderização (SSG/SSR) para o Google e o WhatsApp lerem a página', nome)
        else:
            rel.add('atencao', 'Arquivos do site',
                    'Site montado por JavaScript (React/Vite/SPA): rode o build (npm run build) e audite a pasta gerada (dist/), ou audite a URL publicada', nome)
        ctx['spa'] = True
        return

    # ----- <html lang>, charset, viewport
    if not p.lang:
        rel.add('atencao', 'SEO e compartilhamento', 'Falta o idioma da página: `<html lang="pt-BR">`', nome)
    if not any(m.get('charset') for m in p.metas) and not any('charset' in m.get('content', '') for m in p.metas):
        rel.add('sugestao', 'SEO e compartilhamento', 'Falta `<meta charset="utf-8">` (acentos podem quebrar)', nome)
    viewport = p.meta('viewport')
    if viewport is None:
        rel.add('erro', 'Celular e acessibilidade', 'Sem `<meta name="viewport">`: no celular a página aparece minúscula', nome)
    else:
        rel.add('ok', 'Celular e acessibilidade', 'Meta viewport presente')
        if 'user-scalable=no' in viewport.replace(' ', '') or re.search(r'maximum-scale\s*=\s*1(\.0)?\b', viewport):
            rel.add('atencao', 'Celular e acessibilidade', 'O viewport bloqueia o zoom (`user-scalable=no` / `maximum-scale=1`): tire isso, quem enxerga pouco precisa ampliar', nome)

    # ----- título
    titulo = ' '.join(p.titulo.split())
    if not titulo:
        rel.add('erro', 'SEO e compartilhamento', 'Página sem `<title>` (o nome que aparece na aba e no Google)', nome)
    elif titulo.lower() in TITULOS_GENERICOS:
        rel.add('erro', 'Cara de IA', f'Título genérico de modelo: "{titulo}"', nome)
    else:
        if len(titulo) < 25 or len(titulo) > 65:
            rel.add('sugestao', 'SEO e compartilhamento',
                    'Título fora do tamanho ideal (entre 50 e 60 caracteres, com o nome e o que você faz)', nome, f'"{titulo}" ({len(titulo)} caracteres)')
        else:
            rel.add('ok', 'SEO e compartilhamento', 'Título da página no tamanho certo')
        ctx['titulos'].setdefault(titulo, []).append(nome)

    # ----- meta description
    desc = p.meta('description')
    if not eh_404:
        if not desc:
            rel.add('erro', 'SEO e compartilhamento', 'Sem meta descrição (o texto que aparece no Google)', nome)
        elif len(desc) < 100 or len(desc) > 170:
            rel.add('sugestao', 'SEO e compartilhamento', 'Meta descrição fora do tamanho ideal (140 a 160 caracteres)', nome, f'{len(desc)} caracteres')
        else:
            rel.add('ok', 'SEO e compartilhamento', 'Meta descrição no tamanho certo')

    # ----- noindex
    robots = (p.meta('robots') or '').lower()
    if 'noindex' in robots:
        if eh_404 or eh_obrigado:
            rel.add('ok', 'SEO e compartilhamento', 'Página de erro/obrigado fora do Google (noindex)')
        else:
            rel.add('erro', 'SEO e compartilhamento', 'A página está escondida do Google (`noindex`)', nome)

    # ----- canonical, Open Graph
    if not eh_404:
        if not any('canonical' in l.get('rel', '').lower() for l in p.links):
            rel.add('sugestao', 'SEO e compartilhamento', 'Sem link canônico (`<link rel="canonical" href="https://seudominio.com/">`)', nome)
        faltam = [t for t in ('og:title', 'og:description', 'og:image') if not p.meta(t)]
        if faltam:
            rel.add('atencao', 'SEO e compartilhamento', 'Prévia do link incompleta no WhatsApp/Instagram: faltam ' + ', '.join(faltam), nome)
        else:
            rel.add('ok', 'SEO e compartilhamento', 'Prévia do link (Open Graph) configurada')
            og = p.meta('og:image') or ''
            if not og.startswith('http'):
                rel.add('atencao', 'SEO e compartilhamento', '`og:image` precisa do endereço completo (https://seudominio.com/imagem.jpg), não caminho relativo', nome, og)
        if not p.meta('twitter:card'):
            rel.add('sugestao', 'SEO e compartilhamento', 'Sem `twitter:card` (`summary_large_image` mostra a imagem grande)', nome)

    # ----- favicon e ícone do celular
    icones = [l for l in p.links if 'icon' in l.get('rel', '').lower()]
    if not any('apple-touch-icon' not in l.get('rel', '').lower() for l in icones):
        rel.add('erro', 'Cara de IA', 'Sem favicon (o ícone da aba do navegador)', nome)
    else:
        rel.add('ok', 'Cara de IA', 'Favicon declarado')
        if ctx['modo'] == 'pasta':
            for l in icones:
                alvo = resolver(l.get('href', ''), ctx, nome)
                if alvo and not os.path.exists(alvo):
                    rel.add('erro', 'Arquivos do site', 'O favicon declarado não existe', nome, l.get('href'))
    if not any('apple-touch-icon' in l.get('rel', '').lower() for l in icones):
        rel.add('sugestao', 'SEO e compartilhamento', 'Sem `apple-touch-icon` (180×180), o ícone quando salvam o site na tela do celular', nome)
    if not p.meta('theme-color'):
        rel.add('sugestao', 'Celular e acessibilidade', 'Sem `<meta name="theme-color">` (cor da barra do navegador no celular)', nome)

    # ----- dados estruturados
    blocos = [s['_texto'] for s in p.scripts if s.get('type', '').lower() == 'application/ld+json']
    if blocos:
        for b in blocos:
            try:
                json.loads(b)
            except ValueError:
                rel.add('atencao', 'SEO e compartilhamento', 'Dados estruturados (JSON-LD) com erro de sintaxe', nome)
        rel.add('ok', 'SEO e compartilhamento', 'Dados estruturados (JSON-LD) presentes')
    elif not eh_404:
        rel.add('sugestao', 'SEO e compartilhamento', 'Sem dados estruturados (JSON-LD de LocalBusiness/Organization ajuda no Google)', nome)

    # ----- títulos H1-H6
    h1 = [t for n, t in p.titulos if n == 1]
    if not h1:
        rel.add('erro', 'SEO e compartilhamento', 'Página sem `<h1>` (o título principal)', nome)
    elif len(h1) > 1:
        rel.add('atencao', 'SEO e compartilhamento', f'{len(h1)} títulos `<h1>` na página: deixe só um (a promessa principal)', nome,
                ' | '.join(h[:50] for h in h1[:4]))
    else:
        rel.add('ok', 'SEO e compartilhamento', 'Um único `<h1>`')
    anterior = 0
    for n, t in p.titulos:
        if anterior and n > anterior + 1:
            rel.add('sugestao', 'SEO e compartilhamento', 'Níveis de título pulados (ex.: de h2 direto para h4)', nome, f'h{anterior} → h{n}: "{t[:40]}"')
            break
        anterior = n
    for n, t in p.titulos:
        if n <= 3 and EMOJI.search(t):
            rel.add('atencao', 'Cara de IA', 'Emoji dentro de títulos (marca de texto gerado por IA)', nome, f'"{t[:50]}"')

    # ----- textos: travessões, clichês, placeholders, exclamações
    todos = texto + ' ' + ' '.join(p.textos_attr) + ' ' + (desc or '') + ' ' + titulo
    travessoes = [m.start() for m in re.finditer('—', todos)]
    meias = [m.start() for m in re.finditer(r'(?<=[^\d\s]) – (?=[^\d\s])|(?<=[A-Za-zÀ-ú])–(?=[A-Za-zÀ-ú])', todos)]
    if travessoes or meias:
        rel.add('atencao', 'Cara de IA', f'{len(travessoes) + len(meias)} travessão(ões) no texto: troque por vírgula, ponto, dois-pontos ou parênteses', nome)
        for pos in (travessoes + meias)[:6]:
            rel.add('atencao', 'Cara de IA',
                    f'{len(travessoes) + len(meias)} travessão(ões) no texto: troque por vírgula, ponto, dois-pontos ou parênteses',
                    None, trecho(todos, pos))
    else:
        rel.add('ok', 'Cara de IA', 'Nenhum travessão no texto')
    baixo = todos.lower()
    achados = []
    for c in CLICHES:
        n = len(re.findall(r'(?<![\wÀ-ú])' + re.escape(c), baixo))
        if n:
            achados.append(f'"{c}" ×{n}' if n > 1 else f'"{c}"')
    if achados:
        rel.add('sugestao', 'Cara de IA', 'Expressões-clichê de texto feito por IA: reescreva como o dono do negócio fala', nome, ', '.join(achados[:12]))
    for padrao, descricao in PLACEHOLDERS:
        m = re.search(padrao, todos)
        if m:
            rel.add('atencao', 'Cara de IA', 'Dado de exemplo ou texto de modelo ainda na página: ' + descricao, nome, trecho(todos, m.start()))
    excl = todos.count('!')
    if excl > 6:
        rel.add('sugestao', 'Cara de IA', f'{excl} pontos de exclamação: excesso deixa o texto com cara de anúncio genérico', nome)
    emojis_texto = len(EMOJI.findall(texto))
    if emojis_texto > 8:
        rel.add('sugestao', 'Cara de IA', f'{emojis_texto} emojis no texto: troque os que fazem papel de ícone por ícones de verdade (SVG)', nome)

    # ----- logo, marcos, rodapé, privacidade
    no_topo = [l for l in p.logos if l['header']]
    if no_topo:
        if no_topo[0]['link']:
            rel.add('ok', 'Links e botões', 'Logo do topo clicável')
        else:
            rel.add('atencao', 'Links e botões', 'A logo do topo não é clicável: envolva num link para o início (`<a href="/" aria-label="Início">`)', nome)
    else:
        rel.add('sugestao', 'Links e botões', 'Não identifiquei a logo no topo (classe "logo"/"marca"/"brand" ou alt com "logo"). Confira se ela existe e leva ao início', nome)
    if 'footer' not in p.marcos and not eh_404:
        rel.add('sugestao', 'Celular e acessibilidade', 'Sem `<footer>` (rodapé com contato, redes, política de privacidade)', nome)
    if 'main' not in p.marcos and not eh_404:
        rel.add('sugestao', 'Celular e acessibilidade', 'Sem `<main>` (marca o conteúdo principal para leitores de tela)', nome)
    tem_privacidade = any(re.search(r'privacidade|privacy|lgpd', (a.get('href', '') + ' ' + a.get('_texto', '')).lower()) for a in p.ancoras)
    codigo = ' '.join(s.get('src', '') + ' ' + s['_texto'] for s in p.scripts)
    rastreios = [n for n, r in RASTREIO.items() if r.search(codigo)]
    ctx['rastreios'].update(rastreios)
    if not tem_privacidade and not eh_404:
        if rastreios or p.forms or p.campos:
            rel.add('atencao', 'Segurança e LGPD', 'Coleta dados (formulário ou rastreamento) mas não tem link para a política de privacidade (LGPD)', nome)
        else:
            rel.add('sugestao', 'Segurança e LGPD', 'Sem link para política de privacidade no rodapé (exigida por Google Ads e Meta Ads)', nome)
    if rastreios and not re.search(r'cookie', texto + codigo, re.IGNORECASE):
        rel.add('sugestao', 'Segurança e LGPD', 'Tem rastreamento (' + ', '.join(rastreios) + ') mas não vi aviso de cookies', nome)

    # ----- imagens
    sem_alt = [i.get('src', '?') for i in p.imagens if 'alt' not in i]
    if sem_alt:
        rel.add('atencao', 'Celular e acessibilidade', f'{len(sem_alt)} imagem(ns) sem `alt` (descrição para o Google e leitores de tela; decorativa usa `alt=""`)',
                nome, ', '.join(os.path.basename(s) for s in sem_alt[:6]))
    elif p.imagens:
        rel.add('ok', 'Celular e acessibilidade', 'Todas as imagens com `alt`')
    sem_medida = [i.get('src', '?') for i in p.imagens if not (i.get('width') and i.get('height'))]
    if sem_medida:
        rel.add('sugestao', 'Imagens e desempenho', f'{len(sem_medida)} imagem(ns) sem `width` e `height` (a página "pula" enquanto carrega)',
                nome, ', '.join(os.path.basename(s) for s in sem_medida[:6]))
    if p.imagens and p.imagens[0].get('loading') == 'lazy':
        rel.add('atencao', 'Imagens e desempenho', 'A primeira imagem tem `loading="lazy"`: a imagem do topo deve carregar já (use `fetchpriority="high"`)', nome)
    sem_lazy = [i for i in p.imagens[3:] if i.get('loading') != 'lazy']
    if len(sem_lazy) >= 3:
        rel.add('sugestao', 'Imagens e desempenho', f'{len(sem_lazy)} imagens abaixo do topo sem `loading="lazy"`', nome)
    for i in p.imagens:
        candidatos = []
        for parte in i.get('srcset', '').split(','):
            pedacos = parte.strip().split()
            if pedacos:
                largura = int(re.sub(r'\D', '', pedacos[1]) or 0) if len(pedacos) > 1 and pedacos[1].endswith('w') else 0
                candidatos.append((largura, pedacos[0]))
        medir = {i.get('src', '')} | ({min(candidatos)[1]} if candidatos else set())
        for f in medir | {c for _, c in candidatos}:
            if f and not f.startswith('data:'):
                reg = ctx['imagens'].setdefault(f, {'paginas': set(), 'medir': False})
                reg['paginas'].add(nome)
                reg['medir'] = reg['medir'] or f in medir
    for v in p.videos:
        if 'autoplay' in v and 'muted' not in v:
            rel.add('atencao', 'Imagens e desempenho', 'Vídeo com `autoplay` sem `muted`: o navegador bloqueia (e som sozinho incomoda)', nome)
        if not v.get('poster') and 'autoplay' not in v:
            rel.add('sugestao', 'Imagens e desempenho', 'Vídeo sem `poster` (imagem de capa leve enquanto carrega)', nome)
        if v.get('preload', '') == 'auto':
            rel.add('sugestao', 'Imagens e desempenho', 'Vídeo com `preload="auto"`: use `metadata` ou `none` se não for o destaque do topo', nome)
        for f in [v.get('src', '')] + v['_fontes']:
            if f:
                ctx['videos'].setdefault(f, set()).add(nome)

    # ----- scripts que travam a página
    bloqueantes = [s.get('src') for s in p.scripts if s.get('src') and s['_head']
                   and 'defer' not in s and 'async' not in s and s.get('type', '') != 'module']
    if bloqueantes:
        rel.add('atencao', 'Imagens e desempenho', 'Script no `<head>` sem `defer`/`async` trava a página até baixar', nome,
                ', '.join(os.path.basename(b) for b in bloqueantes[:5]))
    if any('jquery' in (s.get('src') or '').lower() for s in p.scripts):
        rel.add('sugestao', 'Imagens e desempenho', 'jQuery carregado: costuma ser peso desnecessário em página nova', nome)
    terceiros = {urllib.parse.urlparse(s['src']).netloc for s in p.scripts if s.get('src', '').startswith('http')}
    if ctx['host']:
        terceiros.discard(ctx['host'])
    if len(terceiros) > 6:
        rel.add('atencao', 'Imagens e desempenho', f'{len(terceiros)} serviços de terceiros carregando scripts', nome, ', '.join(sorted(terceiros)[:8]))
    if re.search(r'src=["\']data:image/[^"\']{140000,}', ctx['html_bruto'].get(nome, '')):
        rel.add('atencao', 'Imagens e desempenho', 'Imagem grande embutida em base64 no HTML (pesa tudo de uma vez)', nome)

    # ----- fontes
    familias = []
    for l in p.links:
        href = l.get('href', '')
        if 'fonts.googleapis.com' in href:
            familias += [urllib.parse.unquote_plus(f.split(':')[0]) for f in re.findall(r'family=([^&]+)', href)]
    ctx['familias_google'].update(familias)

    # ----- links e botões
    for a in p.ancoras:
        href = (a.get('href') or '').strip()
        rotulo_link = (a['_texto'] or a.get('aria-label') or a.get('title') or '').strip()
        if 'href' not in a:
            continue
        if href in ('', '#') or href.lower().startswith('javascript:'):
            if any(k.startswith('data-') for k in a):
                rel.add('sugestao', 'Links e botões', 'Links com `href="#"` que parecem ser preenchidos por JavaScript: confira no navegador se abrem o destino certo', nome, f'"{rotulo_link[:40]}"')
            elif a.get('role') != 'button' and 'onclick' not in a:
                rel.add('atencao', 'Links e botões', 'Link/botão sem destino (`href="#"` ou vazio)', nome, f'"{rotulo_link[:40]}"')
            continue
        if href.startswith('#') and len(href) > 1:
            alvo = urllib.parse.unquote(href[1:])
            if alvo not in p.ids and alvo.lower() not in ('top', 'topo'):
                rel.add('erro', 'Links e botões', 'Link para uma seção que não existe na página', nome, f'{href} ("{rotulo_link[:30]}")')
        baixo_href = href.lower()
        if re.match(r'https?://(localhost|127\.0\.0\.1|0\.0\.0\.0)', baixo_href):
            rel.add('erro', 'Links e botões', 'Link apontando para o seu computador (localhost)', nome, href)
        if baixo_href.startswith('http://'):
            rel.add('sugestao', 'Links e botões', 'Link sem HTTPS (`http://`)', nome, href[:60])
        if a.get('target') == '_blank' and 'noopener' not in a.get('rel', '') and 'noreferrer' not in a.get('rel', ''):
            rel.add('sugestao', 'Segurança e LGPD', 'Link que abre em nova aba sem `rel="noopener"`', nome, href[:60])
        if 'wa.me/' in baixo_href or 'api.whatsapp.com' in baixo_href or baixo_href.startswith('whatsapp:'):
            numero = re.sub(r'\D', '', re.search(r'(?:wa\.me/|phone=)(\+?[\d\s-]*)', href).group(1) if re.search(r'(?:wa\.me/|phone=)', href) else '')
            if not numero:
                rel.add('atencao', 'Links e botões', 'Link de WhatsApp sem número', nome, href[:70])
            elif set(numero[2:]) <= {'0'} or len(set(numero)) <= 2:
                rel.add('atencao', 'Links e botões', 'WhatsApp com número de exemplo', nome, numero)
            elif not numero.startswith('55') or len(numero) not in (12, 13):
                rel.add('atencao', 'Links e botões', 'Número de WhatsApp fora do formato 55 + DDD + número (só dígitos)', nome, numero)
            else:
                rel.add('ok', 'Links e botões', 'Link de WhatsApp no formato certo')
                if 'text=' not in baixo_href:
                    rel.add('sugestao', 'Links e botões', 'Link de WhatsApp sem mensagem pronta (`?text=`)', nome)
        if baixo_href.startswith('tel:') and len(re.sub(r'\D', '', href)) < 10:
            rel.add('atencao', 'Links e botões', 'Link de telefone (`tel:`) incompleto', nome, href)
        if not rotulo_link and not a['_img_alt']:
            rel.add('atencao', 'Celular e acessibilidade', 'Link sem texto nem `aria-label` (ícone sem descrição)', nome, href[:60])
        if ctx['modo'] == 'pasta' and not re.match(r'^[a-z][a-z0-9+.-]*:|^//|^#', href):
            caminho = resolver(href, ctx, nome)
            if caminho and not os.path.exists(caminho) and not os.path.exists(caminho + '.html') \
                    and not os.path.exists(os.path.join(caminho, 'index.html')):
                rel.add('erro', 'Links e botões', 'Link para arquivo/página que não existe na pasta', nome, href)
    for b in p.botoes:
        if 'hidden' in b or b.get('aria-hidden') == 'true':
            continue
        if not b['_texto'] and not b.get('aria-label') and not b['_img_alt'] and not b.get('title') and not b.get('aria-labelledby'):
            if any(k.startswith('data-') for k in b):
                rel.add('sugestao', 'Celular e acessibilidade', 'Botão vazio no HTML (talvez preenchido por JavaScript): confira se tem texto ou `aria-label`', nome)
            else:
                rel.add('atencao', 'Celular e acessibilidade', 'Botão sem texto nem `aria-label` (leitor de tela não sabe o que ele faz)', nome)

    # ----- formulários
    for c in p.campos:
        tipo = c.get('type', 'text').lower()
        if c['_tag'] == 'input' and tipo in ('hidden', 'submit', 'button', 'image', 'reset'):
            continue
        if not (c['_label'] or (c.get('id') and c['id'] in p.labels_for) or c.get('aria-label') or c.get('aria-labelledby') or c.get('title')):
            rel.add('atencao', 'Celular e acessibilidade', 'Campo de formulário sem rótulo (`<label>`): só o placeholder não basta', nome,
                    c.get('name') or c.get('placeholder') or c['_tag'])
    if p.forms:
        anti_spam = re.search(r'turnstile|recaptcha|hcaptcha|honeypot|hp-field|cf-turnstile', ctx['html_bruto'].get(nome, ''), re.IGNORECASE)
        if not anti_spam:
            rel.add('sugestao', 'Segurança e LGPD', 'Formulário sem proteção contra spam (Cloudflare Turnstile, hCaptcha ou campo isca/honeypot)', nome)

    # ----- recursos sem HTTPS
    inseguros = re.findall(r'(?:src|href)=["\'](http://[^"\']+\.(?:js|css|png|jpe?g|webp|gif|svg|mp4|woff2?))', ctx['html_bruto'].get(nome, ''), re.IGNORECASE)
    if inseguros:
        rel.add('atencao', 'Segurança e LGPD', 'Arquivos carregados por `http://` (o navegador bloqueia em site https)', nome, inseguros[0][:70])

    ctx['paginas_ok'] += 1


def resolver(ref, ctx, nome_pagina):
    """Caminho local de um src/href (modo pasta)."""
    if not ref or re.match(r'^[a-z][a-z0-9+.-]*:|^//', ref, re.IGNORECASE) or ref.startswith('#'):
        return None
    ref = urllib.parse.unquote(ref.split('#')[0].split('?')[0])
    if not ref:
        return None
    if ref.startswith('/'):
        candidato = os.path.normpath(os.path.join(ctx['raiz_site'], ref.lstrip('/')))
        if not os.path.exists(candidato):
            # build com caminho base (ex.: /minha-pagina/images/x.webp → images/x.webp)
            partes = [x for x in ref.split('/') if x]
            for k in range(1, min(3, len(partes))):
                alternativo = os.path.normpath(os.path.join(ctx['raiz_site'], *partes[k:]))
                if os.path.exists(alternativo):
                    ctx['base_detectada'] = '/' + '/'.join(partes[:k]) + '/'
                    return alternativo
        return candidato
    pasta = os.path.dirname(os.path.join(ctx['raiz_site'], nome_pagina))
    return os.path.normpath(os.path.join(pasta, ref))


# ---------------------------------------------------------------- verificações do conjunto
def checar_css(rel, css_por_origem, classes, ctx):
    tudo = '\n'.join(css_por_origem.values())
    variaveis = variaveis_css(tudo)
    roxos = []
    for origem, css in css_por_origem.items():
        for g in gradientes(css):
            if cores_roxas(g, variaveis):
                roxos.append(f'{origem}: {g[:90]}')
    tw = sorted({m.group(0).strip(' "\'`:') for c in classes for m in TAILWIND_ROXO.finditer(' ' + c)})
    if roxos or tw:
        rel.add('atencao', 'Cara de IA', 'Gradiente roxo/violeta: é a assinatura visual de site feito por IA. Use as cores da marca')
        for r in roxos[:4]:
            rel.add('atencao', 'Cara de IA', 'Gradiente roxo/violeta: é a assinatura visual de site feito por IA. Use as cores da marca', None, r)
        if tw:
            rel.add('atencao', 'Cara de IA', 'Gradiente roxo/violeta: é a assinatura visual de site feito por IA. Use as cores da marca', None,
                    'classes Tailwind: ' + ', '.join(tw[:8]))
    else:
        rel.add('ok', 'Cara de IA', 'Nenhum gradiente roxo/violeta')

    # fontes
    declaradas = []
    for m in re.finditer(r'font-family\s*:\s*([^;}{]+)', tudo):
        primeira = m.group(1).split(',')[0].strip().strip('"\'')
        if primeira and not primeira.startswith('var('):
            declaradas.append(primeira.lower())
    for f in ctx['familias_google']:
        declaradas.append(f.lower())
    genericas = {'inherit', 'initial', 'sans-serif', 'serif', 'monospace', 'system-ui', '-apple-system',
                 'blinkmacsystemfont', 'segoe ui', 'arial', 'helvetica', 'helvetica neue', 'ui-sans-serif',
                 'ui-monospace', 'cursive', 'emoji', 'unset'}
    proprias = {f for f in declaradas if f not in genericas}
    if declaradas and proprias and proprias <= {'inter', 'inter var', 'inter variable'}:
        rel.add('sugestao', 'Cara de IA', 'A página usa só a fonte Inter (padrão de sites gerados por IA): escolha uma tipografia com a cara da marca')
    elif declaradas and not proprias:
        rel.add('sugestao', 'Cara de IA', 'Só fontes do sistema (Arial/Helvetica/system-ui): uma fonte da marca dá personalidade')
    if len(ctx['familias_google']) > 3:
        rel.add('atencao', 'Imagens e desempenho', f'{len(ctx["familias_google"])} famílias de fonte do Google Fonts: use no máximo 2 ou 3',
                None, ', '.join(sorted(ctx['familias_google'])))
    if re.search(r'@font-face', tudo) and not re.search(r'font-display\s*:\s*(swap|optional|fallback)', tudo):
        rel.add('sugestao', 'Imagens e desempenho', 'Fontes próprias (@font-face) sem `font-display: swap` (texto some enquanto a fonte carrega)')

    # responsividade
    tw_responsivo = any(re.search(r'(?:^|\s)(?:sm|md|lg|xl|2xl):', c) for c in classes)
    if tudo.strip() and '@media' not in tudo and not tw_responsivo and not ctx['spa']:
        rel.add('atencao', 'Celular e acessibilidade', 'Nenhuma regra `@media` no CSS: a página provavelmente não foi ajustada para o celular')
    sem_media = re.sub(r'@(?:media|container|supports)[^{]*\{', '@regra{', tudo)
    largos = re.findall(r'(?<![-\w])(?:min-)?width\s*:\s*(\d{4,})px', sem_media)
    if largos:
        rel.add('sugestao', 'Celular e acessibilidade', 'Larguras fixas grandes no CSS (risco de rolagem lateral no celular): prefira `max-width`',
                None, ', '.join(sorted(set(largos))[:6]) + 'px')
    if re.search(r'\b100vw\b', tudo):
        rel.add('sugestao', 'Celular e acessibilidade', '`100vw` no CSS pode causar rolagem lateral (soma a barra de rolagem): prefira `100%`')


def checar_arquivos_locais(rel, ctx):
    raiz = ctx['raiz_site']
    # imagens referenciadas
    total = 0
    for ref, reg in ctx['imagens'].items():
        nome_pag = sorted(reg['paginas'])[0]
        caminho = resolver(ref, ctx, nome_pag)
        if not caminho:
            continue
        if not os.path.exists(caminho):
            rel.add('erro', 'Arquivos do site', 'Imagem que não existe (link quebrado)', nome_pag, ref)
            continue
        if not reg['medir']:
            continue
        tam = os.path.getsize(caminho)
        total += tam
        ext = os.path.splitext(caminho)[1].lower()
        base = os.path.basename(caminho)
        if tam > 1024 * 1024:
            rel.add('erro', 'Imagens e desempenho', 'Imagem acima de 1 MB (converta para WebP e reduza para até 2× o tamanho em que aparece)', nome_pag, f'{base} · {kb(tam)}')
        elif tam > 300 * 1024:
            rel.add('atencao', 'Imagens e desempenho', 'Imagem acima de 300 KB', nome_pag, f'{base} · {kb(tam)}')
        elif ext in ('.jpg', '.jpeg', '.png') and tam > 150 * 1024:
            rel.add('sugestao', 'Imagens e desempenho', 'JPG/PNG que ficaria bem menor em WebP', nome_pag, f'{base} · {kb(tam)}')
        if ext == '.gif' and tam > 500 * 1024:
            rel.add('atencao', 'Imagens e desempenho', 'GIF pesado: troque por vídeo MP4/WebM curto', nome_pag, f'{base} · {kb(tam)}')
    if ctx['imagens']:
        rel.add('ok', 'Imagens e desempenho', f'Imagens analisadas: {len(ctx["imagens"])} arquivos; as que carregam por padrão somam {kb(total)}')
    for ref, paginas in ctx['videos'].items():
        caminho = resolver(ref, ctx, sorted(paginas)[0])
        if caminho and os.path.exists(caminho) and os.path.getsize(caminho) > 8 * 1024 * 1024:
            rel.add('atencao', 'Imagens e desempenho', 'Vídeo acima de 8 MB: comprima (H.264, até ~3–5 MB para fundo de seção)', sorted(paginas)[0],
                    f'{os.path.basename(caminho)} · {kb(os.path.getsize(caminho))}')

    # robots, sitemap, 404
    robots = os.path.join(raiz, 'robots.txt')
    publico = os.path.join(raiz, 'public')
    if not os.path.exists(robots) and os.path.exists(os.path.join(publico, 'robots.txt')):
        robots = os.path.join(publico, 'robots.txt')
    if os.path.exists(robots):
        conteudo = ler(robots) or ''
        if re.search(r'(?im)^user-agent:\s*\*\s*$[\s\S]*?^disallow:\s*/\s*$', conteudo):
            rel.add('erro', 'SEO e compartilhamento', '`robots.txt` bloqueia o site inteiro para o Google (`Disallow: /`)')
        else:
            rel.add('ok', 'Arquivos do site', '`robots.txt` presente')
        if 'sitemap:' not in conteudo.lower():
            rel.add('sugestao', 'SEO e compartilhamento', '`robots.txt` sem a linha `Sitemap: https://seudominio.com/sitemap.xml`')
    else:
        rel.add('atencao', 'Arquivos do site', 'Sem `robots.txt` (gere com scripts/gerar_sitemap.py)')
    if any(os.path.exists(os.path.join(d, n)) for d in (raiz, publico) for n in ('sitemap.xml', 'sitemap_index.xml')):
        rel.add('ok', 'Arquivos do site', '`sitemap.xml` presente')
    else:
        rel.add('atencao', 'Arquivos do site', 'Sem `sitemap.xml` (o mapa do site para o Google; gere com scripts/gerar_sitemap.py)')
    if any(os.path.exists(os.path.join(d, '404.html')) for d in (raiz, publico)):
        rel.add('ok', 'Arquivos do site', 'Página 404 personalizada')
    else:
        rel.add('sugestao', 'Arquivos do site', 'Sem `404.html` (página de erro no visual do site, com botão para o início)')
    if any(f.endswith('.map') for _, _, fs in os.walk(raiz) for f in fs):
        rel.add('sugestao', 'Segurança e LGPD', 'Arquivos `.map` (source maps) na pasta publicada expõem o código-fonte original')


def varrer_codigo(rel, ctx):
    """Segredos, console.log, gradiente Tailwind e travessões em componentes."""
    raiz = ctx['raiz_projeto']
    consoles = 0
    gitignore = ler(os.path.join(raiz, '.gitignore')) or ''
    for pasta, subpastas, arquivos in os.walk(raiz):
        subpastas[:] = [s for s in subpastas if s not in IGNORAR_PASTAS]
        for arq in arquivos:
            caminho = os.path.join(pasta, arq)
            relativo = os.path.relpath(caminho, raiz)
            ext = os.path.splitext(arq)[1].lower()
            if arq.startswith('.env'):
                if arq in ('.env.example', '.env.sample', '.env.modelo'):
                    continue
                publicado = os.path.exists(os.path.join(pasta, 'index.html')) and not os.path.exists(os.path.join(pasta, 'package.json'))
                if publicado:
                    rel.add('erro', 'Segurança e LGPD', 'Arquivo `.env` dentro da pasta publicada: qualquer pessoa pode baixar', relativo)
                elif '.env' not in gitignore:
                    rel.add('atencao', 'Segurança e LGPD', 'Arquivo `.env` sem estar no `.gitignore` (vai parar no GitHub)', relativo)
            if ext not in EXT_TEXTO and not arq.startswith('.env'):
                continue
            if arq in ('package-lock.json', 'pnpm-lock.yaml', 'yarn.lock', 'bun.lock'):
                continue
            conteudo = ler(caminho)
            if conteudo is None:
                continue
            for padrao, descricao, nivel in SEGREDOS:
                for m in re.finditer(padrao, conteudo):
                    valor = m.group(0)
                    if 'exemplo' in valor.lower() or 'example' in valor.lower() or 'xxxx' in valor.lower():
                        continue
                    linha = conteudo.count('\n', 0, m.start()) + 1
                    rel.add(nivel, 'Segurança e LGPD',
                            f'Possível {descricao} no código: chave secreta nunca vai no site (só no servidor/variável de ambiente)'
                            if nivel == 'erro' else f'{descricao.capitalize()}: confira se é pública e está restrita ao seu domínio',
                            f'{relativo}:{linha}', mascarar(valor))
                    break
            for m in JWT.finditer(conteudo):
                try:
                    meio = m.group(0).split('.')[1]
                    dados = json.loads(base64.urlsafe_b64decode(meio + '=' * (-len(meio) % 4)))
                except Exception:  # noqa: BLE001
                    continue
                if dados.get('role') == 'service_role':
                    linha = conteudo.count('\n', 0, m.start()) + 1
                    rel.add('erro', 'Segurança e LGPD', 'Chave `service_role` do Supabase no código: ela ignora todas as regras do banco. Troque já e use só no servidor',
                            f'{relativo}:{linha}')
            if ext in ('.js', '.mjs', '.jsx', '.ts', '.tsx', '.vue', '.svelte') and '.min.' not in arq:
                consoles += len(re.findall(r'\bconsole\.log\(', conteudo))
            if ext in EXT_CODIGO_TEXTO:
                ctx['classes_codigo'].append(conteudo)
                for i, linha in enumerate(conteudo.splitlines(), 1):
                    limpa = linha.strip()
                    if '—' in limpa and not limpa.startswith(('//', '*', '/*', '{/*')):
                        rel.add('atencao', 'Cara de IA', 'Travessão em texto de componente (JSX/Vue/Svelte)', f'{relativo}:{i}',
                                trecho(limpa, limpa.index('—')))
    if consoles > 5:
        rel.add('sugestao', 'Segurança e LGPD', f'{consoles} `console.log` no código: limpe antes de publicar')


def checar_url(rel, url, status, final, cab, ctx):
    partes = urllib.parse.urlparse(final)
    base = f'{partes.scheme}://{partes.netloc}'
    if partes.scheme != 'https':
        rel.add('erro', 'Segurança e LGPD', 'O site não está em HTTPS (cadeado): o navegador mostra "Não seguro"')
    else:
        rel.add('ok', 'Segurança e LGPD', 'Site em HTTPS')
        s, f, _, _ = baixar('http://' + partes.netloc + (partes.path or '/'), metodo='GET', limite=2000)
        if s and not f.startswith('https://'):
            rel.add('atencao', 'Segurança e LGPD', 'A versão `http://` não redireciona para `https://`')
    # www e sem www
    host = partes.netloc
    outro = host[4:] if host.startswith('www.') else 'www.' + host
    s, f, _, _ = baixar(f'https://{outro}/', limite=2000)
    if s and urllib.parse.urlparse(f).netloc == outro:
        rel.add('sugestao', 'SEO e compartilhamento', f'O site abre em `{host}` e em `{outro}` sem redirecionar: escolha um e redirecione o outro')
    # cabeçalhos de segurança
    faltam = [n for n, c in (('Strict-Transport-Security (HSTS)', 'strict-transport-security'),
                             ('X-Content-Type-Options', 'x-content-type-options'),
                             ('Referrer-Policy', 'referrer-policy'),
                             ('proteção contra iframe (X-Frame-Options ou frame-ancestors)', 'x-frame-options'),
                             ('Content-Security-Policy', 'content-security-policy'),
                             ('Permissions-Policy', 'permissions-policy')) if c not in cab]
    if 'x-frame-options' not in cab and 'frame-ancestors' in cab.get('content-security-policy', ''):
        faltam = [f for f in faltam if 'iframe' not in f]
    if faltam:
        rel.add('sugestao', 'Segurança e LGPD', 'Cabeçalhos de segurança ausentes (modelos em assets/): ' + ', '.join(faltam))
    else:
        rel.add('ok', 'Segurança e LGPD', 'Cabeçalhos de segurança configurados')
    # robots, sitemap
    s, _, _, corpo = baixar(base + '/robots.txt', limite=200_000)
    robots = corpo.decode('utf-8', 'replace') if s == 200 else ''
    if s == 200 and 'user-agent' in robots.lower():
        if re.search(r'(?im)^user-agent:\s*\*\s*$[\s\S]*?^disallow:\s*/\s*$', robots):
            rel.add('erro', 'SEO e compartilhamento', '`robots.txt` bloqueia o site inteiro para o Google (`Disallow: /`)')
        else:
            rel.add('ok', 'Arquivos do site', '`robots.txt` publicado')
    else:
        rel.add('atencao', 'Arquivos do site', 'Sem `robots.txt` no ar')
    mapas = re.findall(r'(?im)^sitemap:\s*(\S+)', robots) or [base + '/sitemap.xml']
    s, _, _, corpo = baixar(mapas[0], limite=500_000)
    if s == 200 and b'<urlset' in corpo or s == 200 and b'<sitemapindex' in corpo:
        rel.add('ok', 'Arquivos do site', f'Sitemap publicado ({corpo.count(b"<loc>")} endereço(s))')
    else:
        rel.add('atencao', 'Arquivos do site', 'Sem `sitemap.xml` no ar (envie no Google Search Console depois de criar)')
    # 404
    s, _, _, _ = baixar(base + '/pagina-que-nao-existe-auditoria-9x7', limite=50_000)
    if s == 200:
        rel.add('atencao', 'Arquivos do site', 'Endereço que não existe devolve página normal (código 200): configure uma página 404 de verdade')
    elif s == 404:
        rel.add('ok', 'Arquivos do site', 'Endereço inexistente devolve erro 404')
    # arquivos sensíveis expostos
    s, _, cabx, corpo = baixar(base + '/.env', limite=20_000)
    if s == 200 and 'html' not in cabx.get('content-type', '') and re.search(rb'^[A-Z_]{3,}\s*=', corpo, re.MULTILINE):
        rel.add('erro', 'Segurança e LGPD', 'O arquivo `.env` está público no site: troque TODAS as chaves que estão nele e apague o arquivo da hospedagem')
    s, _, cabx, corpo = baixar(base + '/.git/HEAD', limite=2_000)
    if s == 200 and corpo.startswith(b'ref:'):
        rel.add('erro', 'Segurança e LGPD', 'A pasta `.git` está pública: dá para baixar todo o código e o histórico. Remova da hospedagem')
    # favicon padrão
    if not ctx['tem_favicon_link']:
        s, _, _, _ = baixar(base + '/favicon.ico', limite=50_000)
        if s == 200:
            rel.add('ok', 'Cara de IA', '`favicon.ico` publicado na raiz')


def tamanhos_url(rel, ctx, base_url):
    total = 0
    vistos = 0
    for ref, reg in [kv for kv in ctx['imagens'].items() if kv[1]['medir']][:40]:
        absoluto = urllib.parse.urljoin(base_url, ref)
        s, _, cab, _ = baixar(absoluto, metodo='HEAD')
        if s == 405 or s is None:
            continue
        if s and s >= 400:
            rel.add('erro', 'Arquivos do site', 'Imagem que não abre (link quebrado)', None, f'{ref[:70]} → {s}')
            continue
        tam = int(cab.get('content-length', '0') or 0)
        if not tam:
            continue
        vistos += 1
        total += tam
        nome = os.path.basename(urllib.parse.urlparse(absoluto).path)
        if tam > 1024 * 1024:
            rel.add('erro', 'Imagens e desempenho', 'Imagem acima de 1 MB', None, f'{nome} · {kb(tam)}')
        elif tam > 300 * 1024:
            rel.add('atencao', 'Imagens e desempenho', 'Imagem acima de 300 KB', None, f'{nome} · {kb(tam)}')
    if vistos:
        rel.add('ok', 'Imagens e desempenho', f'{vistos} imagens medidas (as que carregam por padrão): {kb(total)}')


# ---------------------------------------------------------------- principal
def main():
    ap = argparse.ArgumentParser(description='Auditoria de site/landing page (skill site-sem-cara-de-ia).')
    ap.add_argument('alvo', help='pasta do site, arquivo .html ou URL (https://...)')
    ap.add_argument('--saida', help='salva o relatório em Markdown neste arquivo')
    ap.add_argument('--json', action='store_true', help='imprime o resultado em JSON')
    ap.add_argument('--max-paginas', type=int, default=60)
    args = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

    rel = Relatorio()
    ctx = {'modo': None, 'raiz_site': None, 'raiz_projeto': None, 'host': None, 'spa': False,
           'imagens': {}, 'videos': {}, 'familias_google': set(), 'rastreios': set(), 'titulos': {},
           'html_bruto': {}, 'classes_codigo': [], 'paginas_ok': 0, 'tem_favicon_link': False}
    css = {}
    classes = []
    info = []
    alvo = args.alvo

    if re.match(r'^https?://', alvo, re.IGNORECASE):
        ctx['modo'] = 'url'
        status, final, cab, corpo = baixar(alvo)
        if status is None:
            print(f'Não consegui abrir {alvo}: {corpo.decode(errors="replace")}', file=sys.stderr)
            sys.exit(2)
        if status >= 400:
            print(f'{alvo} respondeu com erro {status}', file=sys.stderr)
            sys.exit(2)
        ctx['host'] = urllib.parse.urlparse(final).netloc
        html_txt = decodificar(corpo, cab)
        nome = urllib.parse.urlparse(final).path or '/'
        ctx['html_bruto'][nome] = html_txt
        p = Pagina()
        p.feed(html_txt)
        ctx['tem_favicon_link'] = any('icon' in l.get('rel', '').lower() for l in p.links)
        checar_pagina(rel, p, nome, ctx)
        classes += p.classes
        css['<style> da página'] = '\n'.join(p.estilos + p.estilos_inline)
        for l in [l for l in p.links if 'stylesheet' in l.get('rel', '').lower()][:8]:
            absoluto = urllib.parse.urljoin(final, l.get('href', ''))
            if urllib.parse.urlparse(absoluto).netloc != ctx['host']:
                continue
            s, _, cabc, corpoc = baixar(absoluto, limite=3_000_000)
            if s == 200:
                css[os.path.basename(urllib.parse.urlparse(absoluto).path)] = decodificar(corpoc, cabc)
        checar_url(rel, alvo, status, final, cab, ctx)
        tamanhos_url(rel, ctx, final)
        info.append(f'Endereço final: {final}')
        alvo_titulo = final
    else:
        caminho = os.path.abspath(alvo)
        if not os.path.exists(caminho):
            print(f'Não encontrei {alvo}', file=sys.stderr)
            sys.exit(2)
        ctx['modo'] = 'pasta'
        if os.path.isfile(caminho):
            ctx['raiz_site'] = os.path.dirname(caminho)
            ctx['raiz_projeto'] = ctx['raiz_site']
            paginas = [caminho]
        else:
            ctx['raiz_projeto'] = caminho
            ctx['raiz_site'] = caminho
            if os.path.exists(os.path.join(caminho, 'package.json')):
                for b in PASTAS_BUILD:
                    if os.path.exists(os.path.join(caminho, b, 'index.html')):
                        ctx['raiz_site'] = os.path.join(caminho, b)
                        info.append(f'HTML auditado na pasta gerada `{b}/` (rode o build antes para ela estar atualizada)')
                        break
            paginas = []
            for pasta, subpastas, arquivos in os.walk(ctx['raiz_site']):
                subpastas[:] = [s for s in subpastas if s not in IGNORAR_PASTAS
                                and not (pasta == ctx['raiz_projeto'] and s in PASTAS_BUILD and ctx['raiz_site'] == ctx['raiz_projeto'])]
                for arq in sorted(arquivos):
                    if arq.lower().endswith(('.html', '.htm')):
                        paginas.append(os.path.join(pasta, arq))
            paginas.sort(key=lambda c: (c.count(os.sep), c))
        if not paginas:
            print('Nenhum arquivo .html encontrado.', file=sys.stderr)
        if len(paginas) > args.max_paginas:
            info.append(f'{len(paginas)} páginas encontradas; analisei as {args.max_paginas} primeiras')
            paginas = paginas[:args.max_paginas]
        for arq in paginas:
            nome = os.path.relpath(arq, ctx['raiz_site'])
            html_txt = ler(arq, limite=12_000_000) or ''
            ctx['html_bruto'][nome] = html_txt
            p = Pagina()
            try:
                p.feed(html_txt)
            except Exception as e:  # noqa: BLE001
                rel.add('atencao', 'Arquivos do site', 'HTML com erro de estrutura (não consegui ler tudo)', nome, str(e)[:80])
            if re.search(r'<!--\s*@include', html_txt):
                info.append(f'{nome} usa includes (<!-- @include -->): audite também a pasta gerada pelo build')
            checar_pagina(rel, p, nome, ctx)
            classes += p.classes
            css[f'<style> de {nome}'] = '\n'.join(p.estilos + p.estilos_inline)
            for l in p.links:
                if 'stylesheet' in l.get('rel', '').lower():
                    local = resolver(l.get('href', ''), ctx, nome)
                    if local and os.path.exists(local) and os.path.relpath(local, ctx['raiz_site']) not in css:
                        css[os.path.relpath(local, ctx['raiz_site'])] = ler(local) or ''
        # CSS soltos (projetos com CSS importado pelo JS)
        for pasta, subpastas, arquivos in os.walk(ctx['raiz_projeto']):
            subpastas[:] = [s for s in subpastas if s not in IGNORAR_PASTAS]
            for arq in arquivos:
                if arq.endswith('.css') and '.min.' not in arq:
                    cam = os.path.join(pasta, arq)
                    chave = os.path.relpath(cam, ctx['raiz_site'])
                    if chave not in css and len(css) < 80:
                        css[chave] = ler(cam) or ''
        checar_arquivos_locais(rel, ctx)
        varrer_codigo(rel, ctx)
        if ctx.get('base_detectada'):
            info.append(f'O build usa o caminho base `{ctx["base_detectada"]}` (normal quando a página fica numa subpasta do domínio)')
        info.append(f'Páginas analisadas: {len(paginas)}')
        alvo_titulo = os.path.relpath(caminho)

    for conteudo in ctx['classes_codigo']:
        classes += re.findall(r'class(?:Name)?=["\'{`]+([^"\'}`]+)', conteudo)
    checar_css(rel, css, classes, ctx)
    duplicados = {t: ps for t, ps in ctx['titulos'].items() if len(ps) > 1}
    for t, ps in duplicados.items():
        rel.add('atencao', 'SEO e compartilhamento', 'Páginas diferentes com o mesmo título', ', '.join(ps[:4]), f'"{t}"')
    if ctx['rastreios']:
        rel.add('ok', 'SEO e compartilhamento', 'Medição instalada: ' + ', '.join(sorted(ctx['rastreios'])))
    elif ctx['paginas_ok']:
        rel.add('sugestao', 'SEO e compartilhamento', 'Nenhuma ferramenta de medição (Google Analytics 4, Clarity…): sem ela você não sabe quantas pessoas visitam')

    if args.json:
        print(json.dumps({'alvo': alvo_titulo, 'info': info, 'itens': rel.dados()}, ensure_ascii=False, indent=2))
    else:
        texto = rel.markdown(alvo_titulo, info)
        if args.saida:
            with open(args.saida, 'w', encoding='utf-8') as f:
                f.write(texto)
            print(f'Relatório salvo em {args.saida}')
        print(texto)


if __name__ == '__main__':
    main()
