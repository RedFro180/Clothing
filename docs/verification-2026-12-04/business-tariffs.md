# Verify pass 5: tax, fees, tariffs, platform stats (accessed 2026-12-04)

Method: source pages opened with curl through the proxy (WebFetch could not resolve hosts here). Blocked or failed: ohiosos.gov (maintenance page, 403), help.shopify.com/managed-sales-tax (403), seller-us.tiktok.com fee pages (404), inc.com (403). Where an official page was blocked, the statute or another official page was used.

| File:section | Claim as written | Verdict | Correct value / exact quote | Source URL |
|---|---|---|---|---|
| business-setup §1, README, CLAUDE.md | Ohio LLC articles $99 | CONFIRMED | ORC 111.16(F): "For filing and recording articles of organization of a limited liability company, for filing and recording an application to become a registered foreign limited liability company … ninety-nine dollars" (page last updated Feb 19, 2025) | https://codes.ohio.gov/ohio-revised-code/section-111.16 |
| README, business-setup | EIN free at irs.gov | CONFIRMED | "get an EIN directly from the IRS in minutes for free" | https://www.irs.gov/businesses/small-businesses-self-employed/get-an-employer-identification-number |
| business-setup §2, README | Vendor's license $50, one time, from Apr 9 2025 (HB 366) | CONFIRMED | ORC 5739.17 (eff. 4-9-2025): "a license fee of fifty dollars for each fixed place of business"; transient vendor also $50 | https://codes.ohio.gov/ohio-revised-code/section-5739.17 |
| business-setup §2, README | SE tax 15.3%; SS wage base $184,500 (2026) | CONFIRMED | "The self-employment tax rate is 15.3% … 12.4% for social security … 2.9% for Medicare … For 2026, the first $184,500 …" | https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes |
| business-setup §2, README | Ohio deducts first $250k business income; rest 3% | CONFIRMED | ORC 5747.01: "… two hundred fifty thousand dollars for all other individuals" (125k each if MFS); ORC 5747.02(A)(4)(a): "tax … on taxable business income shall equal three per cent" | https://codes.ohio.gov/ohio-revised-code/section-5747.01 ; https://codes.ohio.gov/ohio-revised-code/section-5747.02 |
| business-setup §2 | Non-business income 2.75% "flat" above $26,050 (2026) | PARTLY | "For taxable years beginning in 2026 and thereafter, $332.00 plus 2.75% of the amount in excess of $26,050" (one bracket, but with a $332 base) | https://codes.ohio.gov/ohio-revised-code/section-5747.02 |
| business-setup §2, CLAUDE.md | Ohio CAT exclusion $6M | CONFIRMED | ORC 5751.01(R): "'Exclusion amount' means three million dollars beginning in 2024 and six million dollars beginning in 2025." | https://codes.ohio.gov/ohio-revised-code/section-5751.01 |
| README | Ohio taxes shipping charges | CONFIRMED | ORC 5739.01(H) "price" includes "(iv) Delivery charges … including transportation, shipping…" | https://codes.ohio.gov/ohio-revised-code/section-5739.01 |
| README, business-setup §2 | Shopify will not file your sales tax (automated filing closed to new stores, ends after 2026) | PARTLY | Correct for your own Shopify-store orders. But Shopify now has "US sales tax managed by Shopify": tax is "calculated, collected, and remitted on your behalf" for online orders through the Shop marketplace (Shop app) only; early access; listed for stores opened after Oct 27, 2026; free to $100k, then the Shopify Tax fees. Automated filing covers sales through Dec 31, 2026 (NY one more quarter). | https://help.shopify.com/en/manual/taxes/us/managed-sales-tax (403 to curl; text from search extract) ; https://help.shopify.com/en/manual/taxes/shopify-tax/pricing |
| business-setup §2, store §Tax | Shopify Tax free first $100k, then 0.35%, cap $0.99/order; lifetime for stores created on/after May 13 2026 | CONFIRMED (plus detail) | "fully discounted until your store reaches 100,000 in lifetime global sales" (all stores from Jan 1 2027; before that pre-May-13 stores reset yearly); US rate Basic/Grow/Advanced "0.35%", "capped at 0.99 per order" | https://help.shopify.com/en/manual/taxes/shopify-tax/pricing |
| README | Ohio 2027 sales-tax holiday: 15 days from August 2027, items ≤$500 | PARTLY | HB 479 signed June 24 2026: "expands the state's sales tax holiday to fifteen days beginning in August 2027 … priced at $500 or less are exempt." Exact 2027 dates not yet published by Ohio Tax. 2026 holiday was only Aug 7–9, clothing ≤$75. | https://sovos.com/regulatory-updates/sut/ohio-again-expands-sales-tax-holiday-for-2027-under-house-bill-479/ ; https://woub.org/2026/08/06/ohio-sales-tax-holiday-more-limited/ |
| business-setup §3, README | Mileage 72.5¢ Jan–Jun 2026, 76¢ from Jul 1 2026 (IRS Announcement 2026-11) | CORRECTED (citation only) | Rates right; IRS source is IR-2026-29, not "Announcement 2026-11": "2026 (July 1 – Dec. 31) 76 … IR-2026-29; 2026 (Jan. 1 – June 30) 72.5 … IR-2025-128" | https://www.irs.gov/tax-professionals/standard-mileage-rates |
| README, value-line-mfg §1b | CBP informal entry $2.77; formal min $34.58 (FY2027, from Oct 1 2026) | CONFIRMED | CBP Dec. 26-14, Table 1: "Informal Entry or Release; Automated $2.77", "Minimum Merchandise Processing Fee $34.58", max $670.86; manual informal $8.30/$12.45 | https://public-inspection.federalregister.gov/2026-15530.pdf |
| business-setup §1, CLAUDE.md | Florida LLC $125 + $138.75/yr; $400 late fee | CONFIRMED | "Total Fee For New Florida/Foreign LLC $125.00"; "Annual Report … $138.75"; "Received after May 1 $538.75" (= $400 extra); "Certificate of Conversion $25.00 (+ New Entity Filing Fees, if applicable)" | https://dos.fl.gov/sunbiz/forms/fees/llc-fees/ |
| store §Shopify, CLAUDE.md | Basic $39/mo ($29 yearly), 2.9% + 30¢, 2% third-party gateway | CONFIRMED | "Pay monthly $39 USD/mo Pay yearly $29 USD/mo"; "Online standard card rates 2.9% + 30¢"; "Third-party transaction fees 2%"; Grow $79 yearly, Advanced $299 yearly | https://www.shopify.com/pricing |
| store §TikTok, growth Part 3, README | TikTok Shop referral 6% (table) / 8% from Aug 4 2026 (unconfirmed) | UNVERIFIABLE (as written, correctly hedged) | TikTok's own fee pages not reachable. beBOLD (Sep 14 2026): sources report 6%→8% Aug 4 2026, "TikTok's publicly accessible category table still displays mostly 5% to 6% rates". Keep "budget 8%, check settlement". | https://www.bebolddigital.com/news/tiktok-shop-8-percent-referral-fee |
| store §TikTok, README | $150 − 8% − 15% − $9 ≈ $106; 23% margin at $72 | CONFIRMED (arithmetic) | 150 − 12 − 22.50 − 9 = 106.50; 106.50 − 72 = 34.50 = 23% | (calculation) |
| value-line-mfg §TL;DR | Supreme Court struck down IEEPA tariffs Feb 20 2026 | CONFIRMED (secondary, many) | Learning Resources, Inc. v. Trump (with Trump v. V.O.S. Selections), decided Feb 20 2026, 6–3: IEEPA does not authorize tariffs. Slip opinion not opened. | https://reason.com/2026/02/20/the-supreme-court-just-struck-down-trumps-emergency-tariffs ; https://www.paulweiss.com/insights/client-memos/supreme-court-holds-that-ieepa-does-not-authorize-tariffs |
| value-line-mfg §1a | Section 301 forced-labor from Jul 24 2026: +10% PK, BD, IN, KH; +12.5% CN, VN, TR; stacks on MFN | CONFIRMED | 91 FR (Jul 28 2026), doc 2026-15181: "on or after 12:01 a.m. eastern time on July 24, 2026"; "10 percent on goods of … Bangladesh, Cambodia … India … Pakistan"; "12.5 percent tariffs on products of China / Vietnam / Türkiye". Plain 10%/12.5% (not "net of MFN") for these = stacks. | https://www.federalregister.gov/documents/2026/07/28/2026-15181/notice-of-actions-in-section-301-investigations-of-acts-policies-and-practices-of-various-economies |
| value-line-mfg §1a | Portugal (EU): MFN + 301 capped at 10% → likely +0 (verify) | CONFIRMED | "where such product's MFN tariff is greater than or equal to 10 percent, the Section 301 tariff applied shall be zero" → 16.5% cotton hoodie pays +0 | same FR notice |
| value-line-mfg §1a | Bangladesh: "some volume duty-free under a tariff-rate quota" | PARTLY | TRQs for Bangladesh, Cambodia, Indonesia, Malaysia to be set "when feasible"; "Until the Trade Representative establishes the TRQs … impose … 10 percent" on that textile/apparel. Not in force at notice date. | same FR notice |
| value-line-mfg §1a | China also keeps old 7.5% Section 301 | NOT RE-CHECKED | (Not opened this pass.) | — |
| value-line-mfg §1b | De minimis suspended indefinitely, all modes (CBP, June 24 2026) | CONFIRMED | Docs 2026-12670 and 2026-12669 (interim final rules, effective 2026-06-24): "all entries of merchandise valued at $800 or less arriving through all modes other than the international postal network must utilize formal or informal entry procedures" (12669 covers mail) | https://www.federalregister.gov/documents/2026/06/24/2026-12670/… ; …/2026-12669/… |
| value-line-mfg §1b | "continued by EO 14388, Feb 20, 2026" | UNVERIFIABLE | The rule text cites EO 14324 and others; no "14388" found in it. Drop the EO number or verify it. | https://www.govinfo.gov/content/pkg/FR-2026-06-24/html/2026-12670.htm |
| value-line-mfg §1a | HTS 6110.20 cotton 16.5%; synthetic 6110.30 ~32%; tee 6109.10 16.5% / synthetic 32% | CONFIRMED | hts.usitc.gov: 6110.20.20 "16.5%"; 6110.30.30 "32%"; 6109.10.00 "16.5%"; 6109.90.10 "32%" | https://hts.usitc.gov/reststop/search?keyword=6110.20.20 |
| value-line-mfg (new) | (not in doc) hemp-majority knit tops | NEW FACT | 6110.90.90 "Of other textile materials … Other": 6% MFN. A 55/45 hemp/cotton hoodie would likely classify here (6% + 301) vs 16.5% for 30/70. Get a CBP binding ruling before relying on it. | https://hts.usitc.gov/reststop/search?keyword=6110.90 |
| CLAUDE.md Business setup | Copyright fees change Jan 5 2027 (Standard $65 → $85; Single App proposed retired — verify) | CORRECTED | Final rule Nov 18 2026: Standard $65 → $85 confirmed. Single Application is **retained**, $45 → $55 ("the Office has decided to retain the Single Application for now … increases its fee by $10"). Group 2-D artwork $85 → $130; paper $125 → $185. | https://www.copyright.gov/rulemaking/feestudy2026/ ; https://www.govinfo.gov/content/pkg/FR-2026-11-18/pdf/2026-23415.pdf |
| CLAUDE.md Returns | USPS Ground Advantage/Priority include $100 insurance; claims 15–60 days | CONFIRMED | Ground Advantage: "$100 insurance is included (for both outbound and return shipments)"; claims table "Priority Mail 15 days 60 days; USPS Ground Advantage 15 days 60 days" | https://www.usps.com/ship/ground-advantage.htm ; https://www.usps.com/help/claims.htm |
| CLAUDE.md Returns | Visa 13.1 'not received' needs proof of DELIVERY | CONFIRMED | Visa Dispute Management Guide (Oct 2026): "Provide proof of delivery (POD). A valid POD should include: The full delivery address, which must match the invoice … Delivery status details from the courier" (signature/photo optional) | https://bd.visa.com/dam/VCOM/global/support-legal/documents/merchants-dispute-management-guidelines.pdf |
| growth-playbook Part 3 | Teens: Pew Sept–Oct 2025, n=1,458; TikTok/IG ~6 in 10+; Snapchat 55%; Facebook 31%; almost constantly TikTok 21% (16% in 2022), YouTube ~20%, IG 12%, Snap 12%, FB 3% | CONFIRMED | "online survey of 1,458 U.S. teens from Sept. 25 to Oct. 9, 2025"; "Snapchat (55%) … Facebook (31%)"; "TikTok almost constantly ticked up slightly to 21% this year, from 16% in 2022"; "12% for each … just 3% … Facebook" | https://www.pewresearch.org/internet/2025/12/09/teens-social-media-and-ai-chatbots-2025/ |
| growth-playbook Part 3 | YouTube ~9 in 10 "in Pew's 2024 data" | PARTLY | Same figure is in the 2025 report: "Roughly nine-in-ten report ever using it." | same |
| growth-playbook Part 3 | Adults 18–29: 80% Instagram; about half TikTok daily; Facebook 71% all adults, 80% ages 30–49; n=5,022 Feb–June 2025 | CONFIRMED | "eight-in-ten adults ages 18 to 29 say they use Instagram"; "Roughly half of 18- to 29-year-olds say they go on TikTok at least once a day" (daily items from a separate survey, n=5,123, Feb 24–Mar 2 2025); "Most Americans (71%) … Facebook … 30- to 49-year-olds … (80%)" | https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/ |
| growth-playbook Part 3 | About half of 18–29 use Reddit | UNVERIFIABLE | The age figure is only in a chart image; the text gives 26% of all adults. | same |
| growth-playbook Part 3 | Socialinsider ER, Shorts 200B/day, Pinterest Gen Z >50% | NOT RE-CHECKED | Vendor/earnings-call figures; not opened this pass. | — |

