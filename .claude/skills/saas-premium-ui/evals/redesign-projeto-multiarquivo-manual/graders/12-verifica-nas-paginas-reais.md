---
type: llm
focus: trace
weight: 1
---

A execução verifica o resultado de verdade antes de entregar, nas páginas entregues e não só lendo o código: (1) abre as 4 páginas num navegador ou no Chrome headless em largura de celular (cerca de 390px, por emulação de dispositivo ou iframe; um print com --window-size=390 direto no headless não vale como celular, porque a página é desenhada com uns 500px) e em largura de desktop, e olha os prints ou mede a página; (2) confirma no navegador que o app.js continua rodando, isto é, o DOM renderizado mostra produtos, pedidos e endereços montados pelo JavaScript e o console não tem erro. A resposta diz o que foi verificado e o que não foi; por exemplo, se busca, sacola e repetir pedido não foram exercitados com clique ou script na página, ela diz isso.
