# Publicação e entrega para o cliente

## Antes de publicar

1. Rode a auditoria: `python3 scripts/auditar_site.py dist/` (ou a pasta do site). Zero erros (❌) e o máximo possível de atenções (⚠️) resolvidas.
2. Troque **todos** os dados de exemplo: telefone, WhatsApp, endereço, e-mail, CNPJ, redes sociais, nomes, depoimentos.
3. Gere o sitemap e o robots: `python3 scripts/gerar_sitemap.py dist/ https://dominiodocliente.com.br`.
4. Crie a imagem de prévia (`og:image`, 1200×630) e coloque o endereço completo no `<head>`.
5. Rode o build do projeto (`npm run build`) e confira se não deu erro.
6. Teste a versão gerada localmente (`npm run preview` ou abrindo o `index.html`).

## Onde hospedar

| Hospedagem | Bom para | Observações |
|---|---|---|
| **Vercel** | Sites em Vite, React, Next, HTML | HTTPS e CDN automáticos; ligado ao GitHub publica a cada alteração. Cabeçalhos em `vercel.json` (modelo em `assets/vercel-modelo.json`). |
| **Netlify** | Sites estáticos | Formulários grátis (Netlify Forms); cabeçalhos em `_headers` (modelo em `assets/_headers`). |
| **Cloudflare Pages** | Sites estáticos | CDN muito rápida; usa o mesmo `_headers`. |
| **Hostinger, Locaweb, HostGator (Apache)** | Quem já tem hospedagem | Envie os arquivos da pasta gerada para `public_html`. Configure o `.htaccess` (modelo em `assets/htaccess-modelo.txt`). Ative o SSL no painel. |
| **GitHub Pages** | Páginas simples | Grátis; sem cabeçalhos personalizados. |

Publique **a pasta gerada pelo build** (dist/, build/, out/), nunca a pasta com `node_modules`, `.env` ou arquivos de desenvolvimento.

## Domínio

- `.com.br` se registra no **registro.br** (precisa de CPF ou CNPJ); `.com` em registradores como Cloudflare, GoDaddy, Hostinger.
- Aponte o DNS para a hospedagem seguindo o passo a passo dela (normalmente um registro A para o domínio e um CNAME para o www).
- Escolha o endereço oficial (com ou sem www) e redirecione o outro.
- Domínio no nome do cliente (CPF/CNPJ dele), com renovação automática e 2FA.
- Para e-mail profissional (contato@dominio), use Google Workspace, Zoho ou o e-mail da hospedagem, e configure SPF, DKIM e DMARC no DNS (evita cair no spam).

## Depois de publicar (no mesmo dia)

- [ ] Abrir o site no celular e no computador, com e sem www, com http e https: todos chegam no endereço oficial, com cadeado.
- [ ] Clicar em todos os botões e links (WhatsApp abre com o número e a mensagem certa; telefone liga; formulário chega no e-mail ou na planilha).
- [ ] Testar um endereço que não existe (`/teste-404`): aparece a página 404 do site.
- [ ] Colar o link no WhatsApp: título, descrição e imagem certos. Se mostrar uma versão antiga, atualize no depurador do Facebook (developers.facebook.com/tools/debug).
- [ ] PageSpeed (pagespeed.web.dev) no celular.
- [ ] Rodar a auditoria pela URL: `python3 scripts/auditar_site.py https://dominiodocliente.com.br` (confere HTTPS, cabeçalhos, robots, sitemap, 404 e arquivos expostos).
- [ ] Search Console, Perfil da Empresa no Google e Analytics configurados (`05-seo-e-google.md`).

## Entrega para o cliente

Entregue por escrito (pode ser um PDF ou um documento simples):
- Endereço do site e onde ele está hospedado.
- Acessos que pertencem ao cliente: domínio, hospedagem, Google (Search Console, Analytics, Perfil da Empresa), e-mail. O ideal é o cliente ser o dono das contas e você ter acesso de administrador.
- O que foi configurado: Analytics (quais eventos), pixel, formulários (para onde vão), WhatsApp.
- Como pedir alterações e o que está incluído no suporte.
- Backup: onde está o código (GitHub ou arquivo .zip) e a data.

## Manutenção (sugestão de rotina mensal)

- Conferir o Search Console (erros de indexação, quedas).
- Conferir se formulários e WhatsApp continuam funcionando.
- Atualizar fotos, depoimentos, preços e horários.
- Responder avaliações no Perfil da Empresa.
- Ver os números do Analytics (visitas, cliques no WhatsApp) e mandar um resumo para o cliente.
- Renovação do domínio e da hospedagem em dia.

## Monitoramento

- **UptimeRobot** ou **Better Stack** (gratuitos): avisam por e-mail se o site sair do ar.
- Alerta no Search Console já vem por e-mail para o dono da propriedade.
