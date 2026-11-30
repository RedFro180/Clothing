# Dashboard research: what to add and how to show it

2026-11-30. Research for the trend/market dashboard (`docs/intel/dashboard/index.html`). Benchmarks come from vendor reports and blogs, so treat them as rough ranges, not targets. Nothing here is a number about this business. Every "your number" below has to come from the owner or a connector.

## TL;DR

- **The biggest gap: the page is all about the outside world and shows nothing about the business itself.** Every tile is a meme, event, trend or date. Founder dashboards (Shopify Home, Triple Whale Summary, Klaviyo Home) open with the owner's own numbers: sales, sessions, conversion, list growth, spend. Before launch, the owner's equivalents are waitlist size, followers, posts published, cash and launch readiness.
- **Add a "My numbers" band at the top, filled from saved rows the owner types once a week** (about 2 minutes). Each tile gets a big number, the change since last week and a thin bar toward a goal the owner sets.
- **Add a launch-readiness meter and countdown.** The README's "Do next" list (LLC, EIN, samples, photos, Shopify) turns into tick boxes and a % ready figure.
- **Add two calculators that use numbers already in `facts.json`:** margin by channel, and "how many emails do I need to break even".
- **Make the trend data answer a question, not just show a line.** Label each topic Rising, Steady or Peaked, the way Exploding Topics does. Add a free search-demand log from Google Trends, with Rising and Breakout queries.
- **Copy what big brands do, but cheaply.** WGSN watches "Shows, Social, Shelf, Search, Sentiment". A solo owner can copy Search (Google Trends), Shelf (a weekly competitor price and drop log) and Sentiment (a log of customer words and objections) for free.
- **Build the post-launch block now and keep it hidden until Shopify, PostHog and Klaviyo are connected:** conversion, AOV, top designs, sell-through by size, issues/chargebacks, email and ad efficiency.
- **Design rules:** the most important number goes top-left. 4–6 KPIs at the top. One screen on a phone shows the answer. Color only means good or bad. Every number shows its date and whether it is real or an estimate.

## What the reference dashboards do (short)

