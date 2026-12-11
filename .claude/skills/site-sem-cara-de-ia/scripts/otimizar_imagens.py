#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
otimizar_imagens.py · converte as fotos do site para WebP, no tamanho certo
Skill "site-sem-cara-de-ia" · Upward Academy

Uso:
  python3 otimizar_imagens.py PASTA [--largura-max 1920] [--qualidade 80]
                              [--atualizar-referencias] [--mover-originais]

  PASTA                    pasta com as imagens (ou a pasta do site inteiro).
  --largura-max            maior largura permitida (padrão 1920px; use ~2× a
                           largura em que a imagem aparece na tela).
  --qualidade              qualidade do WebP (padrão 80; aumente se notar perda).
  --atualizar-referencias  troca "foto.jpg" por "foto.webp" nos arquivos .html,
                           .css, .js, .jsx, .tsx, .vue, .svelte e .astro da pasta
                           (só quando o nome da imagem é único na pasta).
  --mover-originais        move os JPG/PNG convertidos para _originais/ (fora do
                           que vai para a hospedagem). Sem esta opção, os
                           originais ficam onde estão.

Não converte: SVG, GIF, favicons/ícones, imagens de prévia de link (og.jpg,
share, social) e arquivos menores que 40 KB. Se o WebP sair maior que o
original, mantém o original.

Precisa do Pillow:  python3 -m pip install --user pillow
"""
import argparse
import os
import re
import shutil
import sys

IGNORAR = {'node_modules', '.git', 'dist', 'build', 'out', '.next', '_originais', '.vercel', '.netlify'}
NAO_CONVERTER = re.compile(r'(favicon|apple-touch|icon-|android-chrome|mstile|^og[-_.]|share|social|logo)', re.IGNORECASE)
TEXTO = ('.html', '.htm', '.css', '.js', '.mjs', '.jsx', '.ts', '.tsx', '.vue', '.svelte', '.astro', '.md')


def kb(n):
    return f'{n / 1024:.0f} KB' if n < 1024 * 1024 else f'{n / 1024 / 1024:.1f} MB'


def main():
    ap = argparse.ArgumentParser(description='Converte imagens para WebP (skill site-sem-cara-de-ia).')
    ap.add_argument('pasta')
    ap.add_argument('--largura-max', type=int, default=1920)
    ap.add_argument('--qualidade', type=int, default=80)
    ap.add_argument('--atualizar-referencias', action='store_true')
    ap.add_argument('--mover-originais', action='store_true')
    ap.add_argument('--minimo-kb', type=int, default=40)
    args = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

    try:
        from PIL import Image, ImageOps
    except ImportError:
        print('O Pillow não está instalado. Instale com:\n'
              '  python3 -m pip install --user pillow\n\n'
              'Alternativas sem Python:\n'
              '  - Node: npx sharp-cli -i "pasta/*.{jpg,png}" -o pasta/ -f webp -q 80\n'
              '  - cwebp (Google): cwebp -q 80 foto.jpg -o foto.webp\n'
              '  - No navegador, uma por uma: https://squoosh.app')
        sys.exit(3)

    pasta = os.path.abspath(args.pasta)
    if not os.path.isdir(pasta):
        sys.exit(f'Pasta não encontrada: {args.pasta}')

    imagens = []
    nomes = {}
    for raiz, subpastas, arquivos in os.walk(pasta):
        subpastas[:] = [s for s in subpastas if s not in IGNORAR and not s.startswith('.')]
        for arq in arquivos:
            ext = os.path.splitext(arq)[1].lower()
            if ext in ('.jpg', '.jpeg', '.png', '.webp', '.gif', '.svg', '.avif'):
                nomes[arq] = nomes.get(arq, 0) + 1
            if ext in ('.jpg', '.jpeg', '.png'):
                imagens.append(os.path.join(raiz, arq))

    antes_total = depois_total = 0
    trocas = {}
    for caminho in sorted(imagens):
        arq = os.path.basename(caminho)
        tamanho = os.path.getsize(caminho)
        if NAO_CONVERTER.search(arq) or tamanho < args.minimo_kb * 1024:
            continue
        destino = os.path.splitext(caminho)[0] + '.webp'
        if os.path.exists(destino):
            print(f'  já existe: {os.path.relpath(destino, pasta)}')
            continue
        try:
            with Image.open(caminho) as img:
                img = ImageOps.exif_transpose(img)
                if img.mode in ('P', 'LA'):
                    img = img.convert('RGBA')
                elif img.mode == 'CMYK':
                    img = img.convert('RGB')
                if img.width > args.largura_max:
                    altura = round(img.height * args.largura_max / img.width)
                    img = img.resize((args.largura_max, altura), Image.LANCZOS)
                img.save(destino, 'WEBP', quality=args.qualidade, method=6)
        except Exception as e:  # noqa: BLE001
            print(f'  erro em {arq}: {e}')
            continue
        novo = os.path.getsize(destino)
        if novo >= tamanho:
            os.remove(destino)
            print(f'  mantido (WebP não ficou menor): {os.path.relpath(caminho, pasta)}')
            continue
        antes_total += tamanho
        depois_total += novo
        print(f'  {os.path.relpath(caminho, pasta)}: {kb(tamanho)} → {kb(novo)} (WebP)')
        if nomes.get(arq, 0) == 1:
            trocas[arq] = os.path.basename(destino)
        else:
            print(f'    (o nome "{arq}" se repete na pasta: atualize as referências dele à mão)')
        if args.mover_originais:
            guarda = os.path.join(pasta, '_originais', os.path.relpath(caminho, pasta))
            os.makedirs(os.path.dirname(guarda), exist_ok=True)
            shutil.move(caminho, guarda)

    if not antes_total:
        print('Nada para converter (ou tudo já estava otimizado).')
        return
    print(f'\nTotal: {kb(antes_total)} → {kb(depois_total)} '
          f'({100 - round(depois_total * 100 / antes_total)}% menor)')

    if args.atualizar_referencias and trocas:
        print('\nAtualizando referências:')
        for raiz, subpastas, arquivos in os.walk(pasta):
            subpastas[:] = [s for s in subpastas if s not in IGNORAR and not s.startswith('.')]
            for arq in arquivos:
                if not arq.lower().endswith(TEXTO):
                    continue
                caminho = os.path.join(raiz, arq)
                with open(caminho, 'r', encoding='utf-8', errors='replace') as f:
                    conteudo = f.read()
                novo = conteudo
                for velho, webp in trocas.items():
                    novo = re.sub(r'(?<![\w.-])' + re.escape(velho) + r'(?![\w])', webp, novo)
                if novo != conteudo:
                    with open(caminho, 'w', encoding='utf-8') as f:
                        f.write(novo)
                    print(f'  {os.path.relpath(caminho, pasta)}')
    elif trocas:
        print('\nLembre de trocar as referências (.jpg/.png → .webp) no código, ou rode de novo com --atualizar-referencias.')
    print('Confira a página depois: as imagens precisam continuar nítidas e no lugar.')


if __name__ == '__main__':
    main()
