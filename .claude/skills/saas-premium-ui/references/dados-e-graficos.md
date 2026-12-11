# Dados, dashboards e gráficos

Dashboard genérico é o sinal número um de "tela feita por IA". Este arquivo cobre como transformar números em uma leitura clara e elegante.

## Sumário
1. [O dashboard responde a uma pergunta](#pergunta)
2. [Anatomia de um KPI](#kpi)
3. [Layout de dashboard](#layout)
4. [Escolhendo o gráfico](#escolha)
5. [Estilo de gráfico](#estilo)
6. [Configurações prontas (Recharts, Chart.js, SVG)](#configs)
7. [Formatação de números em pt-BR](#formatacao)

---

## Pergunta

Antes de desenhar, escreva a pergunta que o dashboard responde. "Como está a saúde financeira da agência este mês?" pede uma tela diferente de "Quais clientes precisam da minha atenção hoje?".

- **Topo:** a resposta direta (as 3–5 métricas que respondem à pergunta).
- **Meio:** o porquê (a tendência no tempo e a decomposição).
- **Base:** o que fazer (a lista acionável: clientes em risco, faturas vencidas, tarefas atrasadas).

Um dashboard sem a parte de baixo é só decoração. A lista acionável é o que faz o usuário voltar todo dia.

## KPI

**Não faça:** quatro cards idênticos, cada um com um ícone numa bolinha colorida, um número e "+12,5% vs mês passado" em verde.

**Faça:** uma faixa única de métricas (um container `bg-surface` com borda e `rounded-lg`) dividida em células por linhas verticais de 1px. Cada célula tem:

```
Receita recorrente                     ← 12–13px, fg-secondary, 500
R$ 184.920,40                          ← 24–28px, 600, tabular, tracking −0,02em
▲ 8,2%  vs. set                        ← 12px: seta + valor na cor semântica (suave), comparação em fg-tertiary
╱╲__╱‾‾╲_╱‾                            ← sparkline de 24–32px de altura, opcional
```

- **Hierarquia entre KPIs:** se uma métrica é a principal, dê mais espaço a ela (coluna dupla, número de 32–40px, gráfico de área embaixo) e deixe as outras menores ao lado. Igualdade visual diz que nada é mais importante.
- **Cor do delta é semântica, não automática.** Churn subindo é ruim (danger), mesmo sendo "+". Custo caindo é bom. Na dúvida, use a cor neutra com a seta.
- **Contexto sempre:** "vs. setembro", "meta: R$ 200 mil (92%)", "últimos 30 dias". Um número sem comparação não informa nada.
- **Moeda e unidade menores:** <small>R$</small> 184.920<small>,40</small>. Reduzir o símbolo e os centavos (em `fg-tertiary` ou `fg-secondary`) faz o número parecer mais "desenhado".
- **Tooltip no rótulo** (ícone ⓘ de 14px) explicando como a métrica é calculada.

## Layout

Grade de 12 colunas, gap de 16–20px. Uma composição que funciona na maioria dos SaaS:

```
┌───────────────────────────────────────────────────────────────┐
│ Header: título · período ▾ · comparar · exportar              │
├───────────────────────────────────────────────────────────────┤
│ Faixa de KPIs (4–5 células, a principal mais larga)           │
├──────────────────────────────────────────┬────────────────────┤
│ Gráfico principal (8 col)                │ Decomposição (4)   │
│ tendência no tempo, área/linha           │ barras horizontais │
│                                          │ ou lista ranqueada │
├──────────────────────────────────────────┴────────────────────┤
│ Lista acionável (12 col): tabela com o que precisa de atenção │
└───────────────────────────────────────────────────────────────┘
```

- Painéis com header interno: título 14/600 + subtítulo 12 `fg-tertiary` à esquerda, e controles pequenos (segmented control de período, menu `⋯`) à direita. Padding de 16–20px.
- Evite mosaicos de 9 gráficos do mesmo tamanho. Varie o tamanho conforme a importância.
- Uma "faixa de alerta" no topo (só quando há algo) vale mais que um card: "3 faturas venceram ontem · R$ 14.200 · Ver faturas →".

## Escolha

| Pergunta | Gráfico |
|---|---|
| Como evoluiu no tempo? | Linha (várias séries) ou área (uma série, volume) |
| Qual é maior? | Barras horizontais ordenadas (rótulos legíveis) |
| Como evoluiu por categoria? | Barras verticais agrupadas (no máximo 3 grupos) ou empilhadas (composição) |
| Qual a composição? | Barra única empilhada 100% ou donut com **no máximo 4** fatias + "Outros" |
| Qual o progresso até a meta? | Barra de progresso ou medidor linear com marcador da meta |
| Onde está a concentração? | Heatmap (atividade por dia/hora) |
| Tendência rápida ao lado de um número? | Sparkline sem eixos |
| Funil de conversão? | Barras horizontais decrescentes com % de passagem entre etapas |

Evite: pizza com muitas fatias, 3D, radar (quase ninguém lê), dois eixos Y (confunde), e gráfico de linha para categorias sem ordem.

## Estilo

O objetivo é que o gráfico pareça parte da interface, e não uma imagem colada de outra biblioteca.

- **Grid:** só linhas horizontais, de 1px, na cor `--border` (pode ser tracejado 2 4). Sem grid vertical. Três a cinco linhas bastam.
- **Eixos:** sem linha de eixo e sem ticks. Rótulos em 11–12px `--text-tertiary`, tabulares, abreviados ("12 out", "R$ 40 mil", "40k").
- **Séries:** a protagonista em `--chart-1`, com 2px de espessura e cantos arredondados (`strokeLinecap: round`). Comparação (período anterior) em `--text-tertiary` tracejada e 1,5px. Outras séries em cores mais neutras.
- **Área:** gradiente vertical de `--chart-1` a 18–24% de opacidade no topo até 0% na base.
- **Barras:** raio de 3–4px no topo (ou nas pontas, nas horizontais), largura que deixe um vão de 30–40% entre elas. Barra "atual" no accent e anteriores em neutro, quando o foco for o período atual.
- **Pontos:** escondidos por padrão. Mostre só no hover (raio 4 com anel de 2px na cor do fundo).
- **Tooltip:** `--surface-raised`, `--shadow-md`, raio `md`, padding 8×10. Título (data) em 12 `fg-secondary`, e uma linha por série com marcador de 8px + nome + valor tabular alinhado à direita. Cursor como linha vertical tracejada de 1px em `--border-strong`.
- **Legenda:** pequena (12px), em linha, acima do gráfico e à direita, ou ausente se houver uma série só (o título já diz o que é). Nunca uma legenda gigante embaixo.
- **Rótulos diretos** no fim da linha ou na barra, no lugar da legenda, quando houver espaço. É mais elegante e mais legível.
- **Animação:** só na entrada (400–600ms ease-out), uma vez. Atualizações de dados com transição curta.
- **Altura:** gráfico principal de 240–320px, secundário de 160–200px, sparkline de 24–32px.

## Configs

### Recharts (React)
```jsx
<ResponsiveContainer width="100%" height={280}>
  <AreaChart data={data} margin={{ top: 8, right: 8, left: 0, bottom: 0 }}>
    <defs>
      <linearGradient id="fill" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stopColor="var(--chart-1)" stopOpacity={0.22} />
        <stop offset="100%" stopColor="var(--chart-1)" stopOpacity={0} />
      </linearGradient>
    </defs>
    <CartesianGrid vertical={false} stroke="var(--border)" strokeDasharray="2 4" />
    <XAxis dataKey="label" axisLine={false} tickLine={false} tickMargin={8}
      tick={{ fill: 'var(--text-tertiary)', fontSize: 12 }} />
    <YAxis axisLine={false} tickLine={false} width={56} tickFormatter={compactBRL}
      tick={{ fill: 'var(--text-tertiary)', fontSize: 12 }} />
    <Tooltip content={<ChartTooltip />} cursor={{ stroke: 'var(--border-strong)', strokeDasharray: '3 3' }} />
    <Area type="monotone" dataKey="anterior" stroke="var(--text-tertiary)" strokeWidth={1.5}
      strokeDasharray="4 4" fill="none" dot={false} activeDot={false} />
    <Area type="monotone" dataKey="atual" stroke="var(--chart-1)" strokeWidth={2} fill="url(#fill)"
      dot={false} activeDot={{ r: 4, strokeWidth: 2, stroke: 'var(--surface)' }} />
  </AreaChart>
</ResponsiveContainer>
```

### Chart.js (HTML)
Chart.js não lê variáveis CSS diretamente. Leia os valores com `getComputedStyle`:

```js
const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const hexToRgba = (h, a) => { const n = parseInt(h.slice(1), 16); return `rgba(${n >> 16},${(n >> 8) & 255},${n & 255},${a})`; };
Chart.defaults.font.family = css('--font-sans');
Chart.defaults.font.size = 12;
Chart.defaults.color = css('--text-tertiary');
Chart.defaults.plugins.legend.display = false;
Chart.defaults.elements.line.borderWidth = 2;
Chart.defaults.elements.line.tension = 0.35;
Chart.defaults.elements.point.radius = 0;
Chart.defaults.elements.point.hoverRadius = 4;
Chart.defaults.elements.bar.borderRadius = 4;
Chart.defaults.plugins.tooltip = Object.assign(Chart.defaults.plugins.tooltip, {
  backgroundColor: css('--surface-raised'), titleColor: css('--text-secondary'), bodyColor: css('--text'),
  borderColor: css('--border-strong'), borderWidth: 1, padding: 10, cornerRadius: 8,
  boxWidth: 8, boxHeight: 8, usePointStyle: true, titleFont: { weight: '500' },
});
const scales = {
  x: { grid: { display: false }, border: { display: false }, ticks: { padding: 8 } },
  y: { grid: { color: css('--border'), drawTicks: false }, border: { display: false, dash: [2, 4] },
       ticks: { padding: 8, maxTicksLimit: 5 } },
};
// gradiente da área:
const g = ctx.createLinearGradient(0, 0, 0, 280);
g.addColorStop(0, hexToRgba(css('--chart-1'), 0.22)); g.addColorStop(1, hexToRgba(css('--chart-1'), 0));
```
Defina `interaction: { mode: 'index', intersect: false }` para o tooltip seguir o cursor.

### Sparkline em SVG inline (sem biblioteca)
```html
<svg viewBox="0 0 100 28" preserveAspectRatio="none" class="h-7 w-full" aria-hidden="true">
  <defs><linearGradient id="sp" x1="0" x2="0" y1="0" y2="1">
    <stop offset="0" stop-color="var(--chart-1)" stop-opacity=".2"/><stop offset="1" stop-color="var(--chart-1)" stop-opacity="0"/>
  </linearGradient></defs>
  <path d="M0,20 L12,18 L25,21 L37,14 L50,15 L62,10 L75,12 L87,6 L100,8 L100,28 L0,28 Z" fill="url(#sp)"/>
  <path d="M0,20 L12,18 L25,21 L37,14 L50,15 L62,10 L75,12 L87,6 L100,8" fill="none"
    stroke="var(--chart-1)" stroke-width="1.5" vector-effect="non-scaling-stroke" stroke-linejoin="round" stroke-linecap="round"/>
</svg>
```

## Formatacao

Números mal formatados denunciam o produto na hora. Use `Intl` sempre:

```js
const brl = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' });
brl.format(48392.17);                       // "R$ 48.392,17"
const compactBRL = v => new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL',
  notation: 'compact', maximumFractionDigits: 1 }).format(v);   // "R$ 48,4 mil"
const pct = new Intl.NumberFormat('pt-BR', { style: 'percent', maximumFractionDigits: 1 });
pct.format(0.124);                          // "12,4%"
const num = new Intl.NumberFormat('pt-BR'); // "1.284"
const rel = new Intl.RelativeTimeFormat('pt-BR', { numeric: 'auto' });
rel.format(-3, 'minute');                   // "há 3 minutos"
new Intl.DateTimeFormat('pt-BR', { day: '2-digit', month: 'short' }).format(d); // "12 de out."
```

- Mesma quantidade de casas decimais numa coluna.
- Valores grandes compactos em gráficos e KPIs secundários ("R$ 1,2 mi"), e completos em tabelas e no tooltip.
- Variação com sinal e seta: "▲ 8,2%" / "▼ 3,1%". Nunca "+-".
- Datas: relativas para eventos recentes (< 7 dias), curtas para o resto ("12 out"), com o ano só quando não for o atual.
- Valores negativos em finanças: "−R$ 1.200,00" com o sinal de menos tipográfico (−), ou entre parênteses no padrão contábil.
