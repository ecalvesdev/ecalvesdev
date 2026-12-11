# HTML Documentation Template

Use este template como base para gerar o arquivo de documentação.
Substitua os placeholders com os dados extraídos.

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Design System — [SITE_NAME]</title>
  <style>
    /* Reset e base */
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    
    :root {
      /* ← Injete as variáveis do site aqui */
      --doc-bg: #0f0f13;
      --doc-surface: #1a1a22;
      --doc-border: #2a2a35;
      --doc-text: #e8e8f0;
      --doc-muted: #888899;
      --doc-accent: [COR_PRIMARIA_DO_SITE];
    }
    
    body {
      font-family: 'Inter', -apple-system, sans-serif;
      background: var(--doc-bg);
      color: var(--doc-text);
      line-height: 1.6;
    }
    
    /* Layout */
    .container { max-width: 1200px; margin: 0 auto; padding: 0 24px; }
    
    /* Header hero */
    .hero {
      background: linear-gradient(135deg, var(--doc-surface) 0%, #0f0f18 100%);
      border-bottom: 1px solid var(--doc-border);
      padding: 48px 0 40px;
    }
    .hero-inner { display: flex; gap: 32px; align-items: center; flex-wrap: wrap; }
    .hero-favicon { width: 48px; height: 48px; border-radius: 10px; }
    .hero-info h1 { font-size: 28px; font-weight: 700; }
    .hero-info p { color: var(--doc-muted); margin-top: 4px; }
    .hero-url { 
      display: inline-flex; align-items: center; gap: 6px;
      background: var(--doc-surface); border: 1px solid var(--doc-border);
      border-radius: 20px; padding: 4px 12px; font-size: 13px; 
      color: var(--doc-accent); text-decoration: none; margin-top: 8px;
    }
    .hero-screenshot { 
      width: 100%; max-width: 500px; border-radius: 12px; 
      border: 1px solid var(--doc-border); box-shadow: 0 20px 60px rgba(0,0,0,0.5);
    }
    
    /* Nav lateral sticky */
    .layout { display: flex; gap: 32px; padding: 40px 0; }
    .sidebar {
      width: 220px; flex-shrink: 0;
      position: sticky; top: 24px; align-self: flex-start;
      max-height: calc(100vh - 48px); overflow-y: auto;
    }
    .sidebar-nav { list-style: none; }
    .sidebar-nav li a {
      display: block; padding: 6px 12px; border-radius: 6px;
      color: var(--doc-muted); text-decoration: none; font-size: 14px;
      transition: all 0.15s;
    }
    .sidebar-nav li a:hover { background: var(--doc-surface); color: var(--doc-text); }
    .main-content { flex: 1; min-width: 0; }
    
    /* Seções */
    .section { margin-bottom: 64px; }
    .section-header {
      display: flex; align-items: center; gap: 12px;
      padding-bottom: 16px; border-bottom: 1px solid var(--doc-border);
      margin-bottom: 28px;
    }
    .section-icon { font-size: 20px; }
    .section-title { font-size: 20px; font-weight: 700; }
    .section-count {
      background: var(--doc-surface); border: 1px solid var(--doc-border);
      border-radius: 20px; padding: 2px 10px; font-size: 12px; color: var(--doc-muted);
    }
    
    /* Color swatches */
    .color-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(120px, 1fr)); gap: 12px; }
    .color-card {
      border-radius: 12px; overflow: hidden;
      border: 1px solid var(--doc-border);
      cursor: pointer; transition: transform 0.15s;
    }
    .color-card:hover { transform: translateY(-2px); }
    .color-swatch { height: 80px; }
    .color-info { padding: 10px; background: var(--doc-surface); }
    .color-hex { font-size: 13px; font-weight: 600; font-family: monospace; }
    .color-name { font-size: 11px; color: var(--doc-muted); margin-top: 2px; }
    .color-count { font-size: 10px; color: var(--doc-muted); opacity: 0.6; }
    
    /* Typography */
    .font-card {
      background: var(--doc-surface); border: 1px solid var(--doc-border);
      border-radius: 12px; padding: 20px; margin-bottom: 16px;
    }
    .font-preview { font-size: 32px; margin-bottom: 8px; }
    .font-meta { font-size: 12px; color: var(--doc-muted); font-family: monospace; }
    
    .type-scale { display: flex; flex-direction: column; gap: 8px; }
    .type-row { 
      display: flex; align-items: baseline; gap: 16px;
      padding: 12px 16px; background: var(--doc-surface); 
      border-radius: 8px; border: 1px solid var(--doc-border);
    }
    .type-label { font-size: 11px; color: var(--doc-muted); width: 60px; flex-shrink: 0; font-family: monospace; }
    .type-size { font-size: 11px; color: var(--doc-accent); width: 40px; flex-shrink: 0; font-family: monospace; }
    .type-sample { font-weight: 500; }
    
    /* Spacing */
    .spacing-scale { display: flex; flex-direction: column; gap: 6px; }
    .spacing-row { display: flex; align-items: center; gap: 12px; }
    .spacing-bar-wrap { flex: 1; background: var(--doc-surface); border-radius: 4px; height: 28px; display: flex; align-items: center; padding: 0 8px; }
    .spacing-bar { background: var(--doc-accent); height: 8px; border-radius: 4px; opacity: 0.7; }
    .spacing-label { font-size: 12px; font-family: monospace; color: var(--doc-muted); width: 50px; }
    .spacing-val { font-size: 12px; font-family: monospace; color: var(--doc-text); width: 40px; }
    
    /* Radius */
    .radius-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(100px, 1fr)); gap: 12px; }
    .radius-card {
      background: var(--doc-surface); border: 1px solid var(--doc-border);
      border-radius: 10px; padding: 16px; text-align: center;
    }
    .radius-preview {
      width: 60px; height: 60px; background: var(--doc-accent);
      opacity: 0.8; margin: 0 auto 10px;
    }
    .radius-val { font-size: 12px; font-family: monospace; color: var(--doc-muted); }
    
    /* Shadows */
    .shadow-list { display: flex; flex-direction: column; gap: 16px; }
    .shadow-card {
      background: var(--doc-surface); border: 1px solid var(--doc-border);
      border-radius: 12px; padding: 20px;
    }
    .shadow-preview {
      width: 80px; height: 40px; background: var(--doc-text);
      border-radius: 6px; margin-bottom: 12px;
    }
    .shadow-code { font-size: 12px; font-family: monospace; color: var(--doc-muted); word-break: break-all; }
    
    /* Components */
    .component-preview {
      background: var(--doc-surface); border: 1px solid var(--doc-border);
      border-radius: 12px; padding: 24px; margin-bottom: 16px;
    }
    .component-row { display: flex; gap: 12px; flex-wrap: wrap; margin-bottom: 16px; }
    .component-meta { 
      font-size: 12px; font-family: monospace; color: var(--doc-muted);
      background: var(--doc-bg); border-radius: 6px; padding: 10px 14px;
      border: 1px solid var(--doc-border);
    }
    
    /* Code blocks */
    .code-block {
      background: #0d0d11; border: 1px solid var(--doc-border);
      border-radius: 10px; padding: 20px;
      position: relative; margin-top: 16px;
    }
    .code-block pre { font-family: monospace; font-size: 13px; color: #a0e0ff; overflow-x: auto; white-space: pre-wrap; }
    .copy-btn {
      position: absolute; top: 10px; right: 10px;
      background: var(--doc-surface); border: 1px solid var(--doc-border);
      border-radius: 6px; padding: 4px 10px; font-size: 12px;
      color: var(--doc-muted); cursor: pointer; transition: all 0.15s;
    }
    .copy-btn:hover { background: var(--doc-accent); color: #fff; border-color: var(--doc-accent); }
    
    /* CSS Vars table */
    .vars-table { width: 100%; border-collapse: collapse; }
    .vars-table th, .vars-table td {
      padding: 8px 12px; text-align: left; border-bottom: 1px solid var(--doc-border);
      font-size: 13px;
    }
    .vars-table th { color: var(--doc-muted); font-size: 11px; text-transform: uppercase; letter-spacing: 0.08em; }
    .vars-table td:first-child { font-family: monospace; color: var(--doc-accent); }
    .vars-table td:last-child { font-family: monospace; color: var(--doc-muted); }
    .color-dot { 
      display: inline-block; width: 12px; height: 12px; 
      border-radius: 50%; margin-right: 6px; vertical-align: middle; 
    }
    
    /* Quick start */
    .quickstart-card {
      background: linear-gradient(135deg, rgba(var(--accent-rgb),0.08) 0%, var(--doc-surface) 100%);
      border: 1px solid var(--doc-border); border-radius: 16px; padding: 28px;
    }
    
    /* Tags */
    .tag {
      display: inline-block; background: var(--doc-surface); 
      border: 1px solid var(--doc-border); border-radius: 20px;
      padding: 3px 10px; font-size: 12px; color: var(--doc-muted); margin: 3px;
    }
    
    /* Toast */
    .toast {
      position: fixed; bottom: 24px; right: 24px;
      background: #1e1e2e; border: 1px solid var(--doc-border);
      border-radius: 8px; padding: 12px 20px;
      font-size: 14px; color: var(--doc-text);
      box-shadow: 0 8px 32px rgba(0,0,0,0.5);
      transform: translateY(80px); opacity: 0;
      transition: all 0.3s cubic-bezier(0.34,1.56,0.64,1);
      z-index: 9999;
    }
    .toast.show { transform: translateY(0); opacity: 1; }
    
    /* Responsive */
    @media (max-width: 768px) {
      .layout { flex-direction: column; }
      .sidebar { width: 100%; position: static; }
      .hero-inner { flex-direction: column; }
    }
  </style>
</head>
<body>

<!-- HERO -->
<div class="hero">
  <div class="container">
    <div class="hero-inner">
      <div style="flex:1; min-width:280px;">
        <div style="display:flex; align-items:center; gap:14px; margin-bottom:12px;">
          <img src="[FAVICON_URL]" class="hero-favicon" onerror="this.style.display='none'" alt="">
          <div>
            <h1>[SITE_NAME]</h1>
            <p>[SITE_DESCRIPTION]</p>
          </div>
        </div>
        <a href="[SITE_URL]" target="_blank" class="hero-url">
          🔗 [SITE_URL]
        </a>
        <div style="margin-top:20px; display:flex; gap:8px; flex-wrap:wrap;">
          <span class="tag">📅 Extraído em [DATA]</span>
          <span class="tag">🎨 [N_CORES] cores</span>
          <span class="tag">✍️ [N_FONTS] fontes</span>
          <span class="tag">📐 [N_SPACINGS] espaçamentos</span>
        </div>
      </div>
      <!-- Screenshot do site virá aqui como base64 ou URL -->
    </div>
  </div>
</div>

<!-- MAIN LAYOUT -->
<div class="container">
  <div class="layout">
    
    <!-- SIDEBAR NAV -->
    <aside class="sidebar">
      <div style="font-size:11px; text-transform:uppercase; letter-spacing:0.1em; color:var(--doc-muted); margin-bottom:12px; padding:0 12px;">
        Seções
      </div>
      <ul class="sidebar-nav">
        <li><a href="#colors">🎨 Cores</a></li>
        <li><a href="#css-vars">🔧 CSS Variables</a></li>
        <li><a href="#typography">✍️ Tipografia</a></li>
        <li><a href="#spacing">📐 Espaçamento</a></li>
        <li><a href="#radius">🔵 Border Radius</a></li>
        <li><a href="#shadows">🌑 Sombras</a></li>
        <li><a href="#gradients">🌈 Gradientes</a></li>
        <li><a href="#components">🧩 Componentes</a></li>
        <li><a href="#tokens">📦 Design Tokens</a></li>
        <li><a href="#quickstart">🚀 Quick Start</a></li>
      </ul>
    </aside>
    
    <!-- MAIN CONTENT - preencher com dados extraídos -->
    <main class="main-content">

      <!-- SEÇÃO CORES -->
      <section class="section" id="colors">
        <div class="section-header">
          <span class="section-icon">🎨</span>
          <h2 class="section-title">Paleta de Cores</h2>
          <span class="section-count">[N] cores</span>
        </div>
        <div class="color-grid">
          <!-- Repetir para cada cor: -->
          <!-- 
          <div class="color-card" onclick="copyText('[HEX]')">
            <div class="color-swatch" style="background:[HEX]"></div>
            <div class="color-info">
              <div class="color-hex">[HEX]</div>
              <div class="color-name">[NOME_FUNCIONAL]</div>
            </div>
          </div>
          -->
        </div>
        <!-- Código das cores -->
        <div class="code-block">
          <button class="copy-btn" onclick="copyBlock(this)">Copiar</button>
          <pre>/* Paleta de Cores — [SITE_NAME] */
:root {
  --color-primary:    [HEX_PRIMARY];
  --color-secondary:  [HEX_SECONDARY];
  --color-accent:     [HEX_ACCENT];
  --color-background: [HEX_BG];
  --color-surface:    [HEX_SURFACE];
  --color-text:       [HEX_TEXT];
  --color-text-muted: [HEX_MUTED];
  --color-border:     [HEX_BORDER];
}</pre>
        </div>
      </section>

      <!-- SEÇÃO CSS VARS (somente se existirem) -->
      <section class="section" id="css-vars">
        <div class="section-header">
          <span class="section-icon">🔧</span>
          <h2 class="section-title">CSS Custom Properties</h2>
          <span class="section-count">[N] variáveis</span>
        </div>
        <table class="vars-table">
          <thead><tr><th>Variável</th><th>Valor</th><th>Preview</th></tr></thead>
          <tbody>
            <!-- Repetir:
            <tr>
              <td>--variable-name</td>
              <td>[VALOR]</td>
              <td><span class="color-dot" style="background:[VALOR]"></span></td>
            </tr>
            -->
          </tbody>
        </table>
      </section>

      <!-- SEÇÃO TIPOGRAFIA -->
      <section class="section" id="typography">
        <div class="section-header">
          <span class="section-icon">✍️</span>
          <h2 class="section-title">Tipografia</h2>
        </div>
        <!-- Fonte principal -->
        <div class="font-card">
          <div class="font-preview" style="font-family: [FONT_PRIMARY]">Aa Bb Cc — The quick brown fox</div>
          <div class="font-meta">[FONT_PRIMARY] • Primária (body)</div>
        </div>
        <!-- Fonte display (se diferente) -->
        
        <!-- Escala tipográfica -->
        <h3 style="font-size:14px; color:var(--doc-muted); margin:20px 0 12px; text-transform:uppercase; letter-spacing:0.08em;">Escala de tamanhos</h3>
        <div class="type-scale">
          <!-- Repetir para cada tamanho:
          <div class="type-row">
            <span class="type-label">3xl</span>
            <span class="type-size">48px</span>
            <span class="type-sample" style="font-size:48px; font-family:[FONT]">Heading</span>
          </div>
          -->
        </div>
        
        <!-- Pesos disponíveis -->
        <h3 style="font-size:14px; color:var(--doc-muted); margin:20px 0 12px; text-transform:uppercase; letter-spacing:0.08em;">Pesos</h3>
        <!-- Renderizar para cada peso -->
        
        <div class="code-block">
          <button class="copy-btn" onclick="copyBlock(this)">Copiar</button>
          <pre>/* Tipografia */
:root {
  --font-primary:   '[FONT_PRIMARY]', sans-serif;
  --font-display:   '[FONT_DISPLAY]', sans-serif;
  
  --text-xs:   [SIZE_XS]px;
  --text-sm:   [SIZE_SM]px;
  --text-base: [SIZE_BASE]px;
  --text-lg:   [SIZE_LG]px;
  --text-xl:   [SIZE_XL]px;
  --text-2xl:  [SIZE_2XL]px;
  --text-3xl:  [SIZE_3XL]px;
  
  --font-normal:   400;
  --font-medium:   500;
  --font-semibold: 600;
  --font-bold:     700;
}</pre>
        </div>
      </section>

      <!-- SEÇÃO ESPAÇAMENTO -->
      <section class="section" id="spacing">
        <div class="section-header">
          <span class="section-icon">📐</span>
          <h2 class="section-title">Espaçamento</h2>
        </div>
        <p style="font-size:14px; color:var(--doc-muted); margin-bottom:16px;">
          Base unit: <strong style="color:var(--doc-accent)">[BASE_UNIT]px</strong> — Escala identificada no site
        </p>
        <div class="spacing-scale">
          <!-- Repetir para cada valor:
          <div class="spacing-row">
            <span class="spacing-label">space-1</span>
            <span class="spacing-val">4px</span>
            <div class="spacing-bar-wrap">
              <div class="spacing-bar" style="width:4px"></div>
            </div>
          </div>
          -->
        </div>
        <div class="code-block">
          <button class="copy-btn" onclick="copyBlock(this)">Copiar</button>
          <pre>/* Espaçamento — base: [BASE_UNIT]px */
:root {
  --space-0:  0px;
  --space-1:  [1x]px;   /* [BASE_UNIT] */
  --space-2:  [2x]px;
  --space-3:  [3x]px;
  --space-4:  [4x]px;
  --space-6:  [6x]px;
  --space-8:  [8x]px;
  --space-12: [12x]px;
  --space-16: [16x]px;
  --space-24: [24x]px;
}</pre>
        </div>
      </section>

      <!-- SEÇÃO BORDER RADIUS -->
      <section class="section" id="radius">
        <div class="section-header">
          <span class="section-icon">🔵</span>
          <h2 class="section-title">Border Radius</h2>
          <span class="section-count">[N] valores</span>
        </div>
        <div class="radius-grid">
          <!-- Repetir:
          <div class="radius-card">
            <div class="radius-preview" style="border-radius:[VALUE]"></div>
            <div class="radius-val">[VALUE]</div>
          </div>
          -->
        </div>
        <div class="code-block">
          <button class="copy-btn" onclick="copyBlock(this)">Copiar</button>
          <pre>/* Border Radius */
:root {
  --radius-sm:   [SM]px;
  --radius-md:   [MD]px;
  --radius-lg:   [LG]px;
  --radius-xl:   [XL]px;
  --radius-full: 9999px;
}</pre>
        </div>
      </section>

      <!-- SEÇÃO SOMBRAS -->
      <section class="section" id="shadows">
        <div class="section-header">
          <span class="section-icon">🌑</span>
          <h2 class="section-title">Sombras</h2>
          <span class="section-count">[N] sombras</span>
        </div>
        <div class="shadow-list">
          <!-- Repetir:
          <div class="shadow-card">
            <div class="shadow-preview" style="box-shadow:[VALUE]"></div>
            <div class="shadow-code">[VALUE]</div>
          </div>
          -->
        </div>
        <div class="code-block">
          <button class="copy-btn" onclick="copyBlock(this)">Copiar</button>
          <pre>/* Sombras */
:root {
  --shadow-sm:  [SM];
  --shadow-md:  [MD];
  --shadow-lg:  [LG];
  --shadow-xl:  [XL];
}</pre>
        </div>
      </section>

      <!-- SEÇÃO GRADIENTES -->
      <section class="section" id="gradients">
        <div class="section-header">
          <span class="section-icon">🌈</span>
          <h2 class="section-title">Gradientes</h2>
        </div>
        <!-- Preencher se houver gradientes -->
      </section>

      <!-- SEÇÃO COMPONENTES -->
      <section class="section" id="components">
        <div class="section-header">
          <span class="section-icon">🧩</span>
          <h2 class="section-title">Componentes</h2>
        </div>
        
        <h3 style="font-size:15px; margin-bottom:12px;">Botões</h3>
        <div class="component-preview">
          <div class="component-row">
            <!-- Renderizar botões reais do site com os estilos extraídos -->
          </div>
        </div>
        
        <h3 style="font-size:15px; margin:20px 0 12px;">Inputs</h3>
        <div class="component-preview">
          <!-- Renderizar inputs com estilos reais -->
        </div>
      </section>

      <!-- SEÇÃO DESIGN TOKENS COMPLETO -->
      <section class="section" id="tokens">
        <div class="section-header">
          <span class="section-icon">📦</span>
          <h2 class="section-title">Design Tokens Completo</h2>
        </div>
        <div class="code-block">
          <button class="copy-btn" onclick="copyBlock(this)">Copiar tudo</button>
          <pre>/**
 * Design System — [SITE_NAME]
 * Extraído de: [SITE_URL]
 * Data: [DATA]
 * Gerado por: Design System Extractor
 */

:root {
  /* ════ CORES ════ */
  --color-primary:    [HEX_PRIMARY];
  --color-secondary:  [HEX_SECONDARY];
  --color-accent:     [HEX_ACCENT];
  --color-background: [HEX_BG];
  --color-surface:    [HEX_SURFACE];
  --color-text:       [HEX_TEXT];
  --color-text-muted: [HEX_MUTED];
  --color-border:     [HEX_BORDER];
  
  /* ════ TIPOGRAFIA ════ */
  --font-primary:   '[FONT_PRIMARY]', sans-serif;
  --font-display:   '[FONT_DISPLAY]', sans-serif;
  --text-xs:   [SIZE_XS]px;
  --text-sm:   [SIZE_SM]px;
  --text-base: [SIZE_BASE]px;
  --text-lg:   [SIZE_LG]px;
  --text-xl:   [SIZE_XL]px;
  --text-2xl:  [SIZE_2XL]px;
  --text-3xl:  [SIZE_3XL]px;
  --font-normal:   400;
  --font-medium:   500;
  --font-semibold: 600;
  --font-bold:     700;
  
  /* ════ ESPAÇAMENTO ════ */
  --space-1:  [1x]px;
  --space-2:  [2x]px;
  --space-3:  [3x]px;
  --space-4:  [4x]px;
  --space-6:  [6x]px;
  --space-8:  [8x]px;
  --space-12: [12x]px;
  --space-16: [16x]px;
  
  /* ════ BORDAS ════ */
  --radius-sm:   [SM]px;
  --radius-md:   [MD]px;
  --radius-lg:   [LG]px;
  --radius-full: 9999px;
  
  /* ════ SOMBRAS ════ */
  --shadow-sm: [SM];
  --shadow-md: [MD];
  --shadow-lg: [LG];
  
  /* ════ TRANSIÇÕES ════ */
  --transition-fast:   150ms ease;
  --transition-normal: 250ms ease;
  --transition-slow:   350ms ease;
}</pre>
        </div>
      </section>

      <!-- QUICK START -->
      <section class="section" id="quickstart">
        <div class="section-header">
          <span class="section-icon">🚀</span>
          <h2 class="section-title">Quick Start</h2>
        </div>
        <div class="quickstart-card">
          <p style="color:var(--doc-muted); font-size:14px; margin-bottom:16px;">
            Cole os tokens CSS no seu projeto e comece a criar páginas com o mesmo visual do [SITE_NAME].
          </p>
          <ol style="color:var(--doc-text); font-size:14px; padding-left:20px; line-height:2;">
            <li>Copie os <strong>Design Tokens</strong> acima para o seu CSS global</li>
            <li>Importe a fonte: <code style="background:var(--doc-bg); padding:2px 6px; border-radius:4px;">[IMPORT_FONT_GOOGLE]</code></li>
            <li>Use as variáveis CSS nos seus componentes</li>
            <li>Consulte os exemplos de componentes para padrões de botão e input</li>
          </ol>
        </div>
      </section>

    </main>
  </div>
</div>

<div class="toast" id="toast">✅ Copiado!</div>

<script>
  function copyText(text) {
    navigator.clipboard.writeText(text).then(() => showToast());
  }
  
  function copyBlock(btn) {
    const code = btn.nextElementSibling.textContent;
    navigator.clipboard.writeText(code).then(() => {
      showToast();
      btn.textContent = '✓ Copiado!';
      setTimeout(() => btn.textContent = 'Copiar', 2000);
    });
  }
  
  function showToast() {
    const t = document.getElementById('toast');
    t.classList.add('show');
    setTimeout(() => t.classList.remove('show'), 2000);
  }
  
  // Smooth scroll para links da sidebar
  document.querySelectorAll('.sidebar-nav a').forEach(a => {
    a.addEventListener('click', e => {
      e.preventDefault();
      document.querySelector(a.getAttribute('href'))
        ?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  });
</script>
</body>
</html>
```

## Instruções de preenchimento

Ao usar este template:

1. **Substitua TODOS os placeholders** `[...]` com dados reais
2. **Para as cores**, gere os `color-card` dinamicamente via JavaScript no HTML
3. **Para tipografia**, renderize previews com as fontes reais do site (usando `@import` do Google Fonts se detectado)
4. **Para os componentes**, use `innerHTML` real do site ou recrie com CSS extraído
5. **O HTML deve ser standalone** — sem dependências externas além de fontes
6. **Use as próprias cores do site** como `var(--doc-accent)` para criar um doc temático
