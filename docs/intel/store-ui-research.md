# Store UI research: making the shop feel alive (2026-11-30)

Scope: ideas that keep the current design and layout (Darkroom smoke, spinning hoodie cards, 3-D ring hero, filter bar, product pop-up) and add life. Not legal advice. Vendor numbers are marked "vendor" and usually overstate the effect. Effort is for plain JS/CSS in the existing `app.js` / `style.css` / `index.html` / `config.js`, with no new files.

## TL;DR

- The "boring" feeling is probably not the visuals. The page moves a lot already (smoke, ring, spins). What it lacks is **response and voice**: clicks get little feedback, and the copy is generic shop text, not the dark-humor voice of the hoodies. NN/g's view is that motion helps most as short feedback on an action, not as decoration.
- The best value is small, cheap work: brand-voice microcopy, a visible "added" animation with a count bump, a ticker that states real facts, search suggestions as you type, and a "dig one up" random-design button. All are size S except search (M).
- Search: Baymard says about 80% of e-commerce sites have autocomplete but only 19% get the details right. With 191 products, suggestions with thumbnails are worth building.
- Sizing gives the strongest conversion evidence, but most of it comes from vendors (Fit Analytics/True Fit: about +1% to +30% conversion, small drops in returns; one independent study found little effect on returns). A 3-question fit finder only works once real SIZE_CHART numbers exist.
- Product video and customer photos show the biggest reported lifts (vendor numbers: video +21% median on apparel product pages; customer photos 20–200%, inflated by selection bias). The store has neither yet. Real photos and a 5–10 s turntable clip are still the biggest upgrade.
- Hard limits: no fake countdowns, no "X people viewing" and no fake stock counts (FTC 2022 dark-patterns report). No made-up reviews or testimonials (FTC rule 16 CFR 465 has been in force since Oct 21 2024, with civil penalties). Any motion that runs longer than 5 s needs a pause (WCAG 2.2.2). New motion should respect `prefers-reduced-motion` (WCAG 2.3.3).
- Skip: AR try-on, custom cursors, sound, haptics as a core feature (iOS Safari still has no `navigator.vibrate`), infinite scroll, more pop-ups.
- Modern CSS now helps: scroll-driven animations became Baseline in Oct 2026 (Chrome, Safari 26, Firefox 159). Scroll reveals can therefore be pure CSS that degrades to "just visible". View Transitions (same-document) are Baseline too, so the grid could animate when filters change.

## What the research says

**Baymard (2025–2026).** In the 2026 update, up to 62% of sites have product pages rated "mediocre" or worse. In product lists, 80% have serious issues (2025). Visual products like apparel can load in bigger batches. Quick views help visually driven products (the pop-up already covers this). Cross-sells without thumbnails get ignored, and 68% of desktop sites give too little information on cross-sells. Earlier intel from this project: 82% of apparel sites give too little sizing information, and 48% of shoppers read reviews mainly for fit. For homepage carousels, 46% have usability problems, and a static alternative tests as well.

**NN/g.** Microinteractions are trigger-and-feedback pairs. Animation should confirm that the system registered an action, and it should be short and subtle when it happens often. Auto-forwarding carousels annoy users, get ignored as if they were ads, and reduce visibility. This store's ring auto-rotates, has a pause button, and does not hold content that is only found there. Keep it that way: every ring item also appears in the grid.

**Shopify Horizon (Summer '25; Winter '26 "performance and UX" updates).** The platform focus is on modular theme blocks and AI-generated sections, not new storefront gimmicks. Horizon presets lean on large imagery, editorial sections and quick add. Treat this as a check that the current layout is in line with the market, not a reason to redesign.

**Streetwear sites (articles only, live sites not fetched).** The patterns are drop-centered homepages (Kith), editorial or magazine framing (HBX), minimal dark palettes, mobile-first builds, and curation over volume. Drop urgency is common, but it only stays legal when the date and the limits are real.

