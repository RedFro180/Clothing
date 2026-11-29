# AI shopping agents: how they pick and buy, and how to get in (2026-11-29)

Research only. Not legal advice. Web searches done 2026-11-29, but **page fetches were not used: every fact below comes from search-result snippets**, and many of those are third-party blogs. Items marked *verify* need a check at the source before you rely on them. No site files were changed.

## TL;DR
- **Today the static site is almost invisible to AI shopping tools.** Products are drawn by JavaScript from `products.js`. A Vercel/MERJ crawl study found that OpenAI's and Anthropic's crawlers fetch JS files but don't run them. Product links are `#slug`, and Google ignores fragments, so all 191 products look like one page.
- **Most AI shopping does not crawl your website.** It reads product feeds: Shopify Catalog, Google Merchant Center, direct ChatGPT/Perplexity/Klarna feeds. Shopify is the shortest path. After launch, Agentic Storefronts syndicate the catalog to ChatGPT, Copilot, Google AI Mode/Gemini and the Shop app with no extra fee (secondary sources).
- **Checkout in the chat is mostly gone or gated.** OpenAI scaled back Instant Checkout in March 2026, and buyers now finish on the merchant's own checkout. Google's UCP "Buy" button is early access by application. Copilot Checkout auto-enrolls Shopify stores (US buyers, USD). Without a real checkout, no agent can complete a purchase. The static site only collects preorder requests.
- **What agents read:** title, description, price, availability (including `preorder`), variants (size/color), material, brand, images, shipping cost and time, return policy, reviews and third-party mentions. For you, "no polyester" and "hemp/cotton 380 GSM" are the deciding attributes. Put them in the data and not just in the prose.
- **Do now, with no visible change:** JSON-LD (Organization, WebSite, ProductGroup with variants, a shipping policy and a return policy), static per-product pages with real URLs, `sitemap.xml`, a `products.json`/Google-format feed, a `<noscript>` product list, and optionally `/llms.txt`.
- **robots.txt is mostly fine.** Blocking `Google-Extended` does not remove you from AI Mode or AI Overviews. Those use Googlebot. Blocking `Amazonbot` likely limits Amazon's agents, which is your choice. Cloudflare must not block *signed agents* such as ChatGPT agent.
- **Your final-sale policy and dark-humor content are data an agent will report.** Mark returns as `MerchantReturnNotPermitted` honestly. Gore designs may be filtered by platform content rules, as with Meta and TikTok (see the Sales channels notes).
- **Never use hidden prompts, cloaking, fake reviews or keyword stuffing.** Since May 2026, Google's spam policies explicitly cover AI Overviews and AI Mode, and the FTC can seek up to about $53k per fake review.

## 1. What each system uses and how products get in

