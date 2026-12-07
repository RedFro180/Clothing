# Design clearance screen (2026-12-07)

Not legal advice and not a legal clearance. Nobody can "approve" a design as lawsuit-proof; this is a screen for obvious problems.
Only a trademark attorney's search and opinion comes close to clearance.

## What was checked
- **Trademarks (words):** every caption sold in the shop (69 designs), as the whole caption and as each sentence in it,
  exact-phrase search of the USPTO trademark search service on 2026-12-07 (`python3 tools/tm_check.py`,
  raw results in `docs/design-clearance-data.json`). The search was confirmed working (common words return hundreds of marks).
- **Web:** spot searches for a few captions and for the art-style questions below.
- **Not checked:** the pictures themselves against other artists' work (no tool can do this reliably), state or foreign
  trademarks, unregistered (common-law) marks, Etsy/Redbubble/Amazon listings one by one.

## Result: words
No live or dead USPTO mark matches any full caption. Partial matches in clothing (class 25), none identical:

| Our line | Nearest live clothing mark | Risk |
|---|---|---|
| Bad ideas. Good shade. | NO BAD IDEAS (reg. 5423214); GOOD SHADE ONLY (reg. 7462015) | Low: different phrases, ours is a design caption |
| Toe tag: not yet issued. / Everyone gets a toe tag. | TOE TAG ATHLETICS (filed 2026-09-04, pending) | Low to medium: shares "toe tag" in clothing; never use "Toe Tag" alone as a product or collection name |
| Brand: Bury Me Softly | BURY ME WITH ART (class 25, published for opposition) | Medium: found 2026-12-06; attorney check before filing |

Exact matches outside clothing only (no conflict for apparel): ASHES TO ASHES (cosmetics, wine), DUST TO DUST (pest control, ammunition),
BIRD BRAIN (entertainment), ROOM FOR GROWTH (education), GOOD SHADE (medical).

"I'm not arguing, I'm just explaining why I'm right." is an old novelty-shirt line sold by many sellers (Walmart, eBay).
No registration found, but it is not original to this brand and can't be protected by it.

A caption used as decoration on the front of a garment is usually not trademark use; the risk rises when a phrase is used
as a brand, collection name, label or hang tag.

## Result: pictures (my judgement, not a search)
| Design | Concern | Suggested fix |
|---|---|---|
| Tee "Everything I bottled up is carbonated." | The bottle is drawn with the curved, fluted outline of the Coca-Cola contour bottle, which is a registered trademark. The skeleton has white cartoon gloves in the 1930s "rubber hose" style: the style itself is free to use, but it should not look like a specific character (Mickey, Cuphead). | Redraw the bottle as a plain straight-sided bottle |
| Tee "My anxiety has a relaxed fit." (sheet ghost) and other ghosts | Generic bedsheet ghost; fine. | None |
| Hoodie "Load-bearing." (teddy bears) | Generic bears; fine as long as they don't resemble a branded bear (Care Bears, Build-A-Bear). | None |
| All skull / skeleton / acorn / peach art | Generic subjects. | None |

## Ownership of the art
- Art made with an AI image generator can't be registered for US copyright (US Copyright Office report, Jan 2025;
  Thaler v. Perlmutter, D.C. Cir. 2025). You can sell it, but you can't stop others copying the AI-made parts.
- AI output can still copy someone else's protected work by accident. The generator's terms decide whether you have
  commercial rights: check them and keep the prompts and dates.
- Fonts in the mock-ups are unknown. For print files, re-set the lettering in fonts you hold a commercial licence for
  (the open fonts in `tools/fonts` are safe).

## Before printing anything
1. Fix the bottle on the "carbonated" tee.
2. Have each final print file redrawn or vectorised by a person (also fixes the resolution problem); that human work is yours.
3. Before using any caption as a product line name or on a label, pay for a trademark attorney search.