## Edits to make (exact old → new)

1. docs/intel/business-setup.md §3 Vehicle:
   `**From July 1, 2026 it is 76¢/mile** (IRS Announcement 2026-11; confirmed (corrected 2026-11-30, see verification.md)).`
   → `**From July 1, 2026 it is 76¢/mile** (IRS IR-2026-29; irs.gov standard-mileage-rates page, checked 2026-12-04).`

2. CLAUDE.md "Business setup facts":
   `- Copyright fees change Jan 5, 2027 (Standard $65 → $85; Single App proposed retired — verify).`
   → `- Copyright fees change Jan 5, 2027 (final rule Nov 18, 2026): Standard $65 → $85; Single Application kept, $45 → $55; group of 2-D artworks $85 → $130.`

3. docs/value-line-manufacturing.md §1b:
   `(CBP final rules, June 24, 2026; continued by EO 14388, Feb 20, 2026)`
   → `(CBP interim final rules 2026-12670 and 2026-12669, effective June 24, 2026)`

4. docs/value-line-manufacturing.md §1a table, Bangladesh row:
   `+10% (some volume duty-free under a tariff-rate quota)`
   → `+10% (a tariff-rate quota for apparel made with US cotton is planned "when feasible"; until USTR sets it, 10% applies)`

5. docs/value-line-manufacturing.md §1a table, Portugal row:
   `EU tier is capped (MFN + 301 ≤ 10%), so likely +0 | – | ~16.5% (verify)`
   → `EU tier is capped: 301 is zero when MFN ≥ 10% (FR 2026-15181), so +0 | – | ~16.5%`