**Open-source storefronts (GitHub).** `gh api search/repositories` worked. Reading the READMEs was refused (this session has no GitHub access to those repos), so the feature notes below come from vendor and docs pages.

| Repo | Stars | Notable features (ideas only) |
|---|---|---|
| vercel/commerce | 14.3k | Optimistic cart: the UI updates before the server confirms, with shared cart state. Now Shopify-only. |
| vuestorefront/vue-storefront (Alokai) | 11.0k | Composable front end. Storefront-UI component kit (2.8k) with an accessible product card and gallery patterns. |
| bagisto/nextjs-commerce | 6.5k | Headless storefront. |
| yournextstore/yournextstore | 5.6k | Stripe-based, "AI-native" store. |
| sadmann7/skateshop | 5.4k | Niche (skate) demo store. Shows a small subculture shop can carry a strong single voice. |
| Shopify/hydrogen | 2.2k | Cart with optimistic updates, a pending state, and errors scoped to the line that failed. |
| saleor/storefront | 1.7k | Next.js App Router plus GraphQL reference store. |
| itswadesh/svelte-commerce | 1.8k | One front end for 26 backends. |

What carries over to a static site: **instant optimistic feedback**, so the list updates at once with a visible confirmation, and **errors shown next to the item that caused them**. No code was copied.

## Ranked features

Effort: S = under a day, M = 1–3 days, L = more than a week or needs outside assets. Risk covers accessibility (a11y), FTC, and fit with the brand.

| # | Feature | Why it helps here | Evidence | Effort | Risk |
|---|---|---|---|---|---|
| 1 | Brand-voice microcopy (empty states, no-results, add confirmation, 404, footer, loading) | The cheapest way to make the site feel like this brand, not a template | No conversion study found. This is judgment, plus NN/g on the value of feedback text | S | Low. Stay inside the design line: no wish-to-die lines |
| 2 | "Added" feedback: thumbnail flies to the list icon, count bumps, toast with Undo, `aria-live` | Right now the main action has weak feedback | NN/g feedback animation. Optimistic carts in vercel/commerce and Hydrogen | S | Low if the animation is under 400 ms and skipped under reduced motion |
| 3 | Announcement ticker with real facts (ship window, free shipping at $200+, preorder status, 988 line) | Movement plus information at the top. Streetwear standard | Common pattern. No reliable lift data | S | WCAG 2.2.2: a scrolling ticker over 5 s needs pause. Use a static fade rotation, or a marquee with pause, and keep it static under reduced motion |
| 4 | Search-as-you-type with thumbnails, design numbers, and "did you mean" | 191 items. Search already has aliases and tags | Baymard: about 80% of sites have it, 19% get it right. Keep to 8 suggestions or fewer on mobile | M | Low. Needs a combobox pattern (arrow keys, Esc, `aria-activedescendant`) |
| 5 | "Dig one up" random-design button (shovel icon, opens a random hoodie pop-up) | Turns 107 designs into discovery and fits the theme | Engagement idea only. No conversion data | S | Low |
| 6 | Scroll reveals on grid cards and section titles (CSS `animation-timeline: view()`) | Adds life to a long, static grid | Baseline since Oct 2026. Aesthetic only | S | Must work with no animation at all. Turn off under reduced motion. Never hide content until JS runs |
| 7 | Animated filter changes (same-document View Transitions) | Filters feel reactive instead of jumping | Baseline. Aesthetic | S | Reduced motion: skip the transition |
| 8 | Shareable saved list (`#saved=12,44,1005` link plus `navigator.share` on phones) | December gifting. Saved hearts already exist | Wishlist sharing is common. No lift data | S | Low. Ids only, no personal data |
| 9 | Fit finder (height, weight, preferred fit → size, with a "why") | Fit is the top apparel question, and sales are final | Vendor: Armedangels +29.9% conversion, The Iconic +1%. Independent: small or no effect on returns | M | Blocked until SIZE_CHART numbers are real. Phrase as "suggested", not a promise |
| 10 | Honest drop countdown (config date, disappears when it passes, never resets) | Gives preorders a reason to act now | Common in drop sites | S | **FTC**: fake or resetting timers are a named dark pattern. Only use a real deadline |
| 11 | Product video or 24–36 frame turntable | The biggest jump in believability | Vendor: +21% median on apparel pages (Idukki, 500 pages) | L (needs real hoodies) | Video weight hurts speed. No autoplay sound. Needs captions or a text equivalent |
| 12 | Customer photo wall (tagged posts) | Social proof for a new brand | Vendor: 20–200% for people who interact (selection bias) | L (needs customers) | **FTC 16 CFR 465**: only real customers, disclose any free product |
| 13 | "Complete the look" | Already built (Get the set, Buy it with, Also in this design) | Baymard: shoppers look for supplementary items. Vendor: top recommendation type | none | Keep thumbnails and prices visible (Baymard 68% finding) |
| 14 | Hover or long-press caption reveal on cards (caption text slides up) | Captions are the product. Today only the art is visible | Aesthetic | S | Must also work by focus and tap |
| 15 | Haptic tick on add (Android `navigator.vibrate(10)`) | A small touch on phones | iOS Safari has no Vibration API. Workarounds rely on a hidden-switch trick | S | Optional only. Off under reduced motion |
| 16 | Sound effects | Brand texture | No evidence. Users dislike unexpected sound | S | Autoplay policies. Must be opt-in. Skip |
| 17 | Custom cursor or cursor trail | Awwwards look | No evidence for shops | S | Hurts touch and low-vision users, and adds motion. Skip |
| 18 | AR or virtual try-on | Novelty | Mostly vendor claims | L | Needs 3-D garment models. Skip |

