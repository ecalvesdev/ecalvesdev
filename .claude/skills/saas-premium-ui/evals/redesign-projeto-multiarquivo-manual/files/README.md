# Feira em Casa — app de pedidos

Delivery de hortifruti da Vila Mariana (São Paulo). Pedidos feitos até 11h chegam no mesmo dia, entre 14h e 19h.

## Como abrir

Não precisa instalar nada: dê dois cliques em `index.html`. É tudo HTML, CSS e JavaScript puros, sem build. A fonte vem do Google Fonts (sem internet, o navegador usa uma fonte do sistema).

## Páginas

- `index.html` — Início: ofertas da semana e categorias.
- `loja.html` — todos os produtos, com busca e filtro por categoria; botão de adicionar à sacola.
- `pedidos.html` — Meus pedidos: o pedido em andamento com as etapas da entrega, os pedidos anteriores e "Repetir pedido".
- `conta.html` — Minha conta: perfil, endereços, forma de pagamento, avisos e sair.

## Arquivos

- `css/base.css` — cores, fonte e regras gerais.
- `css/componentes.css` — menu lateral, topo, cards, botões, etiquetas, sacola.
- `css/paginas.css` — o que é específico de cada página.
- `js/dados.js` — produtos, pedidos e dados da cliente (exemplo; depois vem do sistema).
- `js/app.js` — monta as listas, busca e filtro, sacola com contador (salva no navegador), repetir pedido e o menu do celular.
- `assets/logo.svg` e `assets/logo-branco.svg` — logo oficial.
- `MANUAL-DA-MARCA.md` e `HISTORICO.md` — manual de 2022 e o que já foi tentado no design.

## Quem usa

Cerca de **80% dos pedidos são feitos pelo celular** (dados de setembro de 2026), a maioria entre 7h e 10h30, antes do horário de corte. Muita gente pede com uma mão só, na cozinha ou no ônibus; boa parte da clientela tem mais de 50 anos.

## Fotos dos produtos

Ainda não temos fotos próprias dos produtos. Por enquanto cada produto aparece como um quadrado colorido com as iniciais (a cor fica em `js/dados.js`).
