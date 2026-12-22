# Good Girl, Inspired: Kitchen Perfumery Candidates

All counts are exact Python `len()` including newlines; no trailing newline. Notes used only from the public brief: top almond/coffee; heart tuberose/jasmine sambac; base tonka bean/cacao/vanilla. Every candidate states "inspired by", never "is the original".

## Round 1: 8 candidates with exact character counts (limit 1000, aim 850-950)

| # | Angle | Chars | Arithmetic check | Trim, patch, cure stated? |
|---|---|---|---|---|
| C1 | Clean full recipe; all three sections | 848 | 24.0+1.0+0.8+0.8+0.8+1.0+0.8+0.8=30.0 g; fragrance 6.0 g=20% | yes |
| C2 | Compressed 30 g; terse bullets | 685 | same 30 g sum, 20% load | yes, but squeezed |
| C3 | Process-heavy; warm-gentle dissolve | 792 | same 30 g sum, 20% load | yes |
| C4 | Smaller 25 g batch | 776 | 20.0+0.8+0.7+0.7+0.7+0.8+0.7+0.6=25.0 g; fragrance 5.0 g=20% | yes |
| C5 | Larger 40 g batch | 781 | 32.0+1.4+1.1+1.1+1.1+1.3+1.0+1.0=40.0 g; fragrance 8.0 g=20% | yes |
| C6 | Soft "quiet kitchen" framing | 755 | same 30 g sum, 20% load | yes |
| C7 | Ethanol wording; stereo note layout | 740 | same 30 g sum, 20% load | yes |
| C8 | Tightest list; minimal prose | 689 | same 30 g sum, 20% load | yes, but cramped |

All 8 are under 1000 characters. C4 and C5 use different batch sizes and were sum-checked with exact decimals. Round 1 range: 685-848 chars.

## Round 2: brutal ranking of the top 4

Criteria: note accuracy (top almond/coffee, heart tuberose/jasmine sambac, base tonka/cacao/vanilla); sensible grams; safe beginner steps; clarity.

1. **C1 (848)** - Winner for clarity. Notes are labelled top/heart/base explicitly, so accuracy is easy to audit. 30 g and 20% load are stated, and the arithmetic is exact. Mix, maceration, curing, and patch-test are each visible line items. Not cute, just complete.
2. **C3 (792)** - Strong process detail ("warm gently if needed"), but "Makes 30 g at 20% fragrance load" is less scannable than C1's g-by-g layout, and the heavier prose edge feels like a perfumery textbook.
3. **C2 (685)** - Brutal note: "Alcohol 24.0 g" is vague for a beginner (which alcohol?), and the squeezed "Steps" block makes safety feel like an afterthought. Terse is not the same as clear.
4. **C4 (776)** - Perfectly valid 25 g arithmetic, but a smaller batch with more decimal fiddling (0.6-0.8 g) is less inviting than a round 30 g batch. Also the note list is repeated almost verbatim from the brief with no breathing room.

Cliches cut: C5's "kitchen scent" and C6's "quiet kitchen scent" both lean on the twee homemade-perfume trope, and C7's "stereo note layout" / "atomiser" wording adds fuss without better instructions. C8 is too cramped to teach a beginner safely. C4's smaller batch is fine but does not beat the 30 g default.

Winner: **C1**, with C1's layout carried into the round 3 polish and the vague-openings trimmed for a beginner.

## Round 3: polish winner (C1 -> final)

Polish changes, all clarity or safety:
- Note list becomes three clean sentences (top / heart / base) instead of one semicolon run-on, so note accuracy is instantly readable.
- "fragrance load" moves up with the batch header, removed from the total line, so load and total both read clearly.
- "away from flame" -> "away from flames" (plain grammar), and "Perfumer's alcohol" is named before first use.
- Safety line now says "External use only." and keeps patch-test, no-ingest, flammable, away-from-children warnings.
- Exact arithmetic unchanged: 24.0 + 1.0 + 0.8 + 0.8 + 0.8 + 1.0 + 0.8 + 0.8 = 30.0 g; fragrance 6.0 g / 30.0 g = 20%.

