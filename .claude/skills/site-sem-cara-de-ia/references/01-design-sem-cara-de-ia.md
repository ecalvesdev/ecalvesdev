# Design sem cara de IA

Site "vibe codado" tem um visual que o público já reconhece de longe. Este guia lista os sinais e o que fazer no lugar. A regra geral: **toda decisão visual precisa vir da marca e do nicho do cliente**, nunca do padrão que a IA usa quando ninguém diz nada.

## Os sinais e como trocar

| Sinal de site feito por IA | O que fazer no lugar |
|---|---|
| Gradiente roxo, violeta ou azul-arroxeado (roxo → rosa, índigo → roxo) | Usar as cores da marca. Gradiente só quando a marca tem, e com as cores dela. |
| Fundo escuro com brilho neon em qualquer nicho | Escuro só quando combina com o nicho (tecnologia, noite, luxo). Saúde, beleza, infantil e alimentação costumam pedir fundo claro. |
| Vidro fosco (glassmorphism) em todos os cartões | Usar vidro só onde tem algo atrás para mostrar (sobre foto ou vídeo). No resto, cartão sólido ou sem cartão. |
| Tudo centralizado, todas as seções iguais (título no meio + 3 cartões) | Variar a composição: texto à esquerda com imagem à direita, depois uma seção em grade, depois uma faixa cheia, depois uma lista. Cada seção com um desenho diferente. |
| Grade de 3 ou 6 cartões iguais com ícone em cima, título e duas linhas | Trocar por lista com números, linha do tempo, comparativo, foto grande com texto, cartões de tamanhos diferentes (bento). |
| Emojis no lugar de ícones (🚀 ✨ 💡 🔥 ✅) | Ícones de verdade, todos da mesma família e com o mesmo traço (Lucide, Phosphor, Tabler, Heroicons). |
| Ícones de famílias diferentes misturados | Uma família só, mesmo tamanho e mesma espessura em toda a página. |
| Fonte Inter (ou só a fonte do sistema) em tudo | Escolher um par de fontes com a cara do nicho (veja abaixo). Um peso para títulos, outro para texto. |
| Todo título com gradiente colorido | Gradiente em no máximo uma palavra de destaque, se a marca permitir. O resto em cor sólida. |
| Botão pílula com gradiente e sombra colorida brilhando | Botão na cor principal da marca, sólido, com contraste bom. Um estado de hover discreto. |
| Cantos muito arredondados e iguais em tudo | Definir uma escala de raio (ex.: 6px em botões, 12px em cartões, 24px em imagens grandes) e seguir. Nicho sério (advocacia, contabilidade) pede cantos mais retos. |
| Sombras pesadas e cinza em tudo | Sombra só para separar camadas, leve e na cor do fundo (sombra rosada no fundo rosado, por exemplo). |
| Foto de banco genérica (aperto de mão, pessoa sorrindo no laptop) | Fotos reais do cliente. Se não houver, foto gerada por IA **bem dirigida** (o nicho, o público, a luz da marca) ou banco gratuito escolhido a dedo. |
| Ilustração 3D genérica, "blobs" e formas soltas | Só se a marca usa ilustração. Senão, foto, textura ou nada. |
| Foto colada dentro de um retângulo sem conversar com o fundo | Integrar: recorte com o fundo removido, máscara com cantos da marca, degradê para a cor do fundo, foto sangrando até a borda. |
| Tudo animando igual (todo bloco "sobe e aparece") | Animação com propósito: destacar o que importa, guiar o olho, mostrar um processo. Menos e melhor. |
| Contadores e números genéricos ("+10.000 clientes satisfeitos") | Só números reais, com contexto ("312 implantes desde 2019"). Se não tem número, não inventa. |
| Depoimentos inventados com foto de banco | Depoimentos reais, com nome, autorização e, de preferência, print ou vídeo. Sem depoimento, use outro tipo de prova (antes e depois permitido, certificados, casos). |
| Seções sempre na mesma ordem e com os mesmos nomes ("Recursos", "Benefícios", "Depoimentos", "Preços", "FAQ") | Ordem pensada para o público do cliente e títulos que falam a língua dele ("Como funciona a primeira consulta", "Quanto custa"). |
| Selos "Novo ✨", "Feito com IA", "Powered by" | Só selos que significam algo para o cliente final. |
| Paleta com cores demais | Regra 60-30-10: 60% cor de fundo, 30% cor de apoio, 10% cor de destaque (botões, links). |
| Textos em inglês esquecidos ("Get started", "Learn more", "Features") | Tudo em português, com verbos específicos ("Agendar avaliação", "Ver cardápio"). |
| Favicon padrão (Vite, React, Lovable) e título "Vite App" | Favicon com a logo do cliente e título com o nome e o que ele faz. |
| "© 2024 Company. All rights reserved." | "© 2026 Nome da Empresa · CNPJ" no ano certo. |
| Cursor personalizado, partículas, efeitos que atrapalham | Efeito só se ajuda a contar a história. Nada que atrapalhe ler ou clicar. |

