# Exam notecard playbook

For Claude agents asked to build a printed exam notecard. It records how the Math 215 Exam 2 card was made on 2026-10-27, the Exam 3 card on 2026-11-16 and the final-exam card (Lessons 28 to 36) on 2026-12-08, what went wrong, and what to do next time. The user called the Exam 2 card "beautiful" and, afterward, a "big success", then asked for the Exam 3 card to be denser still. After Exam 3: "this was SOOOO good. The layout was literally perfect in every way." For the final they asked for the same card again, a little smaller and with no stamp block. The next day they asked to try 3.0 pt and to spend the room gained on fuller plain-language explanations; that variant sits beside the 3.2 pt card. On 2026-12-14 the same layout carried a different course: the ECEN 350 (electronics) final, built from Word, PowerPoint and HTML sources instead of PDFs.

![The finished Unit 2 card: front on the left half, back on the right](examples/unit2/preview.png)

![The finished Unit 3 card, set solid with no margins](examples/unit3/preview.png)

![The finished final-exam card: 3.2 pt, 119 lines per column, no stamp block](examples/final/preview.png)

![The 3.0 pt variant of the final-exam card: 127 lines per column, fuller explanations](examples/final-3pt/preview.png)

![The ECEN 350 final-exam card: circuits instead of calculus, front = BJT, back = MOSFET, CMOS and the project](examples/ecen350-final/preview.png)

## Start here

1. Follow [docs/workflow.md](docs/workflow.md) in order.
2. Copy `template/notecard-solid.tex` and `template/letter-sheet.tex` into the user's notecard folder as `UnitN_Notecard_6x5.tex` and `UnitN_Notecard_Letter.tex`. Point `\cardpdf` in the sheet at the new card PDF. `notecard-solid.tex` is the current layout (zero margins, lines set solid); its knobs are set as shipped for the final-exam card (3.2 pt, 119 lines, no stamp block), with the 3.0 pt variant's settings in the comments beside them. `template/notecard.tex` is the roomier Unit 2 layout, kept in case the user wants it back.
3. Check [docs/gotchas.md](docs/gotchas.md) when anything looks wrong.

## The spec that worked

| Item | Unit 2 (2026-10-27) | Unit 3 (2026-11-16) | Final, Lessons 28 to 36 (2026-12-08), current |
|---|---|---|---|
| Deliverables | `UnitN_Notecard_6x5.pdf`, `UnitN_Notecard_Letter.pdf`, and both `.tex` sources, in the user's notecard folder | Same, plus an optional duplex sheet | Same three PDFs and sources, named `Final_Notecard_*` |
| Sheet | One 6 × 5 in page, 4 columns, dashed center line. Each half is one face of a 3 × 5 card | Same, with a solid center line | Same as Unit 3 |
| Margins and gaps | 0.06 in margins, 0.12 in between columns | No margins. 1.4 pt between columns with a solid hairline rule | Same as Unit 3 |
| Body type | Bell Centennial Std Address, `\fontsize{3.55}{3.774}` | Same face, 3.3 pt on a 3.129 pt pitch: 115 lines per column, set solid | Same face, 3.2 pt on a 3.024 pt pitch: 119 lines per column |
| Math | Fira Math at `Scale=0.92`, slashed fractions, prefix radicals | Same, plus scripts held inside the line, and a caret for nested exponents | Same. Scripts kept at Unit 3's absolute size (2.25 PDF pt) while the body shrank |
| Entries | One paragraph per problem type | Run-in: only lesson headers start a line | Same. Examples of a type that was on a quiz are marked **Q7**, **Q8** |
| Sheet formulas | Short ones typed out beside their tag | Tag instead of the formula, with every letter explained | Same |
| Marker glyphs | DejaVu Sans for ▸ ⚠ ★ | Same, plus ✓ | Same |
| Stamp area | Hollow "STAMP HERE" at the bottom of column 4 | Same, 9 lines tall | None. The user: it "was only something put in as a placeholder because one time we had blank space" |
| Engine | Tectonic 0.17.0 (XeTeX), installed with Homebrew | Same | Same |
| Capacity (`pdftotext -enc UTF-8 card.pdf - \| wc -m`) | 25,367 characters, against 14,360 on the Unit 1 card | 40,736 characters | 44,851 characters |

### The 3.0 pt variant of the final card (2026-12-09)