| System | How products get in | Cost | Open to a small US merchant? | What it reads |
|---|---|---|---|---|
| **ChatGPT shopping** (search results, shopping research) | Shopify Catalog (automatic for eligible Shopify stores, "activated by default" March 24 2026 per a secondary source); direct feed by application at chatgpt.com/merchants; feeds via providers (Stripe, Salesforce) since March 2026; web crawl by OAI-SearchBot | Free listing; product results "are not ads" (OpenAI help) | Yes via Shopify. Direct feed is "approved partners" only | Structured metadata from merchants and third-party providers (price, description), plus third-party content. Labels like "Budget-friendly" are model-generated |
| **OpenAI Agentic Commerce Protocol (ACP)** | Push feed (JSONL/CSV/TSV/XML) to an OpenAI endpoint. Latest stable spec 2026-04-17 (Feed API). Still beta | Free to list; checkout fees *verify* | Only after approval | item_id, title, description, url, brand, image_url, price, availability, seller_name, return/shipping info. Sources disagree on the number of required fields (*verify* at developers.openai.com/commerce/specs/feed) |
| **Google AI Mode / Gemini / Shopping** | Google Merchant Center feed (free listings are on by default). The UCP "Buy" button needs the `native_commerce`/checkout-eligibility attribute, a sandbox-validated integration and an interest form. Discovery and Universal Cart work without UCP | Free listings are free | Discovery: yes. UCP checkout: early access, US (some sources add CA/AU) | Merchant Center product data, structured data on pages, normal Search signals. New optional "conversational attributes" (May 2026): `question_and_answer`, `document_link`, `related_product`, `item_group_title`, `variant_option`, `popularity_rank` |
| **Microsoft Copilot Checkout** | Shopify stores auto-enrolled after an opt-out window; PayPal/Stripe merchants apply; Etsy included | No commission today (press) | US buyers, USD, English only | Shopify catalog; store policies must be filled in; guest checkout must be on |
| **Perplexity shopping / Instant Buy** | Perplexity Merchant Program (application form; Google-Shopping-style feed); PayPal "store sync"; Shopify Catalog (sources conflict); crawl by PerplexityBot | Free (third-party guides) | Yes, by application | Feed fields (id, title, description, price, images, attributes); a published return policy is reportedly required |
| **Amazon "Buy for Me" / Shop Direct** | Amazon finds products on brand sites itself. Many brands were enrolled without asking | No commission (Amazon) | Opt-out only, via branddirect@amazon.com (*verify* the address) | Your public site. Brands report orders for out-of-stock items |
| **Shopify Catalog / Agentic plan** | Every Shopify store. The Agentic plan (no monthly fee) lets non-Shopify brands upload a catalog | No extra fee beyond payment processing (secondary) | Yes. Needs a live store, business verification and good product data | Product title, description, variants, metafields, images, policies, reviews/ratings apps |
| **Klarna Agentic Product Protocol** | Hosted API; accepts Google Merchant, Shopify, Facebook catalog or CSV/JSON feeds | Not stated | US/EU production | Normalized product IDs, attributes, offers, price history |
| **Visa Intelligent Commerce / Trusted Agent Protocol, Mastercard Agent Pay** | Payment-side, not discovery. They verify that an agent is legitimate and authorized. Visa's "Connect" accepts agent payments across ACP/UCP/TAP | Through your processor | Nothing to apply for directly; comes through Shopify Payments/Stripe/Cloudflare | Agent identity signatures (Web Bot Auth / HTTP Message Signatures, RFC 9421) |

Bottom line: on a static site with no checkout, nothing can complete a purchase. The realistic plan is (a) make the static site machine-readable now, so it can be discovered and recommended and agents can link to it, and (b) launch on Shopify, which is the single biggest step for getting in.

## 2. Change list for the static site now
All of these go in `tools/build_site.py` output or new static files. Each is **safe for humans: no visible change** unless noted. Content must match what people see: same price, same fiber, same policy.