## Fundamentos que fazem parecer profissional

### Hierarquia
- Um título principal por tela, bem maior que o resto.
- O olho precisa saber o que ler primeiro, segundo e terceiro: título, frase de apoio, botão.
- Um **botão principal** por tela. Os outros ficam discretos (contorno ou link).

### Espaçamento
- Use uma escala fixa (4, 8, 12, 16, 24, 32, 48, 64, 96, 128px) e não invente valores soltos.
- Seções com respiro generoso (64 a 160px entre elas no computador, 48 a 96px no celular).
- Elementos relacionados ficam perto; grupos diferentes ficam longe.

### Tipografia
- No máximo 2 famílias. Títulos com personalidade, texto corrido legível (16 a 18px no corpo).
- Linhas de texto com 45 a 75 caracteres de largura.
- Ideias de pares por nicho (Google Fonts, gratuitas):
  - **Saúde, estética, odontologia:** Cormorant Garamond ou Playfair Display (títulos) + Manrope, DM Sans ou Plus Jakarta Sans (texto).
  - **Advocacia, contabilidade, consultoria:** Libre Caslon, Cormorant ou Fraunces + Source Sans 3 ou IBM Plex Sans.
  - **Academia, esporte:** Oswald, Anton, Bebas Neue ou Archivo Black + Barlow ou Archivo.
  - **Tecnologia, SaaS, curso digital:** Space Grotesk, Sora, Geist ou Unbounded + Geist, Manrope ou DM Sans.
  - **Restaurante, café, confeitaria:** Fraunces, DM Serif Display ou Recoleta + Work Sans ou Nunito Sans.
  - **Infantil, pet:** Fredoka, Baloo 2 ou Nunito.
  - **Arquitetura, imóveis de alto padrão:** Gilda Display, Italiana ou Cormorant + Manrope ou Jost.

### Cor
- Comece pela logo do cliente: tire dela a cor principal e uma de apoio.
- Teste o contraste: texto corrido precisa de 4,5:1 com o fundo (ferramenta: webaim.org/resources/contrastchecker).
- Cor de destaque reservada para botões e links. Se tudo é destaque, nada é destaque.
- Defina as cores como variáveis (`--cor-marca`, `--cor-fundo`…) para trocar fácil.

### Imagens
- Fotos com a mesma luz, o mesmo tratamento de cor e o mesmo estilo em toda a página.
- A imagem do topo mostra o resultado que o cliente vende (o sorriso, o corpo, a casa pronta), não um objeto genérico.
- Foto de pessoa olhando para a câmera gera mais identificação.
- Foto recortada (fundo removido) pode ficar solta no fundo da página, com sombra suave ou um elemento gráfico atrás.

### Movimento
- Entradas curtas e suaves (0,4 a 0,9 s), sem quique.
- Nada pisca na entrada: a página não pode aparecer sem estilo, nem com elementos que surgem e somem no primeiro segundo.
- Respeite quem desliga animações no celular (`prefers-reduced-motion`): tudo visível e parado.
- Rolagem que trava a tela para contar uma história (pin) só em momentos especiais, e funcionando no celular.

## Teste final do "parece feito por IA?"

Mostre a página para alguém e pergunte: "isso parece um site de verdade de uma empresa daqui?". Se a resposta demorar, procure nesta lista o que está entregando.
