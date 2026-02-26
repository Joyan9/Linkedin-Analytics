# LinkedIn Analytics: Analysis Guide

How to interpret the processed JSON and what insights to surface in the dashboard.

---

## 1. Summary Metrics — What to Flag

| Metric | Benchmark | Action |
|---|---|---|
| Avg engagement rate | >1% = strong for LinkedIn | Flag if below 0.5% |
| Follower growth | >5% MoM = accelerating | Flag stall months |
| Members reached / Impressions | >30% = good reach efficiency | Low = algorithm not amplifying |

**Engagement rate formula:** `(engagements / impressions) × 100`

---

## 2. Follower Growth Analysis

From `followers[]`:
- **Growth spikes**: Any day with new_followers > 3× the daily average is a spike worth annotating
- **Growth acceleration**: Calculate MoM growth rate — is the slope increasing or flattening?
- **Stall periods**: Consecutive weeks with <5 new followers/day = red flag
- **Key insight to surface**: "You gained X% of your total followers in just Y months" — find the period of fastest growth

---

## 3. Engagement Timeline Analysis

From `engagement[]`:
- **Rolling 30-day avg**: Smooth the daily noise to show the trend
- **Volatility**: Days >2× the rolling avg = outlier post (likely viral or promoted)
- **Trend direction**: Is engagement rate rising or falling over the year?
- **Best 30-day window**: Find the 30-day stretch with highest total impressions — what was happening then?
- **Worst 30-day window**: Find the stretch with lowest avg engagement rate — was it a burnout period?

---

## 4. Posting Pattern Analysis

From `patterns.by_day_of_week[]`:
- Rank days by `avg_engagement_rate` to find best/worst posting days
- Rank days by `avg_impressions` separately — the highest-impression day may differ from highest-rate day
- **Key insight**: "Posts on [day] get X% more impressions than your weekly average"
- Look for weekend vs weekday performance gap

---

## 5. Top Posts Analysis

From `top_posts.by_impressions[]` and `top_posts.by_engagements[]`:
- **Overlap**: Posts appearing in BOTH lists are your "true best" content — flag these prominently
- **Date clustering**: Do top posts cluster in a specific month? That's when your content was sharpest
- **Day-of-week clustering**: Which day of week do top posts most commonly land on?
- **Recency check**: Are top posts old (early in the year) or recent? Old = declining performance
- **Gap between lists**: A post with huge impressions but low engagements = clickbait or controversy. A post with high engagements but low impressions = resonant but not algorithmic

---

## 6. Demographics Analysis

From `demographics{}`:
- **Primary audience**: Top 3 job titles = the core persona
- **Geographic opportunity**: Is there a strong cluster in one city/region? That's the market to double down on
- **Industry alignment**: Does the industry breakdown match the intended audience?
- **Mismatch signals**: If audience is 60% engineers but content is career-focused, there's a message-market mismatch

---

## 7. Strategic Recommendations — How to Generate Them

Generate exactly 5 data-driven recommendations. Each must cite a specific number from the data.

**Recommendation types to prioritize (in order):**

1. **Best day to post** — "Your engagement rate on [best_day] is [X]% vs your [Y]% average. Shift more posts to [best_day]."
2. **Growth momentum** — "You gained [X] followers in [best_month] alone — [Z]× your monthly average. What drove that spike?"
3. **Reach efficiency** — "Your members reached is [X]% of impressions — [above/below] the LinkedIn average. [Insight about what this means]."
4. **Top post pattern** — "[N] of your top 10 posts were published in [month]. That's your peak performance window."
5. **Engagement trend** — "Your engagement rate [increased/decreased] from [X]% to [Y]% over the year — [what this signals and what to do]."

Each recommendation card should have:
- A bold headline (1 sentence)
- Supporting data (1-2 sentences citing specific numbers)
- One action to take (1 sentence, starts with a verb)
