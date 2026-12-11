---
name: design-system-extractor
description: >
  Extrai e documenta o design system completo de qualquer site ou URL, gerando uma documentação
  HTML interativa com tokens de design, tipografia, paleta de cores, espaçamentos, componentes,
  sombras, bordas, grid e padrões de interface. Use esta skill sempre que o usuário quiser
  capturar a identidade visual de um site, clonar o estilo de uma marca, criar páginas consistentes
  com base em um site existente, ou documentar design tokens para uso em projetos. Trigger keywords:
  "extrair design system", "capturar estilo do site", "identidade visual", "design tokens",
  "documentar o visual", "copiar o estilo", "analisar o design", "paleta de cores do site",
  "tipografia do site", "componentes visuais".
compatibility: "Requer ferramentas de browser: computer, navigate, javascript_tool, bash_tool, present_files"
---

# Design System Extractor

## Objetivo
Extrair automaticamente a identidade visual completa de qualquer site e gerar uma documentação
HTML que **usa o próprio design system extraído** — cores, tipografia, componentes e estilo
visual da página original aplicados na documentação, provando fidelidade da extração.

---

## Processo Passo-a-Passo

### FASE 1 — Navegação e Screenshot

1. Navegue para a URL com `navigate`
2. Aguarde 3s para carregamento completo (`wait`)
3. Redimensione a janela para 1024×600 antes do screenshot: `resize_window`
4. Tire screenshot — se falhar por tamanho, reduzir mais e tentar novamente
5. Role a página para ver mais seções e componentes

### FASE 2 — Extração em Duas Passagens

> ⚠️ **SEMPRE executar as duas passagens**. Sites com Tailwind/CSS-in-JS escondem cores de accent no CSS bundle — a Passagem 1 sozinha perde cores críticas como o laranja de CTAs.

**Passagem 1 — Extração principal** (computed styles do DOM):