| Tool | What it shows first | Idea to borrow |
|---|---|---|
| Shopify Home / Analytics | Sessions, total sales, orders, conversion rate. Today vs yesterday, % change on every metric, customizable metric cards | Every number gets a comparison period |
| Triple Whale Summary | Pinned tiles; blended ROAS and MER (spend vs revenue across all channels) | "Pin" the 4–6 numbers that matter; blend all channels |
| Polar / Lifetimely | Contribution margin, LTV by cohort, CAC, COGS, inventory | Profit, not just revenue (Lifetimely from $149/mo, Polar from ~$300/mo, so it's too early to pay for either) |
| Klaviyo Home | Total vs email-attributed revenue, performance vs benchmarks | Compare with peer benchmarks |
| Exploding Topics / Glimpse | Topic status (Exploding, Regular, Peaked), growth %, search volume, alerts | A status label instead of a raw line |
| Google Trends | Relative interest 0–100; Rising queries, "Breakout" = more than 5,000% growth | Free early signal on new search phrases |
| TikTok Creative Center | Free: trending hashtags, songs, creators, videos by region/industry; "Top Products" in ads | Weekly look at the Apparel category, logged as rows |
| Notion/Taskade founder templates | Goals with status, weekly review, burn and runway | Goal progress and cash runway |

## Ranked additions

Effort: S = under 2 h of page code, M = half a day, L = needs a connector or a new data file + scan step.

| # | Addition | What it shows | Why it matters | Data today → after launch | Effort |
|---|---|---|---|---|---|
| 1 | **My numbers band** (top of page, above trends) | 4–6 tiles: waitlist emails, TikTok followers, IG followers, posts this week, cash on hand. Big number, ▲/▼ vs last week, thin bar to the owner's goal | Every founder dashboard reviewed opens with the owner's own results. Right now the page can't tell the owner whether they're making progress | Saved rows typed weekly (one row per week) → Klaviyo list size, Shopify sales/orders replace tiles | S |
| 2 | **Launch readiness meter + countdown** | Ring "62% ready", days to the January drop, the next 3 unticked steps | Turns the README's "Do next" list into progress you can see. Fewer words than the Do cards | Saved rows (step, done yes/no, date) seeded from README → same | S |
| 3 | **Content scoreboard** | 7 dots per platform (filled = posted) vs target (TikTok 5/wk, IG 3–5/wk). Best post this week by views, with engagement rate | Posting consistency is the main lever before ads. Engagement by views is how Dash Social benchmarks TikTok | Saved rows per post (date, platform, views, likes, comments, shares, saves) → same; no Claude connector reads TikTok/IG | M |
| 4 | **Break-even / waitlist calculator** | Inputs: price, cost, launch conversion %. Output: "Need ~N emails to sell 89 hoodies" | Shows whether the waitlist is big enough for the first run. Uses break-even 89–221 units from CLAUDE.md | Page calc + facts.json → real conversion from first launch | S |
| 5 | **Margin by channel calculator** | Bars: site vs TikTok Shop vs Basics line. Profit per hoodie and % | Facts already say TikTok Shop is ~23% margin vs ~52% on the site. A bar shows it at a glance | facts.json + inputs → Shopify COGS/fees | S |
| 6 | **Cash & runway tile** | Cash, spend this month, months left, first-run budget used (round 1 ≈ $3,145) | First business. Running out of cash is the risk you can't undo | Saved rows (date, amount, category) → Shopify payouts | S |
| 7 | **Trend status labels** | Each sparkline gets a Rising / Steady / Peaked / Fading tag from the 13-week slope. Hollow dots still mean estimate | Exploding Topics-style labels cut reading. The data is already in topics.json | topics.json (page calc) → same | S |
| 8 | **Search demand log** | 5–8 owner terms (e.g. "heavyweight hoodie", "hemp hoodie", "goth gym", the brand name) with weekly Google Trends value and Rising/Breakout queries | Google says Breakout = >5,000% growth, often a new phrase. WGSN calls search an early signal | Weekly scan adds rows to a new `search.json` (Trends is free; Glimpse adds absolute volume, paid) → same + Shopify search terms | M |
| 9 | **Competitor price & drop watch** | Table, changes only: new drop, price change, discount, sold-out sizes; red/green chips | This is EDITED's core feature (price, discount, sell-out tracking), done by hand for 5–8 brands | Saved rows or scan → same | M |
| 10 | **Customer words board** | Tags with counts: "fit", "price", "too dark", "want XS", "plastic", "gift". Top 3 quotes | Sentiment is one of WGSN's 5 inputs. Size/fit drives about 53% of apparel returns (Coresight) | Saved rows from comments/DMs → Shopify contact/email replies, reviews | S |
| 11 | **Design scoreboard** | Top 10 designs by votes, saves or waitlist picks; later by units sold. Flags designs with ad risk H | Decides what to make first. Links the 219 sketches to demand | Saved rows (poll/story votes) → Shopify top products, PostHog product_viewed | M |
| 12 | **Post-launch block** (hidden until connected) | Sessions, conversion %, AOV, orders, top products, sell-through by size, issues (wrong/lost/damaged), chargebacks, email revenue, ad spend, MER/ROAS | Standard Shopify/Triple Whale set. Ready the day connectors arrive | Hidden → Shopify, PostHog, Klaviyo | L |
| 13 | **"What changed" strip** | 3 auto-sentences or chips: biggest move, anything over/under its goal, next date | Cuts reading. The owner sees changes, not everything | Page calc on all of the above | S |
| 14 | **Decision log** | Rows: signal → what I did → result 2 weeks later | Closes the loop. Shows which signals were worth acting on | Saved rows | S |

Not recommended now: paid trend tools (Exploding Topics Pro, Glimpse, Polar, Triple Whale). There's no sales data for them to work on yet, and the free sources cover pre-launch.

## Weekly numbers to log (8–10)

Log every Sunday, 2 minutes, as one saved row. The benchmarks are rough guides for brands in general. A brand-new account will start lower.

| # | Number | Phase | Benchmark (source quality) |
|---|---|---|---|
| 1 | **Waitlist / email list size** and new this week | Pre + post | Waitlist→buyer usually 5–20%; plain "notify me" lists can be 1–4% (vendor/SaaS data, weak for apparel). Klaviyo only gives an example for form signup rate ("1% vs peers' 3%") |
| 2 | **Followers** TikTok + IG, net new | Pre + post | No reliable benchmark for small accounts. Watch your own week-over-week trend |
| 3 | **Posts published** vs target | Pre + post | Plan: TikTok 5/wk, IG 3–5/wk (docs/intel) |
| 4 | **Engagement rate by views** (likes+comments+shares+saves ÷ views), median of the week's posts | Pre + post | Fashion on TikTok 2.4% (Dash Social 2026); all industries 3.4% on TikTok, IG 1.9% by views. By followers: TikTok 2.5%, IG 0.45% (Socialinsider). Always say which formula you used |
| 5 | **Site visitors and signup rate** (PostHog) | Pre + post | See #1 |
| 6 | **Cash on hand and months of runway** | Pre + post | Your own number; keep the first-run budget (≈$3.1k round 1) visible |
| 7 | **Conversion rate** (orders ÷ sessions) | Post | Apparel ~1–3%; top quartile ~3.1%; Shopify reports men's clothing ~0.8%, women's ~3.6% |
| 8 | **AOV and orders** | Post | AOV ≈ price × items per order. Fashion overall about £92 (IRP, May 2026). At $150 per hoodie, watch for items per order above 1 |
| 9 | **Sell-through by design and size** (sold ÷ made) | Post | 60–80% by end of season is a common apparel range; 80%+ is strong (SPS, RepSpark, vendor blogs) |
| 10 | **Problems**: wrong/lost/damaged claims, size complaints, chargebacks; plus **ad spend → CAC / MER** once ads start | Post | Apparel online returns ~24% (Coresight 2023), 53% of them for size/fit. With final sale, track complaints instead. Meta fashion median ROAS ~2.2× (vendor compilations); apparel CAC estimates run from $35–65 up to $200+ depending on method. Email: Clothing campaign placed-order rate 0.12%, flows 2.13%; all-industry click rate 1.69% (Klaviyo) |

## What big companies track, and the free version

| Big-company signal | Who does it | Free solo version |
|---|---|---|
| Search demand (WGSN "Search Index", "earlier than Shelf or Social") | WGSN | Google Trends weekly for a fixed term list; Rising/Breakout queries |
| Social listening (WGSN: 100k+ posts/month) | WGSN, Emplifi, Dash | TikTok Creative Center (Apparel filter), TikTok/Reddit search for owner terms, and the existing meme scan |
| Shelf: competitor price, discount, sell-outs, new arrivals | EDITED | Weekly visit to 5–8 rival sites. Log price, discount and sold-out sizes (#9) |
| Sentiment / surveys / reviews | WGSN surveys, brand CX teams | Comment/DM tags (#10); a 3-question poll in stories |
| Sell-through and replenishment | Every retailer | Shopify inventory after launch (#12) |
| Calendar/seasonality | Everyone | Already on the page (dates + hoodie demand) |

WGSN warns that social data "is easily fooled by heavy marketing spend". Prefer signals you can check two ways, e.g. a meme that also shows up in search.

## Design rules

1. **5-second test.** A first look should answer "am I on track this week?" in about 5 seconds. Put that number top-left, biggest (F-pattern reading; vendor guidance, not hard science).
2. **4–6 KPIs at the top**, supporting charts in the middle, detail collapsed at the bottom (Stephen Few: the most important information, at a glance; not a lookup report).
3. **Your numbers first, the world second.** Move memes and events below the owner's band.
4. **Every number has a comparison** (vs last week, vs goal), as Shopify and Klaviyo do. A number on its own needs reading.
5. **Show amounts with length and position** (bars, dots, sparklines). NN/g says these are read without effort. No pies, treemaps or gauges with many colors.
6. **Color means status only:** green = on track, red = act. Brand-fit stays one accent. Never use color as the only cue; add ▲▼ or a word.
7. **Label how real each number is:** "estimate" / "reported" / "from Shopify", plus a last-updated date on each block. A blank tile showing "—" beats a made-up number.
8. **Phone first.** One column, tiles 2 across, tap to expand, no tables in the top half.
9. **Words only as verbs.** Card text = one action ("Post the Wrapped grief recap Wed"). Detail goes behind a tap.
10. **Typing should take 2 minutes a week:** one weekly form row with fields prefilled from last week.

## Sources

- Shopify Help, Overview dashboard: https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/overview-dashboard ; Shopify Home: https://help.shopify.com/en/manual/shopify-admin/shopify-home
- Triple Whale, Summary pinning: https://kb.triplewhale.com/en/articles/5725275-track-kpis-with-the-summary-dashboard ; metrics library: https://kb.triplewhale.com/en/articles/6127778-summary-page-metrics-library
- Polar vs Lifetimely (vendor pages): https://useamp.com/products/analytics/lifetimely-vs-polar-analytics ; https://www.polaranalytics.com/alternatives/lifetimely ; https://apps.shopify.com/polar-analytics
- Klaviyo Home dashboard: https://help.klaviyo.com/hc/en-us/articles/9974064152347 ; benchmarks: https://www.klaviyo.com/marketing-resources/email-benchmarks-by-industry ; https://academy.klaviyo.com/en-us/quick-guides/compare-your-performance-with-benchmarks
- Exploding Topics statuses (Semrush KB): https://de.semrush.com/kb/1490-exploding-topics
- Glimpse (Chrome Web Store): https://chromewebstore.google.com/detail/glimpse-%E2%80%93-google-trends-s/ocmojhiloccgbpjnkeiooioedaklapap
- Google Trends related searches / Breakout: https://support.google.com/trends/answer/4355000
- TikTok Creative Center: https://ads.tiktok.com/help/article/creative-center ; https://ads.tiktok.com/help/article/how-to-use-trends
- Notion team dashboards: https://www.notion.com/blog/team-dashboard-to-measure-startup-performance
- Stephen Few definition: https://www.informationweek.com/government/dashboard-confusion-2 ; https://www.uxmatters.com/mt/archives/2007/04/book-review-information-dashboard-design.php
- NN/g, Dashboards and preattentive attributes: https://www.nngroup.com/articles/dashboards-preattentive/
- 5-second rule / top-left: https://ljkelly3141.github.io/bi-book/15.4-dashboard-design-principles.html ; https://www.aufaitux.com/blog/good-dashboard-design/
- Conversion benchmarks: https://www.size.ly/blog/fashion-ecommerce-benchmarks ; https://www.shopify.com/enterprise/blog/fashion-conversion-rate-optimization ; https://www.truefit.com/post/fashion-ecommerce-conversion-rate-benchmarks ; https://scandiweb.com/ecommerce-conversion-rate-calculator
- Social benchmarks: https://www.dashsocial.com/social-media-benchmarks/fashion-industry ; https://pages.dashsocial.com/hubfs/social-media-benchmark/2026/H1/all-industries.pdf ; https://www.socialinsider.io/social-media-benchmarks
- Returns: https://coresight.com/research/the-true-cost-of-apparel-returns/
- Waitlist conversion: https://www.lennysnewsletter.com/p/what-is-good-waitlist-conversion ; https://blog.getlaunchlist.com/blog/convert-waitlist-to-paying-customers
- Sell-through: https://www.spscommerce.com/community/articles/key-metrics-to-track-in-fashion-apparel-and-footwear ; https://www.repspark.com/blog/sell-through-is-the-most-important-metric-in-wholesale-heres-why ; https://www.aims360.com/fashion-business-resources/sell-through-rate-apparel-industry-erp-software-sellthrough-calculator
- CAC/ROAS (vendor/agency): https://foundrycro.com/blog/dtc-fashion-marketing-benchmarks-2026/ ; https://www.triplewhale.com/blog/facebook-ads-benchmarks ; https://eightx.co/blog/average-ecommerce-roas-by-vertical-2026
- WGSN methodology / search: https://www.wgsn.com/en/wgsn-methodology ; https://www.wgsn.com/en/what-we-do/ai-data ; https://wgsn.com/en/blogs/how-does-wgsn-use-search-data-predict-future-trends
- EDITED: https://en.wikipedia.org/wiki/EDITED_(company) ; https://edited.com/customer-story/how-puma-uses-edited-to-optimize-assortment-and-pricing-decisions/
