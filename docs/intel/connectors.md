# Claude connectors and self-running agents for the brand (researched 2026-11-29)

Research only. Nothing was connected, installed or enabled. Prices and features change often, so check each one at the source before you rely on it. "Unverified" means only third-party pages said so.

## TL;DR

- Every option below runs in the cloud. Nothing has to go on your phone or computer. Avoid four things: desktop extensions, `claude mcp add` local servers, Chrome or computer-use, and Remote Control.
- Your Claude Code plan already covers connectors and cloud scheduled tasks (Pro or higher). There is no extra Claude fee, but runs use up your plan's usage.
- **Free starter set:** GitHub (already linked), cloud scheduled tasks, Claude artifacts as the owner dashboard, Google Drive + Gmail + Calendar, Canva (free Canva account), Notion (free plan).
- **Add at launch:** Shopify (official connector, needs a Shopify plan, $29–39/mo), PostHog (free up to 1M events/mo; the site already has the hooks), Klaviyo (free tier) for email.
- **No official Claude connector found for TikTok, TikTok Shop, Instagram or Meta Ads.** Claude can't post or run ads there without third-party paid tools or approved developer apps.
- TikTok's posting API keeps posts **private** until TikTok audits your app. Instagram's API needs a Business account and a Meta app, with a cap of 50–100 posts per 24 h (Meta's own pages disagree).
- What self-running agents can do today: a weekly trend scan, competitor price notes, a nightly site test, and a "what changed" summary. Results get saved to the repo and to one private dashboard page, with a phone push notification.
- **Limits:** a cloud task can run at most once per hour. Every run uses your Claude plan's usage. Some websites are blocked by the environment's network rules. Anything a task does through a connector shows up as **you**.
- Keep a human approval step before anything is posted, sent or charged. Give each task only the connectors it needs, because by default a task gets all of them, including write access.
- Skip for now: Stripe (Shopify Payments covers payments), Zapier (the free plan is only about 50 calls/mo), and the paid ad-analytics suites (Supermetrics, Windsor.ai) until you are spending on ads.

## Connector table

"Device?" is always **No** for the web or cloud connector named. Every connector logs in to the outside service on your behalf (OAuth). Anything Claude reads from it goes into the session transcript.

| Connector (where) | What it does for this brand | Cost | Data / privacy risk | Setup |
|---|---|---|---|---|
| **GitHub** (already linked) | Tasks save reports to `docs/intel/`, open `claude/` branches and run the site checks. This is the memory for every agent. | Free. Actions on a private repo: 2,000 min/mo on GitHub Free | Low. Tasks push as you, so keep the Cloudflare manual deploy as the gate. | Done |
| **Cloud scheduled tasks** (claude.ai/code/routines) | The "agents that run themselves", described in the next section | Included in Pro/Max/Team (research preview) | Uses your plan's usage. Each task gets all connectors unless you remove them. | 5 min per task |
| **Claude artifacts** (built in) | A private dashboard page that a task republishes weekly (5–8 lines + links) | Included | Private until you share it. Don't put customer data on it. | Built in |
| **Google Drive** (directory, Anthropic-verified) | Store swatch photos, supplier quotes and the margin sheet. Claude can read and upload. | Free Google account | Medium. Claude can see the Drive files you give it access to. Use a separate business Google account. | 2 min |
| **Gmail** (directory) | Draft supplier and sewer emails, summarize quote threads, search the inbox. It drafts; you press send. | Free | Medium/high. It reads all your mail, so use a business-only Gmail. | 2 min |
| **Google Calendar** (directory) | Drop dates, sample deadlines, 2027 copyright fee date | Free | Low | 2 min |
| **Canva** (directory, partner) | Turn approved designs into TikTok/IG post layouts, resize to ad sizes, check brand use | Free Canva account works. Autofill and resize need paid Canva (Pro ~$15/mo, verify). | Low. Designs live in Canva. | 2 min |
| **Notion** (directory, partner) | Content calendar, caption bank, idea board with status | Free personal plan | Low | 5 min |
| **Figma** (directory) | Only if you move design work into Figma | Free Starter plan (limited) | Low | Optional |
| **Shopify** (official connector, launched ~May 2026) | Read orders, sales, inventory. Some guides say it can also add products and discounts (unverified). Weekly sales summary, low-stock alerts. | Free connector. Needs Shopify Basic $39/mo ($29/mo billed yearly). | **High.** Customer names and addresses would enter transcripts. Prompts should ask for totals only. | 5 min at launch |
| **Shopify AI Toolkit** (plugin) | Helps when moving the site to a Shopify theme (Liquid code, docs). Sends usage telemetry. | Free | Low | Only when building the theme |
| **PostHog** (plugin with a remote server) | Plain-English answers about the site: "top viewed designs", "where people drop off". `site/analytics.js` already sends these events. | Free up to 1M events/mo | Low. The site is set up cookieless with no personal data. | 10 min, plus POSTHOG_KEY in config |
| **Klaviyo** (remote MCP, mcp.klaviyo.com) | Drop-alert email list, campaign drafts, flow stats | Free Klaviyo tier (small list; verify the limit) | Medium (subscriber emails) | 10 min at launch |
| **Slack** (directory) | Somewhere for agents to post alerts. Not needed for one person; phone push from tasks does the job. | Free | Low | Skip |
| **Zapier** (plugin) | Bridge to 8,000+ apps, e.g. "new Shopify order → Google Sheet" | Free plan = 100 tasks/mo, each MCP call = 2 tasks (≈50 calls) | Medium (wide access) | Skip for now |
| **Stripe** (plugin) | Payments/refund data | Free plugin; Stripe fees per sale | Medium | Skip; Shopify Payments covers this |
| **Ayrshare / social-posting plugins** (community) | Schedule posts to TikTok/IG from Claude | Paid service (free tier unverified) | High (posting as you) | Later, if ever |
| **Supermetrics / Windsor.ai / Porter Metrics** (partner plugins) | Ad reports (Meta, TikTok Ads, GA4, Shopify) | Supermetrics and Windsor are paid. Porter says it has a free plan (unverified). | Medium | When ads start |
| **TikTok / TikTok Shop / Instagram / Meta Ads** | No official Claude connector found. Use the official TikTok for Shopify channel app (free) on the Shopify side instead. | None | — | — |

What **not** to use (each touches your device): desktop extensions (Claude Desktop only), servers added with `claude mcp add` (stored on your machine), the Klaviyo **local** server (Mac/Windows only), Claude in Chrome, computer use, and Remote Control folders.

## Agents that run themselves

### How it works now

A **cloud scheduled task** is a saved prompt plus this repo plus chosen connectors. It runs on Anthropic's servers on a schedule (hourly at most), when an API call fires it, or on a GitHub event. Your devices can be off. Each run is a full Claude Code session in auto mode. It pushes to a `claude/` branch and can send a push notification to your phone. You can open any run to see exactly what it did.

### Realistic tasks today (all free beyond your Claude plan)

| Task | Schedule | Output |
|---|---|---|
| **Trend scan:** dark humor, gym and alt fashion on TikTok/IG, read through web search (not the apps) | Weekly | `docs/intel/trends-YYYY-WW.md`: 5 trends, 5 caption ideas checked against the design line |
| **Competitor watch:** prices, drops and sales from heavyweight/goth/gym hoodie brands | Weekly | `docs/intel/competitors.md` table plus "what changed" |
| **Site health:** run `check_site.js`, scroll, fold and abuse tests, plus link checks | Nightly | Pass/fail line; opens an issue only on failure |
| **Platform rule watch:** TikTok Shop fees and content rules, Meta ad rules, FTC, tariffs | Monthly | Changes with sources in `docs/intel/rules.md` |
| **Trademark/name recheck:** web search for new uses of "Bury Me Softly" | Monthly | One line plus links. USPTO itself may be blocked, so you still check it by hand. |
| **Owner dashboard** | Weekly, after the others | Republishes one private artifact: 5–8 lines (site OK?, top trend, competitor change, to-dos) plus phone push |
| After launch: **sales/stock digest** (Shopify + PostHog) | Daily | Totals only: orders, top designs, low stock, drop-off step |
| After launch: **content drafts** (Canva + Notion) | Weekly | 3 draft posts in Canva and a Notion calendar entry. **You** post them. |

### Limits to know

- **No posting to TikTok or Instagram.** There's no connector. Direct API access needs your own developer app. TikTok shows API posts only to the poster until its audit passes, and unaudited apps are capped at 5 users per 24 h. Instagram needs a Business account and allows 50–100 API posts per 24 h. Meta and TikTok also restrict gore and death imagery in ads and shoppable content (see CLAUDE.md), so a human check is needed anyway.
- **Usage:** runs use the same plan usage as your chats. Once you hit your limit, runs are rejected until it resets, unless you turn on paid usage credits. **Don't** turn those on if you want $0. A few weekly tasks plus one nightly test should fit in Pro (est.).
- **Rate caps:** no more than once per hour per task. The account allows 100 scheduled runs/hour and 30 "Run now"/API fires per task per hour. GitHub events have hourly caps.
- **Network:** the Default environment has Limited access. Some sites are blocked (thehappyclothingcompany.com was). Web search still works. Connectors don't need allowlist changes. Adding a site needs your approval.
- **Reliability:** research preview, so behavior may change. A "Succeeded" run can still have done nothing useful; read the dashboard. If the GitHub link expires, tasks skip runs, and they turn off after 72 h.
- **Acts as you:** commits, emails and connector writes carry your name. Keep the Cloudflare manual production deploy as the gate.

### Recommended setup order

1. **Now ($0):** create 3 tasks (weekly trends + competitor watch, nightly site test, weekly dashboard). Each gets this repo and **no** connectors except GitHub. Add Drive, Gmail, Calendar, Canva and Notion only to the tasks that need them.
2. **At launch:** Shopify connector, PostHog key, Klaviyo free tier, the TikTok for Shopify channel app (Shopify side), and a daily sales/stock digest that reports totals only.
3. **Later (paid, when there's revenue):** an ad-reporting plugin (Supermetrics or Windsor.ai) once ads run, a social scheduler if you trust it, and Zapier paid only if a real workflow needs it.

## Sources

- Claude Code scheduled tasks (formerly routines), including plans, limits, connectors and branches: https://code.claude.com/docs/en/routines and https://code.claude.com/docs/en/web-scheduled-tasks
- Scheduled task types (cloud vs desktop vs /loop): https://code.claude.com/docs/en/scheduled-tasks
- Connectors directory: https://claude.com/connectors ; https://support.claude.com/en/articles/11724452-browsing-and-connecting-to-tools-from-the-directory ; https://claude.com/blog/connectors-directory
- Plugin catalog entries (PostHog, Notion, Stripe, Slack, Zapier, Canva, Shopify AI Toolkit, Supermetrics, Windsor.ai, Ayrshare, Porter-type): Claude plugin directory search, 2026-11-29
- Shopify connector launch: https://www.shopifreaks.com/shopify-launches-chatgpt-and-claude-connector-apps-that-let-merchants-manage-their-store-from-within-their-preferred-ai-agent/ ; https://craftshift.com/claude-connector-for-shopify-guide/ ; https://www.ringly.io/blog/claude-shopify ; Shopify Dev MCP: https://shopify.dev/docs/apps/build/devmcp
- Canva connector, free accounts: https://www.canva.com/help/mcp-agent-setup/ ; https://www.canva.dev/docs/connect/canva-mcp-server-setup
- Klaviyo MCP: https://developers.klaviyo.com/en/docs/klaviyo_mcp_server ; https://help.klaviyo.com/hc/en-us/articles/52833598880923
- TikTok Content Posting API (unaudited apps post privately only): https://developers.tiktok.com/doc/content-posting-api-reference-direct-post ; https://developers.tiktok.com/doc/content-sharing-guidelines
- Instagram content publishing limit: https://developers.facebook.com/docs/instagram-platform/content-publishing/ ; https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/content_publishing_limit
- PostHog pricing: https://posthog.com/pricing
- GitHub Actions billing: https://docs.github.com/en/billing/concepts/product-billing/github-actions
- Zapier MCP usage/pricing: https://docs.zapier.com/mcp/usage ; https://zapier.com/pricing
- Network and secrets in cloud environments: https://code.claude.com/docs/en/cloud-environments
