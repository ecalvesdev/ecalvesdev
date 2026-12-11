#!/usr/bin/env bash
# =============================================================================
# capturar.sh · screenshots de desktop e celular com o Chrome headless
# =============================================================================
#
# USO
#   capturar.sh <alvo> [opções]
#   capturar.sh comparar <antes.png> <depois.png> [saida.png]
#   capturar.sh sessao <url-de-login> <arquivo.json>
#
#   <alvo>  um arquivo .html (caminho relativo ou absoluto) ou uma URL
#           (http://localhost:5173/rota). Gera <base>-desktop.png e <base>-mobile.png.
#
# OPÇÕES
#   -o, --saida BASE          prefixo dos PNGs. Padrão: ao lado do .html
#                             (direcao-a.html -> direcao-a-desktop.png) ou, para URL,
#                             ./captura-<host>-<rota>
#   -s, --so desktop|mobile   tira só uma das duas capturas
#   -l, --largura-desktop N   largura da janela desktop (padrão 1440)
#   -a, --altura-desktop N    altura da janela desktop (padrão 900; prancha inteira: 3000)
#   -w, --largura-mobile N    largura do celular (padrão 390)
#   -m, --altura-mobile N     altura do celular (padrão 844)
#   -e, --escala N            densidade de pixels: 1 ou 2 (padrão 1; 2 = print nítido)
#   -t, --tempo MS            tempo virtual para fontes, fotos e animações (padrão 8000;
#                             com --sessao é espera real, padrão 2500)
#   -S, --sessao ARQ.json     captura LOGADO com a sessão salva por "capturar.sh sessao"
#                             (usa Playwright; veja TELAS LOGADAS abaixo)
#   -h, --ajuda               mostra esta ajuda
#
# EXEMPLOS
#   capturar.sh design/direcao-a.html -s desktop -a 3000     # prancha de direção inteira
#   capturar.sh http://localhost:5173/ -o prints/antes-inicio  # antes de mexer no app
#   capturar.sh http://localhost:5173/ -o prints/depois-inicio
#   capturar.sh comparar prints/antes-inicio-mobile.png prints/depois-inicio-mobile.png
#   capturar.sh sessao http://localhost:5173/entrar .auth/cliente.json   # login à mão, 1 vez
#   capturar.sh http://localhost:5173/meus-pedidos -S .auth/cliente.json -o prints/depois-pedidos
#
# POR QUE O IFRAME NO CELULAR
#   O Chrome headless não estreita a janela abaixo de ~500px: com --window-size=390
#   a página é desenhada com 500px de largura e só a imagem sai cortada, então as
#   media queries de celular nem disparam. A captura mobile abre um HTML temporário
#   com um <iframe> de 390px; dentro dele a página enxerga 390px de verdade.
#   Limites: o iframe muda a largura, não o user agent nem o toque (pointer: coarse);
#   sites que proíbem iframe (X-Frame-Options/CSP) não abrem. Nesses casos use o
#   servidor de desenvolvimento local ou a emulação de dispositivo do navegador.
#   A altura do celular vira a altura da tela: -m 3000 mostra mais da página, mas
#   layouts com 100vh/100dvh esticam junto.
#
# TELAS LOGADAS (-S / --sessao)
#   O modo normal usa um perfil vazio a cada execução, então só vê páginas
#   públicas. E mesmo com uma sessão, o iframe do celular não serviria: a página
#   moldurada (file:// -> localhost) é de outro site, o navegador não manda os
#   cookies SameSite=Lax e particiona o localStorage, onde Supabase, Firebase e
#   muitos apps guardam a sessão. Por isso o modo logado usa o Playwright, que
#   define o viewport de verdade (sem iframe, celular com largura real):
#   1. "capturar.sh sessao <url-de-login> .auth/papel.json" abre uma janela do
#      navegador. Faça o login À MÃO com a conta de teste e feche a janela: a
#      sessão fica salva no .json. Senha nunca vai na linha de comando.
#   2. "capturar.sh <url> -S .auth/papel.json" tira desktop e celular logado.
#   Um arquivo por papel (cliente.json, parceiro.json, admin.json). Ponha .auth/
#   no .gitignore: o arquivo é uma sessão válida. Precisa de Node (npx baixa o
#   Playwright na primeira vez) e usa o Chrome instalado. Para usar um Playwright
#   já instalado: PLAYWRIGHT=/caminho/node_modules/playwright/cli.js.
#   Com -S a opção -e (escala) é ignorada.
#
# COMPARAR (teste do leigo)
#   Monta "Antes" e "Depois" lado a lado numa imagem só, na mesma escala, para
#   mostrar a quem não é designer. Use duas capturas da mesma tela, no mesmo estado
#   e no mesmo tamanho.
#
# CHROME
#   Detectado em macOS e Linux (Chrome, Chromium, Edge, Brave). Para forçar outro:
#   CHROME=/caminho/do/navegador capturar.sh ...
# =============================================================================