```javascript
(() => {
  const all = Array.from(document.querySelectorAll('*'));
  const computed = (el) => window.getComputedStyle(el);

  function rgbToHex(rgb) {
    const m = rgb.match(/\d+/g);
    if (!m || m.length < 3) return rgb;
    return '#' + m.slice(0,3).map(x => parseInt(x).toString(16).padStart(2,'0')).join('').toUpperCase();
  }

  const colorMap = new Map();
  all.forEach(el => {
    const s = computed(el);
    ['color','backgroundColor','borderColor','borderTopColor','borderBottomColor'].forEach(p => {
      const v = s[p];
      if (v && v !== 'rgba(0, 0, 0, 0)' && v !== 'transparent') colorMap.set(v, (colorMap.get(v)||0)+1);
    });
  });
  document.querySelectorAll('svg *').forEach(el => {
    ['fill','stroke'].forEach(attr => {
      const v = el.getAttribute(attr);
      if (v && v !== 'none' && v !== 'currentColor') colorMap.set('SVG:'+v, (colorMap.get('SVG:'+v)||0)+1);
    });
  });

  const topColors = [...colorMap.entries()].sort((a,b)=>b[1]-a[1]).slice(0,40)
    .map(([raw,count]) => ({ raw, hex: rgbToHex(raw), count }));

  const fontMap = new Map();
  const fontSizes = new Set();
  const fontWeights = new Set();
  all.forEach(el => {
    const s = computed(el);
    const f = s.fontFamily.split(',')[0].replace(/['"]/g,'').trim();
    if (f) fontMap.set(f, (fontMap.get(f)||0)+1);
    const sz = parseFloat(s.fontSize);
    if (sz > 0) fontSizes.add(Math.round(sz));
    fontWeights.add(s.fontWeight);
  });

  const spacings = new Set();
  all.slice(0,300).forEach(el => {
    const s = computed(el);
    ['paddingTop','paddingBottom','paddingLeft','paddingRight','gap','marginTop','marginBottom'].forEach(p => {
      const v = parseFloat(s[p]);
      if (v > 0 && v < 200) spacings.add(Math.round(v));
    });
  });

  const radii = new Set();
  const shadows = new Set();
  const gradients = new Set();
  all.forEach(el => {
    const s = computed(el);
    const r = parseFloat(s.borderRadius);
    if (r > 0) radii.add(r);
    if (s.boxShadow !== 'none') shadows.add(s.boxShadow);
    if (s.backgroundImage?.includes('gradient')) gradients.add(s.backgroundImage);
  });

  const cssVars = {};
  try {
    for (const sheet of document.styleSheets) {
      try {
        for (const rule of sheet.cssRules) {
          if (rule.selectorText === ':root' || rule.selectorText === 'html') {
            for (const [,name,value] of rule.cssText.matchAll(/--([\w-]+):\s*([^;]+)/g))
              cssVars['--'+name] = value.trim();
          }
        }
      } catch(e){}
    }
  } catch(e){}

  const meta = {
    title: document.title,
    favicon: document.querySelector("link[rel*='icon']")?.href || '',
    description: document.querySelector("meta[name='description']")?.content || '',
    themeColor: document.querySelector("meta[name='theme-color']")?.content || '',
    url: location.href,
  };

  const buttons = Array.from(document.querySelectorAll('button,[role=button],a.btn,.btn'))
    .slice(0,6).map(el => {
      const s = computed(el);
      return { text: el.innerText?.trim().slice(0,40), bg: s.backgroundColor, color: s.color,
               radius: s.borderRadius, padding: s.padding, fontSize: s.fontSize,
               fontWeight: s.fontWeight, border: s.border, backgroundImage: s.backgroundImage };
    });

  return { meta, cssVars, colors: topColors,
    typography: { fonts: [...fontMap.entries()].sort((a,b)=>b[1]-a[1]).map(([f])=>f).slice(0,6),
      sizes: [...fontSizes].sort((a,b)=>a-b),
      weights: [...fontWeights].filter(w=>['400','500','600','700','800','900'].includes(w)) },
    spacing: [...spacings].sort((a,b)=>a-b),
    borderRadius: [...radii].sort((a,b)=>a-b),
    shadows: [...shadows].slice(0,8),
    gradients: [...gradients].slice(0,8),
    components: { buttons } };
})()
```

**Passagem 2 — Caça às cores de accent no CSS bundle** (obrigatória para Tailwind/CSS-in-JS):

```javascript
(() => {
  const oranges = [];
  const allHex = new Set();
  const accentRules = [];

  for (const sheet of document.styleSheets) {
    try {
      for (const rule of sheet.cssRules) {
        const text = rule.cssText || '';
        for (const [,hex] of text.matchAll(/#([0-9a-fA-F]{6})/g)) {
          allHex.add('#'+hex.toUpperCase());
          const r=parseInt(hex.slice(0,2),16), g=parseInt(hex.slice(2,4),16), b=parseInt(hex.slice(4,6),16);
          if (r>180 && g>50 && g<200 && b<80)
            oranges.push({ hex:'#'+hex.toUpperCase(), selector: rule.selectorText?.slice(0,60) });
        }
        if (/orange|amber|accent|brand|cta|primary/i.test(text))
          accentRules.push(text.slice(0,150));
      }
    } catch(e){}
  }

  return { accents: oranges.slice(0,10), accentRules: accentRules.slice(0,15), allHex: [...allHex].slice(0,60) };
})()
```

### FASE 3 — Análise e Interpretação

**Categorização funcional das cores:**
- `background`: cor do `body` / `html`
- `surface`: fundos de cards e painéis (levemente diferente do bg)
- `text`: cor mais frequente em textos
- `text-muted`: segunda cor de texto mais usada
- `accent/brand`: **cor dos botões CTA e highlights** — buscar na Passagem 2 se não aparecer na 1
- `success/error/warning/info`: cores de status
- `border`: cor mais usada em bordas e divisores

**Detecção do base unit:**
- Se spacings são 4, 8, 12, 16, 24 → base = **4px**
- Se spacings são 8, 16, 24, 32, 48 → base = **8px**
- Se spacings são 5, 10, 15, 20 → base = **5px**