## Top 8 for this site

1. **Rewrite microcopy in the brand voice.** Examples: "Your list is empty. So is everything, eventually." / "Nothing found. Try 'skull', 'grave' or a design number." / toast "Bagged. 1 hoodie on the list." Keep a short pool of variants in `app.js`. This answers "boring" more directly than any animation.
2. **Better "add" feedback.** A short fly-to-list animation, the count pulses, and a toast with Undo announced through `aria-live`. Skip the motion under reduced motion. Optionally add `navigator.vibrate(10)` on Android.
3. **Ticker with real facts.** Content: ship window, free shipping on $200+, "Preorders open", "988 call or text". It should be a slow fade between lines, a pause button sized like the ring's, and static text under reduced motion. No fake stock or "viewers".
4. **Search-as-you-type.** Show 6–8 thumbnail suggestions from the existing `searchWords` and alias data, with arrow-key and Esc support. If nothing matches, show the existing suggestion chips.
5. **"Dig one up" button** in the filter row or hero. It opens a random design's pop-up, never the same one twice in a row, and logs a `random_opened` event in analytics.
6. **Motion that reacts to the user.** Cards rise and fade in as they scroll into view (pure CSS, Baseline) and View Transitions run on filter changes, both turned off under reduced motion. This gives "alive" without adding more ambient motion. The smoke and ring already supply that.
7. **Shareable saved list.** "Share my list" in the Saved tab builds a `#saved=` link and uses `navigator.share` on phones, with clipboard as the fallback. Opening a shared link shows those items under "Shared with you" without overwriting the visitor's own saves.
8. **Fit finder, once the size chart is filled.** Three questions, a suggested size, and "between sizes? size up for the boxy fit", saved through the existing `last-size` memory. Until then, build only the Size guide improvements.

Also keep **#10 (honest countdown)** ready behind a config date for the first real preorder window, and plan **#11 (turntable/video)** for when sample hoodies arrive.

## Skip these

