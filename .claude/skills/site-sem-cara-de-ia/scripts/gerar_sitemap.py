#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gerar_sitemap.py · cria o sitemap.xml e o robots.txt de um site estático
Skill "site-sem-cara-de-ia" · Upward Academy

Uso:
  python3 gerar_sitemap.py PASTA_PUBLICADA https://seudominio.com.br [--sem-extensao] [--forcar-robots]

  PASTA_PUBLICADA  a pasta que vai para a hospedagem (dist/, build/, out/ ou a
                   pasta com o index.html).
  URL              o endereço final do site, com https:// (e com www, se o site
                   usar www).

O que faz:
  - lista todas as páginas .html da pasta (menos 404.html, páginas com
    "noindex" e páginas de obrigado/rascunho/teste);
  - escreve sitemap.xml na pasta, com a data da última alteração de cada página;
  - escreve robots.txt liberando o site e apontando o sitemap (se já existir um
    robots.txt, só acrescenta a linha do Sitemap; use --forcar-robots para
    substituir).
  --sem-extensao  usa endereços sem ".html" (ex.: /contato em vez de
                  /contato.html), para hospedagens com "URL limpa" ligada.

Só usa a biblioteca padrão do Python 3.8+.
"""
import argparse
import datetime
import os
import re
import sys
from xml.sax.saxutils import escape

IGNORAR = {'node_modules', '.git', '_originais', '.vercel', '.netlify'}
FORA_DO_SITEMAP = re.compile(r'(^|/)(404|500|obrigado|thank[-_]?you|sucesso|rascunho|teste|test|draft|admin)[^/]*\.html?$', re.IGNORECASE)


def main():
    ap = argparse.ArgumentParser(description='Gera sitemap.xml e robots.txt (skill site-sem-cara-de-ia).')
    ap.add_argument('pasta')
    ap.add_argument('url')
    ap.add_argument('--sem-extensao', action='store_true')
    ap.add_argument('--forcar-robots', action='store_true')
    args = ap.parse_args()

    pasta = os.path.abspath(args.pasta)
    if not os.path.isdir(pasta):
        sys.exit(f'Pasta não encontrada: {args.pasta}')
    base = args.url.strip()
    if not re.match(r'^https?://', base):
        sys.exit('Informe o endereço completo, com https:// (ex.: https://seudominio.com.br)')
    base = base.rstrip('/')

    enderecos = []
    for raiz, subpastas, arquivos in os.walk(pasta):
        subpastas[:] = [s for s in subpastas if s not in IGNORAR and not s.startswith('.')]
        for arq in sorted(arquivos):
            if not arq.lower().endswith(('.html', '.htm')):
                continue
            caminho = os.path.join(raiz, arq)
            relativo = os.path.relpath(caminho, pasta).replace(os.sep, '/')
            if FORA_DO_SITEMAP.search(relativo):
                continue
            with open(caminho, 'r', encoding='utf-8', errors='replace') as f:
                inicio = f.read(20000)
            if re.search(r'<meta[^>]+name=["\']robots["\'][^>]+noindex', inicio, re.IGNORECASE):
                print(f'  fora (noindex): {relativo}')
                continue
            if relativo.endswith('index.html'):
                url = base + '/' + relativo[:-len('index.html')]
            elif args.sem_extensao:
                url = base + '/' + re.sub(r'\.html?$', '', relativo)
            else:
                url = base + '/' + relativo
            data = datetime.date.fromtimestamp(os.path.getmtime(caminho)).isoformat()
            prioridade = '1.0' if relativo == 'index.html' else '0.8' if relativo.count('/') == 0 else '0.6'
            enderecos.append((url, data, prioridade))

    if not enderecos:
        sys.exit('Nenhuma página .html encontrada para o sitemap.')
    enderecos.sort(key=lambda e: (e[2] != '1.0', e[0]))

    linhas = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for url, data, prioridade in enderecos:
        linhas += ['  <url>', f'    <loc>{escape(url)}</loc>', f'    <lastmod>{data}</lastmod>',
                   f'    <priority>{prioridade}</priority>', '  </url>']
    linhas.append('</urlset>')
    with open(os.path.join(pasta, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(linhas) + '\n')
    print(f'sitemap.xml criado com {len(enderecos)} página(s):')
    for url, _, _ in enderecos:
        print(f'  {url}')

    robots = os.path.join(pasta, 'robots.txt')
    linha_sitemap = f'Sitemap: {base}/sitemap.xml'
    if os.path.exists(robots) and not args.forcar_robots:
        with open(robots, 'r', encoding='utf-8', errors='replace') as f:
            atual = f.read()
        if re.search(r'(?im)^disallow:\s*/\s*$', atual):
            print('ATENÇÃO: o robots.txt atual tem "Disallow: /" e bloqueia o site inteiro para o Google. '
                  'Rode de novo com --forcar-robots para liberar.')
        if 'sitemap:' not in atual.lower():
            with open(robots, 'a', encoding='utf-8') as f:
                f.write(('' if atual.endswith('\n') else '\n') + linha_sitemap + '\n')
            print('robots.txt: linha do Sitemap acrescentada.')
        else:
            print('robots.txt já aponta um sitemap: não mexi.')
    else:
        with open(robots, 'w', encoding='utf-8') as f:
            f.write('User-agent: *\nAllow: /\n\n' + linha_sitemap + '\n')
        print('robots.txt criado (site liberado para o Google, com o endereço do sitemap).')
    print('\nPróximo passo: publique e envie o sitemap no Google Search Console (Sitemaps → '
          f'"{base}/sitemap.xml").')


if __name__ == '__main__':
    main()