set -euo pipefail

LARG_DESK=1440
ALT_DESK=900
LARG_MOB=390
ALT_MOB=844
ESCALA=1
TEMPO=8000
SO=""
SAIDA=""
ALVO=""
SESSAO=""
TEMPO_DEFINIDO=""

ajuda() { awk 'NR == 1 { next } /^#/ { if ($0 ~ /^# =+$/) next; sub(/^# ?/, ""); print; next } { exit }' "$0"; }
erro() { printf 'capturar.sh: %s\n' "$*" >&2; exit 1; }
aviso() { printf 'aviso: %s\n' "$*" >&2; }

numero() { case "$2" in '' | *[!0-9]*) erro "$1 precisa de um número inteiro (recebi \"$2\")" ;; esac; }

achar_chrome() {
  if [ -n "${CHROME:-}" ]; then
    [ -x "$CHROME" ] || command -v "$CHROME" >/dev/null 2>&1 || erro "CHROME=$CHROME não é executável"
    printf '%s\n' "$CHROME"; return
  fi
  local c
  for c in \
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
    "$HOME/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
    "/Applications/Chromium.app/Contents/MacOS/Chromium" \
    "/Applications/Google Chrome Canary.app/Contents/MacOS/Google Chrome Canary" \
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge" \
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"; do
    if [ -x "$c" ]; then printf '%s\n' "$c"; return; fi
  done
  for c in google-chrome google-chrome-stable chromium chromium-browser microsoft-edge brave-browser; do
    if command -v "$c" >/dev/null 2>&1; then command -v "$c"; return; fi
  done
  erro "não achei o Chrome. Instale o Google Chrome ou rode com CHROME=/caminho/do/chrome"
}

caminho_absoluto() { (cd "$(dirname "$1")" && printf '%s/%s\n' "$(pwd -P)" "$(basename "$1")"); }

# Caminho de arquivo -> URL file:// (escapa o que quebraria a URL)
url_de_arquivo() {
  printf 'file://%s\n' "$(printf '%s' "$1" | sed -e 's/%/%25/g' -e 's/ /%20/g' -e 's/#/%23/g' -e 's/?/%3F/g')"
}

# Texto -> valor seguro dentro de atributo HTML
attr() { printf '%s' "$1" | sed -e 's/&/\&amp;/g' -e 's/"/\&quot;/g' -e 's/</\&lt;/g'; }

# Dimensões de um PNG lidas com `file` (existe em macOS e Linux)
dim_png() {
  local d
  d=$(file -b "$1" | sed -n 's/^PNG image data, \([0-9]*\) x \([0-9]*\).*/\1 \2/p')
  [ -n "$d" ] || erro "$1 não parece ser um PNG"
  printf '%s\n' "$d"
}

