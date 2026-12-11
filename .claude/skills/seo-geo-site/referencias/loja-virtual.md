## Parte extra C · Loja virtual (e-commerce)

Use quando o site vende produtos com carrinho: Shopify, Nuvemshop, Tray, WooCommerce, VTEX ou loja própria.

### C.1 Antes de mexer, veja o que a plataforma já faz
Shopify, Nuvemshop, Tray e WooCommerce (com Yoast/Rank Math) já geram **sitemap**, **canonical** e boa parte dos
**dados estruturados de produto**. Confira no código-fonte da página do produto (`application/ld+json`) antes de
acrescentar: **dois blocos de Product para o mesmo produto confundem o Google.** Se a plataforma já põe, complete o
que faltar pelo próprio tema/app, sem duplicar.

### C.2 Página de produto
- **Título e descrição próprios** de cada produto (nada de copiar a descrição do fornecedor, que está em dezenas de
  lojas): o que é, para quem, medidas/material, diferenciais, como usar, troca e entrega.
- **Fotos próprias** com texto alternativo descrevendo o produto.
- **Dados estruturados `Product`** (modelo `schema-produto`) com `offers`: preço real, `priceCurrency: "BRL"`,
  disponibilidade (`InStock`, `OutOfStock`, `PreOrder`) e a URL.
- **Frete e devolução:** o jeito mais simples é declarar a política geral **uma vez**, no bloco da empresa
  (`Organization`, com `hasShippingService`/`shippingDetails` e `hasMerchantReturnPolicy`), e marcar no produto só
  as exceções. Se a loja usa o Merchant Center (C.5), o que está configurado lá vale mais que a marcação do site.
- **Variações** (cor, tamanho): o Google entende grupos de variações (`ProductGroup` com `hasVariant`). Se cada
  variação tem endereço próprio, todas apontam o canonical certo; não deixe dez cópias quase iguais indexadas.
- **Avaliações** (`aggregateRating`/`review`) **só reais e visíveis na página**.

### C.3 Categorias e filtros
- A **página de categoria** ("Tênis de corrida feminino") é a que mais ranqueia em loja: dê a ela um texto curto de
  apresentação, título e descrição próprios.
- **Filtros e ordenação** (`?cor=azul&ordem=preco`) geram milhares de endereços parecidos. Eles não vão para o
  sitemap. O Google recomenda **bloquear o rastreamento dos filtros no robots.txt** (ou fazer os filtros com `#` no
  endereço); apontar o canonical para a categoria é um sinal mais fraco. Filtro sem nenhum produto deve dar 404. A
  exceção é o filtro que é uma busca real ("tênis de corrida feminino azul") e merece página própria.

### C.4 Produto que acabou
Produto **temporariamente** sem estoque: mantenha a página, marque `OutOfStock` e mostre "avise-me". Produto que
**não volta mais**: se existe um substituto realmente equivalente (novo modelo do mesmo produto), redirecione (301)
para ele. Sem substituto, há dois caminhos aceitos: manter a página com `availability: Discontinued` e sugestões de
produtos parecidos, ou deixar a página responder 404/410. **Não redirecione para a categoria ou para a página
inicial:** o Google costuma tratar isso como página inexistente ("soft 404") e a posição se perde do mesmo jeito.

### C.5 Aparecer na aba Shopping de graça
O **Google Merchant Center** (https://merchants.google.com) permite mostrar os produtos de graça nas listagens do
Google ("listagens gratuitas"), sem anunciar. As plataformas grandes têm app/integração que envia o catálogo. O dono
cria a conta e verifica o site; você confere se preço e estoque do site batem com o do catálogo (diferença faz o
Google reprovar o produto).

### C.6 GEO para loja
As IAs recomendam produto quando entendem **o que é, para quem serve e por que é melhor**. Ajudam: descrição
completa em texto (não só imagem), perguntas frequentes reais em cada produto, comparações honestas ("X ou Y, qual
escolher"), avaliações reais e a marca citada fora do site (reviews, vídeos, imprensa).
