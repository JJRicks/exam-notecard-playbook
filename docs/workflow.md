# Workflow

The Unit 2 card took about an hour from first file listing to final PDF. Follow these steps in order.

## 1. Confirm the brief

These held for Unit 2, so assume them unless told otherwise:

- A 3 × 5 double-sided printed card is allowed, delivered as a 6 × 5 sheet.
- No CAS calculator on the exam.
- Testing center staff stamp the card.
- The printer is about 1200 DPI. The user reported the Unit 1 card at 3.92 pt as "EASY to read", and the printed Unit 2 card at 3.54 pt as great, with room to go smaller.

Ask only about what you can't find out: the lessons covered, if the topic list is missing, and whether a basic calculator is allowed.

## 2. Inventory the sources

```bash
for f in *.pdf; do
  echo "$(pdfinfo "$f" | awk '/^Pages:/{print $2}') pages, $(pdftotext "$f" - | wc -c) chars: $f"
done
pdfimages -list "big file.pdf" | head   # a huge one-page PDF is probably a collage
```

A low character count on a large file means it's images, so plan to view it.

## 3. Read in this order

1. **Topic list.** It fixes the scope.
2. **Equation sheet, as PNGs.** `pdftotext -layout` scrambles its two columns. Render with `pdftoppm -r 110 -png`.
3. **Lessons.** `pdftotext` works for prose, but tables and figures are images. Lesson 10's quadric table never appeared in the text.
4. **Quizzes, with answer explanations.** These show real question formats, answer-entry rules, and the user's own misses.
5. **The user's notes and collages.** Their annotations are high-signal. "WATCH FOR X AND Y QUADRANT" and "for cyn -> rect use double angle identity" both became card entries.
6. **AI-generated notes.** Treat these as secondary. The Unit 2 compilation ran past the exam's lessons and needed scoping.

To read a large collage, tile it directly from the PDF:

```bash
for r in 0 1 2 3 4 5; do for c in 0 1 2; do
  pdftoppm -r 300 -png -x $((c*850)) -y $((r*550)) -W 850 -H 550 -singlefile collage.pdf "t_r${r}_c${c}"
done; done
```

## 4. Map the sheet

Check [equation-sheet-map.md](equation-sheet-map.md) against the current sheet, since a new version may reorder things. Count formulas from the rendered page.

## 5. List the problem types

Go lesson by lesson and write down every numbered example and quiz question as a problem type. This checklist is how you know the card is complete. See [content.md](content.md).

## 6. Set up the tools

```bash
which tectonic || brew install tectonic   # first compile downloads the bundle: a minute or two
```

Copy the templates into the user's folder and draft there. Later compiles of a full card take about a second. Write the whole card in one pass using the rules in [typesetting.md](typesetting.md), then compile.

## 7. Fit the size

```bash
tools/fit_size.sh UnitN_Notecard_6x5.tex 3.50 3.55 3.58 3.60
python3 tools/card_stats.py UnitN_Notecard_6x5.pdf
```

The final Unit 2 content measured:

| Body size | Result |
|---|---|
| 3.50 | 79 pt free in column 4 |
| 3.55 | 30.5 pt free (shipped) |
| 3.58 | 3 lines over |
| 3.60 | 10 lines over, and 7 pt stranded in column 3 |

Near a full card, each extra 0.01 pt of body size costs about 10 pt of column height. Don't assume a size that overflows is simply too big: a header pushed to the next column can strand several lines, so check the blanks in columns 1 to 3.

If the content really doesn't fit, go smaller before cutting anything, since the Unit 2 card wasn't near the user's limit. For a big drop, offer a test print first.

## 8. Proof

Do all three passes.

1. **Layout.** Run `tools/proof_tiles.sh card.pdf tiles` and view all 12 tiles at 600 DPI. Look for collisions, merged tags, fake underlines, and orphaned headers. Zoom on anything doubtful with `pdftoppm -r 1200 -x ... -y ... -W ... -H ...`.
2. **Text.** Dump the card with `pdftotext` and read every line. Math comes out as readable Unicode.
3. **Math.** Recompute every worked example and check every sheet tag against the rendered sheet.

Also check the log, which needs `--keep-logs`:

```bash
out=$(mktemp -d)
tectonic -X compile --keep-logs --outdir "$out" card.tex
grep -c Overfull "$out/card.log"
grep "Missing character" "$out/card.log" | sort -u
```

## 9. Spend the leftover space

