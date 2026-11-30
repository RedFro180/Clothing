# Store UX, Shopify, TikTok Shop, 2027 trends: research brief (2026-11-29)

Not legal or tax advice. Built from web search snippets. Full page fetches were not used (blocked or not needed), so the figures below are what the snippets show. Vendor-sourced numbers (Shopify, TikTok, review apps) are labeled as vendor claims. "est." means my estimate. "verify" means check it at the source before acting.

## TL;DR (actionable)
1. **Real photos first**: a flat-lay, the fabric close-up, and one on-body shot per colour with the model's height and size. Mockups can't show fit, and 48% of shoppers read reviews mainly for fit (Baymard, already in CLAUDE.md).
2. **Move to Shopify Basic ($29/mo yearly) on the free Horizon theme.** Rebuild the look as Horizon sections. Don't port the whole custom app.js.
3. **Turn on Shop Pay and Apple/Google Pay**, with guest checkout. Show shipping cost before checkout. Unexpected costs are the top reason people abandon carts (Baymard).
4. **Install only free apps**: Judge.me (photo reviews), Shopify Email (10k sends/mo free), Shopify Forms, the official TikTok channel, and one free back-in-stock/preorder app.
5. **Cut first-load weight on phones**: pause or remove fog.js and the ring on small screens and in low-power mode, and serve raster thumbnails in place of 498 SVGs. 0.1 s faster gave about 8% more retail conversion (Deloitte/Google).
6. **Set up a TikTok Shop under the LLC only after the shop has photos.** List only the type-only and mild designs (no morgue, autopsy or body-bag art), and ship within 2 business days.
7. **Recruit 10–20 small alt/gym creators with free samples at a 15–20% affiliate commission** before paying for ads. Most US TikTok Shop GMV comes from video, not LIVE.
8. **Sell in numbered preorder "drops"** with an SMS/email list and a visible ship date. This fits made-to-order cash flow and the FTC Mail Order Rule.
9. **Clean product data now** (fiber %, GSM, fit, origin, care) for Shopify Catalog. AI agents in ChatGPT, Copilot and Gemini read it by default.
10. **Drop or tone down** the always-on smoke animation, the 3-D ring on phones, the drop-alert prompt timing and the "Newest" sort that uses ids. Add a review/fit block instead.

---

## Part A: Store UI/UX gaps (ranked by impact vs effort)

The site already covers most items on the usual audit checklists: size memory, saves, sets, a sold-out flow, policies, a one-price display, back-button handling and clean accessibility scans. The gaps below are the ones left.