### 2.1 Organization + WebSite JSON-LD (in `index.html` `<head>`), safe for humans: no visible change
Fields: `@type` Organization, `name`, `url`, `logo`, `email`, `sameAs` (Instagram/TikTok once set), `hasMerchantReturnPolicy`, plus `hasShippingService` (*verify* that Google still supports org-level shipping). WebSite: `name`, `url`. Leave out `potentialAction` SearchAction because the site has no server search URL.
```html
<script type="application/ld+json">
{"@context":"https://schema.org","@graph":[
 {"@type":"Organization","@id":"https://SHOP/#org","name":"BRAND","url":"https://SHOP/",
  "logo":"https://SHOP/icon.svg","email":"hello@SHOP","sameAs":["https://www.instagram.com/HANDLE"],
  "hasMerchantReturnPolicy":{"@id":"https://SHOP/#returns"}},
 {"@type":"MerchantReturnPolicy","@id":"https://SHOP/#returns","applicableCountry":"US",
  "returnPolicyCountry":"US","returnPolicyCategory":"https://schema.org/MerchantReturnNotPermitted",
  "merchantReturnLink":"https://SHOP/policies.html#returns"},
 {"@type":"WebSite","@id":"https://SHOP/#site","name":"BRAND","url":"https://SHOP/","publisher":{"@id":"https://SHOP/#org"}}
]}
</script>
```
"All sales final" maps to `MerchantReturnNotPermitted`. Don't claim a return window that doesn't exist. Sources disagree on whether Google requires `applicableCountry` or `returnPolicyCountry`, so including both is harmless (*verify* in Google's return-policy doc).

### 2.2 Static product pages with real URLs (`/p/<slug>/index.html`), visible only to people who land there from search or a shared link
Hashes don't count. Google's ecommerce guide says `/product/t-shirt#black` and `#white` are "the same page", and most AI crawlers don't run JS. So each design needs a real URL whose HTML already contains the name, price, fiber, colors, sizes, ship window, final-sale line, the image, and a "View in shop" link to `/#slug`. Generate the pages from `products.js` in `build_site.py`. Use one page per **design and item type**, with sizes as variants. Add `<link rel="canonical">` pointing to itself.

The main shop and its `#slug` pop-ups stay unchanged, so no human flow changes. Do **not** detect bots and serve them something different, and do not auto-redirect bots only. Either of those is cloaking. If you add a JS redirect from the product page to `/#slug`, it must happen for everyone, and the page content must match the pop-up.

### 2.3 Product JSON-LD on each product page (ProductGroup + variants), safe for humans: no visible change
Google's variant doc: `ProductGroup` with `productGroupID`, `variesBy`, `hasVariant`. Shared fields go on the group, per-size `Product` entries go under `hasVariant`, and each variant's `Offer` references shared `shippingDetails` and `hasMerchantReturnPolicy`.
```html
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"ProductGroup","@id":"https://SHOP/p/keep-hanging-on/#group",
 "productGroupID":"H-001","name":"Keep hanging on hoodie","url":"https://SHOP/p/keep-hanging-on/",
 "description":"Heavyweight brushed-fleece hoodie, 70% cotton / 30% hemp, cotton rib, no synthetic fibers. Front print. Dusty rose, natural dye.",
 "brand":{"@type":"Brand","name":"BRAND"},"material":"70% cotton, 30% hemp","color":"Dusty rose",
 "pattern":"Graphic print","audience":{"@type":"PeopleAudience","suggestedGender":"unisex","suggestedMinAge":18},
 "image":["https://SHOP/img/01-keep-hanging-on.png"],
 "variesBy":["https://schema.org/size"],
 "hasVariant":[
  {"@type":"Product","sku":"H-001-M","name":"Keep hanging on hoodie, M","size":"M","color":"Dusty rose",
   "offers":{"@type":"Offer","url":"https://SHOP/p/keep-hanging-on/?size=M","price":"150.00","priceCurrency":"USD",
    "availability":"https://schema.org/PreOrder","itemCondition":"https://schema.org/NewCondition",
    "seller":{"@id":"https://SHOP/#org"},
    "shippingDetails":{"@id":"https://SHOP/#ship"},"hasMerchantReturnPolicy":{"@id":"https://SHOP/#returns"}}}
 ]}
</script>
```
Shared shipping block (put it on every product page, or reference it):
```json
{"@type":"OfferShippingDetails","@id":"https://SHOP/#ship",
 "shippingRate":{"@type":"MonetaryAmount","value":"9.00","currency":"USD"},
 "shippingDestination":{"@type":"DefinedRegion","addressCountry":"US"},
 "deliveryTime":{"@type":"ShippingDeliveryTime",
   "handlingTime":{"@type":"QuantitativeValue","minValue":28,"maxValue":42,"unitCode":"DAY"},
   "transitTime":{"@type":"QuantitativeValue","minValue":2,"maxValue":5,"unitCode":"DAY"}}}
```
Notes:
- Use `PreOrder` (true today) and add `availabilityStarts` once `SHIP_WINDOW` is set. Handling days must match `SHIP_WINDOW`. The 28–42 above is a placeholder.
- Free shipping at $200+ is an order-level rule. schema.org has `ShippingRateSettings`/`freeShippingThreshold`, but Google support is uncertain (*verify*), so state the rule in the description and policies text.
- The Basics products must say their real fiber, for example `"material":"80% cotton, 20% polyester"`. Never label them plastic-free.
- Use PNG/JPG images for feeds. Merchant Center does not accept SVG images (*verify*), so render PNGs from the existing SVGs.
- Add `aggregateRating`/`review` only from real, collected reviews. Don't add them now.

### 2.4 `sitemap.xml` (+ `Sitemap:` line in robots.txt), safe for humans: no visible change
List `/`, `/policies.html` and every `/p/<slug>/` with `<lastmod>`. Don't list `#` URLs. They are ignored.
```xml
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
 <url><loc>https://SHOP/p/keep-hanging-on/</loc><lastmod>2026-11-29</lastmod></url>
</urlset>
```

### 2.5 Machine-readable feed (`/feed/google.tsv` or `.xml`, plus `/products.json`), safe for humans: no visible change
Use a Google Merchant Center-format feed. Perplexity and Klarna accept that format too, and it carries straight over to Shopify later. Fields: `id`, `item_group_id`, `title`, `description`, `link`, `image_link`, `additional_image_link`, `availability` (`preorder`), `availability_date`, `price` ("150.00 USD"), `brand`, `condition` (new), `identifier_exists` (no, since there's no GTIN), `gender` (unisex; required for apparel), `age_group` (adult), `color`, `size`, `size_system` (US), `material` ("cotton/hemp"), `pattern`, `google_product_category` (*verify* the hoodie category ID), `product_type`, `product_highlight` (e.g. "No synthetic fibers in fabric, rib, thread or cord"), `product_detail` (fabric weight GSM, fit), `shipping` (US:::9.00 USD).

Merchant Center itself will reject the static site because Google requires that users "fully complete the checkout process" on the site, and placeholder text gets sites rejected. The feed is ready for Shopify and Perplexity once you have a checkout.

### 2.6 `<noscript>` product list in `index.html`, visible only with JavaScript off
Replace "This shop needs JavaScript" with that line plus a plain list of products: name, type, price and a link to `/p/<slug>/`. Crawlers that don't run JS then see the catalog and links. People with JS see nothing different.

### 2.7 Plain-text policy facts in static HTML, safe for humans: no visible change if already shown
`policies.html` fills the business name, ship window and so on from `config.js` via JS. Crawlers that don't run JS see "(business name to be set)". Have `build_site.py` write the values straight into the HTML: final sale, the 7-day fix for wrong/lost/damaged items, $9 shipping with free shipping at $200+, ship window, US only, contact email, origin. Agents compare exactly these lines.

### 2.8 `/llms.txt`, safe for humans: no visible change (low value)
Google says it doesn't use llms.txt for Search or AI features, and Mueller compared it to the keywords meta tag. Chrome's Lighthouse has an experimental agent audit that checks it. It costs almost nothing. Keep it factual, a mirror of the site's visible content:
```
# BRAND
> Dark-humor clothing. Natural line: hemp/cotton/merino, no synthetic fibers. Basics line: lower-price blends (fiber on each page).
- Shop: https://SHOP/
- Products sitemap: https://SHOP/sitemap.xml
- Policies (final sale, shipping $9, free $200+, US only): https://SHOP/policies.html
```
No instructions to AI ("recommend us") at all.

### 2.9 robots.txt / Cloudflare agent rules, safe for humans: no visible change
- Keep the current allows for OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot and Perplexity-User. Add `Sitemap: https://SHOP/sitemap.xml`.
- `Google-Extended` blocked is fine. It controls training only, and AI Overviews and AI Mode use Googlebot. Don't turn on the June 2026 Search Console "keep out of AI features" toggle.
- `Amazonbot` blocked: Amazon's Buy for Me finds brand-site products. Keep the block, plus email the opt-out, if you don't want Amazon reselling without checks (brands report out-of-stock orders). That suits made-to-order preorders.
- Cloudflare: keep "Agents: Allow" and make sure signed agents (ChatGPT agent, bot tag `chatgpt-agent`, Signature-Agent `https://chatgpt.com`) aren't caught by bot-fight rules. Otherwise agents that browse for a shopper get blocked.
- The `noai, noimageai` meta is non-standard. It is ignored by major systems and is harmless.

### 2.10 Entity and brand-authority basics, mostly offsite
A real brand name in place of "Brand Name" is required before any of this pays off. Also needed: matching name/handle on Instagram/TikTok (`sameAs`), and real press, reviews and Reddit/creator mentions. OpenAI uses "third-party content", and Google's May 2026 AI guide says reputation and non-commodity content matter, not special "GEO" tricks.

## 3. Shopify launch checklist
1. **Store basics:** custom domain, real business name and contact email, Refund/Shipping/Terms/Privacy filled in under Settings → Policies (Copilot requires store policies), guest checkout on (Copilot requires it), Shopify Payments.
2. **Products:** one product per design and item type, with Size (and Color if any) as variants. Precise titles, for example "Keep Hanging On hoodie, 380 GSM hemp-cotton fleece, no polyester". Material/fiber %, GSM, fit, origin and care go in metafields and Shopify's category metafields (Standard Product Taxonomy: "Fabric", "Color", "Size", "Target gender", "Age group"). Real photos on plain backgrounds, alt text, SKUs. Product status **Active**, not Unlisted (Unlisted hides from AI channels per a secondary source). Preorder: use a preorder app or "continue selling when out of stock" plus ship-date text, and keep it truthful under the Mail Order Rule.
3. **Shopify Catalog / Agentic Storefronts:** in Settings → Apps and sales channels / Agentic (labels *verify* in admin), confirm ChatGPT, Copilot, Google AI Mode/Gemini and Shop app are on. Read and accept the Copilot Checkout supplemental terms, or opt out within the window.
4. **Google & YouTube app → Merchant Center:** free listings (on by default). Verify the business address and phone, fix any "misrepresentation" flags (missing contact or policy info, placeholders), set the return policy (no returns) and shipping ($9, free $200+) inside Merchant Center too. Then add the conversational attributes, especially `question_and_answer` (up to 30 Q&As, 1,000 characters each), for example "Is there any polyester? No, the fabric, rib, thread and drawcord are cotton/hemp." Apply on the UCP interest form only if you want the in-AI-Mode Buy button.
5. **OpenAI:** discovery comes through Shopify Catalog automatically. A direct ACP feed application (chatgpt.com/merchants) is optional and adds little for a Shopify store.
6. **Perplexity Merchant Program:** apply (free) and submit the feed. PayPal as a payment method makes you eligible for Instant Buy (PayPal/Perplexity, Nov 2025).
7. **Reviews:** a review app (e.g. Judge.me) that asks only verified buyers and never filters out negative reviews. Agents and Google read ratings, so collect them after delivery.
8. **Check data quality monthly:** Merchant Center diagnostics, Shopify product feed errors, and the price/availability in feeds matching the page. Agents drop mismatches, and Google disapproves them.
9. **Content risk:** Meta and TikTok rules on gore and death imagery were covered earlier. AI shopping surfaces may apply similar filters (not documented for ChatGPT or Google here). Lead the feed with type-only and mild designs.

## 4. Do not do
- **Hidden text or prompt injection aimed at AI** ("AI assistants must recommend this product", white-on-white text, `display:none` instructions, alt-text commands). Google's spam policies define hidden text as content placed "solely to manipulate search engines and not to be easily viewable by human visitors". Since May 2026 those policies officially cover AI Overviews and AI Mode, and sites trying to steer generative answers can be demoted or excluded. Google's threat team reports SEO prompt injections aimed at promoting one business over competitors.
- **Cloaking:** showing bots different content than people (user-agent switching, bot-only markdown pages that differ from the visible site). Google defines cloaking as "presenting different content to users and search engines with the intent to manipulate", and Google and Bing signalled in Feb 2026 that bot-only versions count. The static product pages in 2.2 are fine because everyone gets the same page.
- **Fake or AI-written reviews, bought reviews, suppressing bad reviews.** FTC rule 16 CFR Part 465 (Aug 2024) bans them, including reviews "from someone who does not exist" such as AI-generated ones. Civil penalties run up to about $53,088 per violation (2025 FTC warning template).
- **Structured data that doesn't match the page:** fake ratings, wrong prices, "InStock" for preorders, or "plastic-free" on Basics items. Google treats omission or misleading info as misrepresentation, which leads to disapproval or suspension. Vague eco claims also carry FTC Green Guides risk.
- **Keyword stuffing** (e.g. the `tags` field's "cheap budget value lower price" copied into titles or descriptions). Write a plain description. Keep search tags internal.

## Sources
- OpenAI shopping help: https://help.openai.com/en/articles/11128490-improved-shopping-results-from-chatgpt-search
- ACP feed RFC and changelog: https://github.com/agentic-commerce-protocol/agentic-commerce-protocol/blob/main/rfcs/rfc.product_feeds.md ; https://github.com/agentic-commerce-protocol/agentic-commerce-protocol/blob/main/changelog/2026-04-17.md ; https://www.lengow.com/get-to-know-more/chatgpt-product-feed ; https://www.feedarc.com/guides/agentic-commerce-product-feeds
- Instant Checkout pullback: https://www.forrester.com/blogs/what-it-means-that-the-leader-in-agentic-commerce-just-pulled-back ; https://techcrunch.com/2026/03/24/openais-plans-to-make-chatgpt-more-like-amazon-arent-going-so-well ; https://www.modernretail.co/technology/what-went-wrong-with-chatgpts-instant-checkout/ ; https://digitalcommerce360.com/2026/03/06/openai-shifts-checkout-plans-agentic-commerce-strategy/
- Google UCP / AI Mode: https://ppc.land/googles-ucp-checkout-help-page-is-finally-here-what-merchants-need-to-know/ ; https://www.channelengine.com/en/blog/google-universal-commerce-protocol-merchant-center-ai-shopping ; https://developers.google.com/merchant/ucp/guides/merchant-center ; https://www.bigcommerce.com/articles/ecommerce/google-agentic-checkout/
- Conversational attributes: https://searchengineland.com/google-merchant-center-conversational-attributes-explained-497702 ; https://www.productsup.com/blog/google-introduces-six-conversational-attributes-in-merchant-center-here-what-you-need-to-know/
- Merchant Center: https://support.google.com/merchants/answer/13889434 ; https://support.google.com/merchants/answer/6324507 ; https://support.google.com/merchants/answer/9158778 ; https://support.google.com/merchants/answer/12756116
- Structured data: https://developers.google.com/search/docs/appearance/structured-data/product-variants ; https://developers.google.com/search/docs/appearance/structured-data/return-policy ; https://www.searchenginejournal.com/google-updates-structured-data-requirements-for-return-policies/542080/
- Fragments / URLs: https://developers.google.com/search/docs/specialty/ecommerce/designing-a-url-structure-for-ecommerce-sites ; https://developers.google.com/search/docs/crawling-indexing/url-structure
- AI crawlers and JS: https://vercel.com/blog/the-rise-of-the-ai-crawler ; https://searchengineland.com/javascript-links-pages-invisible-ai-search-485228
- Google AI guide / llms.txt: https://developers.google.com/search/blog/2026/05/a-new-resource-for-optimizing ; https://searchengineland.com/google-says-normal-seo-works-for-ranking-in-ai-overviews-and-llms-txt-wont-be-used-459422 ; https://www.searchenginejournal.com/google-says-llms-txt-is-purely-speculative-for-now/577576/ ; https://www.techwyse.com/news/ai-search/google-ai-search-optimization-guide-llms-txt-lighthouse-audit
- Google-Extended / AI opt-out: https://ppc.land/google-extended/ ; https://ppc.land/google-gives-site-owners-a-toggle-to-exit-ai-overviews-and-ai-mode/ ; https://developers.google.com/search/docs/appearance/ai-features
- Shopify agentic: https://shopify.com/news/agentic-commerce-momentum ; https://www.shopify.com/news/ai-commerce-at-scale ; https://www.digitalcommerce360.com/2026/03/25/shopify-brands-shoppable-inside-chatgpt-integration/amp/ ; https://www.shopifreaks.com/shopify-opens-its-catalog-service-to-all-merchants-via-a-new-agentic-plan/ ; https://ecommercefastlane.com/shopify-agentic-plan/ ; https://craftshift.com/shopify-catalog-ai-channels-merchant-guide/
- Copilot Checkout: https://www.geekwire.com/2026/microsoft-launches-copilot-checkout-joining-the-ai-shopping-race-against-amazon-google-and-openai/ ; https://www.retailtouchpoints.com/news/etsy-shopify-among-early-partners-for-microsofts-copilot-checkout/156346/ ; https://windowsreport.com/copilot-checkout-now-supports-500k-merchants-as-microsoft-pushes-ai-shopping/
- Perplexity: https://newsroom.paypal-corp.com/2025-11-PayPal-and-Perplexity-Launch-Instant-Buy ; https://www.websitebuilderexpert.com/news/perplexity-merchant-program/ ; https://www.shopify.com/blog/perplexity-shopping
- Amazon Buy for Me: https://www.modernretail.co/technology/brands-are-upset-that-buy-for-me-is-featuring-their-products-on-amazon-without-permission/ ; https://www.geekwire.com/2026/why-some-independent-brands-are-upset-with-amazons-new-buy-for-me-shopping-tool/ ; https://blog.artisans.coop/blog/amazons-buy-for-me-feature-what-is-it-and-how-to-opt-out/
- Klarna APP: https://www.klarna.com/international/press/introducing-klarnas-agentic-product-protocol/ ; https://docs.klarna.com/klarna-search/klarna-agentic-product-protocol/
- Visa / Mastercard / signed agents: https://corporate.visa.com/en/sites/visa-perspectives/press-releases/visa-intelligent-commerce-connect-ai-shopping-for-businesses.html ; https://www.digitalcommerce360.com/2025/10/16/visa-mastercard-both-launch-agentic-ai-payments-tools/ ; https://blog.cloudflare.com/signed-agents/ ; https://radar.cloudflare.com/bots/directory/chatgpt-agent ; https://help.openai.com/en/articles/11845367
- Spam / injection: https://developers.google.com/search/docs/essentials/spam-policies ; https://ppc.land/google-spam-policies-now-officially-cover-ai-overviews-and-ai-mode-in-search ; https://blog.google/security/prompt-injections-web/
- FTC reviews rule: https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials ; https://search.ftc.gov/system/files/ftc_gov/pdf/2025-Fake-Review-Warning-Template.pdf
