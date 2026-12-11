# Imagens e velocidade

Site lento perde visita antes de carregar e perde posição no Google. Na maioria das páginas, imagem pesada é a causa número um.

## Metas

- **LCP** (tempo até aparecer o conteúdo principal): até 2,5 s no celular.
- **CLS** (quanto a página "pula" enquanto carrega): até 0,1.
- **INP** (tempo de resposta a um toque ou clique): até 200 ms.
- Nota do PageSpeed no celular: 80+ é bom; 90+ é ótimo.
- Peso da primeira tela: idealmente abaixo de 1 MB; página inteira abaixo de 3 MB (sem contar vídeo que carrega depois).

Meça em **pagespeed.web.dev** (aba celular) antes e depois de mexer. Anote a nota e o LCP.

## Imagens

1. **Formato:** WebP (ou AVIF) para fotos; SVG para logo e ícones; PNG só quando precisa de transparência e o WebP não serve. Imagem de prévia de link (`og:image`) em JPG ou PNG.
2. **Tamanho:** no máximo 2× a largura em que aparece na tela (aparece com 600px → arquivo com 1200px). Foto de tela cheia: 1920px no computador é suficiente.
3. **Peso de referência:** foto comum abaixo de 200 KB; imagem do topo abaixo de 300 KB; nada acima de 500 KB sem um bom motivo.
4. **Versões por tela (`srcset`):** o celular baixa a menor.
   ```html
   <img src="/img/hero-1200.webp"
        srcset="/img/hero-800.webp 800w, /img/hero-1200.webp 1200w, /img/hero-1920.webp 1920w"
        sizes="(min-width: 1024px) 50vw, 100vw"
        width="1200" height="800" alt="Descrição da foto"
        fetchpriority="high">
   ```
5. **`width` e `height`** em toda `<img>` (evita a página pular).
6. **Carregamento preguiçoso:** `loading="lazy"` e `decoding="async"` em tudo que fica abaixo da primeira tela. A imagem principal do topo **não** leva lazy: leva `fetchpriority="high"`.
7. **Fundo em CSS** (`background-image`) com imagem leve; para a imagem do topo, prefira `<img>` (carrega antes).
8. **Nomes descritivos:** `corte-feminino-moema.webp`, não `IMG_4482.webp`.

### Como converter
- Esta skill: `python3 scripts/otimizar_imagens.py pasta/ --atualizar-referencias` (precisa do Pillow).
- Node: `npx sharp-cli -i "img/*.jpg" -o img/ -f webp -q 80`
- Google: `cwebp -q 80 foto.jpg -o foto.webp`
- Navegador: squoosh.app (uma por uma).
- A imagem convertida tem que continuar nítida. Se aparecer perda, suba a qualidade (85 a 90).

## Vídeo

- Vídeo de fundo: MP4 (H.264) comprimido, sem áudio, com 3 a 6 s em loop, idealmente com até 3 a 5 MB. Com `muted`, `playsinline`, `loop`, `autoplay` e um `poster` (imagem leve que aparece antes).
- Vídeo que não é do topo: `preload="none"` ou `preload="metadata"`.
- YouTube/Vimeo: mostre uma capa com botão de play e só carregue o player no clique (o player sozinho pesa mais de 1 MB).
- Comprimir: `ffmpeg -i entrada.mp4 -vcodec libx264 -crf 28 -preset slow -an -movflags +faststart -vf "scale=1280:-2" saida.mp4`
- GIF animado pesado: troque por vídeo MP4 curto.

## Fontes

- No máximo 2 famílias e só os pesos usados (ex.: 400 e 600).
- Formato WOFF2.
- `font-display: swap` (o texto aparece com a fonte do sistema até a fonte carregar).
- Google Fonts: `<link rel="preconnect" href="https://fonts.googleapis.com">` e `<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>`, ou baixe as fontes e sirva do próprio site (melhor para velocidade e LGPD).
- Pré-carregue só a fonte do título principal: `<link rel="preload" href="/fonts/titulo.woff2" as="font" type="font/woff2" crossorigin>`.

## CSS e JavaScript

- Use o build do projeto (`npm run build`) para gerar arquivos minificados. Publique a pasta gerada (dist/, build/, out/), não a de desenvolvimento.
- Scripts com `defer` (ou `type="module"`). Nada de `<script src>` sem `defer`/`async` no `<head>`.
- Remova bibliotecas que não são usadas (jQuery inteiro para um efeito, três bibliotecas de animação, ícones carregados inteiros).
- Biblioteca de ícones: importe só os ícones usados ou use SVG inline.
- Animações: anime `transform` e `opacity`, não `width`, `height`, `top`, `left` nem `filter` pesado em área grande.
- Evite `backdrop-filter` (vidro fosco) em áreas enormes e muitas camadas ao mesmo tempo: pesa no celular.
- WebGL/3D: só se for o diferencial; pause quando sai da tela e tenha uma imagem de reserva.

## Terceiros (pixel, chat, widgets)

- Cada script de terceiro (chat, pixel, mapa, widget de avaliação) custa velocidade. Mantenha só o que é usado.
- **Não mexa em scripts de rastreamento já instalados** (Pixel do Meta, gtag/GTM, Clarity) sem pedir: eles alimentam os anúncios do cliente.
- Mapa do Google: troque o iframe por uma imagem do mapa com link "Abrir no Google Maps", ou carregue o iframe com `loading="lazy"`.
- Chat de atendimento: carregue depois de alguns segundos ou no primeiro toque.

## Hospedagem e cache

- Use hospedagem com CDN (Vercel, Netlify, Cloudflare Pages) ou ative cache/CDN na hospedagem comum.
- Arquivos com nome versionado (`app-3f9a2.js`) podem ter cache de 1 ano; o HTML, cache curto.
- Compressão (gzip/brotli) ligada. Modelos em `assets/htaccess-modelo.txt` (Hostinger/Apache), `assets/vercel-modelo.json` e `assets/_headers`.

## Ordem das correções (maior impacto primeiro)

1. Imagens (formato, tamanho, srcset, lazy).
2. Vídeos (compressão, poster, carregar no clique).
3. Fontes (menos famílias, swap, preconnect).
4. Scripts (defer, remover o que não usa).
5. Terceiros (adiar chat, mapa, widgets).
6. Cache e CDN.

Meça de novo e mostre o antes → depois.