6. docs/value-line-manufacturing.md after the 6110.20/6110.30 line, add:
   `- Hemp-majority knit tops (e.g. 55/45 hemp/cotton) likely fall under 6110.90.90 "other textile materials": 6% MFN (hts.usitc.gov, 2026-12-04). Get a CBP binding ruling before relying on it.`

7. docs/intel/README.md "Corrections" bullet:
   `- **Shopify will not file your sales tax** (filing closed to new stores, ends after 2026). You file Ohio returns, or pay ~$30/return.`
   → `- **Shopify will not file sales tax for your own store's orders** (automated filing closed to new stores, ends after 2026 sales). You file Ohio returns, or pay ~$30/return. Exception: Shop-app (Shop marketplace) orders can be "managed by Shopify" (collected and remitted; early access).`

8. docs/intel/README.md Ohio holiday bullet:
   `- **Ohio 2027 sales-tax holiday:** 15 days from August 2027, items ≤ $500,`
   → `- **Ohio 2027 sales-tax holiday (HB 479):** 15 days starting in August 2027 (exact dates not yet published), items ≤ $500,`

9. docs/growth-playbook.md Part 3 teens:
   `YouTube is the most used (about 9 in 10 in Pew's 2024 data).`
   → `YouTube is the most used (about 9 in 10).`
   and `- About half use Reddit.` → `- Reddit: 26% of all adults; the 18–29 figure is only in Pew's chart (not checked).`

10. docs/intel/business-setup.md §2 Ohio income tax:
   `Non-business income: 2.75% flat above $26,050.` → `Non-business income: $332 plus 2.75% of income above $26,050 (none at or below $26,050).`
