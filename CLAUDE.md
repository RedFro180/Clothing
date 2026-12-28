# Bury Me Softly (clothing brand): short project notes

Shortened 2026-12-28 to save usage. **The full history is `docs/project-history.md` (about 94,000 characters). Do not read it all: grep it for the topic before changing anything it covers.** Add new detail there, and only lasting rules here. Not legal or tax advice.

## Owner
- First business. Ohio, may move to Florida. Trained food inspector. Wants unbiased facts, no agreeableness, short plain replies, low usage cost.
- The food, trailer and building project is separate: repo RedFro180/Armory-vs-John-St. Do not mix the two.

## Lines that hold
- Never draw a suicide or self-harm method or near-miss, a hanging shape, or a wish to die. No violence against others. Other dark humor is fine.
- 988 and Crisis Text Line (HOME to 741741) as plain text only.
- Never add made-up reviews, fake urgency, hidden prompts or cloaking.
- Natural line: no plastic or synthetic polymer anywhere. Never call Common items natural, eco, plastic-free or waterproof. Never tell shoppers "ready-made blanks".
- Push only to `claude/` branches. No pull request unless asked.

## Current decisions
- Brand: **Bury Me Softly**. No exact USPTO match found; nearest is BURY ME WITH ART (class 25, published for opposition). Attorney clearance advised. burymesoftly.com was free on 2026-12-06.
- Two lines: Natural (about 30% hemp / 70% cotton, natural dye) and Common (config key `basics`).
- Prices: Natural hoodie $150, tee $60, sweatpants $140, hats $60, boxers $38, crew socks $24. Common hoodie $70, tee $35, sweatpants $60, hats $30, boxers $20, crew socks $15. Change in `tools/build_site.py` AND `docs/intel/data/products.json`.
- All sales final. Wrong, lost, damaged or faulty items are fixed within 7 days. Free shipping at $200; the $9 rate is a placeholder.
- Core buyers 22 to 34. No ads under 18. Gore, bones and sexual art is likely refused in ads.

## Where things are
- `site/`: static storefront (HTML, CSS, JS), settings in `site/config.js`, build with `python3 tools/build_site.py --seo`.
- Tests: `tools/check_site.js`, `scroll_test.js`, `fold_test.js`, `back_test.js`, `abuse_tests.js`, `customer_runs.js`, `reviews_test.js`, `hosted_test.py`. Run the ones that cover the change.
- Art: `designs/owner-hoodies`, `designs/owner-natural`, `designs/owner-items` are on the shop. Older sketches are not.
- Docs: `docs/owner-guide.md`, `docs/intel/`, `docs/suppliers.md`, `docs/design-clearance.md`, `docs/tech-pack-*.md`.
- Weekly scan follows `docs/intel/SCAN.md`. Paused by the owner 2026-12-28; the scheduled task "Weekly trend scan" is off, not deleted, and is tied to the old long chat.

## Artifacts
- Storefront preview: slug 5b74a0d4-d6f9-494f-9228-089e5255c623. It is PUBLIC: republish with shared_live "public" and artifact_title "Storefront preview". Limits: 512 files, 256 per call. Leave out `_headers`, keep the downloads capability.
- Dashboard: slug 47726fac-4c9c-4793-b780-89611a363253. Database writes may need the owner's click.
- Others (all designs, item ideas, logos, sketch review): slugs in the history file.

## Still needed from the owner
Contact email, business name and address, ship window, origin, size charts, form endpoint, handles, swatch tests, factory samples.

## Saving usage
- No agents for what a few searches can settle. When agents are needed, follow `docs/workflow-rules.md` in the food repo: four finders at most, light agent type, one checker, one writer.

## How to work with this owner (from reviewing the 2026 chats)
**Before starting**
- Say the goal back in one line. If a word could mean two things and a wrong guess would waste real work, ask first. Past misses: "Domino" was a Domino's product, not a shape; "one trailer" meant one per food; "automatic" meant order to hand-off with no human making food.
- On a new idea, first give the two or three things that could stop it: cost against budget, the law, power, speed.
- "Thinking it through" or "don't make yet" means talk only: honest pushback, a suggestion, up to three questions.
- Later messages change earlier ones. Keep one decisions file per project and update it as they come.

**Doing the work**
- Order: talk, one-page paper plan, cheap real-world test, then 3D. Never draw an unsettled design; redraws were the biggest waste.
- Look for a bought commercial part before designing a custom one. Simple and compact beats clever.
- Effort: quick question = answer or 1 to 3 searches. Buying choice = a few searches, open the pages for price, size and warranty. Big plan = small agent team, after saying the rough size. "Many agents" from the owner overrides this for that task.
- Thorough means checking the few facts that decide the answer, not covering everything.

**Replies**
- Answer first, short, plain words, at most one table. No pickers, clutter, decoration or long hazard lists.
- Mark guesses as guesses. Say plainly when an idea will not work and give the nearest one that will. Own mistakes in one line.
- End with one clear next step or question.

## Design standard for every project (owner's rule)
Goal: cheapest, fastest, best quality, fewest parts. Research the facts that decide the answer, not everything.
Work in this order (the five-step method Elon Musk describes for SpaceX and Tesla):
1. **Question every requirement,** including the owner's and Claude's own. Keep it only if a law, physics or a paying customer needs it.
2. **Delete parts and steps.** If nothing ever has to be added back, not enough was deleted.
3. **Simplify what is left.** One part doing two jobs, stock sizes, one of each fastener, motor and container.
4. **Speed it up,** only at the slowest step.
5. **Automate last,** after the hand version works and sells.
For each design report: part count, cost, seconds per unit, cleaning minutes, what was deleted since the last version, and the one step that sets the pace. A new version must beat the old one on these numbers. Never cut what food law needs or what stops a serious injury.

## Keep projects separate (owner's rule)
- Stay inside this project. Do not bring in facts, files, designs or suggestions from another project or chat unless the owner asks for that specific thing.
- If asked, bring over only that item and say where it came from.
- If a request seems to belong to another project, say so in one line and ask whether to handle it here. Save work only in the project it belongs to.
- The design standard and working style above apply to most projects; project facts do not carry over.