Add high-value extras first, marked ★. Unit 2 used textbook-standard problem types the lessons skipped and shortcuts like `N = (a − a_T T)/a_N`. Then set `\stampheight` to the column 4 blank minus about 2.5 pt, which leaves a gap under the last line of text.

## 10. Deliver

Build in place, with no `--outdir`. Tectonic then writes only the PDF next to the source.

```bash
tectonic -X compile UnitN_Notecard_6x5.tex
tectonic -X compile UnitN_Notecard_Letter.tex   # second, because it embeds the card PDF
ls -la UnitN_*                                   # every file you are about to link
pdfinfo UnitN_Notecard_6x5.pdf | grep -E "Pages|Page size"      # 1 page, 432 x 360 pts
pdfinfo UnitN_Notecard_Letter.pdf | grep -E "Pages|Page size"   # 1 page, 612 x 792 pts
pdffonts UnitN_Notecard_Letter.pdf                              # all embedded
```

Confirm the sheet is at 100%: a word's position should differ from the card by exactly 90 pt in x and 216 pt in y.

```bash
pdftotext -bbox UnitN_Notecard_6x5.pdf - | grep -m1 ">MATH<"
pdftotext -bbox UnitN_Notecard_Letter.pdf - | grep -m1 ">MATH<"
```

## 11. Hand over

Link both PDFs, state the print setting (100% / Actual size), and flag any choice the user might want to reverse. They appreciated having the stamp-ink problem raised before they asked. Ask how the card printed, then record it in the README.

## Solid layout: what differs (Unit 3 onward)

Steps 1 to 5 and 11 are unchanged. Use these in place of steps 6 to 10 when building on `template/notecard-solid.tex`. The Unit 3 card took about an hour and a half, a third of it on typography tests that the template now makes unnecessary.