# Corta o PNG no canto superior esquerdo (só se o Chrome não tiver cortado sozinho)
cortar() {
  local png="$1" w="$2" h="$3"
  if command -v magick >/dev/null 2>&1; then
    magick "$png" -crop "${w}x${h}+0+0" +repage "$png"
  elif command -v convert >/dev/null 2>&1; then
    convert "$png" -crop "${w}x${h}+0+0" +repage "$png"
  elif command -v python3 >/dev/null 2>&1 && python3 -c 'import PIL' >/dev/null 2>&1; then
    python3 -c 'import sys; from PIL import Image; im = Image.open(sys.argv[1]); im.crop((0, 0, int(sys.argv[2]), int(sys.argv[3]))).save(sys.argv[1])' "$png" "$w" "$h"
  elif command -v python3 >/dev/null 2>&1; then
    # Sem ImageMagick nem Pillow: corte em Python puro (só zlib), lendo e regravando o PNG.
    # O sips do macOS não serve aqui porque ignora --cropOffset e corta pelo centro.
    python3 - "$png" "$w" "$h" <<'PYCROP' || aviso "não consegui cortar $png para ${w}x${h}"
import struct, sys, zlib
path, W, H = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
data = open(path, 'rb').read()
pos, chunks = 8, []
while pos < len(data):
    n = struct.unpack('>I', data[pos:pos + 4])[0]
    chunks.append((data[pos + 4:pos + 8], data[pos + 8:pos + 8 + n]))
    pos += 12 + n
ihdr = dict(chunks)[b'IHDR']
w0, h0, depth, ctype = struct.unpack('>IIBB', ihdr[:10])
if depth != 8 or ctype not in (2, 6) or ihdr[12] != 0:
    sys.exit('formato de PNG não suportado no corte em Python')
bpp = 4 if ctype == 6 else 3
raw = zlib.decompress(b''.join(c for t, c in chunks if t == b'IDAT'))
stride, prev, rows = w0 * bpp, bytearray(w0 * bpp), []
for y in range(min(h0, H)):
    f, line = raw[y * (stride + 1)], bytearray(raw[y * (stride + 1) + 1:(y + 1) * (stride + 1)])
    for i in range(stride):
        a = line[i - bpp] if i >= bpp else 0
        b = prev[i]
        c = prev[i - bpp] if i >= bpp else 0
        if f == 1: line[i] = (line[i] + a) & 255
        elif f == 2: line[i] = (line[i] + b) & 255
        elif f == 3: line[i] = (line[i] + (a + b) // 2) & 255
        elif f == 4:
            pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
            line[i] = (line[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
    rows.append(b'\x00' + bytes(line[:min(w0, W) * bpp]))
    prev = line
def chunk(t, d):
    return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
hdr = struct.pack('>IIBBBBB', min(w0, W), min(h0, H), 8, ctype, 0, 0, 0)
open(path, 'wb').write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', hdr) + chunk(b'IDAT', zlib.compress(b''.join(rows), 6)) + chunk(b'IEND', b''))
PYCROP
  else
    aviso "não consegui cortar $png para ${w}x${h} (instale ImageMagick, Pillow ou Python 3); a imagem ficou com sobra"
  fi
}

# Roda o Playwright: PLAYWRIGHT (cli.js ou executável), o do projeto ou o do npx
pw() {
  if [ -n "${PLAYWRIGHT:-}" ]; then
    case "$PLAYWRIGHT" in *.js) node "$PLAYWRIGHT" "$@" ;; *) "$PLAYWRIGHT" "$@" ;; esac
  elif [ -x ./node_modules/.bin/playwright ]; then
    ./node_modules/.bin/playwright "$@"
  elif command -v npx >/dev/null 2>&1; then
    npx --yes playwright "$@"
  else
    erro "o modo logado precisa do Node (npx) ou de PLAYWRIGHT=/caminho/do/playwright"
  fi
}

# Usa o Chrome instalado quando existe (evita baixar o navegador do Playwright)
tem_chrome() {
  [ -x "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" ] ||
    [ -x "$HOME/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" ] ||
    command -v google-chrome >/dev/null 2>&1 || command -v google-chrome-stable >/dev/null 2>&1
}

# pw_print <url> <largura> <altura> <saida.png>
pw_print() {
  local url="$1" w="$2" h="$3" out="$4" espera
  espera="${TEMPO_DEFINIDO:-2500}"
  mkdir -p "$(dirname "$out")"
  rm -f "$out"
  if tem_chrome; then
    pw screenshot --channel chrome --load-storage="$SESSAO" --viewport-size="$w,$h" \
      --wait-for-timeout="$espera" "$url" "$out" >/dev/null 2>&1 || true
  else
    pw screenshot --load-storage="$SESSAO" --viewport-size="$w,$h" \
      --wait-for-timeout="$espera" "$url" "$out" >/dev/null 2>&1 || true
  fi
  [ -s "$out" ] || erro "o Playwright não gerou $out (a URL abre? o servidor está rodando? sem Chrome, rode: npx playwright install chromium)"
}

modo_sessao() {
  [ $# -eq 2 ] || erro "uso: capturar.sh sessao <url-de-login> <arquivo.json>"
  local url="$1" arq="$2"
  mkdir -p "$(dirname "$arq")"
  printf 'Abrindo %s\nFaça o login com a conta de teste e FECHE a janela para salvar a sessão em %s\n' "$url" "$arq" >&2
  if tem_chrome; then pw open --channel chrome --save-storage="$arq" "$url"
  else pw open --save-storage="$arq" "$url"; fi
  [ -s "$arq" ] || erro "a sessão não foi salva em $arq (a janela foi fechada antes do login?)"
  printf '%s\n' "$arq"
  aviso "ponha $(dirname "$arq")/ no .gitignore: o arquivo dá acesso à conta"
}

TMP=""
limpar() { if [ -n "$TMP" ] && [ -d "$TMP" ]; then rm -rf "$TMP"; fi; }
trap limpar EXIT

# chrome_print <url> <largura> <altura> <saida.png> <escala>
chrome_print() {
  local url="$1" w="$2" h="$3" out="$4" esc="$5"
  mkdir -p "$(dirname "$out")"
  rm -f "$out"
  "$CHROME_BIN" --headless=new --disable-gpu --hide-scrollbars --mute-audio \
    --no-first-run --no-default-browser-check --disable-extensions \
    --user-data-dir="$TMP/perfil" \
    --force-device-scale-factor="$esc" \
    --window-size="$w,$h" \
    --virtual-time-budget="$TEMPO" \
    --screenshot="$out" "$url" >/dev/null 2>&1 || true
  [ -s "$out" ] || erro "o Chrome não gerou $out (a URL abre? o arquivo existe?)"
}

modo_comparar() {
  [ $# -ge 2 ] || erro "uso: capturar.sh comparar <antes.png> <depois.png> [saida.png]"
  local antes depois out
  antes=$(caminho_absoluto "$1"); depois=$(caminho_absoluto "$2")
  [ -f "$antes" ] || erro "não achei $1"
  [ -f "$depois" ] || erro "não achei $2"
  if [ $# -ge 3 ]; then out="$3"; else out="$(dirname "$depois")/comparar-$(basename "$depois")"; fi

  local wa ha wd hd col
  read -r wa ha <<<"$(dim_png "$antes")"
  read -r wd hd <<<"$(dim_png "$depois")"
  # Retrato estreito (celular) fica com 390px por coluna; o resto com 720px.
  if [ "$wa" -lt "$ha" ] && [ "$wd" -lt "$hd" ] && [ "$wa" -le 900 ]; then col=390; else col=720; fi
  local sa sd hmax larg alt
  sa=$((ha * col / wa)); sd=$((hd * col / wd))
  hmax=$sa; [ "$sd" -gt "$hmax" ] && hmax=$sd
  larg=$((col * 2 + 32 * 3)); alt=$((hmax + 32 + 40 + 32))

  TMP=$(mktemp -d "${TMPDIR:-/tmp}/capturar.XXXXXX")
  cat >"$TMP/comparar.html" <<EOF
<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<style>
  html,body{margin:0;background:#EEF0F3;font:600 15px/1 -apple-system,"Segoe UI",system-ui,sans-serif;color:#1B1F24}
  .g{display:grid;grid-template-columns:${col}px ${col}px;gap:32px;padding:32px}
  b{display:block;height:40px;letter-spacing:.06em;text-transform:uppercase;font-size:13px;color:#5A6370}
  b.d{color:#1B1F24}
  img{display:block;width:${col}px;height:auto;border-radius:10px;box-shadow:0 0 0 1px rgba(0,0,0,.08),0 12px 32px -16px rgba(0,0,0,.28)}
</style></head><body><div class="g">
  <div><b>Antes</b><img src="$(attr "$(url_de_arquivo "$antes")")"></div>
  <div><b class="d">Depois</b><img src="$(attr "$(url_de_arquivo "$depois")")"></div>
</div></body></html>
EOF
  CHROME_BIN=$(achar_chrome)
  chrome_print "$(url_de_arquivo "$TMP/comparar.html")" "$larg" "$alt" "$out" "$ESCALA"
  printf '%s\n' "$out"
}

# ---------------------------------------------------------------------------
# Argumentos
# ---------------------------------------------------------------------------
if [ $# -eq 0 ]; then ajuda; exit 1; fi

if [ "$1" = "sessao" ]; then
  shift
  modo_sessao "$@"
  exit 0
fi

if [ "$1" = "comparar" ]; then
  shift
  # aceita -e antes dos arquivos: capturar.sh comparar -e 2 a.png b.png
  if [ "${1:-}" = "-e" ] || [ "${1:-}" = "--escala" ]; then numero "$1" "${2:-}"; ESCALA="$2"; shift 2; fi
  modo_comparar "$@"
  exit 0
fi

while [ $# -gt 0 ]; do
  case "$1" in
    -h | --ajuda | --help) ajuda; exit 0 ;;
    -o | --saida) SAIDA="${2:-}"; [ -n "$SAIDA" ] || erro "$1 precisa de um valor"; shift 2 ;;
    -s | --so)
      SO="${2:-}"
      case "$SO" in desktop | mobile) ;; *) erro "--so aceita desktop ou mobile" ;; esac
      shift 2 ;;
    -l | --largura-desktop) numero "$1" "${2:-}"; LARG_DESK="$2"; shift 2 ;;
    -a | --altura-desktop) numero "$1" "${2:-}"; ALT_DESK="$2"; shift 2 ;;
    -w | --largura-mobile) numero "$1" "${2:-}"; LARG_MOB="$2"; shift 2 ;;
    -m | --altura-mobile) numero "$1" "${2:-}"; ALT_MOB="$2"; shift 2 ;;
    -e | --escala) numero "$1" "${2:-}"; ESCALA="$2"; shift 2 ;;
    -t | --tempo) numero "$1" "${2:-}"; TEMPO="$2"; TEMPO_DEFINIDO="$2"; shift 2 ;;
    -S | --sessao) SESSAO="${2:-}"; [ -n "$SESSAO" ] || erro "$1 precisa do arquivo .json da sessão"; shift 2 ;;
    -*) erro "opção desconhecida: $1 (veja --ajuda)" ;;
    *) [ -z "$ALVO" ] || erro "só um alvo por vez (recebi \"$ALVO\" e \"$1\")"; ALVO="$1"; shift ;;
  esac
