---
name: "Scroll-Linked Video Frame Sequence Animation"
description: "Processo completo para transformar um vídeo em uma sequência otimizada de imagens WebP e sincronizá-la ao scroll do site usando HTML Canvas e JavaScript."
---

# Scroll-Linked Video Frame Sequence Animation

Esta _skill_ descreve passo a passo como pegar um vídeo (por exemplo, `.mov` ou `.mp4`), extrair os quadros (frames) estáticos de maneira otimizada com ffmpeg, e reproduzir esse vídeo com precisão guiado pela rolagem (scroll) da página usando `<canvas>`.

Isso cria um efeito extremamente fluido e cinematográfico de background, sendo muito superior a embutir vídeos HTML5 normais onde ocorrem travamentos agressivos ao tentar manipular o tempo do vídeo via JavaScript.

---

## 🏗️ 1. Extração dos Frames (FFMPEG)

A conversão do vídeo em uma sequência de imagens WebP de alta qualidade é crucial para a performance. 30 FPS é geralmente ideal para equilibrar fluidez e peso de download.

**Comando Terminal:**
```bash
# 1. Crie uma pasta para receber as imagens
mkdir video-frames

# 2. Rode a extração indicando a pasta, a qualidade (-q:v), formato de pixel com Canal Alpha transparente (-pix_fmt yuva420p) e frames por segundo (-vf fps=)
ffmpeg -i seu_video.mov -vf fps=30 -vcodec libwebp -pix_fmt yuva420p -lossless 0 -q:v 80 -loop 0 video-frames/frame_%04d.webp
```

*Nota:* O parâmetro `%04d` significa que os arquivos serão gerados com 4 dígitos padronizados: `frame_0001.webp`, `frame_0002.webp`, etc. Anote o total de frames gerados.

---

## 🧊 2. Estrutura HTML e CSS

Você precisará de uma seção muito longa (alta) para permitir o scroll. Dentro dela, um container `sticky` prende o canvas na janela do navegador.

**Exemplo Básico em HTML/Tailwind:**
```html
<!-- Seção com altura suficiente para rolar o vídeo todo (ex: 400vh) -->
<section id="video-scroll-section" class="relative w-full overflow-hidden" style="height: 400vh;">
    
    <!-- Container sticky que fica fixo no topo da tela -->
    <div class="sticky top-0 left-0 w-full h-screen overflow-hidden bg-black flex flex-col items-center justify-center">
        
        <!-- Canvas ocupando toda a tela com crop proporcional -->
        <canvas id="hero-canvas" class="w-full h-full object-cover"></canvas>
        
    </div>
</section>
```

---

## ⚡ 3. Sincronização em JavaScript com Canvas e Lerp

Em vez de trocar de atributo `src` em uma tag `<img>` comum, essa lógica pré-carrega todas as imagens em um array na memória e usa a API Canvas 2D (`drawImage`) combinada com a API `requestAnimationFrame` e a técnica de Interpolação Linear (Lerp). O Lerp suaviza a transição de quadros, removendo o engasgo da rodinha de scroll.

**Código Central:**

```javascript
document.addEventListener("DOMContentLoaded", () => {
    const canvas = document.getElementById('hero-canvas');
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    
    // ==========================================
    // 1. CONFIGURAÇÕES
    // ==========================================
    const frameCount = 117; // <<< Mude para a quantidade exata de frames gerados pelo ffmpeg
    const currentFrame = index => `./video-frames/frame_${index.toString().padStart(4, '0')}.webp`;
    
    // ==========================================
    // 2. PRELOAD NA MEMÓRIA
    // ==========================================
    const images = [];
    for (let i = 1; i <= frameCount; i++) {
        const img = new Image();
        img.src = currentFrame(i);
        images.push(img);
    }

    // ==========================================
    // 3. VARIÁVEIS DE CÁLCULO FÍSICO (LERP)
    // ==========================================
    let targetFrame = 0; // Para qual frame queremos ir (baseado no scroll)
    let currentDisplayFrame = 0; // O frame real transitório renderizado na tela agora
    const lerpFactor = 0.5; // Suavidade da inércia (0.1 = Rastro persistente; 1.0 = Sem rastro/duro)

    // ==========================================
    // 4. MOTOR DE RENDERIZAÇÃO
    // ==========================================
    const renderHero = () => {
        // Cálculo do Lerp para criar inércia
        currentDisplayFrame += (targetFrame - currentDisplayFrame) * lerpFactor;
        
        // Transforma a posição flutuante em um índice inteiro de array
        const index = Math.round(currentDisplayFrame);
        
        // Protege contra índices inválidos fora dos limites do array
        const imgIndex = Math.max(0, Math.min(index, frameCount - 1));
        const img = images[imgIndex];

        if (img && img.complete && img.naturalWidth !== 0) {
            
            // Reajusta a resolução interna do canvas caso seja diferente da imagem real
            if (canvas.width !== img.naturalWidth) {
                canvas.width = img.naturalWidth;
                canvas.height = img.naturalHeight;
            }
            
            ctx.clearRect(0, 0, canvas.width, canvas.height); // Limpa tela iterativa
            ctx.drawImage(img, 0, 0); // Desenha a frame
        }
        
        requestAnimationFrame(renderHero);
    };
    
    // Inicia Engine de frames
    requestAnimationFrame(renderHero);

    // ==========================================
    // 5. EVENTO DE SCROLL (EXEMPLO USANDO O EVENTO NATIVO 'scroll')
    // ==========================================
    window.addEventListener('scroll', () => {
        // Cálculo da fração global de decida: de 0.00 (topo) até 1.00 (fim)
        const scroll = window.scrollY;
        const maxScroll = document.body.scrollHeight - window.innerHeight;
        const scrollFraction = Math.max(0, Math.min(scroll / maxScroll, 1.0));
        
        // Se quiser o vídeo rodando invertido do fim para o inicio (reverso):
        // targetFrame = (frameCount - 1) * (1 - scrollFraction);

        // Se quiser rodando de frente normalmente:
        targetFrame = (frameCount - 1) * scrollFraction;
    });

    // NOTA PARA BIBLIOTECAS DE SCROLL SUAVE (Como o Lenis):
    // Dentro da mecânica da sua biblioteca particular você recupera a variável e joga pra variável let 'targetFrame' assim como feito acima.
});
```

---

### Resumo para o Agente IA usar esta Skill
Ao ser solicitado pelo usuário para implementar o "efeito de sequência de vídeo no scroll":
1. Solicite o vídeo e instrua/execute o FFMPEG via terminal para converter para a pasta solicitada. (Avise o total numérico de extensões `.webp` finalizado)
2. Injete a seção Hero HTML/Tailwind com o id `#hero-canvas` contendo uma "gaiola" pegagonta (`sticky` container + section super extensa)
3. Cole a inteligência script do Motor de Renderização adaptando o Path exato das imagens para o contexto real (ex: `./assets/video-frames/...`)
4. Adapte a variável `frameCount` de acordo.
5. Verifique ou injete a base matemática via EventListener simples caso não tenha bibliotecas, ou conecte a variável `scrollFraction` ao interceptador de Lenis ou GSAP ScrollTrigger respectivo caso utilizem arquitetura avançada de manipulação de inércia.