The user, the day after the final card shipped: "what if we tried going to 3.0, and used the extra space to improve the base explanations of each concept; one that reads more naturally and gives more easy to understand 'what it is'/'how it's used and when' detail". It was built beside the 3.2 pt card as `Final_Notecard_3pt_*`, not over it, so they can print both and keep the one they can read. Only these items differ:

| Item | Final at 3.2 pt | 3.0 pt variant |
|---|---|---|
| Body type | 3.2 pt on a 3.024 pt pitch: 119 lines per column | 3.0 pt on a 2.833 pt pitch: 127 lines per column |
| Scripts | 2.25 PDF pt (0.768 of the body) | 2.05 PDF pt (0.745 of the body, the Unit 3 proportion) |
| Entries | Meaning, tag, steps, examples | Each lesson opens with what it is about. Each topic says what it is in sentences, then **When:** (how to spot that kind of problem), then **How:**, then the examples |
| Capacity | 44,851 characters | 51,367 characters, same 120 worked examples |
| Lines touching the next line at 1200 DPI (`tools/solid_collisions.sh`) | 118 (the printed Unit 3 card: 92) | 84 |

Neither size has been seen in print.

### ECEN 350 final-exam card (2026-12-14): a second course

"Last one this semester!!" The user named three files (the instructor's final-exam review deck and two equation sheets) and "every learning homework for this class since october 24th", then added mid-build: "most of the homework assignments should have solutions and shortcuts and whatnot in our learning webpages". Same solid layout and the 3.0 pt settings; what differs:

| Item | ECEN 350 final |
|---|---|
| Deliverables | `ECEN350_Final_Notecard_6x5`, `_Letter`, `_Letter_Duplex` (`.tex` and `.pdf`) in `350 Final Notecard/` |
| Exam | 27 multiple-choice questions on paper, calculator allowed, one 3 × 5 card, both equation sheets attached to the test |
| Body type | 3.0 pt on a 2.833 pt pitch, 127 lines per column, scripts 0.745 (the 3.0 pt variant's settings, unchanged) |
| Subscripts | Upright, in the text face: `V_BE`, `R_DS(on)`. Math italic subscripts were wider and weaker at this size |
| Sheet tags | Sheet number plus the item's own heading words: `S2 Darlington`. The sheets are Word files of pictures; no page positions could be trusted |
| Examples | Marked by source: **Ex HW** (homework, real numbers), **Ex R** (review slides), **Ex Lab** (lab or project) |
| Fold | By topic: front = BJT (sections 1 to 6), back = MOSFET, CMOS, project, decibels, toolkit. `tools/where.py` |
| Capacity | 49,864 characters, 10,151 words, 65 topics, 66 marked examples |
| Lines touching the next line at 1200 DPI | 6 (the Math 3.0 pt card: 84; the printed Unit 3 card: 92) |
| Column rules | On the gap centres, 0.52 to 0.60 pt clear of the text on both sides. On every earlier solid card they sit up to 1.2 pt to the left, on the line ends (rule 30) |

Not seen in print.

## Rules that would have saved the most time

1. **Never use stacked fractions or `\sqrt`.** Write `x^2/a^2` and `\rt(x^2+y^2)` from the first draft. Converting 207 fractions and 85 radicals afterward was the biggest rework of the build.
2. **Compile final PDFs in place, then `ls` them before linking.** The one failure the user actually hit: the letter sheet was built and verified in the scratchpad, never copied to their folder, and linked anyway.
3. **Build the stamp block and letter sheet from the start.** The user asked for both at the end, and will want them again.
4. **Recompute every worked example.** A wrong example on a card is worse than none, and the user can't check it mid-exam.
5. **Keep anything worth saving outside the scratchpad.** It was empty when the session resumed, and the fraction converter had to be rebuilt.

From the Unit 3 card:

6. **Start from `template/notecard-solid.tex`.** Its script, integral and bracket macros took a third of the build to get right. TeX's own script positions collide once lines are set solid.
7. **One script per base, none inside another, no powers or roots in stacked limits.** `tools/check_scripts.py` finds all three. None is a TeX error, and each prints as a smudge.
8. **Watch column 4 after every edit.** Nothing in the solid layout can shrink, so an overfull card puts the stamp on top of the text instead of starting a second page.
9. **Solve the examples before writing them down.** The lesson PDFs were guided notes with blank examples. One sympy script covered all of them, and a second agent re-derived the finished card. It found no wrong numbers, and five statements that needed a condition or a clearer wording.
10. **A tag replaces the formula.** The space saved pays for saying what every letter on the sheet means, which is what the user asked for.

From the final-exam card:

11. **Diff the equation sheet against the last one, page by page.** Pages 1 to 7 were unchanged and page 8 had been rewritten, so every Unit 4 tag proposed in advance was wrong. See [docs/equation-sheet-map.md](docs/equation-sheet-map.md).
12. **Mark the examples that came from a quiz.** The user: "question types and variants which appear in the quizzes tend to appear on the exams". Every quiz question became an example tagged with its quiz, and every lesson example and practice problem became one too.
13. **No stamp block: the fit target is a full last line.** Without `\vfill` and the stamp, too much text starts a second page instead of overprinting. `solid_stats.py` now says by how many lines. Write until column 4 shows 0.3 lines blank on one page.
14. **Fill or pull back the last line of every section.** `tools/short_lines.py` lists them. A line that is 7% full is a whole line to win back by trimming ten characters.
15. **When the body shrinks, hold the scripts.** `\scriptratio` keeps integral limits and exponents at the size already proven in print. They were the smallest glyphs on the Unit 3 card.
16. **Never type a number you have not computed, even as a placeholder.** Two "expected" values typed from memory into the check script were both wrong. The script caught them because it computed them too.

From the 3.0 pt variant of the final card:

17. **A variant goes beside the shipped card, under its own name.** "What if we tried" is a request to try, and the shipped size was itself unproven. Say which file is which at hand-over.
18. **Count line-to-line touches; don't eyeball them.** `tools/solid_collisions.sh` sets alternate lines in red and blue and counts where the two inks meet. It settled the script size in a few minutes and showed that the proven Unit 3 card has 92 such touches, so some are normal.
19. **Below 3.2 pt the scripts scale with the body.** Rule 15 runs out: scripts held at 2.25 pt on a 3.0 pt body make stacked integral limits touch each other. Use `\scriptratio{0.745}`. The arithmetic is in [docs/typesetting.md](docs/typesetting.md).
20. **Explain in sentences, and say "When:".** What it is, in words a classmate would use, with one everyday picture; **When:** the wording or notation that identifies the problem; **How:** the steps. A "When:" is a classifier, so test each one against the problems it must not catch: the second reader found four cues that also matched a problem from another lesson. See [docs/content.md](docs/content.md).
21. **Try every edit to a full card before applying it.** `tools/try_edits.py`. Ten characters cost a line in one place and fifty-eight cost nothing in another, because TeX re-breaks the whole paragraph.

From the ECEN 350 card (a new course):

22. **A new course needs a new brief, and the instructor's review deck has it.** One slide gave the format (27 multiple choice), what is allowed (calculator, a 3 × 5 card, both equation sheets attached) and the scope (everything after the midterm, labs and project included). Read that before anything else.
23. **Office files are zip archives.** `tools/ooxml_text.py` dumps a `.docx` or `.pptx` in reading order with its equations as text and its pictures named. Then look at the pictures: both equation sheets were mostly images. Quick Look's render of a `.docx` drops equations and misplaces floats, so it says nothing reliable about positions.
24. **Tag a sheet by its headings when you cannot render its pages.** `S2 Darlington` survives any pagination. Check every tag word against the sheet's own heading.
25. **The user's lesson pages hold the answer keys.** Each ended in a cheat sheet, a list of common mistakes and an answer key, 2 to 4 KB in all: read those yourself. Give the bodies to helpers with a length cap. Uncapped, the notes came back as long as the lessons.
26. **When sources disagree on a convention, the sheet attached to the test wins.** The lesson page drew saturation at 0.2 V; the instructor's sheet says 0.3 V, which changes the region named in one homework answer. The card follows the sheet, names the other rule, and the hand-over says so.
27. **Recompute the instructor's slides too.** One review slide printed 59.2 µW where the answer is 5.94 mW. The card gives the right value and names the slide.
28. **Split the fold by topic.** `tools/where.py` prints the column and line of every section. Moving one general section (decibels) to the back and adding a line put the BJT half on the front and the MOSFET half on the back, exactly.
29. **Give a second reader the figures, and split the card when circuits must be checked against pictures.** Two readers, front and back, each re-derived their half from the homework images. Neither found a wrong answer. Between them they found 24 statements that misled, lacked a condition or did not reproduce from their own digits, and one fault in the template.
30. **Draw the column rules from `\paperwidth`, and measure where they land.** The template computed them from `432pt`, which is the page width in PDF points, not TeX points. Every solid card so far had its rules up to 1.2 pt left of the gaps: the centre rule on the ends of column 2's lines, a hairline through the last character of column 3's. Twenty tiles were read on each of four cards without anyone seeing it. `tools/rule_check.py` after every build; `tools/rule_ink.py` on the last one.
31. **A rule, its examples and its shortcut must give the same answer at the edge.** The saturation rule, two edge-case examples and a star used 0.3 V, 0.2 V and 0 V between them, so one homework problem had three candidate answers on the card's own logic. Work the edge case through every statement that touches it.
32. **Print the digits that reproduce the result.** `0.2/0.0644 = 3.10` is 3.106 on a calculator; the card meant 0.06444. `4.50 Ω, so the closest value is 4.7 Ω` cannot be decided from 4.50, which is midway; it is 4.501. A reader checks a card by redoing a line.
33. **Key a "When:" on the task or the quantity, never on a word.** "The words driver, switch or saturates" also matched problems where β is given, and "a small V_out" sent high-side switches, whose output sits near the supply, to the wrong equation. Rule 20 again: both readers found misrouting cues.
34. **Use the symbol the tagged sheet uses, and say so when the sheet's own picture misleads.** The card wrote θ_JA where Sheet 1 prints R_θJA, and called the tail current I_T where Sheet 2's drawing labels it I_E, beside a formula in which I_E must be half of it.
35. **Test the card against any practice quiz the user has.** After hand-over the user asked how much of an extra-credit review quiz the card covered. Of ten questions, nine had their method and a worked example on the card; the tenth exposed the one gap (a potentiometer in a regulator's divider), closed the same day. See [docs/content.md](docs/content.md).

## What's here

| Path | Contents |
|---|---|
| [docs/workflow.md](docs/workflow.md) | The build, step by step, with commands |
| [docs/content.md](docs/content.md) | What the user asked for, how entries are structured, how to mine sources |
| [docs/typesetting.md](docs/typesetting.md) | Geometry, fonts, spacing, macros, and the measurements behind them |
| [docs/gotchas.md](docs/gotchas.md) | Every failure so far: symptom, cause, fix |
| [docs/equation-sheet-map.md](docs/equation-sheet-map.md) | Tag-by-tag map of the Math 215 sheet, including Units 3 and 4 |
| `template/` | `notecard-solid.tex` (current layout), `notecard.tex` (Unit 2 layout), `letter-sheet.tex`: preamble as shipped, sample entries, the reusable toolkit, the stamp block |
| `tools/` | Solid layout: `solid_stats.py`, `solid_fit.sh`, `solid_tiles.sh`, `check_scripts.py`, `short_lines.py`, `solid_collisions.sh` (which runs `parity_tex.py`, `same_layout.py`, `collisions.py`), `try_edits.py`, `srcdiff.py`, `where.py`, `rule_check.py`, `rule_ink.py`. Unit 2 layout: `card_stats.py`, `fit_size.sh`, `proof_tiles.sh`. Either: `defrac.py`. Sources: `ooxml_text.py` (Word and PowerPoint to text), `html_text.py` (lesson pages to text) |
| `examples/unit2/` | The shipped Unit 2 card: sources, PDFs, preview |
| `examples/unit3/` | The shipped Unit 3 card: sources, PDFs, preview, and `verify_examples.py`, the sympy check of its worked examples |
| `examples/final/` | The shipped final-exam card (Lessons 28 to 36): sources, PDFs, preview, and its `verify_examples.py` |
| `examples/final-3pt/` | Its 3.0 pt variant with fuller explanations: sources, PDFs, preview. The worked examples are the same, so `examples/final/verify_examples.py` covers it |
| `examples/ecen350-final/` | The ECEN 350 final-exam card: sources, PDFs, preview, and `verify_350.py`, which computes every number on it. Start from this file for a circuits course |

The Unit 2 example `.tex` differs from the shipped file only in using an absolute path for the Bell font, so it builds from a clone. Its rebuilt text matches the shipped PDF. The Unit 3 and final-exam examples (both sizes) are the delivered files unchanged. They were built before rule 30 was learned, so their column rules sit on the line ends: start a new card from `template/` or from `examples/ecen350-final/`, and do not copy their furniture block.

## Not in this repo

- **Commercial fonts.** Bell Centennial and Helvetica 95 Black are in `~/Library/Fonts/` on the user's Mac. `.gitignore` blocks font files.
- **Course materials.** The lesson PDFs, quizzes, and equation sheet stay in the user's notecard folder. The Unit 2 set is in `~/Documents/BYUI Assignments/Semester 7/Calc exam 2 notecard/`, along with the Unit 1 card. The Unit 3 set is in `~/Documents/BYUI Assignments/Semester 7/215 Exam3 Notecard/`. The final-exam set is in `~/Documents/BYUI Assignments/Semester 7/215 Final Note Card/References/`. The ECEN 350 review deck and equation sheets are in `~/Documents/BYUI Assignments/Semester 7/350 Final Notecard/`; its homework, labs and lesson pages are loose in `Semester 7/` and in `350 Wk8/` and `350 learning webpage week 7/`.

## Print result

The user's report on the printed Unit 2 card: the text "was great", with "room to spare on font sizing". In their words, "We're not even pushing the boundaries yet." So 3.55 pt is comfortable, not a floor. If a future card runs over, shrink the type before cutting content.

Asking for the Unit 3 card on 2026-11-16 they added: "the printing was super easy to see, I have access to a professional industrial printer. we can probably bump the size down just a tad more. And, the lines should be SMOOSHED up against eachother, no spacing, no page split spacing, and absolutely no margins. Every available square milimeter should be used lol." The Unit 3 card is the answer to that: 3.3 pt, set solid (115 lines per column), no margins.

The user's report on the Unit 3 card, after the exam (2026-11-18): "this was SOOOO good. The layout was literally perfect in every way. Big sections, subsections, topic in plain language, equation, worked example—it was amazing". Keep that structure on the next card: a section per lesson, an entry per topic, and in each entry the plain-language meaning, then the equation (or its sheet tag), then a worked example.

On the text size they added: "the text was the perfect size too, we could probably to even a tad smaller but we might be starting to push it (i print at 1200dpi)". So 3.3 pt set solid is right. They have not commented on the no-margin cut or the fold.

Asking for the final-exam card on 2026-12-08 they went a step further: "It was still clearly legible too, I think we even have more room to turn the text size even further down just a tiny bit. Maximum space usage". The final-exam card is that step: 3.2 pt body, with the scripts left at the Unit 3 size. **3.2 pt has not been reported on yet.** Ask how it printed and record the answer here.

The next day (2026-12-09), before reporting on a print, they asked for more: "what if we tried going to 3.0, and used the extra space to improve the base explanations of each concept; one that reads more naturally and gives more easy to understand 'what it is'/'how it's used and when' detail". The 3.0 pt variant is the answer, delivered beside the 3.2 pt card so they can print both. **3.0 pt has not been reported on either.** Ask which one they used and how it read. Do not go below 3.0 pt without asking.

Asking for the ECEN 350 card five days later (2026-12-14) they said nothing about either print. That card was built at 3.0 pt, with the choice stated at the start of the build and again at hand-over, and a 3.2 pt cut offered. **Still no print report for 3.2 or 3.0 pt.**

## Still unknown

- The smallest size the user can read. No agent has seen a printed card, so any floor has to come from them. 3.3 pt set solid is "the perfect size" and "clearly legible". The final was delivered at 3.2 pt and at 3.0 pt; neither has been reported on. At 3.0 pt the scripts are 2.05 PDF pt, 9% smaller than any the user has read.
- Print settings beyond resolution. The user prints at 1200 DPI on "a professional industrial printer"; the paper and any other settings are unknown.
- Whether a non-CAS calculator is allowed. For Exam 3 the user said the problems "need to be done by hand", so the Unit 3 and final-exam cards give exact-value methods only. One Lesson 28 example says "use a calculator to evaluate the integrals"; the card gives a by-hand shortcut for it instead.
- Whether the final exam covers more than Lessons 28 to 36. The reference folder held only those lessons, Quizzes 7 and 8, the sheet and the user's notes, so the card covers only them. This was stated to the user at hand-over.
- Whether a hand cut holds the zero margin, and whether the fold in a 1.4 pt gutter stays readable.
- Whether the misplaced column rules (rule 30) hid anything on the printed Unit 3 card. The user called that card's layout "perfect", so at 1200 DPI they did not get in the way. The Math final cards as delivered (3.2 and 3.0 pt) still have them; rebuilding those was offered at the ECEN hand-over on 2026-12-14. Nobody has seen the corrected rules in print.
- ECEN 350: which saturation voltage the instructor grades by (the sheet's 0.3 V is on the card), and where each formula sits on the printed equation sheets (tags name headings only).

## Keeping this current

After each new card, add its measurements and any new failures to the docs, and add it under `examples/`. Mark anything untested as untested.
