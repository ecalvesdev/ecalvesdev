## Parte extra E · Auditoria para vender (diagnóstico de SEO e GEO para um cliente)

Use quando o dono quer **analisar o site de um cliente (ou de um possível cliente) e entregar um diagnóstico**, sem
mexer em nada. É um serviço que dá para vender sozinho ou usar para fechar o projeto de refazer o site.

**Regra principal: auditoria só lê.** Não altere código, não publique, não preencha formulário e não faça login em
nada do cliente. Use só o que é público (o site, o Google, as IAs) e o que o cliente der acesso **só de leitura**: no Search
Console, como "usuário restrito". O Perfil da Empresa não tem acesso só de leitura: peça prints da aba de
desempenho; se receber acesso de administrador, não mexa em nada.

### E.1 Coleta (o que olhar)
1. **Pergunte:** o endereço do site, o que o negócio vende, a cidade (se local), 2 ou 3 concorrentes e as buscas
   que o cliente gostaria de aparecer.
2. **Técnico:** rode o diagnóstico da parte 2 nas páginas principais (início, serviços, contato, 2 ou 3 internas) e
   o PageSpeed (https://pagespeed.web.dev) no celular.
3. **Google:** `site:dominio.com.br` só para ver se o site aparece (o número de resultados é uma estimativa e
   costuma errar; a contagem certa de páginas indexadas está em Search Console → Indexação de páginas, se tiver
   acesso), as buscas desejadas (onde o site aparece, quem
   aparece antes) e, se for local, o mapa (Perfil da Empresa: nota, número de avaliações, categoria, fotos).
4. **IAs:** faça as perguntas do arquivo de teste (`perguntas-teste-ia`) no ChatGPT, Gemini e Perplexity e anote
   se a marca aparece e quem aparece no lugar dela.
5. **Concorrentes:** os mesmos testes rápidos nos 2 ou 3 concorrentes, para comparar.

### E.2 Nota (0 a 100) e prioridades
Dê uma nota por área, sempre com o motivo em uma linha. Sugestão de pesos:

| Área | O que pesa | Peso |
|---|---|---|
| Pode ser encontrado | noindex, robots.txt, página só com JavaScript, sitemap, HTTPS | 25 |
| Página bem explicada | título, descrição, H1, palavras-chave, dados estruturados | 20 |
| Velocidade e celular | PageSpeed no celular, imagens | 15 |
| Conteúdo e confiança | páginas de serviço, sobre, autor, perguntas frequentes | 15 |
| Local (se aplicável) | Perfil da Empresa, avaliações, mesmo nome/endereço/telefone | 15 |
| IAs (GEO) | aparece nas respostas, robôs das IAs liberados, texto legível sem JavaScript | 10 |

Se não for negócio local, redistribua os 15 pontos de "Local" nas outras áreas e diga isso no relatório. A nota é
um termômetro para o cliente entender, **não uma métrica oficial do Google** — deixe isso escrito. O `llms.txt`
não entra na nota: é opcional e sem efeito comprovado (o Google diz que não usa).

Ordene os problemas por **impacto × esforço**: primeiro o que bloqueia tudo (noindex, página em branco para as IAs),
depois o que é rápido e rende (título, descrição, Perfil da Empresa), por último o que leva meses (conteúdo, links).

### E.3 O relatório (em HTML, salvo em PDF)
Monte uma página HTML simples, com a cara do dono (logo e cor dele), e salve em PDF pelo navegador (Imprimir →
Salvar como PDF). Estrutura:
1. **Capa:** nome do cliente, site, data, quem fez.
2. **Resumo em 5 linhas:** a nota geral, os 3 maiores problemas e o que eles custam ("o site não aparece quando
   alguém busca 'dentista em Boa Viagem'").
3. **Nota por área** (a tabela acima) com um ✅ ⚠️ ❌ por item.
4. **Comparação com os concorrentes** (quem aparece no Google, no mapa e nas IAs).
5. **Plano de ação** em 3 blocos: *agora* (1 semana), *próximo mês*, *contínuo*. Cada item com o porquê em uma
   frase e quem faz (o técnico ou o dono do negócio).
6. **O que não dá para prometer:** posição e prazo exatos; o Google leva semanas para reagir.
7. **Próximo passo:** a proposta do dono para resolver (se ele quiser incluir).

Linguagem de dono de negócio, sem jargão: "o Google não consegue ler a página" em vez de "falta SSR". Prints das
telas (resultado do Google, mapa, resposta da IA) convencem mais que texto.

### E.4 Antes de entregar
Confira cada afirmação do relatório (nada inventado: se não conseguiu ver algo, escreva "não verificado"), mostre ao
dono e espere o OK. Não inclua dados pessoais de clientes do cliente nem senhas.