**Verificação visual obrigatória:**
Comparar o screenshot com os dados extraídos. Se uma cor aparecer claramente na tela (botão CTA, ícone, highlight) mas não estiver nos dados → ela foi perdida pelo DOM e está apenas no CSS bundle → buscar na Passagem 2.

### FASE 4 — Nome do Design System

**Sempre perguntar ao usuário qual nome usar** antes de gerar, a menos que ele já tenha informado. Não usar o título da página como padrão automático.

Exemplo: *"Qual nome você quer dar a esse design system? Posso usar o nome do site ou você prefere um nome próprio como 'Ordem', 'Aurora', etc."*

### FASE 5 — Geração do HTML

Salvar em `/mnt/user-data/outputs/design-system-[nome].html`

**REGRA CENTRAL: A documentação DEVE usar o design system extraído**

A página da doc é construída com as cores, fontes, espaçamentos e estilo do site analisado — não com um template genérico. Isso prova que a extração foi fiel.

**Estrutura obrigatória:**
1. **Top nav** estilizado com as cores do site (logo, links, CTA)
2. **Sidebar numerada** se o site tiver navegação lateral
3. **Hero** com gradiente/background replicando o mood do site
4. **Seções**: Colors → Typography → Spacing → Radius → Shadows → Components → Tokens → Quick Start
5. **Cada seção**: preview visual + bloco de código copiável com botão "COPY"
6. **Accent strip**: barra horizontal mostrando os tons da cor de destaque
7. **Botões reais** na seção de componentes com os estilos extraídos
8. **Status badges** se o site tiver (ONLINE, PROCESSING, OPTIMAL, etc.)
9. **Bloco de tokens completo** com comentários por categoria

---

## Regras de Qualidade

### ✅ Sempre fazer
- Executar **duas passagens** de extração JavaScript
- **Confirmar o nome** do design system com o usuário antes de gerar
- Verificar visualmente o screenshot: toda cor visível deve estar nos tokens
- A doc usa **as próprias cores, fonte e estilo** do site analisado
- Nomes semânticos: `--color-accent`, `--color-surface` (não `--color-1`)
- Adicionar `--shadow-glow` em sites dark com cor de accent vibrante
- Organizar tokens em categorias com comentários (`/* COLORS */`, `/* SPACING */`)

### ❌ Nunca fazer
- Gerar doc com tema genérico (fundo branco, azul padrão) quando o site é dark/colorido
- Ignorar cores visíveis no screenshot que não saíram do JS — buscar na Passagem 2
- Assumir que a Passagem 1 capturou tudo em sites Tailwind/CSS-in-JS
- Usar o título da aba como nome do design system sem confirmar com o usuário
- Entregar sem testar se o botão "COPY" dos blocos de código funciona

### 🔍 Checklist antes de entregar
- [ ] A cor accent/brand (botão CTA) está nos tokens?
- [ ] A doc está visualmente parecida com o site original?
- [ ] Cada seção tem preview visual + bloco copiável?
- [ ] O nome foi confirmado com o usuário?
- [ ] Os tokens estão organizados com comentários por categoria?
- [ ] Arquivo salvo em `/mnt/user-data/outputs/` e entregue com `present_files`?

---

## Tratamento de Erros

| Problema | Solução |
|----------|---------|
| Screenshot muito grande (>1MB) | `resize_window` para 1024×600 antes de capturar |
| Extensão desconectada | Criar nova aba com `tabs_create_mcp`, navegar novamente |
| Cores de accent não no DOM | Executar Passagem 2 obrigatória — busca no CSS bundle |
| Site usa CSS-in-JS/styled-components | Buscar `<style>` tags injetadas dinamicamente no `<head>` |
| Site SPA (React/Vue/Next) | `wait` 3s + rolar página para trigger lazy-load |
| Fonte não detectada | Buscar `<link>` com `fonts.googleapis.com` no HTML |
| Muitas cores (>50) | Agrupar por similaridade, priorizar as 15 mais usadas |