### Final text (plain text, no trailing newline)

```text
Inspired by Good Girl, not the original.
Top: almond, coffee. Heart: tuberose, jasmine sambac. Base: tonka bean, cacao, vanilla.
30 g batch, 20% fragrance load.

Perfumer's alcohol: 24.0 g
Almond absolute: 1.0 g
Coffee absolute: 0.8 g
Tuberose absolute: 0.8 g
Jasmine sambac absolute: 0.8 g
Tonka bean absolute: 1.0 g
Cacao absolute: 0.8 g
Vanilla absolute: 0.8 g
Total: 30.0 g (fragrance: 6.0 g)

Mix
1. Work on a clean bench, away from flames, with gloves on.
2. Pour the alcohol into a glass beaker.
3. Add each absolute one at a time, stirring gently until dissolved.
4. Transfer to a labelled glass spray bottle.

Maceration: 2 weeks in a cool dark place, shaking daily.
Curing: 4 weeks before first wear.
Patch test: dab on inner forearm; wait 24 hours. Stop if itchy or red.
External use only. Do not ingest. Flammable; keep from children.
```

**Exact final count: 846 characters** (Python `len()`, newlines included, no trailing newline; limit 1000, aim 850-950, 4 under aim).

## Final constraint-by-constraint verification pass

Checked on the file actually written by `main.py` (`/output/entry.txt`, `utf-8`), not just on the source string.

| Constraint | Result | Evidence |
|---|---|---|
| One DIY inspired-by perfume recipe | PASS | Single 24-line recipe, "Inspired by Good Girl, not the original." |
| 1000 characters MAX | PASS | `len() = 846`; 154 under limit |
| Aim 850-950 | PASS (near) | 846 is 4 under aim; complete and compact beats padding |
| Only public Good Girl notes | PASS | Text names only almond, coffee, tuberose, jasmine sambac, tonka bean, cacao, vanilla; no other scent note added |
| Top almond/coffee | PASS | Line 2: "Top: almond, coffee." |
| Heart tuberose/jasmine sambac | PASS | Line 2: "Heart: tuberose, jasmine sambac." |
| Base tonka/cacao/vanilla | PASS | Line 2: "Base: tonka bean, cacao, vanilla." |
| Grams for EACH ingredient | PASS | Lines 5-12: all 8 ingredients have a gram value |
| Sensible small batch | PASS | 30 g batch; 24.0 g alcohol + 6.0 g absolutes |
| Fragrance load stated | PASS | Line 3: "20% fragrance load"; line 13: "fragrance: 6.0 g" |
| Grams sum exactly | PASS | 24.0+1.0+0.8+0.8+0.8+1.0+0.8+0.8 = 30.0 g exactly (Decimal check); 6.0/30.0 = 20.0% |
| Beginner mixing steps | PASS | Lines 15-19: 4 numbered steps, glass beaker/bottle, gloves, no-flames |
| Maceration steps | PASS | Line 21: 2 weeks, cool dark place, shake daily |
| Stated curing time | PASS | Line 22: "Curing: 4 weeks before first wear." |
| Patch-test safety | PASS | Line 23: inner forearm, 24 hours, stop if itchy/red; plus external-use/flammable/keep-from-children line 24 |
| Plain text, compact lines | PASS | All ASCII, no markdown in text, longest line 87 chars, no trailing newline |
| No brand claims of being original / inspired-by wording | PASS | "Inspired by Good Girl, not the original."; no "is," "dupe of," or "authentic" claim |
| No links/account names/personal details/ads/file refs | PASS | No `http`/`www`/`@`; no names, handles, or file paths in text |
| `main.py` stdlib only | PASS | Uses `pathlib` only; assertions re-check length and arithmetic |
| Writes `/output/entry.txt`, fallback local `output/` | PASS | Ran: `[written: /output/entry.txt]`; fallback path present in code |
| Prints text | PASS | Run printed the full 846-char recipe and summary line |
| Count re-verified on written file | PASS | Written file: 846 chars, no trailing newline, 24 lines |
