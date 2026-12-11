# Celular (responsividade) e acessibilidade

A maior parte das visitas vem do celular, principalmente de anúncio e Instagram. Responsivo não é "encolher a versão do computador": é pensar cada seção para a tela em pé.

## Base obrigatória

```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
```
- Nunca use `user-scalable=no` nem `maximum-scale=1`: quem enxerga pouco precisa dar zoom.
- `<html lang="pt-BR">` em todas as páginas.

## Tamanhos para testar

| Aparelho | Largura |
|---|---|
| Android pequeno | 360px |
| iPhone comum | 390 a 393px |
| iPhone grande | 430px |
| Tablet em pé | 768px |
| Notebook | 1280 a 1440px |
| Monitor grande | 1920px |

Teste no modo celular do navegador (DevTools → ícone de celular) **e** num celular de verdade antes de entregar.

## Regras de celular

- **Sem rolagem lateral.** No console: `document.documentElement.scrollWidth > innerWidth` tem que dar `false`. Para achar o culpado:
  ```js
  [...document.querySelectorAll('*')].filter(e => e.getBoundingClientRect().right > innerWidth + 1).map(e => e.tagName + '.' + e.className)
  ```
  Causas comuns: largura fixa em px, `100vw`, imagem sem `max-width: 100%`, texto longo sem quebra (e-mail, link), elemento com `left`/`right` negativo, animação que começa fora da tela. Corrija a causa; `overflow-x: clip` no `html, body` só como último recurso.
- **Texto:** corpo com pelo menos 16px. Títulos grandes que quebram bem, sem palavra cortada no meio.
- **Botões:** pelo menos 44px de altura, com espaço entre eles. Botão principal pode ocupar a largura toda ou ficar justo ao texto e centralizado (o que ficar melhor no layout).
- **Ordem das seções:** no celular, a imagem pode vir depois do título e do botão. O que vende vem primeiro.
- **Imagens:** `max-width: 100%; height: auto;`. Para o celular, use versões menores (`srcset`).
- **Altura de tela:** use `100svh` (com `100vh` antes, como reserva) para seções de tela cheia; o `100vh` sozinho fica atrás da barra do navegador no iPhone.
- **Menu:** abre e fecha no toque, fecha ao escolher um item, não cobre o botão de compra sem ter como fechar.
- **Formulários:** campos com fonte de 16px (menor que isso o iPhone dá zoom sozinho), teclado certo (`type="email"`, `type="tel"`, `inputmode="numeric"`), `autocomplete` (`name`, `email`, `tel`).
- **Elementos fixos:** botão flutuante de WhatsApp não pode cobrir o conteúdo nem o botão principal. Some quando o rodapé ou a área de agendamento aparecem.
- **Animações:** no celular, mais leves. Nada de efeito que dependa de passar o mouse (no celular não existe hover).
- **Toque:** áreas clicáveis grandes; nada que só funcione com o mouse.
- **Celular deitado e tablet:** não podem quebrar.

## CSS responsivo recomendado

- Comece pelo celular e acrescente regras para telas maiores (`@media (min-width: 768px)`, `1024px`, `1280px`).
- Use unidades flexíveis: `clamp()` para tamanhos de fonte (`font-size: clamp(2rem, 1.2rem + 4vw, 4.5rem)`), `%`, `fr`, `minmax()`.
- Grid e flexbox com `flex-wrap` em vez de larguras fixas.
- Container com `max-width` e `padding` lateral (16 a 24px no celular).

## Acessibilidade (também conta para o Google)

- **Contraste:** texto corrido com pelo menos 4,5:1 em relação ao fundo; texto grande (24px ou 19px negrito) e ícones com 3:1. Cuidado com cinza claro sobre branco e texto branco sobre foto clara.
- **Foco visível:** quem navega pelo teclado precisa ver onde está (`:focus-visible` com contorno).
- **Ordem do teclado:** Tab percorre a página na ordem lógica; nada de `tabindex` positivo.
- **Link para pular para o conteúdo** no começo da página (`<a class="skip-link" href="#conteudo">Pular para o conteúdo</a>`).
- **Imagens com `alt`** (decorativas com `alt=""`).
- **Botões e links de ícone** com `aria-label` ("Abrir menu", "WhatsApp", "Instagram").
- **Formulário:** todo campo com `<label>` (placeholder não substitui o rótulo); mensagens de erro claras e perto do campo.
- **Estrutura:** `<header>`, `<nav>`, `<main>`, `<footer>`, títulos em ordem (h1 → h2 → h3).
- **Vídeo:** sem som automático; legendas quando houver fala; botão de pausar quando o vídeo é longo ou em loop.
- **Movimento reduzido:**
  ```css
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { animation-duration: .01ms !important; transition-duration: .01ms !important; scroll-behavior: auto !important; }
  }
  ```
- **Cor não é a única informação:** erro de formulário com texto, não só borda vermelha.
- **Idioma:** `lang="pt-BR"` (o leitor de tela pronuncia certo).
- **Zoom de 200%** não pode quebrar o layout.

Ferramentas: Lighthouse (aba Acessibilidade no DevTools), extensão axe DevTools, WAVE (wave.webaim.org).
