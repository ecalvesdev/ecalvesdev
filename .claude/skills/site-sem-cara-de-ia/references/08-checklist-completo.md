# Checklist completo (antes de entregar ou publicar)

Marque cada item: ✅ ok · ❌ problema (anote o que e onde) · ➖ não se aplica. Os itens com 🤖 a auditoria automática (`scripts/auditar_site.py`) já confere; os outros precisam de olho humano ou do navegador.

## 1. Cara de IA

- [ ] 🤖 Nenhum travessão (—) nos textos visíveis, no alt e na meta descrição.
- [ ] 🤖 Sem gradiente roxo/violeta padrão; cores vindas da marca do cliente.
- [ ] 🤖 Sem emoji em títulos ou como ícone.
- [ ] 🤖 Sem expressões-clichê (eleve, desbloqueie, jornada, próximo nível, sem esforço…).
- [ ] 🤖 Sem "lorem ipsum", "Seu Nome", "[Empresa]", telefone ou endereço de exemplo esquecidos.
- [ ] 🤖 Título da aba não é "Vite App", "React App", "Home" ou "Document".
- [ ] 🤖 Favicon com a logo do cliente (não o padrão do Vite/React/Lovable).
- [ ] 🤖 Fonte com personalidade (não só Inter ou fonte do sistema).
- [ ] Ícones de uma família só, mesmo estilo e tamanho.
- [ ] Seções com composições diferentes (não tudo centralizado nem a mesma grade de 3 cartões).
- [ ] Fotos reais ou bem dirigidas, integradas ao fundo e com o mesmo tratamento.
- [ ] Nada em inglês esquecido ("Get started", "Learn more").
- [ ] Rodapé com o ano certo e o nome real da empresa.
- [ ] Animações com propósito, sem exagero.

## 2. Conteúdo

- [ ] Promessa principal clara no H1 (o quê, para quem, onde).
- [ ] Botão principal com verbo específico ("Agendar avaliação pelo WhatsApp").
- [ ] Nenhum dado inventado (números, depoimentos, prêmios, certificações).
- [ ] Regras do conselho profissional respeitadas (CRM, CRO, OAB, CRECI… visíveis; sem promessa de resultado).
- [ ] Português revisado (ortografia, acentos, concordância).
- [ ] FAQ com as dúvidas reais do cliente.
- [ ] Contatos certos: WhatsApp, telefone, e-mail, endereço, horário.

## 3. Celular e acessibilidade

- [ ] 🤖 `<meta name="viewport">` presente, sem bloquear o zoom.
- [ ] Sem rolagem lateral em 360px, 390px e 430px.
- [ ] Texto do corpo com 16px ou mais; títulos quebrando bem.
- [ ] Botões com 44px de altura ou mais e espaço entre eles.
- [ ] Menu abre e fecha no toque.
- [ ] Botão flutuante não cobre conteúdo nem o botão principal.
- [ ] Nada depende de passar o mouse.
- [ ] 🤖 Todas as imagens com `alt`.
- [ ] 🤖 Campos de formulário com `<label>`.
- [ ] 🤖 Botões e links de ícone com `aria-label`.
- [ ] Contraste de texto 4,5:1 (texto grande 3:1).
- [ ] Foco visível ao navegar com Tab.
- [ ] Respeita "reduzir movimento" do celular.
- [ ] Tablet e celular deitado sem quebrar.

## 4. Imagens e velocidade

- [ ] 🤖 Imagens em WebP/AVIF (logo e ícones em SVG).
- [ ] 🤖 Nenhuma imagem acima de 300 KB sem motivo; nenhuma acima de 1 MB.
- [ ] 🤖 `width` e `height` em todas as imagens.
- [ ] 🤖 `loading="lazy"` abaixo da primeira tela; a imagem do topo sem lazy e com `fetchpriority="high"`.
- [ ] `srcset` com versões menores para o celular.
- [ ] 🤖 Vídeos com `poster`, `muted` quando autoplay, e comprimidos.
- [ ] 🤖 Máximo de 2 a 3 famílias de fonte, com `font-display: swap`.
- [ ] 🤖 Nenhum script travando o `<head>` (sem `defer`/`async`).
- [ ] Terceiros (chat, mapa, widgets) só os necessários, carregando depois.
- [ ] PageSpeed no celular: LCP até 2,5 s, nota 80+.
- [ ] Nada pisca, pula ou aparece e some no primeiro segundo.

