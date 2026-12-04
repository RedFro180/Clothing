# Weekly trend scan: steps (read by the scheduled task)

Runs every Sunday 6:42 pm ET inside the owner's main Claude session (fresh sessions could not push to GitHub or reach the dashboard). Brand: "Bury Me Softly" — funny-but-dark humor (death, graves, skeletons, morgue, grief) plus gym humor; Natural line (hemp/cotton, no plastic) and Basics line (cotton/poly, fast DTF printing); core buyers 22–34, about half women; Shopify, TikTok Shop, Instagram. Keep the result extremely brief.

1. Read docs/intel/README.md and docs/intel/data/*.json so you only report what is NEW.
2. WebSearch (standard; extended only if thin), past 7 days:
   - top 10–20 memes of the week RANKED BY ENGAGEMENT (views, likes, comments, shares) from sources that report numbers (Know Your Meme, Virlo, Tokchart, Postdom, Daily Dot, Dexerto, news reports of viral posts). Skip memes with no reported numbers unless clearly huge. Exclude jokes about minors, fetish content, or coded self-harm;
   - big events only (global, multi-week; score 1–5; ignore blips);
   - trends: alt/goth fashion, gym culture, dark humor; hoodie/tee fit, color, graphics; Shopify, TikTok Shop and AI-shopping-agent changes (fees, rules incl. death/gore imagery);
   - regions (US states, other countries) — "no data" rather than guess;
   - new or changed dates for calendar.json (next 12 months).
   Facts with source links; "est." for guesses; skip what you can't verify.
3. Design ideas (quality bar = designs/humor-rubric.md; read it every scan):
   - For each fitting meme/event, use its MECHANIC (format/structure: "born to X / forced to Y", a split across two photos, a retake count, a formal family email), not its name or picture. Draft 3 lines, score each on the 6 rubric tests (0–2 each), keep the best 1 only if it scores ≥ 9/12. If none passes, leave idea empty. Never fill a slot with a weak line.
   - Write the kept line to `idea`, plus `idea_mechanic` (one phrase) and `idea_score` in memes-engagement.json.
   - Item ideas: add 5 new ideas per week to docs/intel/data/item-ideas.json (fields: week, kind tee|underwear|socks|socks-ankle|hats-beanie|hats-cap|sweatpants, caption, art, placement, score, risk L|M|H, source_meme). Each must use a part of that item (sole, toe, seat, waistband, brim underside, strap, pocket, sleeve, down the leg, a matched pair) and score ≥ 9 with "uses this item" = 2. Use 5 different items. Check the line doesn't repeat tools/item_ideas_data.py (401–540) or an earlier week.
   - Never the meme's image, characters, celebrity names, game/movie/brand names or logos. Never suicide methods or near-misses, self-harm, a wish to die, violence against others, hanging shapes or cords. No sexual jokes on underwear. Never punch at groups. Skip memes about real people's scandals.
4. Week label = most recent Sunday. Replace that week's rows in items.json (fields: week, section do|meme|event|trend|region|watch, rank, title, detail, platform, scale, in_genre, idea, link, note; limits do 4, meme 20, event 5, trend 6, region 5, watch 3), topics.json ({week, topic, score, basis data|reported|estimate} for every tracked topic), insights.json (3–8 connected dots {week, rank, insight, evidence, action, link}); add new dates to calendar.json (same fields). Replace that week's rows in memes-engagement.json (fields: week, rank, title, detail, platform, views, likes, comments, shares, engagement = one defendable number, metric_note = exact metric + date + source, in_genre, idea, link). First scan of each month: re-check niches.json top 10 and competitor prices in competitors.json. Validate JSON.
5. Write docs/intel/weekly/<week>.md (≤12 bullets: Do this week ≤4, New trends/changes ≤5, Watch ≤3, Sources) and replace README's "Latest weekly scan" section.
6. Dashboard (slug 47726fac-4c9c-4793-b780-89611a363253): upload_asset each changed file, then db_get + db_write update (ifVersion) datasets/<name>.source.url and updated {at, by: "Weekly trend scan"} (memes-engagement.json → datasets/memes, item-ideas.json → datasets/itemideas; create the itemideas dataset on the first scan if it is missing). Never touch files/index.html in a scan.
7. Don't edit site/, tools/, designs/. Don't post or contact anyone.
8. Commit + push to claude/dark-humor-apparel-brand-mbgd2e. Reply to the owner with only the "Do this week" bullets and the top big event.