**Sources.** Lesson PDFs may be guided notes with blank examples. Look for worked solutions elsewhere in the folder (HTML lessons, quizzes, the user's notes) and re-derive every one. Check for `sympy` first: `python3 -c "import sympy"`.

**Verify before writing.** Put every example you intend to use in one sympy script and run it, then write the card from those results. `examples/unit3/verify_examples.py` is the Unit 3 script and a pattern to copy.

**Write** the whole card in one pass, in the user's folder. Then:

```bash
python3 tools/check_scripts.py Unit4_Notecard_6x5.tex     # stacked, nested, or in-limit scripts
out=$(mktemp -d)
tectonic -X compile --keep-logs --outdir "$out" Unit4_Notecard_6x5.tex
grep -c Overfull "$out"/*.log; grep "Missing character" "$out"/*.log | sort -u
python3 tools/solid_stats.py "$out"/Unit4_Notecard_6x5.pdf --pitch=3.1289
python3 tools/rule_check.py "$out"/Unit4_Notecard_6x5.pdf                  # column rules on their gap centres, clear of the text
```

**Fit** with the two knobs, not by hand-tuning spacing:

```bash
tools/solid_fit.sh Unit4_Notecard_6x5.tex 3.3:114 3.3:115 3.25:115
```

Column 4 must show at least `\stamplines` lines free. One more line per column is worth about 350 characters; 0.05 pt of body size is worth about 800. If the text is short, add ★ content until column 4 has exactly `\stamplines` free, then fill the part-filled last line of every section (see "Using the last line of every section" in typesetting.md).

**Proof**, all four passes:

1. Layout: `tools/solid_tiles.sh card.pdf tiles` and view all 20 tiles. Repeat after any change that moves line breaks. Then `tools/rule_ink.py card.pdf` on the final build: no ink may touch a rule. A rule lying on the line ends looks like a column edge in a tile; it went unseen on four cards (2026-12-14).
2. Text: `pdftotext -x $((c*108)) -y 0 -W 108 -H 360 -r 72 -layout card.pdf -` for c = 0 to 3, and read it. First letters at the crop edge can go missing in the dump; that is the crop, not the card.
3. Math: the sympy script, again, against what was actually typed.
4. A second reader. Hand the finished `.tex` to a fresh agent with a macro glossary and ask it to re-derive every example and check every tag against the rendered sheet, without telling it what you found. Start it as soon as the text is complete: on Unit 3 it took 32 minutes, longer than everything else left to do, so the card was handed over with the review still running and corrected a few minutes later. Freeze the text first, or tell the reviewer to quote what it flags, because line numbers move while you keep fitting.

   What it found on Unit 3: no wrong numbers. Five statements were true only under a condition the card did not state, or could be misread:

   | Card said | Fixed to |
   |---|---|
   | Horizontal tangent: `F_x = 0` | points of the curve with `F_x = 0`, `F_y ≠ 0` |
   | cone `z² = c²(x² + y²)` is `z = cr` | `z = ±cr` |
   | `4L7` = p4 left column, 7th | 7th row (two formulas share a row on that page) |
   | `y = mx` is `θ = tan⁻¹ m` | adds "(x > 0 half)" |
   | `∫[0→√33]−6ρ²…` | `(−6)ρ²`, so the minus is not read as a subtraction |

   Shortcuts and one-line rules are where the conditions go missing. Reread each ★ asking "always?" before the reviewer has to.

**Deliver** as in step 10. The offsets are the same: 90 pt in x and 216 pt in y between a word on the card and on the letter sheet.

## Final-exam card: what differed (2026-12-08)

Same steps as the solid layout above. The differences, in the order they came up:

**Brief.** The user dropped the stamp block and asked for slightly smaller type. Both are now the template's defaults (`\stamplines{0}`, 3.2 pt). Scope came from the reference folder (Lessons 28 to 36); the hand-over message said so in one line, in case the exam covers more.

**Sheet.** Diff it against the previous copy before reading it (command in [equation-sheet-map.md](equation-sheet-map.md)). Only page 8 had changed, and it had changed completely.

**Reading.** Order that worked: sheet as images, lesson text, quiz text (plain `pdftotext`, no `-layout`), then the user's notes as page images. Crop single lesson problems as images wherever the text looked wrong. About 25 minutes.

**Verify before writing.** One sympy script, 260 checks before the first line of the card was typed, 312 by the end. `examples/final/verify_examples.py`.

**Write, then fill.** The first complete draft left 53 lines free at 3.2 : 119. They went, in this order, to: variants the lessons did not work (flux through a graph, curved surface area, a non-constant divergence, a region between curves, a polar plate, a path given by its end points), then shortcuts from the user's notes, then the section-final lines (`tools/short_lines.py`). Verify each addition in the same script before typing it.

**Fit.** No stamp, so the target is one page with column 4 at 0.3 lines blank:

```bash
tools/solid_fit.sh Final_Notecard_6x5.tex 3.2:118 3.2:119 3.15:121
python3 tools/short_lines.py out/Final_Notecard_6x5.pdf --pitch=3.0237
```

**Proof.** All four passes, with the second reader started the moment the text was complete and the tiles, print sheets and these notes done while it ran. It took 24 minutes. The card was handed over before it finished, with that stated, and re-issued 20 minutes later.

What the second reader found on the final-exam card: no wrong numbers, no wrong tags, no mismatch with a source (119 examples re-derived, 92 tags checked against the sheet images). One orientation rule gave the wrong sign in a case the card did not exclude, and five shortcuts needed a condition:

| Card said | Fixed to |
|---|---|
| Stokes: parametrize the edge ccw "for an upward or outward N" | ccw seen from above when N points UP (upward graph, or outward on a dome above its edge); when N points down (outward on a bowl below its edge), still go ccw and multiply by −1 |
| One-term fields: guess `f` from `P`, "then see whether `f_y = Q` and `f_z = R`" | Only when every component contains every letter; a match proves conservative, a mismatch proves nothing (`⟨−7y, −7x, −6/z²⟩` fails the guess and is conservative) |
| Components of the form `a t² + b`: the path is a segment | adds `t ≥ 0` (if `t` changes sign the point doubles back) |
| "`u` and `v` only to the first power = a flat piece" | "every component = (number)u + (number)v + number (no uv)": the card's own `⟨v, u, uv⟩` is not flat |
| Flatten the dome: `∬ (Q_x − P_y) dA` over the disk | put `z` = the disk's height into `Q_x − P_y` first |
| Source-free exactly when `div F = 0` | adds "domain without holes" |

Smaller ones of the same kind: the center rule needs the rectangle's sides parallel to the axes; "two potentials differ by a constant" needs a connected domain; ball and sphere shortcuts need the center at the origin; `(1/2)∮ x dy − y dx` needs ccw. Two layout points: three circulation examples had drifted under the flux-form heading, and "flux explicitly called outward keeps its sign" belonged next to "the course's clockwise flux is inward", not two lessons away.

The same lesson as Unit 3, sharper: every ★ is a rule with a hidden "when". Write the "when" as part of the shortcut the first time, and test each one against the card's own examples for a counterexample.

## 3.0 pt variant of the final card: what differed (2026-12-09)

A revision of a finished card, not a new one. Most of the time went to the fit and the proof.

1. **Copy, don't overwrite.** `Final_Notecard_3pt_6x5.tex` beside the shipped file, and print sheets under matching names. The user asked "what if we tried", and the shipped size was itself unproven in print.
2. **Fit the old text at the new size first:** `tools/solid_fit.sh card.tex 3.0:126 3.0:127 3.0:128`. The lines left free are the budget.
3. **Settle the script size with `tools/solid_collisions.sh`** before writing anything ([typesetting.md](typesetting.md)).
4. **Write the new text as anchored replacements** in an edits file (`R = [(old, new), ...]`), starting from the lessons' own wording for each concept. Run `tools/try_edits.py`, trim, repeat. Apply only a set that was tried.
5. **Proof.** `tools/srcdiff.py old.tex new.tex` to confirm that only explanations changed; the sympy script again; `solid_collisions.sh`; all 20 tiles at 750 DPI (`tools/solid_tiles.sh card.pdf tiles 750`).
6. **A second reader, on the diff only.** Give it both sources and the `srcdiff.py` output. Ask about each changed statement: correct as written, true always, and does each "When:" send a student to the method the card's own example uses (checked against the quiz questions too). It took about 14 minutes and found four cues that also matched a problem from another lesson. Findings are in [content.md](content.md).
7. **Deliver** the three PDFs beside the 3.2 pt ones, built in place, and say which file is which.

## ECEN 350 final card: what differed (2026-12-14)

A new course, new kinds of source file, the same layout. In the order things happened:

1. **Brief.** No topic list was given. `tools/ooxml_text.py "Final Exam Review.pptx"` showed slide 5, which states the format, what is allowed and the scope. The scope included labs and a project the user had not named; they went on the card and the hand-over said so.
2. **Sheets.** Word files. `ooxml_text.py` gave the typed lines and the order of the pictures; the pictures (`unzip` the `.docx`, `word/media/`) gave the rest. `qlmanage -t` renders page 1 only and drops every equation. Opening Word by script was not tried: the user had Word open on another document.
3. **Homework.** Ten assignments, 33 pages, rendered at 100 DPI and read as images because every circuit is a picture. Solve each problem while reading it and write the solutions to a notes file at once: the context was already large.
4. **Lesson pages.** `tools/html_text.py` strips an 800 KB page to about 30 KB. Read each page's last 60 lines first (cheat sheet, common mistakes, answer key): together they confirmed every homework answer. Five helpers then mined the bodies in parallel for shortcuts, analogies and self-check questions (14 to 19 minutes each). Their notes were 30 to 40 KB per lesson, as long as the lessons; a cap of 8 KB per lesson, shortcuts and cues first, would have served better.
5. **Labs.** `pdftotext` for the reports, the schematics as images. The user's discussion answers went on the card nearly as written.
6. **Verify before writing.** `examples/ecen350-final/verify_350.py`: plain Python, 76 range and answer-key checks (73 at hand-over, 3 for the pot rule added afterwards), every hint range from the homework asserted.
7. **Notation swatch.** Two small test files settled subscripts, the r′e macro and the tags before any card text was typed.
8. **Write, measure, fill.** The first complete draft left 51 of 508 lines free. They went to trends, a diode refresher, the lab's own −3 dB points, and "why" sentences. The readers' corrections then cost lines, paid for by dropping Thevenin's theorem, the resistor color code and a list of typical values.
9. **Fold by topic** with `tools/where.py`.
10. **Proof.** All 20 tiles at 750 DPI; `solid_collisions.sh`; `short_lines.py`; two second readers in parallel, front and back, each given the homework images, the sheet pictures, the review text, the compiled PDF and a macro glossary, and told not to read the author's notes or check script. They took 31 and 43 minutes. A draft went to the user at the 65-minute mark, labelled as a draft, while they were still reading.
11. **Apply the reviews** with `try_edits.py`, one reader's list at a time, adding a check to `verify_350.py` for every new number. Then all 20 tiles again.
12. **Check the rules.** The front reader measured the PDF's drawing operators and found the column rules up to 1.2 pt left of their gaps. `tools/rule_check.py` now does that measurement in a second. The fix moved no word (11,423 word boxes compared).
13. **Deliver** as usual: build in place, card first. Then `rule_check.py` on the delivered card, and the offsets on both sheets.

Timing: the request came at 12:06; first complete draft 12:49; text frozen for the readers 12:51; draft PDFs to the user 13:04; back review applied 13:27 and front review 13:32; column rules moved and final PDFs built 13:41. About an hour and a half, of which the readers' 31 and 43 minutes ran alongside the filling and proofing.