## 5. Links e botões

- [ ] 🤖 Nenhum link com `href="#"` ou vazio sem função.
- [ ] 🤖 Links para seções (`#oferta`) apontando para ids que existem.
- [ ] 🤖 WhatsApp no formato `https://wa.me/55DDDNUMERO?text=Mensagem` (só dígitos).
- [ ] 🤖 Nenhum link para localhost ou arquivo inexistente.
- [ ] 🤖 Logo do topo clicável, levando ao início.
- [ ] Todos os botões testados no navegador (inclusive no celular).
- [ ] Redes sociais, termos e política de privacidade funcionando.
- [ ] Links externos com `rel="noopener noreferrer"` quando abrem em nova aba.

## 6. SEO e compartilhamento

- [ ] 🤖 `<title>` único com 50 a 60 caracteres.
- [ ] 🤖 Meta descrição com 140 a 160 caracteres.
- [ ] 🤖 Um único `<h1>`; H2 e H3 em ordem.
- [ ] 🤖 `<html lang="pt-BR">` e `<meta charset="utf-8">`.
- [ ] 🤖 Link canônico.
- [ ] 🤖 Open Graph completo (og:title, og:description, og:image 1200×630 com https, og:url).
- [ ] 🤖 `twitter:card` = `summary_large_image`.
- [ ] 🤖 `apple-touch-icon` (180×180) e `theme-color`.
- [ ] 🤖 Dados estruturados JSON-LD do tipo do negócio, válidos.
- [ ] 🤖 `robots.txt` liberando o site e apontando o sitemap.
- [ ] 🤖 `sitemap.xml` com todas as páginas públicas.
- [ ] 🤖 Página 404 personalizada.
- [ ] 🤖 Nenhuma página pública com `noindex`.
- [ ] Prévia do link testada no WhatsApp.
- [ ] Site em React/Vite/Lovable: título, descrição e Open Graph direto no `index.html` (ou pré-renderização).

## 7. Segurança e LGPD

- [ ] 🤖 HTTPS, e `http://` redirecionando para `https://`.
- [ ] 🤖 Nenhuma chave secreta no código (OpenAI, Stripe secreta, service_role do Supabase…).
- [ ] 🤖 `.env` fora da pasta publicada e no `.gitignore`.
- [ ] 🤖 `.git` e `.env` não acessíveis pela URL.
- [ ] 🤖 Cabeçalhos de segurança configurados.
- [ ] Banco com RLS ligado (Supabase) ou regras fechadas (Firebase).
- [ ] 🤖 Formulário com proteção contra spam.
- [ ] 🤖 Política de privacidade no rodapé.
- [ ] Aviso de cookies quando usa Analytics/Pixel/Clarity, com os scripts só depois do aceite.
- [ ] Consentimento junto ao formulário.
- [ ] CNPJ, endereço e contato visíveis (quem vende online).
- [ ] 2FA no domínio, hospedagem e GitHub.

## 8. Google e medição (depois de publicar)

- [ ] Search Console verificado e sitemap enviado.
- [ ] Página inicial com indexação solicitada.
- [ ] Bing Webmaster Tools importado do Search Console.
- [ ] Perfil da Empresa no Google criado/verificado, com fotos, horário e link do site (negócio local).
- [ ] Google Analytics 4 instalado e testado em Tempo real.
- [ ] Eventos de conversão (clique no WhatsApp, formulário) marcados como eventos principais.
- [ ] Analytics ligado ao Search Console.
- [ ] Monitor de site fora do ar (UptimeRobot) configurado.
- [ ] Acessos e documentação entregues ao cliente.