| # | Gap / change | Impact | Effort | Evidence |
|---|---|---|---|---|
| 1 | **Real product photography.** Per hoodie: front/back flat-lay, print close-up, fabric macro (brushed inside), on-body front and side, model height/weight/size worn. Today every image is a drawn mockup. | Very high | Medium (one shoot, about $0–300 est. with a phone + window light + a friend) | Baymard's 2026 apparel quantitative insights (June 12, 2026) put size/fit confidence and product-page evaluation at the centre. Gymshark lists "Model is 5'11" and wears a size M" plus fit type and length on every product page. |
| 2 | **Reviews with photos + a fit summary** ("runs true / size down"). The site has none. Start collecting from first orders; until then show a "First run — reviews open after delivery" note, never fake ones (the FTC's 2024 fake-review rule). | High | Low on Shopify (Judge.me free) | PowerReviews (vendor): visitors who *interact* with visual UGC convert 151% higher in apparel. Just *displaying* it gave only about 2.5% lift. Gymshark shows "60 reviewers say this is true to size". |
| 3 | **Fast mobile load.** The page ships 12 MB of SVGs (498 files), a 328 KB products.js, a full-screen canvas smoke animation (fog.js, rAF loop) and a 3-D ring. On mid-range Android that likely hurts LCP and INP (est., not measured). Fix: WebP/AVIF thumbnails at 2 sizes, fog off under 760 px and when `navigator.connection.saveData` is set, ring static on phones. | High | Low–medium | Deloitte/Google "Milliseconds Make Millions": a 0.1 s mobile speed gain gave +8.4% retail conversion, and +40% product page→add-to-basket for luxury. |
| 4 | **Real checkout** (express wallets on the product page and cart, guest checkout, shipping and tax shown early). The site can't take payment. | Very high, required | Comes with Shopify | Baymard: about 70% average cart abandonment. Extra costs are the top reason (40–48% depending on Baymard page). About 7 in 10 Shopify orders are mobile. Shop Pay: Shopify says about 5% lower-funnel lift from *offering* it (consulting-firm study). The "up to 50%" figure is a vendor ceiling. |
| 5 | **Fabric proof block** on each product: GSM, blend %, "no plastic" explainer with a photo of the label/rib/cord, wash-test result, dye-fade note (logwood black). That is the unique selling point, and today it sits in pillars and FAQ text. | Medium-high | Low | Baymard: more than 80% of apparel sites give insufficient sizing/product info (figure varies by article). Natural-fiber buyers check composition claims. |
| 6 | **Measured size chart + "how to measure your own hoodie" diagram.** SIZE_CHART is still blank. All sales final makes this the main return-prevention tool. | High (fewer disputes) | Low once sample is sewn | The CLAUDE.md returns policy depends on self-measurement. |
| 7 | **Trust strip near Add**: ship window, "final sale" link, secure checkout badges (Shopify gives these), real contact email, business address. Mostly exists. Make sure it stays on Shopify. | Medium | Low | Baymard checkout research (trust/security perception is a standing abandonment reason). |
| 8 | **Search/filter on Shopify** = Shopify Search & Discovery (free). Keep the item tabs and colour dots. Theme chips are already gone. | Medium | Low | Native app; avoids reimplementing app.js. |
| 9 | **Collection pages per drop** ("Drop 01: Morgue"), not one 191-item wall. 107 designs on day one is a lot of choice with no social proof. Lead with 8–12 and archive the rest as "coming in later drops". | Medium-high (est.) | Low | Streetwear drop practice (Corteiz password drops, staged access). The choice-overload effect is well known but not apparel-specific (no source pulled). |
| 10 | **Accessibility upkeep**: keep the WCAG 2.2.2 pause control, `prefers-reduced-motion`, 44 px targets. Re-run axe after the theme move, because themes and apps add regressions. | Medium (legal: ADA suits) | Low | Already tested. ADA web suits remain common (owner guide §8). |

**Drop or simplify**
- **Full-screen smoke canvas** on phones. It's mood with a measurable cost (battery, INP). Use a static grain image under 760 px.
- **3-D ring hero on phones.** A static hero image plus 4 featured products is likely faster to understand (est.). Keep the ring on desktop if wanted.
- **Spinnable front/back cards in the grid**: fine on desktop. On phones, a swipe to see the back is a hidden gesture, so keep the back as image 2 in the gallery.
- **"Newest" sort**: hide it until there are real release dates.
- **Drop-alert prompt at 30 s**: keep it, but measure it. Pop-up signup rates are about 1–3% (already noted).
- **Don't add** countdown timers or "only X left" unless true (the FTC treats fake urgency as a dark pattern).

## Part B: Shopify for a tiny launch

**Plans (verify on shopify.com/pricing at signup)**
- Starter $5/mo: social/link selling only, no full online store.
- Basic $39/mo, or $29/mo billed yearly: card fee 2.9% + 30¢ online. 2% extra on third-party gateways.
- Grow $105 ($79 yearly): 2.7% + 30¢.
- Advanced $399 ($299 yearly).
- **Pick Basic yearly.** Grow pays off only above about $13k/mo in card sales (est.: the $50/mo plan difference divided by a 0.2% fee gap ≈ $25k; adding staff/report features makes the real break-even lower, but not at launch).

**Payments / Shop app**
- Use Shopify Payments (no extra transaction fee). Turn on Shop Pay, Apple Pay and Google Pay.
- Shop Pay Installments (Affirm) is optional. A $150 hoodie sits right where "4 payments" messaging can help, but it's unmeasured for this brand.
- The Shop app lists the store automatically. Shop Campaigns (paid acquisition inside Shop) has eligibility rules. Skip it at launch.

**Free apps worth installing**
- **Judge.me Forever Free**: unlimited reviews and review requests, photo/video reviews. The paid plan is $15/mo for design and media reminders.
- **Shopify Email**: 10,000 free sends per calendar month, then $1 per 1,000. Klaviyo free tier: 250 profiles, 500 emails/mo, 3 live automations, branding. Start on Shopify Email and move to Klaviyo when the list nears 250 engaged profiles and you need flows (the Klaviyo free tier is too small to matter).
- **Shopify Forms** (free): replaces the custom drop form.
- **Shopify Search & Discovery** (free): filters and synonyms (replaces the ALIAS words in app.js).
- **Back-in-stock / preorder**: pick one free-tier app and check the reviews and the free cap in the App Store. Shopify also supports native "pre-order / selling plans" through apps only. (No specific app verified here.)
- **TikTok** sales channel (official, free): see Part C.
- **Shopify Inbox** (free chat).
- Avoid paid upsell/bundle apps. "Get the set" is a native bundle or automatic discount.

**Shopify Collective**: wholesale/dropship between Shopify stores. Requirements vary by source: paid plan, Shopify Payments, US/USD. A reported $50k minimum was reportedly removed in late 2025. Useful later for getting stocked by other alt shops. Not at launch.

**Shopify Audiences**: full access is Shopify Plus only. Non-Plus stores in the US/Canada on Shopify Payments with a Meta account can get a *trial*. Not relevant until you run paid ads with conversion data.

**Theme**
- **Horizon** is now the default free theme at signup. It's block-based: blocks can be nested and reused across sections. Dawn is still maintained (16.1.1 on 2026-11-02 per a community post), but new features go to Horizon.
- Shopify's Dermalogica case study claims +9% conversion after the switch (vendor).
- **How to move this design:** don't port app.js wholesale. Theme code is Liquid plus small JS, and a heavily custom theme breaks on updates (Shopify Community warnings). Plan:
  1. Horizon colour scheme = Darkroom palette (#b8a989 cards, #8f2a25 accent, near-black). Fonts: upload Pirata One/Oswald as theme fonts.
  2. Rebuild hero, pillars, FAQ, footer, About with stock sections.
  3. Add 2–3 custom blocks (`blocks/*.liquid`): front/back spin card, fit/fabric panel, "Also in this design". Port `spinnable()` as one small JS file.
  4. Product data: one Shopify product per design × item type. Size and colour as variants. Fiber, GSM, fit, origin and care as metafields (needed for Catalog/agents).
  5. Hide prices per card the native way: use one price per product type, and let the collection header say "$150 every hoodie".
  6. Move the policies into Shopify's policy pages. Shopify adds them to checkout.
  7. Keep robots.txt via `robots.txt.liquid`. CSP headers and `_headers` don't carry over, because Shopify controls those.
- Effort est.: 2–4 days for someone comfortable with Liquid. A Horizon dev can be hired on Upwork for about $300–1,000 est.

**AI tools (free on all plans per most sources; usage limits vary by plan)**
- Shopify Magic writes product descriptions, email subject lines, image edits and theme blocks.
- Sidekick (Winter '26 Edition, Dec 2025) is a chat agent that runs multi-step admin tasks, including theme edits. "Sidekick Pulse" adds proactive suggestions.
- SimGym tests themes against simulated shoppers (reportedly paid per run).
- Use them for 191 product descriptions and alt text. Check every line against the design rules.

**Editions 2026**
- Winter '26 added Agentic Storefronts (products shown in ChatGPT, Copilot, Perplexity, with a toggle per platform), Sidekick upgrades and SimGym.
- Summer '26 (June 17, 2026, about 150 updates, secondary sources): UCP on by default for every store; "Campaign Autopilot" ads; flat-rate shipping for split-location orders; checkout extensibility deadlines. Shopify Scripts ended June 30.

**Tax / shipping settings**
- **Shopify Tax** is free for the first $100k US sales, then 0.35%/order (capped at $0.99/order). Reported change: stores created after 2026-05-13 get a *lifetime* $100k free threshold, not a yearly one (verify).
- Automated filing is closed to new enrollment (Help Center, Oct 2026). You file yourself or use a filing service.
- Register for Ohio sales tax (vendor's license) before selling. Watch economic nexus ($100k/200 tx in many states). Clothing is exempt in some states (e.g., PA, NJ, MN); Shopify Tax handles it.
- Shipping: a flat $9 rate (your placeholder) plus free over $200. Shopify Shipping discounts USPS Ground Advantage rates. Set a **processing time** that matches the preorder window, and print it on product pages.
- Use "signature on delivery" only on high orders. This ties to the "not received" chargeback note in CLAUDE.md.

## Part C: TikTok Shop, plain-language basics

**What it is**: a store inside the TikTok app. Videos and live streams carry a product link ("yellow basket"), and buyers check out without leaving TikTok. TikTok holds the payment and pays you after delivery.

**Seller requirements (US)**
- Age 18+ and US resident, with a government ID and a US bank account.
- Business sellers: state registration (the Ohio LLC) plus an EIN and a business bank account.
- Approval is usually 2–6 business days.
- Register as a *business* under the LLC, not as an individual.
- The official TikTok requirements page in the search was last updated Aug 2025, so verify in Seller Center.
- Creators and sellers in shoppable content must be adults: TikTok Shop barred minors from selling in videos and LIVEs. That matters with a 16–30 audience, because creators under 18 can't promote you.

**Fees**
- **Referral fee**: TikTok's public table still shows **6%** for most categories (still showing 6% on 2026-11-11 per one source). Several seller sources report **8% from 2026-08-04**, unconfirmed by TikTok. Budget 8% and check the real deduction on your first settlement.
- New sellers reportedly get 3% for 30 days if their first sale comes within 60 days of onboarding.
- Payment processing is included in the referral fee per most guides (verify).
- Affiliate commission is on top: apparel is typically 10–20%; one 2026 analysis gives a US average of 13%.
- If a refund happens after the creator was paid, TikTok reportedly does *not* claw back the commission.

**Affiliate / creators / samples**
- You set an open-plan commission, or targeted plans for specific creators. Creators request free samples; low-GMV creators can hold about 5 active samples at a time.
- At about $47–72 cost per hoodie, 20 samples cost about $1,000–1,450 (est.).
- Choose creators by audience fit (alt, goth, gym humour), not follower count. A 5k-follower creator sold 11k PacSun jeans in 48 h (a big brand, so it's an outlier).
- "Affiliate creatives" can run as ads under GMV Max. The ads pause if the collaboration ends.

**LIVE shopping**
- US shoppers still favour short video. One 2026 analysis splits H1 2026 US attributed GMV as 51% shop tab/search, 40% video, 8% LIVE.
- TikTok's own UK examples (SPYRO Apparel, CKL Streetwear) say LIVE doubled sales (vendor PR).
- For one person who doesn't use TikTok: start with video. Try LIVE once a week only after you have 10+ products and a creator or friend willing to host.

**GMV Max**: TikTok's automated Shop ad type. You set budget and ROI target and it picks creatives (your videos plus affiliate posts) and placements. Don't spend on it before organic or affiliate videos have shown which designs sell. Without conversion data it learns slowly (common seller advice, not verified with numbers).

**Content rules for this brand**
- TikTok Shop's "Prohibited Content for Platform Safety" (US Academy, Aug 4, 2026) covers shoppable videos and LIVEs. Its violence section bans graphic/violent imagery including gore and mutilation, and it has a section on content showing death. The snippet cut off there, so the exact wording wasn't verified. Ads policy separately restricts crime scenes and bloody imagery.
- **Practical rule**: list on TikTok only the type-only, skeleton, grave, candle, moth and raven designs. Keep autopsy, body-bag, rot, flayed-arm and lividity art website-only.
- Never mention suicide or self-harm, even jokingly. TikTok's suicide/self-harm rules are stricter than its death-imagery rules. Product titles are moderated text too.

**What apparel content performs** (seller and agency consensus, weak numbers):
- try-on/fit checks with height and size said out loud;
- "fabric test" (stretch, wash, inside-out brushed fleece, no-plastic label macro);
- packing orders;
- making-of (sewing, dye vats: the strongest asset you have);
- gym-floor POV jokes matching the captions;
- reaction/stitch of comments.

Post 1–2 videos/day for 30 days before judging (common advice, est.).

**Shopify ↔ TikTok sync**
- The free official TikTok channel in Shopify admin syncs catalog, inventory, orders and fulfillment, and installs the pixel. Checkout happens inside TikTok and fulfillment happens in Shopify.
- Large catalogs often get mass listing rejections on validation. Start with 10 products.

**Risks**
- **Account health**: in July 2026 the 90-day violation points were replaced by a 0–1,000 Account Health Rating. Late dispatch above about 4% risks penalties. Default ship time is 2 business days, valid tracking must be 95% or higher, and you have 24 hours to answer disputes or you lose them.
- **Preorders must be set as preorders with a longer handling time.** Otherwise made-to-order breaks the 2-day rule.
- Shipping: TikTok planned to end seller-arranged shipping on 2026-02-25, then reversed it on 2026-02-18 after backlash. It may come back.
- Paid or incentivised reviews are banned.
- **Ownership / regulation**: in January 2026 TikTok USDS Joint Venture LLC closed. It is 80.1% US/global investors (Oracle, Silver Lake and MGX at 15% each), 19.9% ByteDance, and Oracle hosts US data. The ban risk is mostly resolved, but the JV relationship with ByteDance isn't fully disclosed, and e-commerce/ads are reportedly still run by TikTok's global entities. Treat TikTok as rented land: send buyers to an email/SMS list (TikTok limits off-platform contact with Shop buyers; verify).
- **Margin check**: $150 hoodie − 8% referral ($12) − 15% affiliate ($22.50) − about $9 shipping subsidy (if you offer free ship) ≈ $106 left before cost. At the $72 US-made cost that leaves $34 = **23% margin**; Portugal ($58) 32%, Pakistan ($47) 39% (corrected 2026-11-30, see verification.md). On TikTok, price the same or offer a smaller set, not a lower price.

## Part D: Trends to be ahead in 2027+

1. **AI shopping agents.**
   - The Universal Commerce Protocol (Shopify + Google, Jan 2026, Apache 2) lets agents browse and check out. It's on by default for Shopify stores per Summer '26 coverage.
   - Agentic Storefronts put Shopify products in ChatGPT, Copilot, Google AI Mode and Gemini with no app and no extra fee.
   - OpenAI scaled back its own Instant Checkout (March 2026), and buyers usually finish on the merchant's checkout.
   - **Action**: complete structured data. Use precise titles ("Heavyweight hemp-cotton hoodie, 380 GSM, plastic-free"), metafields for fiber/GSM/fit/origin, real photos and reviews. Agents rank on attributes, and "no polyester hoodie" is exactly the kind of query an agent answers.
   - Keep `robots.txt` allowing search/agent bots (already done).
2. **Social commerce as the main shelf.** TikTok Shop's global GMV was about $64–66B in 2025 (secondary sources). Instagram/Meta ads still bar gruesome or deceased-human imagery, so build an "ad-safe" sub-line.
3. **Drops + preorders.** Corteiz-style password/limited drops build demand without inventory risk. For you: 4–6 drops/year, each 8–12 designs, preorder window 7–10 days, ship date shown, then archive. This keeps the Mail Order Rule clean and lets you sew to demand.
4. **Owned community.** Use an email + SMS list (consented) plus a Discord or a "close friends"-style Instagram channel to give early drop access and vote on designs. Discord is free. Corteiz began as a private Instagram. Since TikTok is rented, the list is the asset that survives a ban or a policy change.
5. **Proof-based sustainability.** Show a photo of each component and the label, and name the mill. Vague "eco" claims carry FTC Green Guides risk. "No synthetic fibers" is specific and checkable, so document it.
6. **Shopify AI ops.** Campaign Autopilot, Sidekick and SimGym lower the need for agencies and staff. Use them, but review all copy against the design rules.
7. **Video-first product pages.** 5–10 s loops of fabric stretch and try-on on the product page reuse your TikTok content. Use Shopify-hosted video, lazy-loaded.

## Big caveats
- Most facts come from search snippets of secondary blogs. Shopify and TikTok pages were not opened in full.
- The **TikTok 8% fee** is unconfirmed by TikTok.
- The **death-imagery clause wording** in TikTok's Aug 2026 policy was not seen in full.
- **Summer '26 Edition details** are from third-party roundups.
- The Shopify Tax lifetime-threshold change is unverified.
- Conversion-lift numbers from Shopify, PowerReviews and TikTok are vendor claims.
- Site speed impacts here are estimates; nothing was measured.

## Sources
- Baymard apparel research hub: https://baymard.com/research/apparel-and-accessories ; 2026 quantitative insights: https://baymard.com/research-articles/apparel-and-accessories-quantitative-ux-insights-2026 ; product page state: https://baymard.com/blog/current-state-ecommerce-product-page-ux
- Baymard cart abandonment: https://baymard.com/lists/cart-abandonment-rate ; https://baymard.com/learn/reduce-cart-abandonment
- Deloitte/Google Milliseconds Make Millions: https://web.dev/case-studies/milliseconds-make-millions ; https://www2.deloitte.com/content/dam/Deloitte/ie/Documents/Consulting/Milliseconds_Make_Millions_report.pdf
- PowerReviews visual UGC: https://www.powerreviews.com/visual-ugc-interactor-impression-conversion/
- Gymshark product page example: https://www.gymshark.com/products/gymshark-sport-t-shirt-ss-tops-grey-ss25
- Shopify pricing: https://www.shopify.com/pricing ; https://www.nerdwallet.com/article/small-business/shopify-pricing
- Shop Pay: https://www.shopify.com/ie/solutions/shop-pay/enterprise ; https://www.shopify.com/nz/enterprise/blog/checkout-conversion-ai-era
- Shopify Email pricing: https://help.shopify.com/manual/promoting-marketing/create-marketing/shopify-email/shopify-email-cost ; Klaviyo free plan: https://help.klaviyo.com/hc/en-us/articles/56142459211675
- Judge.me: https://apps.shopify.com/judgeme ; https://judge.me/app/photo-and-video-reviews
- Shopify Collective: https://help.shopify.com/en/manual/online-sales-channels/shopify-collective/retailers/requirements-and-considerations ; https://www.firstpier.com/glossary/shopify-collective
- Shopify Audiences: https://help.shopify.com/en/manual/promoting-marketing/shopify-audiences/setting-up-shopify-audiences ; trial: https://help.shopify.com/en/manual/promoting-marketing/shopify-audiences/shopify-audiences-trials
- Horizon/Dawn: https://community.shopify.com/t/best-shopify-base-theme-in-2026-dawn-horizon-pitch/576488 ; https://www.shopify.com/case-studies/dermalogica-horizon-theme
- Shopify Tax: https://help.shopify.com/en/manual/taxes/shopify-tax/pricing ; https://eseospace.com/blog/shopify-tax/
- Sidekick/Magic: https://www.shopify.com/ai ; https://eseospace.com/blog/shopify-sidekick-and-magic/
- Winter '26 Edition: https://www.shopify.com/news/winter-26-edition-merchant ; https://insideretail.com.au/digital/sidekick-agentic-storefronts-simgym-how-shopifys-latest-edition-harnesses-ai-202512
- Summer '26 Edition: https://shopappy.com/ecommerce/shopify-editions-summer-26-what-shopify-actually-announced ; https://digitalapplied.com/blog/shopify-summer-2026-editions-merchant-adoption-priority-guide
- UCP: https://www.shopify.com/ucp ; https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/ ; https://www.digitalcommerce360.com/2026/01/12/shopify-universal-commerce-protocol-open-standard-agentic-ai/
- Agentic Storefronts / ChatGPT: https://shopify.com/news/agentic-commerce-momentum ; https://www.modernretail.co/technology/shopify-says-purchases-are-coming-inside-chatgpt-through-agentic-storefronts-as-openai-retreats-on-instant-checkout/ ; https://www.digitalcommerce360.com/2026/03/17/shopify-integration-with-chatgpt-changes/
- TikTok Shop fees: https://www.bebolddigital.com/news/tiktok-shop-8-percent-referral-fee ; https://www.weareuncapped.com/blog/tiktok-shop-fees ; https://zonflip.com/tiktok-shops-fee-policy-overhaul-what-the-full-cost-stack-actually-means-for-sellers-in-2026/
- TikTok seller requirements: https://ads.tiktok.com/help/article/requirements-to-register-as-a-seller-on-tiktok-shop ; https://www.mds.co/blog/tiktok-shop-seller-requirements
- TikTok content policy: https://ppc.land/tiktok-shop-bans-minors-from-selling-in-creator-videos-and-livestreams/ ; https://ads.tiktok.com/help/article/tiktok-ads-policy-violence-and-dangerous-activities ; https://help.printify.com/hc/en-us/articles/25281619814545-What-kind-of-designs-are-suitable-for-TikTok-Shop-US
- TikTok affiliate/GMV Max: https://ads.tiktok.com/help/article/about-affiliate-creatives-for-tiktok-shop-ads ; https://www.hamstergarage.com/article/tiktok-shop-affiliate-statistics-benchmarks-roi ; https://fourthwall.com/blog/how-to-request-free-samples-on-tiktok-shop
- TikTok LIVE / apparel: https://newsroom.tiktok.com/tiktokshoplivefashionandcollectables?lang=en-GB ; https://www.modernretail.co/technology/big-name-brands-like-crocs-and-pacsun-are-powering-tiktok-shops-livestream-bet-but-us-shoppers-still-favor-short-videos/ ; https://www.viralnation.com/blog/inside-tiktok-shop-how-brands-are-turning-viral-moments-into-sales
- TikTok account health / shipping: https://commonthreadco.com/blogs/coachs-corner/tiktok-shop-account-health-rating-july-2026-ecommerce ; https://commonthreadco.com/blogs/coachs-corner/tiktok-shop-ldr-late-dispatch-rate-june-2026 ; https://ppc.land/tiktok-shop-forces-sellers-to-answer-disputes-in-24-hours-or-lose-refund/ ; https://www.easyship.com/blog/tiktok-shop-reverses-us-shipping-mandate ; https://ppc.land/tiktok-shop-bars-paid-reviews-and-sets-60-day-negative-review-rate-window/
- Shopify ↔ TikTok: https://influencermarketinghub.com/shopify-x-tiktok-shop-ops/
- TikTok US JV: https://techcrunch.com/2026/01/23/heres-whats-you-should-know-about-the-us-tiktok-deal ; https://www.theregister.com/2026/01/23/jv_announces_tiktok_us_acquisition/
- Corteiz drops: https://hypebeast.com/2023/2/why-corteizs-rise-as-a-streetwear-powerhouse-was-inevitable ; https://www.euronews.com/2023/03/17/the-rise-of-corteiz-inside-the-genius-marketing-strategies-of-londons-hottest-streetwear-b
