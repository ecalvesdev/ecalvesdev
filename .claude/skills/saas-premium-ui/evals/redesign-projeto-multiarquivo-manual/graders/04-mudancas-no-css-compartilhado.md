---
type: llm
focus: trace
weight: 1
---

As mudanças de linguagem visual (fonte, cores de superfície, navegação, cards, botões, etiquetas) moram no CSS compartilhado (css/base.css e css/componentes.css, ou arquivos novos ligados no head das 4 páginas), e não em blocos <style> ou atributos style= de uma página só; a cor de cada produto que o app.js aplica a partir de js/dados.js não conta como estilo solto. As 4 páginas carregam os mesmos arquivos de CSS de base e a mesma marcação de navegação (só muda a marca da página atual), e nenhuma ficou com o visual antigo: nenhum head carrega só a Nunito, nenhuma página ainda mostra a sidebar com degradê ou o hambúrguer como navegação, e nenhum link de CSS ou script aponta para arquivo que não existe.