done
[ -n "$ALVO" ] || erro "faltou o alvo: um arquivo .html ou uma URL"

# Alvo -> URL e prefixo padrão
case "$ALVO" in
  http://* | https://* | file://*)
    URL="$ALVO"
    if [ -z "$SAIDA" ]; then
      SAIDA="./captura-$(printf '%s' "$ALVO" | sed -e 's#^[a-z]*://##' -e 's#[^A-Za-z0-9._-]#-#g' -e 's#--*#-#g' -e 's#-$##')"
    fi ;;
  *)
    [ -f "$ALVO" ] || erro "não achei o arquivo $ALVO"
    ABS=$(caminho_absoluto "$ALVO")
    URL=$(url_de_arquivo "$ABS")
    [ -n "$SAIDA" ] || SAIDA="${ABS%.*}" ;;
esac

# Modo logado: Playwright com a sessão salva, viewport real (sem iframe)
if [ -n "$SESSAO" ]; then
  [ -s "$SESSAO" ] || erro "não achei a sessão $SESSAO (crie com: capturar.sh sessao <url-de-login> $SESSAO)"
  [ "$ESCALA" = "1" ] || aviso "com --sessao a escala é ignorada (sai em 1x)"
  if [ "$SO" != "mobile" ]; then
    pw_print "$URL" "$LARG_DESK" "$ALT_DESK" "$SAIDA-desktop.png"
    printf '%s\n' "$SAIDA-desktop.png"
  fi
  if [ "$SO" != "desktop" ]; then
    pw_print "$URL" "$LARG_MOB" "$ALT_MOB" "$SAIDA-mobile.png"
    printf '%s\n' "$SAIDA-mobile.png"
  fi
  exit 0
