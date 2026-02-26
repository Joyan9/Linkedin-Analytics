# LinkedIn Analytics Dashboard — Design Guidelines

---

## Color Palette

```css
--bg:           #0a0a0a;   /* page background */
--surface:      #141414;   /* card/section background */
--surface-2:    #1e1e1e;   /* elevated surface, chart bg */
--border:       #2a2a2a;   /* subtle borders */

--linkedin:     #0A66C2;   /* LinkedIn blue — primary accent */
--linkedin-light: #378fe9; /* lighter variant for hover */
--gold:         #C9A84C;   /* gold — used for overlap highlights and top posts */
--green:        #22c55e;   /* positive trend indicators */
--red:          #ef4444;   /* negative trend indicators */
--purple:       #a855f7;   /* engagement rate line */
--teal:         #14b8a6;   /* followers line */

--text-primary:   #ffffff;
--text-secondary: #a1a1aa;
--text-muted:     #52525b;
```

**Accent color rotation for recommendation cards:**
1. `#0A66C2` (LinkedIn blue)
2. `#C9A84C` (gold)
3. `#22c55e` (green)
4. `#a855f7` (purple)
5. `#14b8a6` (teal)

---

## Typography

**Headlines / Section titles**: Space Grotesk 900
**Body / Labels**: Space Grotesk 300
**Numbers / Metrics / Data**: JetBrains Mono 700
**Small labels / Tooltips**: JetBrains Mono 400

```css
h1, h2, .section-title { font-family: 'Space Grotesk', sans-serif; font-weight: 900; }
body, p, li { font-family: 'Space Grotesk', sans-serif; font-weight: 300; }
.metric, .number, td { font-family: 'JetBrains Mono', monospace; font-weight: 700; }
.label, .tooltip { font-family: 'JetBrains Mono', monospace; font-weight: 400; }
```

**Size scale:**
- Hero numbers: `clamp(2.5rem, 5vw, 4rem)`
- Section titles: `1.75rem`
- Card titles: `1rem`
- Body: `0.875rem`
- Mono labels: `0.75rem`

---

## Layout

**Page**: Sidebar nav (240px) + main content (flex-grow)
**Main content max-width**: 1200px, centered
**Section padding**: `4rem 2rem`
**Card gap**: `1.5rem`
**Border radius**: `12px` for cards, `8px` for smaller elements

**Grid breakpoints:**
- Hero cards: 4-column → 2-column on mobile
- Demographics: 3-column → 1-column on mobile
- Recommendations: 2-column → 1-column on mobile

---

## Chart Defaults (Chart.js)

```js
Chart.defaults.color = '#a1a1aa';
Chart.defaults.borderColor = '#2a2a2a';
Chart.defaults.font.family = "'JetBrains Mono', monospace";
Chart.defaults.font.size = 11;

// Standard chart options
const baseOptions = {
  responsive: true,
  maintainAspectRatio: false,
  animation: { duration: 1000, easing: 'easeInOutQuart' },
  plugins: {
    legend: { labels: { color: '#a1a1aa', font: { family: "'JetBrains Mono'", size: 11 } } },
    tooltip: {
      backgroundColor: '#1e1e1e',
      borderColor: '#2a2a2a',
      borderWidth: 1,
      titleColor: '#ffffff',
      bodyColor: '#a1a1aa',
      padding: 12,
      cornerRadius: 8,
    }
  },
  scales: {
    x: { grid: { color: '#1e1e1e' }, ticks: { color: '#52525b' } },
    y: { grid: { color: '#1e1e1e' }, ticks: { color: '#52525b' } }
  }
};
```

---

## Chart Color Assignments

| Data series | Color |
|---|---|
| Impressions (area) | `rgba(10, 102, 194, 0.15)` fill, `#0A66C2` border |
| Engagement rate (line) | `#a855f7` |
| New followers (bar) | `rgba(20, 184, 166, 0.7)` |
| Cumulative followers (line) | `#14b8a6` |
| Avg impressions (bar, patterns) | `#0A66C2` |
| Avg engagement rate (bar, patterns) | `#a855f7` |
| Monthly impressions | `#0A66C2` |
| Monthly engagements | `#22c55e` |
| Monthly new followers | `#14b8a6` |

---

## Stat Card Design

```
┌──────────────────────────┐
│  [LABEL in mono, muted]  │
│                          │
│  [BIG NUMBER in mono]    │
│                          │
│  [Subtext in small mono] │
└──────────────────────────┘
```

- Background: `--surface`
- Border: `1px solid --border`
- Left accent bar: `4px solid --linkedin` (or accent color variant)
- Hover: `background: --surface-2`, `transform: translateY(-2px)`
- Transition: `all 0.2s ease`

---

## Insight Callout Boxes

Used below charts to surface key takeaways:

```
┌─────────────────────────────────────────────────────┐
│  💡  [Insight headline — Space Grotesk 700]         │
│      [1-2 sentences of context — Space Grotesk 300] │
└─────────────────────────────────────────────────────┘
```

- Background: `rgba(10, 102, 194, 0.08)`
- Border-left: `3px solid #0A66C2`
- Border-radius: `8px`
- Padding: `1rem 1.25rem`

---

## Do / Don't

**Do:**
- Use weight extremes (300 vs 900) — never 400 vs 600
- Let numbers breathe with generous whitespace
- Use color sparingly — only for data differentiation and accent
- Use JetBrains Mono for every number and data label
- Keep chart backgrounds at `--surface-2` for separation

**Don't:**
- Use gradients on text (except the page title/hero)
- Put more than 4 colors in a single chart
- Use grid lines that compete with the data
- Center-align body text
- Use emoji in chart labels (only in recommendation cards and callouts)