- Fake urgency of any kind: resetting timers, "only 2 left" without real stock data, "12 people viewing" (FTC dark-patterns report).
- Made-up, AI-written or staff reviews and testimonials, and placeholder star ratings (FTC 16 CFR 465 has civil penalties per violation).
- More ambient motion (particles, parallax layers, cursor trails). The page already has smoke plus the ring. More motion adds vestibular risk (WCAG 2.3.3) and slows phones.
- Sound, custom cursors, AR try-on, 3-D garment viewers before real photos exist.
- Infinite scroll (Baymard prefers "load more", and the owner declined that too), exit-intent pop-ups (the drop card already covers sign-up), and a second auto-rotating carousel (NN/g, Baymard).
- Haptics as a selling point (no iOS support).

## Sources

- Baymard, product page UX: https://baymard.com/research-articles/current-state-ecommerce-product-page-ux
- Baymard, autocomplete design: https://baymard.com/research-articles/autocomplete-design
- Baymard, product lists and filtering: https://baymard.com/research-articles/current-state-product-list-and-filtering ; items loaded by default: https://baymard.com/research-articles/number-of-items-loaded-by-default
- Baymard, product page suggestions: https://baymard.com/research-articles/product-page-suggestions ; https://baymard.com/research-articles/product-page-suggestions-information
- Baymard, homepage carousels: https://baymard.com/research-articles/homepage-carousel
- NN/g, animation for feedback: https://www.nngroup.com/articles/animation-purpose-ux/ ; microinteractions: https://www.nngroup.com/articles/microinteractions/ ; duration: https://www.nngroup.com/articles/animation-duration/
- Smashing, carousel requirements (cites NN/g): https://www.smashingmagazine.com/2016/07/ten-requirements-for-making-home-page-carousels-work-for-end-users/
- Shopify Summer '25 Horizon: https://www.shopify.com/news/summer-25-edition-design ; Codrops: https://tympanus.net/codrops/2025/05/21/shopify-summer-25-edition-introduces-horizon-a-new-standard-for-creative-control/ ; Winter '26: https://www.shopify.com/news/winter-26-edition-merchant
- Awwwards e-commerce winners: https://www.awwwards.com/websites/winner_category_ecommerce/
- Streetwear and fashion site roundups: https://mycodelesswebsite.com/streetwear-brand-website-examples/ ; https://shopthemedetector.com/blog/spring-2025-website-design-trends-for-shopify-fashion-brands/
- Next.js Commerce: https://vercel.com/templates/next.js/nextjs-commerce ; Hydrogen cart: https://shopify.dev/docs/storefronts/hydrogen/cart
- Fit finder case studies (vendor): https://fitanalytics.com/case-studies/armedangels ; https://www.fitanalytics.com/case-studies/the-iconic ; independent study: https://www.elsevier.es/en-revista-journal-innovation-knowledge-376-articulo-fits-like-glove-knowledge-use-S2444569X25001246
- Product video (vendor): https://idukki.io/blog/shoppable-video-vs-photography.md ; https://www.whatmore.ai/blog/is-your-shoppable-video-lift-real/
- Customer photos (vendor): https://www.yotpo.com/blog/photos-increase-conversion-rate/ ; https://smashballoon.com/ugc-statistics/
- FTC dark patterns report: https://www.hunton.com/privacy-and-cybersecurity-law-blog/ftc-releases-report-on-dark-patterns
- FTC reviews rule: https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials
- WCAG 2.3.3: https://www.w3.org/WAI/WCAG21/Understanding/animation-from-interactions ; C39 technique: https://www.w3.org/WAI/WCAG22/Techniques/css/C39
- Scroll-driven animations Baseline: https://web.dev/blog/web-platform-10-2026 ; View Transitions: https://web.dev/blog/same-document-view-transitions-are-now-baseline-newly-available ; https://caniuse.com/cross-document-view-transitions
- Vibration API (no iOS): https://caniuse.com/mdn-api_navigator_vibrate ; https://w3c.github.io/vibration/reports/implementation.html