fi

CHROME_BIN=$(achar_chrome)
TMP=$(mktemp -d "${TMPDIR:-/tmp}/capturar.XXXXXX")

if [ "$SO" != "mobile" ]; then
  chrome_print "$URL" "$LARG_DESK" "$ALT_DESK" "$SAIDA-desktop.png" "$ESCALA"
  printf '%s\n' "$SAIDA-desktop.png"
fi

if [ "$SO" != "desktop" ]; then
  cat >"$TMP/celular.html" <<EOF
<!doctype html><html><head><meta charset="utf-8">
<style>html,body{margin:0;padding:0;background:#fff;overflow:hidden}
iframe{display:block;border:0;width:${LARG_MOB}px;height:${ALT_MOB}px}</style>
</head><body><iframe src="$(attr "$URL")"></iframe></body></html>
EOF
  OUT="$SAIDA-mobile.png"
  # A janela precisa ser MAIOR que o iframe: o headless desenha uma área útil menor que a
  # janela pedida, e o que fica fora dela some (inclusive a barra de abas fixa no rodapé).
  # Por isso a janela ganha folga e o PNG é cortado depois no canto superior esquerdo.
  JAN_W=$((LARG_MOB + 240)); [ "$JAN_W" -lt 640 ] && JAN_W=640
  JAN_H=$((ALT_MOB + 320))
  chrome_print "$(url_de_arquivo "$TMP/celular.html")" "$JAN_W" "$JAN_H" "$OUT" "$ESCALA"
  # O Chrome costuma cortar a imagem no tamanho pedido; se não cortar, cortamos aqui.
  read -r W H <<<"$(dim_png "$OUT")"
  WANT_W=$((LARG_MOB * ESCALA)); WANT_H=$((ALT_MOB * ESCALA))
  if [ "$W" -gt "$WANT_W" ] || [ "$H" -gt "$WANT_H" ]; then cortar "$OUT" "$WANT_W" "$WANT_H"; fi
  printf '%s\n' "$OUT"
fi
