# LinkedIn Analytics Dashboard — HTML Specification

Single self-contained HTML file. All data embedded as JS variables. Chart.js via CDN. No external dependencies at runtime.

---

## Tech Stack

```html
<!-- Fonts -->
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;700;900&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">

<!-- Charts -->
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/chartjs-plugin-annotation@3.0.1/dist/chartjs-plugin-annotation.min.js"></script>
```

---

## Page Structure

```
<nav>          Fixed sidebar nav with section anchors
<main>
  #hero        Stat cards overview
  #growth      Follower growth timeline
  #engagement  Engagement & impressions timeline
  #patterns    Day-of-week performance chart
  #top-posts   Top posts toggle table
  #demographics Audience breakdown charts
  #monthly     Monthly performance bar chart
  #recommendations Strategic recommendation cards
</main>
```

---

## Section 1: Hero

**Layout**: 4 stat cards in a row, then 2 supporting metrics below.

**Cards (top row):**
| Card | Value source | Label |
|---|---|---|
| Total Impressions | `summary.total_impressions` | formatted with M/K suffix |
| Members Reached | `summary.members_reached` | formatted with M/K suffix |
| Total Followers | `summary.total_followers` | formatted with K suffix |
| Avg Engagement Rate | `summary.avg_engagement_rate` | shown as X.XX% |

**Supporting row:**
- Date range covered: `summary.date_range_start` → `summary.date_range_end`
- Reach efficiency: `(members_reached / total_impressions * 100).toFixed(1)%`

**Micro-animation**: Numbers count up from 0 on page load using requestAnimationFrame.

---

## Section 2: Follower Growth Timeline

**Chart type**: Mixed — Bar (new_followers per day) + Line (cumulative, secondary y-axis)

**Data source**: `followers[]`

**Aggregation**: Show monthly aggregates (not daily) for readability — sum new_followers per month, use last day's cumulative per month.

**Annotations**: Mark top 5 growth spikes (`patterns.top_follower_spikes`) with a vertical dashed line + tooltip "Spike: +N followers"

**Insights callout box below chart:**
- Total followers gained this period
- Best month for follower growth
- Average new followers per day

---

## Section 3: Engagement & Impressions Timeline

**Chart type**: Mixed — Area chart (impressions) + Line (engagement_rate, secondary y-axis)

**Data source**: `engagement[]`

**Aggregation**: Weekly averages (group by week, avg engagement_rate, sum impressions) for cleaner visualization.

**Annotations**: Mark top 5 impression days (`patterns.top_impression_days`) with point annotations.

**Rolling average**: Add a 4-week rolling average line for engagement rate to show trend direction.

**Insights callout box:**
- Best 30-day window (highest total impressions)
- Worst 30-day window (lowest avg engagement rate)
- Overall trend direction (↑ or ↓)

---

## Section 4: Posting Patterns

**Chart type**: Grouped bar chart — day of week on x-axis, two bars: avg_impressions + avg_engagement_rate (separate y-axes)

**Data source**: `patterns.by_day_of_week[]`

**Color coding**: Best day highlighted in accent color (`#0A66C2`), other days in muted color.

**Callout**: "Your best day: [day] — [X]% higher engagement rate than your weekly average"

---

## Section 5: Top Posts

**Layout**: Toggle button row ("By Impressions" | "By Engagements") → interactive table below

**Data source**: `top_posts.by_impressions[]` and `top_posts.by_engagements[]` (show top 10 each)

**Table columns (By Impressions view):**
| # | Date | Day | Impressions | Also Top Engagements | Link |
|---|---|---|---|---|---|

**Table columns (By Engagements view):**
| # | Date | Day | Engagements | Also Top Impressions | Link |
|---|---|---|---|---|---|

**Overlap highlight**: Rows where `also_top_impressions` or `also_top_engagements` = true get a gold star ⭐ and gold left border — these are your "true best" posts.

**Insight callout**: "X posts appear in BOTH top lists — these are your highest-leverage content."

---

## Section 6: Demographics

**Layout**: 3-column grid

**Column 1 — Job Titles**: Horizontal doughnut chart. Top 5 job titles. Show % labels.

**Column 2 — Locations**: Horizontal bar chart. Top 5 locations. Bars fill left to right.

**Column 3 — Industries**: Horizontal bar chart. Top 5 industries.

**Audience summary callout above charts:**
"Your core audience: [top job title] ([X]%) • [top location] ([Y]%) • [top industry] ([Z]%)"

---

## Section 7: Monthly Performance

**Chart type**: Grouped bar chart — month on x-axis, bars for: impressions, engagements, new_followers

**Data source**: `patterns.monthly[]`

**Normalize**: Show engagements and new_followers on secondary y-axis (different scale from impressions).

**Highlight**: Best month for each metric gets a star annotation.

---

## Section 8: Strategic Recommendations

**Layout**: 2-column grid of recommendation cards (5 cards total, last one full-width)

**Each card:**
```
[Icon]  [Bold headline — 1 sentence]
        [Data citation — 1-2 sentences with specific numbers]
        [→ Action — starts with a verb]
```

**Card color coding**: Each card has a distinct left-border color (use 5 accent colors from the palette).

**Icons per card type:**
- Best day to post: 📅
- Growth momentum: 🚀
- Reach efficiency: 📡
- Top post pattern: 🏆
- Engagement trend: 📈

---

## Navigation Sidebar

Fixed left sidebar (collapsible on mobile):
```
● Overview
● Follower Growth
● Engagement
● Posting Patterns
● Top Posts
● Demographics
● Monthly Trends
● Recommendations
```

Active section highlighted as user scrolls (IntersectionObserver).

---

## Animations

- **On load**: Hero numbers count up over 1.2s
- **On scroll**: Sections fade in + slide up using IntersectionObserver
- **Chart entrance**: Charts animate in when scrolled into view (Chart.js `animation.duration: 1000`)
- **Table rows**: Staggered fade-in (50ms delay per row)

---

## Output

Save as: `analytics/linkedin_analytics/linkedin-report-YYYY-MM-DD.html`

Where YYYY-MM-DD is today's date.
