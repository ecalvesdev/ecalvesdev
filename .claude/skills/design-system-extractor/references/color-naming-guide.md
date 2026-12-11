# Guia de Nomenclatura e Interpretação

## Nomeação Funcional de Cores

Ao extrair as cores de um site, categorize-as semanticamente:

### Categorias principais:
| Categoria | Descrição | Dica de identificação |
|-----------|-----------|----------------------|
| `primary` | Cor da marca, dominant color | Cor mais usada em elementos interativos, logo |
| `secondary` | Cor complementar | Segunda cor mais recorrente |
| `accent` | Destaque/CTA | Botões principais, links, highlights |
| `background` | Fundo principal | Cor de fundo do `body` ou `html` |
| `surface` | Cards, painéis, modais | Fundos secundários levemente diferentes do bg |
| `text` | Texto principal | Cor do `color` no `body` ou `p` mais recorrente |
| `text-muted` | Texto secundário | Textos de caption, placeholders, labels |
| `border` | Bordas e dividers | `border-color` mais recorrente |
| `success` | Estados positivos | Geralmente verde |
| `warning` | Alertas | Geralmente amarelo/laranja |
| `error` | Erros | Geralmente vermelho |
| `info` | Informação | Geralmente azul |

## Interpretação da Escala Tipográfica

Mapeie os tamanhos encontrados para escala semântica:
```
xs:   12-13px
sm:   14-15px
base: 16px (padrão web)
lg:   18-20px
xl:   22-24px
2xl:  28-32px
3xl:  36-48px
4xl:  52-72px
```

Se o site usa escala diferente, adapte mantendo a progressão lógica.

## Identificação do Base Unit

O "base unit" é o menor múltiplo de espaçamento usado:
- Se os espaçamentos comuns são 4, 8, 12, 16, 24, 32 → base = **4px**
- Se os espaçamentos comuns são 8, 16, 24, 32, 48 → base = **8px**  
- Se os espaçamentos comuns são 5, 10, 15, 20, 25 → base = **5px**

## Classificação de Sombras

| Nome | Característica |
|------|----------------|
| `shadow-xs` | Quase imperceptível, elevação mínima |
| `shadow-sm` | Sutil, cards planos |
| `shadow-md` | Médio, dropdowns, cards ativos |
| `shadow-lg` | Pronunciado, modais, overlays |
| `shadow-xl` | Forte, toasts, floating elements |

## Categorização de Border Radius

| Nome | Valor típico | Uso |
|------|-------------|-----|
| `radius-sm` | 2-4px | Inputs, chips pequenos |
| `radius-md` | 6-8px | Cards, botões padrão |
| `radius-lg` | 10-16px | Cards grandes, modais |
| `radius-xl` | 20-24px | Painéis arredondados |
| `radius-full` | 9999px | Badges, botões pill |

## Detecção de Temas

Verifique se o site tem **dark mode**:
- Procure `prefers-color-scheme` no CSS
- Verifique se há classe `.dark` ou `data-theme` no `<html>` ou `<body>`
- Se houver, extraia ambas as paletas e documente-as separadamente

## Análise de Grid/Layout

Identifique o sistema de grid:
- Verifique `display: grid` e `grid-template-columns`
- Procure por classes Bootstrap/Tailwind (`.container`, `.col-*`)
- Detecte `max-width` do container principal
- Documente breakpoints se encontrar `@media` queries no CSS
