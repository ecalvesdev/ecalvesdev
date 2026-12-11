# Segurança e LGPD

Site feito com IA costuma vazar chave secreta, deixar formulário aberto para spam e esquecer a parte legal. Estes são os furos mais comuns e como fechar.

## 1. HTTPS sempre

- O site inteiro em `https://`, com certificado válido (Vercel, Netlify e Cloudflare dão automático; na Hostinger e similares, ative o SSL gratuito no painel).
- `http://` redireciona para `https://` (modelo no `assets/htaccess-modelo.txt`).
- Nenhum arquivo carregado por `http://` dentro do site (o navegador bloqueia).

## 2. Chave secreta nunca vai para o site

Tudo o que está no HTML e no JavaScript da página **qualquer pessoa vê** (botão direito → Exibir código-fonte). Nunca coloque no código do site:
- Chave da OpenAI, Anthropic (Claude), Gemini, ElevenLabs etc.
- Chave secreta do Stripe (`sk_live_…`), token do Mercado Pago, chave da Asaas/Pagar.me.
- Chave `service_role` do Supabase, senha do banco, senha de e-mail (SMTP).
- Tokens do GitHub, da Vercel, do Cloudflare.

O que **pode** ficar no site (é público por natureza): ID do Google Analytics (`G-…`), ID do Pixel, chave `anon`/`publishable` do Supabase (desde que o banco tenha RLS ligado), chave publicável do Stripe (`pk_live_…`), chave do Google Maps **restrita ao seu domínio**.

Onde colocar o que é secreto: em variáveis de ambiente do servidor (Vercel/Netlify Functions, Supabase Edge Functions, backend). A página chama a função, e a função usa a chave.

Se uma chave secreta **já foi publicada** (ou subiu para o GitHub): troque-a imediatamente no painel do serviço (gerar nova e apagar a antiga). Apagar do código não basta; ela fica no histórico.

Também:
- `.env` sempre no `.gitignore` e nunca dentro da pasta publicada.
- Pasta `.git` nunca publicada na hospedagem (dá para baixar o código todo).
- Sem arquivos `.map` (source maps) e sem páginas de teste/rascunho no ar.
- Limpe `console.log` com dados.

## 3. Banco de dados (Supabase, Firebase)

- **Supabase:** RLS (Row Level Security) **ligado em todas as tabelas**, com regras: o visitante só pode inserir lead, nunca ler a lista. Sem RLS, qualquer um lê todos os leads com a chave pública.
- **Firebase:** regras do Firestore/Storage que não sejam `allow read, write: if true`.
- Teste: tente ler a tabela de leads com a chave pública (pelo console do navegador). Se conseguir, está aberto.

## 4. Formulários

- Validação no navegador (campos obrigatórios, e-mail válido) **e** no destino.
- Proteção contra spam: **Cloudflare Turnstile** (gratuito e sem quebra-cabeça), hCaptcha ou reCAPTCHA. No mínimo, um campo isca escondido (honeypot) que robôs preenchem e pessoas não.
- Envio por serviço confiável (Formspree, Netlify Forms, Web3Forms, função própria). Nunca com senha de e-mail no JavaScript.
- Mensagem de sucesso e de erro claras; botão mostra "Enviando…" e não deixa enviar duas vezes.
- Peça só os dados necessários (LGPD: minimização).

## 5. Cabeçalhos de segurança

Configure na hospedagem (modelos prontos em `assets/`):

| Cabeçalho | Para quê | Valor recomendado |
|---|---|---|
| Strict-Transport-Security | Força HTTPS | `max-age=31536000; includeSubDomains` |
| X-Content-Type-Options | Evita o navegador "adivinhar" tipo de arquivo | `nosniff` |
| Referrer-Policy | Não vaza o endereço completo para outros sites | `strict-origin-when-cross-origin` |
| X-Frame-Options | Impede seu site dentro de iframe de terceiros (golpe de clique) | `SAMEORIGIN` |
| Permissions-Policy | Desliga câmera, microfone e localização que o site não usa | `camera=(), microphone=(), geolocation=()` |
| Content-Security-Policy | Lista de onde o site pode carregar coisas | Avançado: configure com cuidado e teste, porque uma regra errada quebra pixel, fontes e vídeos |

Confira em **securityheaders.com**.

## 6. Links e conteúdo de terceiros

- Links que abrem em nova aba: `target="_blank" rel="noopener noreferrer"`.
- Nunca colocar texto digitado por visitante na página com `innerHTML` sem tratar (abre brecha para código malicioso).
- Iframes (mapa, vídeo) só de fontes confiáveis.
- Scripts de terceiros: só os necessários e de empresas conhecidas.
- Dependências do projeto atualizadas (`npm audit`).

## 7. Contas e backups

- Autenticação em dois fatores (2FA) no registro do domínio (Registro.br, Hostinger, GoDaddy), na hospedagem, no GitHub e no Google.
- Domínio com renovação automática.
- Backup do site: projeto no GitHub ou cópia datada da pasta a cada alteração importante.
- Quem tem acesso a quê: anote e entregue para o cliente.

## 8. LGPD (Lei nº 13.709/2018)

O site precisa de:
1. **Política de privacidade** acessível no rodapé (modelo em `assets/politica-de-privacidade-modelo.md`), dizendo: quem é o responsável (nome, CNPJ, contato), que dados coleta (formulário, cookies, WhatsApp), para quê, com quem compartilha (Google, Meta, ferramenta de e-mail), por quanto tempo guarda, os direitos da pessoa (acesso, correção, exclusão) e como pedir.
2. **Aviso de cookies** quando usa Analytics, Pixel, Clarity ou similares, com opção de aceitar ou recusar, e os scripts carregando **só depois do aceite** (modelo em `assets/cookies-e-analytics.html`). A ANPD tem um guia orientativo sobre cookies.
3. **Consentimento no formulário:** texto ao lado do botão ("Ao enviar, você concorda com a Política de Privacidade") com link. Caixa de seleção para receber marketing, desmarcada por padrão.
4. **Termos de uso** quando vende, tem área de membros ou cadastro.
5. Para quem vende online: nome, CNPJ, endereço e contato no rodapé (Decreto nº 7.962/2013).

Google Ads e Meta Ads também exigem política de privacidade acessível para aprovar anúncios que levam ao site.

Os modelos desta skill são um ponto de partida. Para empresas que tratam dados sensíveis (saúde, por exemplo), peça a revisão de um advogado.
