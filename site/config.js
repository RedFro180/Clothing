// Site settings. Change these, no code knowledge needed.
window.SITE_CONFIG = {
  BRAND: "Bury Me Softly",             // brand name (owner decision 2026-12-06); trademark not yet filed
  // Headline. Don't claim "no plastic" or "natural" for the whole shop: the Basics line has polyester and plastisol
  // (FTC Green Guides). Keep those claims on the Natural line only.
  TAGLINE: "",                         // line under the brand in the footer; blank = none (the top of the page shows the brand name, then reviews)
  // Small line above the headline. {natural} and {basics} are replaced with the line names below.
  KICKER: "",                                   // small line above the headline; blank = none. {natural}/{basics} = line names
  // The two lines (quality tiers). Rename here; the whole site and the policies page follow.
  //   natural = hemp/cotton/merino, natural dyes, no plastic.   basics = lower price, cotton/polyester, plastisol print (shown as "Common").
  TIER_NAMES: { natural: "Natural", basics: "Common" },
  // Label for the top row. Keep "Featured" until you have real sales; calling unsold
  // items "best sellers" is a false claim (FTC Act Section 5).
  FEATURED_LABEL: "Featured",
  // Where preorder / notify-me requests go.
  // FORM_ENDPOINT: a form service URL (e.g. a Formspree form URL). Leave "" to use email instead.
  FORM_ENDPOINT: "",
  CONTACT_EMAIL: "hello@example.com",  // replace with your shop email
  // The shop's real web address once it has one, e.g. "https://yourbrand.com". Used for search-engine links
  // (sitemap, product pages, structured data). Blank = not set yet; the public build (tools/build_hosted.py --public) needs it.
  SITE_URL: "",
  // Business details for the policies page and footer. Card networks, Shopify, TikTok Shop and ad platforms expect these.
  BUSINESS_NAME: "",                   // legal name, e.g. "Your Name LLC"
  BUSINESS_ADDRESS: "",                // mailing address or registered PO box (also required in marketing emails: CAN-SPAM)
  // Ship time stated to buyers (FTC Mail Order Rule: if none is stated you must be able to ship within 30 days).
  SHIP_WINDOW: "",                     // e.g. "Ships 4–6 weeks after payment"
  ORIGIN: "",                          // country of origin shown on every Natural product, e.g. "Made in USA" or "Imported"
  // Basics are printed on imported blanks: copy the country from the blank's label (FTC Textile Rule), e.g.
  // "Made in Honduras, printed in USA". Text with [brackets] is a placeholder and is NOT shown to shoppers.
  ORIGIN_BASICS: "Made in [country on blank label], printed in USA",
  // California Prop 65 warning for Basics (plastisol ink, polyester). Only shown when PROP65_SHOW is true and the text is filled.
  // Ask the printer for a phthalate-free plastisol statement first; if a warning is needed, use the official wording, e.g.
  // "WARNING: This product can expose you to chemicals including [chemical], which is known to the State of California to cause
  //  [cancer / birth defects or other reproductive harm]. For more information go to www.P65Warnings.ca.gov."
  PROP65_SHOW: false,
  PROP65_WARNING: "",
  POLICY_UPDATED: "2026-12-07",                  // date the policies were last updated, e.g. "2026-12-01"
  CURRENCY: "USD",
  // Shipping shown on products and in the preorder list. PLACEHOLDERS: set your real numbers.
  SHIPPING_FLAT: 9,                    // dollars per order
  FREE_SHIP_OVER: 200,                 // free shipping when the order subtotal is this many dollars or more (0 = off)
  FREE_SHIP_QTY: 0,                    // or: free shipping at this many items (0 = off). Item counts include cheap socks, so dollars is safer.
  // Private analytics (only you see it). Make a free PostHog account, copy the "Project API key", paste it here.
  POSTHOG_KEY: "",
  POSTHOG_HOST: "https://us.i.posthog.com",
  // Order limits (protect against huge or fake orders). Large orders are still accepted but marked for you to check.
  MAX_QTY_PER_ITEM: 3,                 // most of one design + size a shopper can add
  MAX_ITEMS_PER_ORDER: 8,              // most hoodies in one preorder request
  LARGE_ORDER_ITEMS: 4,                // at this many hoodies the request is flagged "large order: verify before payment"
  // Sizes that are out of stock, by design number (the number at the start of each image name).
  // Example: SOLD_OUT: { 11: ["S", "3XL"], 27: ["M"] }. Shoppers can ask to be told when it's back.
  SOLD_OUT: {},
  // Show the "Text me" option for restock alerts. Only turn on once you have an SMS tool that
  // records consent and can send the texts (e.g. a Shopify back-in-stock or SMS app).
  SMS_ENABLED: false,
  // Social links for the footer. Leave "" to hide.
  INSTAGRAM: "",
  TIKTOK: "",
  // Size guides (garment measured flat). Blank = "Measurements coming soon". Natural hoodies use SIZE_CHART below;
  // everything else is here. Basics line: "hoodie-basics", "tee-basics" (different blanks, so measure them separately). Hats are one size.
  SIZE_CHARTS: {
    tee: [
      { size: "S", chest: "", length: "", sleeve: "" }, { size: "M", chest: "", length: "", sleeve: "" },
      { size: "L", chest: "", length: "", sleeve: "" }, { size: "XL", chest: "", length: "", sleeve: "" },
      { size: "2XL", chest: "", length: "", sleeve: "" }, { size: "3XL", chest: "", length: "", sleeve: "" },
      { size: "4XL", chest: "", length: "", sleeve: "" },
    ],
    underwear: [
      { size: "S", waist: "", inseam: "" }, { size: "M", waist: "", inseam: "" }, { size: "L", waist: "", inseam: "" },
      { size: "XL", waist: "", inseam: "" }, { size: "2XL", waist: "", inseam: "" },
    ],
    socks: [
      { size: "S/M", us_men: "", us_women: "" }, { size: "L/XL", us_men: "", us_women: "" },
    ],
    "hoodie-basics": [
      { size: "S", chest: "", length: "", sleeve: "" }, { size: "M", chest: "", length: "", sleeve: "" },
      { size: "L", chest: "", length: "", sleeve: "" }, { size: "XL", chest: "", length: "", sleeve: "" },
      { size: "2XL", chest: "", length: "", sleeve: "" }, { size: "3XL", chest: "", length: "", sleeve: "" },
    ],
    "tee-basics": [
      { size: "S", chest: "", length: "", sleeve: "" }, { size: "M", chest: "", length: "", sleeve: "" },
      { size: "L", chest: "", length: "", sleeve: "" }, { size: "XL", chest: "", length: "", sleeve: "" },
      { size: "2XL", chest: "", length: "", sleeve: "" }, { size: "3XL", chest: "", length: "", sleeve: "" },
    ],
    sweatpants: [
      { size: "S", waist: "", hip: "", inseam: "" }, { size: "M", waist: "", hip: "", inseam: "" },
      { size: "L", waist: "", hip: "", inseam: "" }, { size: "XL", waist: "", hip: "", inseam: "" },
      { size: "2XL", waist: "", hip: "", inseam: "" }, { size: "3XL", waist: "", hip: "", inseam: "" },
      { size: "4XL", waist: "", hip: "", inseam: "" },
    ],
  },
  SIZE_UNITS: "in",
  SIZE_CHART: [
    { size: "S",   chest: "", length: "", sleeve: "" },
    { size: "M",   chest: "", length: "", sleeve: "" },
    { size: "L",   chest: "", length: "", sleeve: "" },
    { size: "XL",  chest: "", length: "", sleeve: "" },
    { size: "2XL", chest: "", length: "", sleeve: "" },
    { size: "3XL", chest: "", length: "", sleeve: "" },
    { size: "4XL", chest: "", length: "", sleeve: "" },
  ],
  // How each item fits and fabric weight, shown on every product and in the size guide. Blank = hidden.
  // All sales are final, so fill these in: e.g. FIT hoodie "Relaxed, boxy fit. True to size; size down for a closer fit." WEIGHT hoodie "400 GSM".
  // hoodie-basics / tee-basics = the Basics line (different blanks, different fit).
  FIT: { hoodie: "", tee: "", sweatpants: "", underwear: "", socks: "", hats: "", "hoodie-basics": "", "tee-basics": "" },
  WEIGHT: { hoodie: "", tee: "", sweatpants: "", "hoodie-basics": "", "tee-basics": "" },
  // "Get the set" (hoodie + sweatpants in the same design). Dollars off when both are in one order; 0 = no discount.
  SET_DISCOUNT: 0,
  // Small "get first access to new drops" card: shows once after 30 seconds or the 2nd product opened, then not again for 30 days.
  DROP_PROMPT: true,
  // About section. Leave text "" to hide it. Template (replace with your own words):
  //   title: "Who makes this"
  //   text: "I'm [name], a lifter from Ohio. I make the Natural line in small batches from hemp, cotton and wool, with no plastic,
  //          because what touches your skin all day should be real. The jokes are dark because life can be. They're for
  //          getting through it, not giving up. If it's more than a joke tonight, call or text 988."
  //   photo: "photos/about.jpg" (optional; put the file in site/photos)
  ABOUT: { title: "", text: "", photo: "" },
  // The spinning ring at the top shows the Featured items (FEATURED in tools/build_site.py).
  HERO_SPEED: 24,                      // seconds for one full turn of the ring; bigger = slower
  // ---------- shop features (true = on, false = off). All of them follow "reduce motion" settings. ----------
  VOICE: true,                         // dark, dry wording for empty list, no results, "added" message, footer line, empty saves
  ADD_FEEDBACK: true,                  // after Add: picture flies to the list button, count pulses, message with Undo
  // News strip above the header. Real facts only: no fake stock, timers or "people viewing" (FTC dark patterns).
  // {ship_window} = SHIP_WINDOW, {free_ship_over} = FREE_SHIP_OVER as money. A line whose {value} is empty is skipped.
  TICKER_ON: true,
  TICKER: [
    "{ship_window}",
    "Free shipping on orders {free_ship_over}+",
    "Preorders open. Nothing is charged until we confirm a ship date.",
    "If it's more than a joke tonight: call or text 988.",
  ],
  // Customer reviews. They cycle at the top of the page (4-5 stars, newest first) and "Read all" shows EVERY review with the average.
  // Rules (FTC 16 CFR Part 465, Consumer Review Fairness Act): only real reviews from real buyers; never write, buy or edit
  // the meaning of a review; post the bad ones too (leave out only spam, slurs, threats, personal details); a free product
  // given for a review must be disclosed (set gifted: true). Blank list = the top shows just the brand name.
  // One review: { name: "Sam R.", rating: 5, text: "Heavy and soft.", product: "slug-from-the-shop", date: "2027-01-20", verified: true }
  REVIEWS_ON: true,
  REVIEW_FORM: true,                   // "Write a review" form in the reviews panel (sends to you like a preorder; you add it here)
  REVIEWS: [
  ],
  SEARCH_SUGGEST: true,                // up to 6 matching products with pictures under the search box while typing
  DIG_BUTTON: true,                    // "Dig one up" button: opens a random product
  MOTION_REVEAL: true,                 // products rise in as you scroll; a short fade when filters change
  SHARE_SAVED: true,                   // "Share this list" in Saved: a link others can open without touching their own saves
  FIT_FINDER: true,                    // "Find my size" in the size guide. Stays hidden until the size chart has chest numbers.
  // Next drop date: shown as "Next drop: <date> · in 3 days" ONLY while it's in the future, then it disappears.
  // Use a real date you will keep (FTC: no fake or resetting countdowns). Format: "2027-01-15T18:00:00-05:00". "" = hidden.
  NEXT_DROP: "",
  NEXT_DROP_LABEL: "Next drop",
  // ---------- stand-out extras (true = on, false = off). All work by keyboard and screen reader and follow "reduce motion". ----------
  EASTER_EGGS: true,                   // a skeleton strolls along the bottom (type ↑↑↓↓←→←→BA, or hold the logo 1 s); grave drawing when a search finds nothing
  MASCOT: false,                        // sleeping cotton skeleton, bottom-left: wakes on hover/tap with "Need a size?", "Dig one up", "Hush" (hides 7 days)
  COFFIN_ICON: true,                   // the preorder list button's coffin fills up as items are added (dirt puff on add)
  BACKGROUND: "crypt",                 // "crypt" = stone crypt photo behind the top of the page (default; image in img/bg/, built by tools/build_bg.py); "black" = plain black; "room" = the old smoke + gallery room canvas
  NEON_COLOR: "#b3121b",               // accent red for picked buttons and the main button (#rrggbb)
  ROOM: true,                          // (only with BACKGROUND "room") background = a dark gallery room (wall, floor, lamp reflections); false = plain smoke
  FLOAT: true,                         // clothes hover above the floor with a slow bob and a floor shadow
  GLOW_STRENGTH: 0.8,                  // red light under the spinning items (and the lamp in the room background): 0 = off, 1 = strongest
  GLOW_COLOR: "#c4322a",               // lamp color (#rrggbb); keep it dark enough that light text stays readable
  NIGHT_SHIFT: true,                   // visitor's local time: 00:00–05:00 darker smoke, thin moon, line below; 05:00–07:00 a faint warm tint
  NIGHT_SHIFT_LINE: "Still up? Same.",  // replaces the small line above the headline at night
  EPITAPH_MAKER: true,                 // "Write your epitaph": makes a headstone picture (story or post size). Nothing typed is saved or sent.
  TOE_TAG: true,                       // after a preorder request: the order summary as a toe tag (Save tag / Print)
  FIELD_STORY: false,                   // "Field to grave": 4 steps of how a Natural-line piece is made (Natural line claims only)
  // Real photos for the 4 story steps (cotton, dye, print, you), e.g. "photos/story-1.jpg". "" = use the drawing.
  STORY_PHOTOS: ["", "", "", ""],
  FIT_SILHOUETTE: true,                // body outline + hoodie/tee at a chosen size, in the size guide. Hidden until the chart has chest + length numbers.
};
