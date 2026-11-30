# Social trends, posting times, seasonality and trend tools (researched 2026-11-29)

For Bury Me Softly (working name). Companion to `docs/growth-playbook.md`, which covers the 90-day plan, platforms, seeding, KPIs and policy risk. This file doesn't repeat those. `docs/intel/connectors.md` covers how cloud scheduled tasks work.

**Research limits.** In this session, page fetches and direct requests were blocked: trends.google.com, ads.tiktok.com, google.com and nrf.com were all refused by the network. So everything below comes from **web search snippets**, not from opening the pages or charts. Most "trend" sources for Sep–Nov 2026 are vendor blogs (Virlo, New Engen, SocialPilot, Buffer, Accio, SaleHoo). They are leads, not measurements. "Est." means my estimate.

---

## TL;DR

- **Timing problem:** hoodie demand peaks Nov–Dec and sinks to a May–June low [S1][S2]; the playbook's week-8 drop lands late Jan–Feb, so pitch it as a **January-gym hoodie** and treat **Sep–Dec 2027** as the real hoodie season.
- **Spring/summer:** sell tees (graphic-tee searches peak Jul–Aug [S3]); announce fall hoodies in July and drop in September.
- **Starting post times** (viewer's local time): TikTok Tue–Thu 2–6 p.m. [T1] plus Sun ~9 a.m./Mon ~1 p.m. [T2]; Instagram Mon–Thu midday–early evening, weekends weakest [T3][T4].
- **Switch to your own data** after 2–4 weeks: TikTok Studio follower activity (~100+ followers) and IG "Most active times" beat any study average [T9][T10].
- **Frequency:** TikTok 5/week (Buffer: 2–5/week ≈ +17% views/post, 11+ ≈ +34%, vs 1/week [T5]); Instagram 3–5/week, native, not watermarked reposts [T6][F6]; steady beats bursts [T7].
- **Formats to test first:** photo carousels (design line-ups, "which would you wear") [F5][F6], packing-orders ASMR [F7], "one hero piece, many outfits" [F3], story-tease gym hooks [F4].
- **Hooks now:** #BicepHeart (from Oct 26, 2026) [F4], recurring Winter Arc (Oct 1 → New Year) [F10], goth mainstream via Pinterest "Vamp Romantic" and "goth-corp" [F8][F9]; Halloween content ends Oct 31.
- **Weather:** cold-weather apparel moves ~3–5% per degree [W2]; Planalytics expects a milder North / cooler South this El Niño winter [W4]; push hoodies before forecast cold snaps.
- **Free tools weekly:** Google Trends, TikTok Creative Center (hashtags only; songs chart reportedly gone [X1]), Tokchart, Pinterest Trends, your own analytics; skip Kalodata/FastMoss (~$50–150+/mo) until TikTok Shop sells.
- **Agents:** no API lets a brand watch TikTok/IG trends (Research API is non-commercial only [A2]; IG hashtag API is 30 tags/week + App Review [A4]); run a **weekly** web-search digest task, and don't scrape with your accounts.

---

## 1. What was popular Sep–Nov 2026

**What can be verified.** I found no authoritative, dated list of TikTok or IG trends for Sep–Nov 2026. Platform-wide lists come from vendors and disagree. Items below appeared in more than one source, or in a source with dates and counts; the rest are leads.

**Fashion formats.**
- Volume (posts measured Nov 8, 2026): "One hero piece, many outfits fast" (15 accounts, median 7× usual views) and "Hold the whole haul pile first" [F3]. Fall hauls, GRWM and jacket finds also trended [F1].
- Big non-niche moments: Kylie Jenner's Victoria's Secret walk recreated to JADE's "Angel of My Dreams"; the Piggyback Flip; "loading percentage" makeup transitions [F1][F2].

**Goth / alt.**
- Pinterest Predicts 2026 "**Vamp Romantic**" (goth "with a sweet twist"). Reported searches: dark romantic makeup +160%, gothic coffin nails +180%, vampire beauty +90%. Pinterest ties it to vampire films, *Wuthering Heights*/*Dracula* and *Wednesday* S2 [F8].
- Bustle: "**goth-corp**" (office basics + dark lace) is a fall 2026 look [F9]. An "emo revival, worn more grown-up" appears only in brand blogs (weak) [F12].

**Halloween** (over by Nov 1; plan none after Oct 31).
- NRF: record **$13.5B**; costumes $4.4B; 71% of shoppers bought costumes (n=7,889, Sept 1–9) [S6].
- Vampires, Wednesday/Morticia led costume forecasts; Lady Gaga's sped-up "**Bloody Mary**" is a returning sound; the "Ramalama costume walk" returned [F1][F13].

**Gym / fitness.**
- **#BicepHeart** (a heart made with the arms): started Oct 26, 2026, ~71,000 TikTok videos in a week [F4]. On-theme (heart, body, iron); post one by mid-December or skip it.
- Virlo, Oct 6 – Nov 16: 26.6% of fitness videos beat 2× their usual views; **story-tease hooks** had the best hit rate (28.4%) [F4]. New Engen (Nov 12): training heavier, real food, tracking, training together, "gymmaxxing/sleepmaxxing" [F4].
- "**Winter Arc**" (lock in Oct 1 → New Year) went viral in fall 2024 and recurs each fall; no 2026-dated coverage found [F10]. Fits the brand ("dread season, still training"); frame it as showing up, not weight loss (it draws body-pressure criticism [F10]).

**Dark humor.** No fall-2026 format documented. Recurring: "**You're so funny**" selfies with a bleak reason as overlay; "Once there was a way" trauma jokes; dark "Cat in the Hat" (Jul 2026) [F14]. Research describes Gen Z making "the pain itself the joke" [F14]: your lane, within the design line in `CLAUDE.md`.

**Small-business and format notes.**
- **#packingorders**: 9B+ views (undated), ASMR style, builds trust [F7]. One seller's 2,000-orders story is an anecdote.
- **Photo carousels**: TikTok Photo Mode takes 4–35 images; one vendor study (800+ accounts) gives fashion carousels 6.5% engagement vs 4.2% for video (single source) [F5]. On IG, carousels get far more saves; limit reportedly 20 slides [F6].
- IG **Trial Reels** show a Reel to non-followers first (public accounts, 1,000+ followers). IG reportedly penalises unoriginal reposts since April 2026 [F6]: post native versions, not watermarked TikToks.

**Sounds.** Creative Center's public **songs chart reportedly no longer exists** (redirects to hashtags; logged-out users see the top 3 hashtags per country) [X1]. Tokchart (daily) listed "Paper Moon Static" (Marnie Cusk) and "Halloween Party" (Zeca Zilocchi) in early November [F15]. As a business, use only **Commercial Music Library / "Approved for business use"** sounds [F15].

**Into winter (est., from section 3).** Nov–Dec: cozy/layering, gift-guide carousels, Cyber Week (Cyber Monday is **Nov 30, 2026**, forecast $15.1B online [S7]). Late Dec–Jan: year-recap and nostalgia formats ("2026 is the new 2016" was huge in Jan 2026 [F11]), then "new year, same dread" gym content as sign-ups spike (Jan ≈ 12% of the year's, IHRSA via Glofox [S8]).

---

## 2. Best days and times, and how often

All times are in the **viewer's local time**. Studies differ in method (total interactions vs engagement rate) and in date range, which is why they disagree.

| Study | TikTok | Instagram |
|---|---|---|
| **Sprout Social** (2B engagements, Nov 27, 2025 – Feb 27, 2026) [T1][T3] | Tue–Thu, 2–6 p.m. Weekends weak, especially Sunday. | Mon 2–4 p.m., Tue 1–7 p.m., Wed noon–9 p.m., Thu noon–2 p.m. Reels follow the same windows. Weekends lowest. Avoid 3–7 a.m. |
| **Buffer** (7.1M TikTok posts; 9.6M IG posts, 2024–2025) [T2][T4] | Sun 9 a.m., Mon 1 p.m., Sat 3–5 p.m. | Thu 9 a.m., Wed noon, Wed 6 p.m. |
| **Hootsuite** (labelled 2025 data) [T8][T4] | Mon 5 p.m., Wed 4–6 p.m., Thu 7–9 a.m., Fri 4–6 p.m. | Monday 3–9 p.m. Avoid after 10 p.m. |
| **Later** (6M+ IG feed posts, 2024) [T4] | — | 5 a.m. for feed posts, Monday the strongest day. Midnight for Reels. |
| **Metricool** (2M+ TikTok posts) [T9] | 6–8 p.m. | — |

**Where they agree:**
- Monday is good on TikTok [T1][T2].
- Midweek daytime is good on Instagram.
- Weekends are weak on Instagram.

For the 18–34 audience (core buyers 22–34; see verification.md), early evening after school or work is a sensible first test (est.).

**Your own analytics beat these averages.**
- **TikTok Studio → Analytics → Followers → Follower activity** shows hours and days. It needs about 100+ followers, and some accounts under 1,000 see "Most active times" under Viewers instead [T10].
- **Instagram Insights → Total followers → Most active times** shows the same for IG. The API stops returning `online_followers` data under 100 followers and keeps only 30 days [A5].
- After 2–4 weeks of steady posting, move to your own peak hours [T9]. TikTok shows videos for days, so timing matters less there than consistency [T1].

**How often to post:**
- **TikTok.** Buffer (11M+ posts) found ~+17% views per post at 2–5 posts/week and ~+34% at 11+/week, compared with one a week. The gain comes from more chances at a hit, because median views stay around 500 [T5].
- **Instagram.** Buffer (2.1M posts, 102K accounts) found posting more often goes with faster follower growth. Its sweet spot is 3–5 posts/week [T6].
- **Consistency.** Over 26 weeks, steady posters beat bursty ones, and the returns flatten at high volume [T7].
- **Advice.** The playbook's "daily TikTok" is the upper end. **5/week TikTok + 3–4/week native IG (1–2 carousels) + daily Stories during drop weeks** is a pace one person can keep (est.). Batch-film it on one day.

---

## 3. Seasonality and weather

**Search patterns** (indexed Google Trends summaries from Accio/SaleHoo, not unit sales; I could not open Google Trends here):

| Term | Peak | Low | Source |
|---|---|---|---|
| Hoodies / sweatshirts (oversized, graphic, zip) | Nov–Dec | May–June | [S1][S2] |
| Google "cozy" searches | December | — | [S4] |
| Graphic tees | Jul–Aug | Nov–Jan | [S3] |
| Activewear / gym clothes | January (+ October), dip in December | — | [S5] |
| "Goth clothes", "gym hoodie" | no data found; check Google Trends yourself | — | — |

**Retail.** US clothing store sales peak every December (Census via Statista) [S2]. Adobe forecasts holiday 2026 online apparel at **$51.3B (+4.7%)**, with the deepest apparel discounts on Black Friday [S7]. NRF back-to-school 2026: record $43.3B K-12, clothing $12.5B, 62% had started by early July (Deloitte expects flat) [S9]. Fitness searches show a smaller September peak [S5].

**Weather.**
- A December cold snap in the East added an est. **$309M** to outerwear sales; a warm Dec 2015 cut outerwear 36–41% in New York/Boston and forced fleece markdowns (Planalytics) [W1].
- Cold-weather apparel moves about **3–5% per degree** (Weather Trends International) [W2]. Regions differ: in Sep 2025 fleece got +8% from weather in the Southeast but −3% in the Northeast [W3].
- Winter 2026–27 (forecast): cold-weather demand strongest **Rockies → West Coast**; El Niño means a **milder North** and a **cooler, wetter South** [W4]. Watch the 7-day forecast in your top-buyer states and post/email hoodies before the first cold weekend (est.).

**12-month calendar** (assumes drop 1 in Jan–Feb 2027 per the playbook; "push" = content and email, not discounts):

| Month | Context | Launch / push |
|---|---|---|
| **Dec 2026** | Hoodie peak; you have no stock | Making-of, waitlist, Bicep Heart / Winter Arc clips, vote carousel of 6 designs |
| **Jan 2027** | Hoodies falling; gym sign-ups and activewear peak [S5][S8] | **Drop 1, gym-first** ("cold 5 a.m. gym" heavy fleece); preorders |
| **Feb** | Falling; Valentine's | Anti-Valentine/grief carousel; ship; collect fit photos |
| **Mar** | Transition | Sample tees in light colors (oatmeal, sand, dusty rose, heather) |
| **Apr** | Low | **Tee drop** (type-only, ad-safe); open TikTok Shop |
| **May** | Hoodie low [S2] | Tees, socks, caps; grow the email list |
| **Jun** | Tees rising | Tee drop 2; "survived school" graduation angle (est.) |
| **Jul** | Tee peak [S3]; back-to-school starts [S9] | **Announce fall hoodies**; start sewing fall stock |
| **Aug** | Back-to-school | Fall teaser; hoodie preorders; sweatpants sets |
| **Sep** | Hoodies climbing; first cool snaps | **Main hoodie drop (fall 2027)**; cold-snap emails; Winter Arc countdown |
| **Oct** | Halloween; goth in season | Darkest feed-safe designs (graves, coffins, moths); stop Halloween content Oct 31; beanies |
| **Nov** | Hoodie peak; Black Friday Nov 26, 2027 | Early-Nov restock; BFCM = sets or free-shipping threshold, not deep discounts (keeps >50% margin) |

---

## 4. Trend tools: free tiers, exports, agent readability

| Tool | Shows | Cost | Login | Agent-readable? |
|---|---|---|---|---|
| **Google Trends** | Search interest by term, region; "Trending now" | Free [X3] | No | Official **Trends API is alpha, approved testers only** (apply at developers.google.com/search/apis/trends) [A1]; CSV download on the page; unofficial pytrends breaks/rate-limits (est.) |
| **TikTok Creative Center** | Top Ads, hashtags (27 countries), videos; "business use" filter | Free | Logged out: top 3 hashtags; free TikTok for Business login: more [X1] | No public API; third-party scrapers (Apify) [X1]; songs chart reportedly removed |
| **TikTok Studio** | Your views, follower activity by hour | Free | Yes | Display API covers your own profile/videos via OAuth (est.) |
| **TikTok Shop Seller Center** | Your shop sales, affiliates | Free with a shop | Yes | Seller API for your own data (not researched) |
| **Instagram Insights / Business Suite** | Reach, views, most active times | Free (Professional account) | Yes | Graph API for your own account (`views` replaced `impressions` Apr 2025) [A5]; post CSV export, follower-time data may not export [X6] |
| **Pinterest Trends** | Rising searches by region/age; Predicts | Free | Account for most features [X4] | Export button (one guide; unverified) [X4] |
| **Exploding Topics** | Rising topics | Free tier + newsletter; Pro from $39/mo [X5] | Some | Paid API |
| **Glimpse** | Google Trends with absolute volumes | Free extension, 10 lookups/mo; Pro ~$99/mo (prices conflict) [X5] | Yes | Paid API |
| **Tokchart** | Daily growing TikTok sounds | Free | No | Public page (check terms) [F15] |
| **Buffer** | Scheduling + basic analytics | Free: 3 channels, 10 queued posts each; TikTok needs a Business profile [X7] | Yes | — |
| **Metricool** | Scheduling, analytics, competitors | Free: 1 brand, ~20 posts/mo, 30 days history (sources conflict) [X8] | Yes | — |
| **Later** | Scheduling, IG analytics | No free plan per a competitor's page; verify [X8] | Yes | CSV export [X6] |
| **Kalodata / FastMoss** | TikTok Shop product and creator sales estimates | Kalodata ~$50–110/mo; FastMoss $29–599/mo (conflicting); 7-day trials, no free plan [X2] | Yes | No |

Shoplus and Trendpop were not verified. **Order of use (est.):** now Google Trends, Creative Center, Pinterest Trends and your own analytics; at launch Buffer or Metricool free; one month of Kalodata/FastMoss only after TikTok Shop has sales.

---

## 5. Can an agent scan Instagram and TikTok daily?

**Honest answer: not directly, and not within platform rules.**

- **TikTok.** The **Research API** requires independence from commercial interests and per-project approval [A2]; a brand doesn't qualify. The Commercial Content (ad library) API is reported as researcher-only too [A2]. **Display API / Login Kit** reads only your own profile and videos. **Content Posting API** posts stay **private until TikTok audits the app**, max 5 posters/day unaudited [A3]. None returns "what's trending."
- **Instagram.** The **Graph API** needs a Business/Creator account, a Meta app and **App Review** for Public Content Access. Hashtag search is capped at **30 unique hashtags per rolling 7 days**; top-media ranking changes Feb 16, 2027 [A4]. `online_followers` returns only 30 days and nothing under 100 followers [A5]. Good for your own insights and a small hashtag watchlist, not discovery.
- **Scraping.** *Meta v. Bright Data* (N.D. Cal., Jan 2024) held Meta's terms didn't bar **logged-out** scraping of public data; Meta dropped the case. It is a district ruling some lawyers call an outlier [A6]. **Logged-in** scraping breaks terms you agreed to and risks your brand account. Don't scrape with your accounts; paid scrapers shift the risk, not remove it.

**Practical setup** (cloud scheduled tasks, see `docs/intel/connectors.md`):
1. **Weekly trend digest** (Monday; daily is mostly noise and uses plan usage). Inputs: fixed web searches ("TikTok trends this week fashion", "gym TikTok trend", "goth fashion", "dark humor meme", "Creative Center hashtags apparel"), Google Trends and Tokchart pages, NRF/Planalytics/Adobe news. Output `docs/intel/trends-YYYY-WW.md`: 5 trends (source, date, verified/lead), 3 caption or format ideas checked against the design line, a 7-day cold-snap note for the Midwest/Southeast, and next week's posting slots. **The network must first allow trends.google.com, ads.tiktok.com, tokchart.com and nrf.com** (all blocked in this session); otherwise it reads search snippets only.
2. **Weekly owner check (you, 10 min).** TikTok Studio follower activity, IG most active times, top 3 Creative Center hashtags under Apparel. Paste 3 numbers (median views, best hour, top post) into the digest.
3. **Later.** Connect the IG Graph API for your own account so a task pulls weekly views; apply for the Google Trends API alpha now (free, slow) [A1].
4. **Never automate posting or commenting** without your approval; TikTok's audit rule makes it impractical anyway [A3].

---

## Sources

All found via web search on 2026-11-29. Pages were not opened (fetches blocked), so content comes from search snippets.

**Trends / formats**
- [F1] New Engen, TikTok trends Nov 2026: https://newengen.com/insights/tiktok-trends/ ; Trendudz fashion 2026-11-01: https://trendudz.com/trends/fashion/2026-11-01 ; Anijam: https://www.anijam.ai/blog/tiktok-trends/
- [F2] Virlo, TikTok trends Nov 2026: https://virlo.ai/trends/2026-11
- [F3] Volume, fashion formats Nov 2026: https://tryvolume.app/working/fashion
- [F4] BoxLife, #BicepHeart: https://boxlifemagazine.com/bicep-heart-trend-tiktok-viral/ ; Virlo fitness: https://virlo.ai/tiktok-ideas/fitness , https://virlo.ai/data/hashtags/fitness ; New Engen fitness: https://newengen.com/insights/social-media-fitness-trends/
- [F5] TikTok carousels: https://ttcalculator.net/learn/tiktok-photo-carousel-engagement/ ; https://www.shopify.com/ie/blog/how-to-make-a-slideshow-on-tiktok ; https://stackinfluence.com/blog/tiktoks-photo-post-comeback
- [F6] Instagram 2026: https://www.socialmediatoday.com/press-release/20260615-metricools-2026-instagram-study-reveals-reels-and-carousels-are-reshaping-1/ ; https://metricool.com/instagram-trends/ ; https://posteverywhere.ai/blog/instagram-trends-2026 ; https://techcrunch.com/2024/05/31/instagram-tests-trial-reels-that-dont-display-to-a-creators-followers
- [F7] Packing videos: https://www.ladn.eu/nouveaux-usages/ces-videos-tiktok-qui-savent-emballer-les-clients/ ; https://seamanpaper.com/blog/packing-videos-the-new-unboxing
- [F8] Pinterest Predicts 2026: https://newsroom.pinterest.com/en-gb/news/pinterest-predicts-nonconformity-self-preservation-and-escapism-drive-21-trends-for-2026/ ; https://www.campaignasia.com/article/pinterest-predicts-the-biggest-gen-z-trends-of-2026/506572
- [F9] Bustle, goth-corp: https://www.bustle.com/style/goth-corp-fall-2026-trend
- [F10] Winter Arc: https://www.hercampus.com/life/what-is-winter-arc-tiktok-trend-explained/ ; https://dailydot.com/winter-arc-meme ; https://www.dazeddigital.com/beauty/article/64982/1/winter-arc-dialogue-brings-summer-body-pressures-into-cooler-temperatures
- [F11] "2026 is the new 2016": https://www.nbcnews.com/pop-culture/pop-culture-news/2016-nostalgia-internet-instagram-celebrities-influencers-rcna254493
- [F12] Emo/goth 2026 (brand blogs): https://fuga-studios.com/en/blogs/journal/emo-fashion-guide ; https://www.midnighthour.com/blogs/resources/alternative-fashion-trends-statistics-2026
- [F13] Halloween 2026: https://newengen.com/insights/halloween-tiktok-reels-trends/ ; https://www.yahoo.com/lifestyle/articles/halloween-costumes-see-everywhere-2026-165005743.html
- [F14] Dark humor: https://dailydot.com/memes/youre-so-funny-meme/ ; https://www.inkl.com/news/tiktok-a-coping-mechanism-for-gen-z-trauma-with-dark-memes-is-the-new-normal ; https://trending.knowyourmeme.com/editorials/guides/what-is-the-cat-in-the-hat-trend-on-tiktok-the-dark-and-disturbing-cat-in-the-hat-memes-explained ; https://ijoc.org/index.php/ijoc/article/download/24885/5103/103128
- [F15] Sounds: https://buffer.com/resources/trending-songs-tiktok/ ; https://www.socialpilot.co/blog/tiktok-trends ; https://tokchart.com/growing

**Timing / frequency**
- [T1] Sprout Social TikTok: https://sproutsocial.com/insights/best-times-to-post-on-tiktok/
- [T2] Buffer TikTok (7M posts): https://buffer.com/library/best-time-to-post-on-tiktok/
- [T3] Sprout Social Instagram (Mar 2026): https://sproutsocial.com/insights/best-times-to-post-on-instagram/
- [T4] Buffer Instagram (9.6M posts): https://buffer.com/library/best-time-to-post-on-instagram ; Hootsuite: https://blog.hootsuite.com/best-time-to-post-on-instagram ; Later via https://www.shopify.com/ca/blog/time-post-instagram
- [T5] Buffer, TikTok frequency: https://buffer.com/resources/how-often-should-you-post-on-tiktok/ ; https://buffer.com/resources/social-media-marketing-statistics/
- [T6] Buffer, Instagram frequency: https://buffer.com/resources/how-often-to-post-on-instagram/
- [T7] Buffer creator playbook: https://buffer.com/resources/creator-growth-playbook/
- [T8] Hootsuite TikTok: https://blog.hootsuite.com/best-time-to-post-on-tiktok
- [T9] Metricool TikTok: https://metricool.com/best-time-post-tiktok/ ; https://metricool.com/best-time-to-post-social-networks/
- [T10] TikTok follower activity: https://www.shopify.com/blog/best-time-to-post-on-tikok ; https://www.socialmediaexaminer.com/how-to-use-tiktok-analytics-for-business/

**Seasonality / retail / weather**
- [S1] Accio hoodie trend summaries: https://www.accio.com/business/hoodie-trend ; https://www.accio.com/business/hot-trend-hoodies
- [S2] SaleHoo: https://salehoo.com/trends/sweatshirt ; https://www.salehoo.com/trends/hooded-sweatshirt ; Shulex: https://www.shulex.com/fr/blog/fashion-hoodies-sweatshirts-market-eports ; Statista (Census): https://statista.com/statistics/289783/us-retail-apparel-store-sales-on-a-monthly-basis
- [S3] SaleHoo graphic tees: https://www.salehoo.com/trends/graphic-t-shirt ; Accio: https://www.accio.com/business/graphic_tshirt_trends
- [S4] Google, cozy season: https://blog.google/products/search/search-interest-trends-history-winter-cozy/
- [S5] Activewear: https://www.accio.com/business/activewear_trends ; Lyst 2020: https://www.lyst.co.uk/data/activewear-2020-fitness-fashion/ ; Pi Datametrics: https://pi-datametrics.com/?p=24628
- [S6] NRF Halloween 2026: https://nrf.com/media-center/press-releases/nrf-halloween-survey-shows-consumer-spending-expected-to-reach-13-5-billion ; https://fashionunited.com/news/retail/costumes-stay-halloweens-biggest-category-as-us-spending-holds-at-13-5-billion-dollars/2026092474824
- [S7] Adobe holiday 2026 forecast: https://news.adobe.com/news/2026/09/adobe-us-holiday-shopping-season-to-hit-record ; https://business.adobe.com/assets/resources/holiday-shopping-report/2026/pdf/2026-adobe-digital-insights-holiday-forecast.pdf ; https://fashionunited.com/news/retail/us-online-apparel-sales-to-reach-51-3-billion-dollars-this-holiday-season-adobe-forecasts/2026092874878
- [S8] January gym sign-ups: https://www.glofox.com/blog/6-new-years-resolution-gym-statistics-you-need-to-know/ ; https://secondmeasure.com/?p=364
- [S9] NRF back-to-school 2026: https://nrf.com/media-center/press-releases/majority-of-back-to-school-shoppers-get-a-head-start-on-the-season ; https://www.retaildive.com/news/back-to-school-record-high-forecast-nrf/825458/ ; https://rsmus.com/insights/economics/back-school-outlook-record-surface-k-shaped-underneath.html
- [W1] Planalytics / Retail Dive: https://www.planalytics.com/?p=4634 ; https://www.retaildive.com/news/report-december-brings-weather-driven-apparel-sales-lift/432075 ; https://qz.com/574378/the-unusually-warm-weather-is-making-a-serious-mess-for-clothing-retailers
- [W2] Weather Trends International via The Robin Report: https://therobinreport.com/never-underestimate-the-power-of-weather/
- [W3] Planalytics, Sept 2025: https://www.planalytics.com/retail-weatherspend-september-2025/
- [W4] Planalytics/NRF, Holiday 2026 + El Niño: https://www.planalytics.com/unwrapping-the-impacts-of-weather-on-holiday-2026-shopping/ ; https://www.planalytics.com/el-nino-is-coming-what-this-can-mean-for-your-business/

**Tools / APIs / legal**
- [X1] Creative Center changes: https://novoads.ai/en/blog/tiktok-creative-center ; https://dev.to/meng_xipeng_139608bde0640/tiktok-creative-center-trends-changed-how-to-get-this-weeks-trending-tiktoks-with-transcripts-3ell ; https://www.gomarble.ai/library/guides/tiktok-creative-center/ ; https://apify.com/symphonic_mullite/tiktok-creative-center-trends
- [X2] Kalodata / FastMoss: https://www.hubfluence.io/blog/kalodata-vs-fastmoss ; https://www.capterra.com/p/10013207/Kalodata/ ; https://www.capterra.com/p/10039198/FastMoss/
- [X3] Google Trends free: https://explodingtopics.com/blog/google-trends-supercharged-alternatives
- [X4] Pinterest Trends: https://help.pinterest.com/en/business/article/pinterest-trends ; https://async.com/blog/pinterest-trends-ecommerce
- [X5] Exploding Topics / Glimpse: https://explodingtopics.com/blog/exploding-topics-pro-vs-free ; https://outlierkit.com/resources/glimpse-pricing/ ; https://makerstack.co/reviews/glimpse-review/
- [X6] IG export: https://blog.coupler.io/how-to-export-data-from-instagram-insights/ ; https://www.planoly.com/blog/analyze-web-dashboard.md ; https://help.later.com/hc/en-us/articles/360043246313
- [X7] Buffer pricing: https://buffer.com/pricing
- [X8] Metricool: https://help.metricool.com/en/article/main-differences-between-free-and-premium-plans-1udj06m/ ; https://metricool.com/metricool-vs-later/
- [A1] Google Trends API alpha: https://developers.google.com/search/blog/2025/07/trends-api ; https://developers.google.com/search/apis/trends ; https://www.searchenginejournal.com/google-trends-api-alpha-mueller-confirms-small-pilot-group/554078/
- [A2] TikTok Research API: https://developers.tiktok.com/products/research-api ; https://developers.tiktok.com/doc/research-api-faq ; Commercial Content API: https://dev.to/odeeb/the-tiktok-ad-library-api-a-developers-honest-guide-to-the-dsa-commercial-content-library-5446
- [A3] TikTok Content Posting API: https://developers.tiktok.com/doc/content-posting-api-get-started ; https://developers.tiktok.com/docs/en/content-sharing-guidelines
- [A4] Instagram hashtag search: https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search
- [A5] Instagram insights metrics: https://developers.facebook.com/docs/instagram-platform/api-reference/instagram-user/insights ; https://developers.facebook.com/docs/instagram-platform/changelog
- [A6] Meta v. Bright Data: https://techcrunch.com/2024/01/24/court-rules-in-favor-of-a-web-scraper-bright-data-which-meta-had-used-and-then-sued ; https://techcrunch.com/2024/02/26/meta-drops-lawsuit-against-web-scraping-firm-bright-data-that-sold-millions-of-instagram-records/ ; https://www.jdsupra.com/legalnews/major-decision-affects-law-of-scraping-1470808/
