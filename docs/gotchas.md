# Gotchas

Everything that went wrong on the Unit 2 card.

## Layout

| Symptom | Cause | Fix |
|---|---|---|
| Lines collide around fractions | Stacked `\frac` with a negative `\lineskiplimit` | Slashed fractions |
| Numerators hard to read | Stacked fractions drop to about 2.2 pt | Slashed fractions |
| Words look underlined | A `\sqrt` vinculum reaches the previous line's baseline | `\rt` prefix radical |
| Lines pushed apart by `√` | The glyph is tall | `\smash`, already in `\rt` |
| Tags run together as `5L15L2` | Adjacent `\colorbox`es | `\sh{5L1}\,\sh{5L2}` |
| Both quotes come out as closing quotes | Straight `"` | ` `` ` and `''` |
| Size overflows despite apparent room | `\needspace` strands blank lines at column bottoms | Run `card_stats.py`, try nearby sizes, use 4 lines not 5 |
| Test swatch renders blank | Page too short, so content moved to page 2 | Make the page taller |

## Fonts and glyphs

| Symptom | Cause | Fix |
|---|---|---|
| `Missing character: ⇒ ... Bell` | `\Rightarrow` in text mode falls to the text font | `\then`, which uses `\ensuremath` |
| `Missing character: ▸ ... FiraMath` | Fira has no U+25B8 | `{\symf ▸}` |
| → missing in the letter-sheet caption | Bell lacks it | `$\rightarrow$` |
| `The font "LeteSansMath" cannot be found` | Not in the Tectonic bundle. Same for `NewCMSansMath-Regular` | See the list in [typesetting.md](typesetting.md) |
| Vectors aren't bold | `\mathbf` under `unicode-math` | `\symbf` |
| `Undefined control sequence \blacksquare` | Not defined under `unicode-math` | `{\symf ■}` |
| `½` looks broken | Bell's glyph | `(1/2)` |
| `Math alphabet identifier \mathrm is undefined in math version` | Every math font loaded with `version=`, and no default | Compile one swatch per font |

Any `Missing character` is silent in the PDF, so grep the log for it.

## LaTeX and Tectonic

| Symptom | Cause | Fix |
|---|---|---|
| `Command \sc already defined` | LaTeX owns `\sc` | The shortcut macro is `\shc` |
| No `.log` to inspect | Tectonic discards it | `--keep-logs` |
| Font not found with `Path=./` | The path is relative to the working directory | Compile from the source folder, or use the template's `\fontdir` |
| `accessing absolute path` warning | Fonts loaded by absolute path | Harmless |

## Measuring

| Symptom | Cause | Fix |
|---|---|---|
| Type size off by about 0.4% | TeX pt versus PDF pt | Report PDF sizes from `card_stats.py` |
| Size guessed wrong from bbox heights | `pdftotext -bbox` uses font ascent and descent | Read `Tf` values |
| "Lines free" estimates wrong | Mixed fonts spoil spacing inferred from bboxes | Measure blanks in points. One line is about 3.76 pt |

## Environment

| Symptom | Cause | Fix |
|---|---|---|
| `blake2` hashlib tracebacks | Printed when this pyenv Python starts from a venv | Harmless |
| Pillow or PyMuPDF missing | Not installed | Crop with `pdftoppm -x -y -W -H`, as `proof_tiles.sh` does |
| `sed -i` fails | macOS BSD sed | `sed -i ''` |
| Scratch files gone | The scratchpad is emptied between sessions | Keep sources in the user's folder or this repo |

## Editing and delivery

| Symptom | Cause | Fix |
|---|---|---|
| User gets errors opening a link | The PDF was built with `--outdir` and never copied | Build in place, `ls` before linking |
| A scripted replacement could hit the wrong text | "lies in the osculating plane" appeared twice | Assert `s.count(anchor) == 1` before every replace |
| Stamp too dark for ink to show | Solid black letters | Hollow outline, on by default in the template |

## Solid layout (Unit 3)

| Symptom | Cause | Fix |
|---|---|---|
| STAMP HERE printed over the last lines of text, or cut off at the bottom | Column 4 overfull, and nothing in the layout can shrink, so there is no second page and no warning | `solid_stats.py`: column 4 must have at least `\stamplines` free. Raise `\nlines`, trim, or shrink the stamp |
| Subscripts touch the superscripts on the next line | TeX's native script positions span 1.18 em and the pitch is 0.96 em | Active `^` and `_` mapped to `\supx` and `\subx` |
| `\fontdimen` changes to script shifts do nothing | XeTeX reads the OpenType MATH table directly | Wrap the script in a shifted, smashed box instead |
| Two scripts on one base overprint | Active scripts place each one alone | `\I`, `\ev`, or `(x_0)^2`. Run `check_scripts.py` |
| A power in a lower limit collides with the upper limit | No room between stacked limits | `\Ia{a}{b}`, which prints ∫[a→b] |
| Nested exponent reaches the line above | Second-level scripts rise to 1.07 em | Caret form: `e\cx(9t^{9/4}+8)` |
| Caret has wide gaps either side | Bell's `^` has a 0.5 em advance | Fira's: `\mathord{\symup{\char"5E}}` |
| Gap after ⟨ or ‖ before a minus sign; gap inside `\|cos u\|` | A smashed delimiter is an ordinary atom | `\mathopen{\smash{\langle}}`, `\mathclose{...}` |
| Two spaces after a ▸ label, or a space before its colon | `\pt` ended with its own `\ ` | `\pt` adds no space |
| "Option clash for package geometry" in a test file | A second `\usepackage[...]{geometry}` after the preamble's | `\geometry{...}` |
| Center dashes read as part of the last letter on a line | A dash 0.5 pt from the text looks like `\|` or `1` | Solid rule |
| Column rules might print as dotted lines (expected, not test-printed) | A gray hairline is halftoned | Solid black, 0.2 pt |
| Stacked limits `π/2` over `3π/2` look like one glyph | The two slashes join | `\Ia`. `check_scripts.py` flags powers and roots in limits; slashes in both limits have to be found by eye or `grep` |
| A one-phrase edit made the stamp overlap the text | The paragraph's last line was full, so the edit added a line | Run `solid_stats.py` after every edit, however small |

## Reading and proofing

| Symptom | Cause | Fix |
|---|---|---|
| Lesson examples have no solutions | The lesson PDFs are guided notes with blanks | Solve them yourself. Worked solutions were in the two HTML lessons and the quiz |
| Quiz text comes out shuffled | Knewton prints math in fragments | Crop the content column: `pdftoppm -r 200 -x 520 -W 680` in two halves per page |
| HTML lesson is 1.4 MB and unreadable | Inlined fonts, KaTeX and three.js | Strip `script`, `style` and `svg`; the math is plain `\( \)` LaTeX in the body |
| Words look misspelled in a per-column text dump ("verything") | `pdftotext -x -W` clips the first glyph at the crop edge | Trust the tiles for spelling, the dump for wording |
| The letter sheet seemed to show card text outside the crop marks | Misread an 80 DPI preview of very dense type | Check positions with `pdftotext -bbox`, not by eye |
| A scripted edit left the file half changed | It did not: every replacement asserted its anchor count, and the file was written only at the end | Keep doing that |
| `git push` and `gh pr create` to this repo were refused | On 2026-11-16 the session's permission check blocked them as outside communication the user had not asked for | Ask the user before pushing; when asked on Unit 3 they approved at once. Until they answer, commit on a branch and leave a `git bundle` in their notecard folder, since the scratchpad clone does not survive. Remove the bundle once the branch is pushed |

## Final-exam card (2026-12-08)

| Symptom | Cause | Fix |
|---|---|---|
| Every page 8 tag proposed in advance was wrong | The sheet was reissued with a new page 8 | Diff the new sheet against the old one page by page, then re-tag from the rendered page |
| One word pushed to the right margin after a header, with a wide gap | The header was nearly a full line wide | Shorten the header. The underfull-box warning names the header's source line |
| The check script reported two wrong values on the first run | They were "expected" values typed from memory as placeholders, not errors on the card | Never type a number that was not computed |
| `'int' object has no attribute 'subs'` in the check script | A field component written as a bare `0` or `1` | `sp.sympify` every component inside the helper functions |
| `solid_fit.sh` showed 0.3 lines blank in every column for text that was too long | The text had run on to a second page and only page 1 was measured | `solid_stats.py` now counts the lines on later pages |
| `short_lines.py` listed hundreds of lines | It grouped words by their bottom edge, so scripts split each line | Group by line slot: `int(mid-height / pitch)` |
| Lesson text reads `8ex y` for `8e^(x²y²)` | `pdftotext` loses nested exponents | Crop the problem: `pdftoppm -r 110 -f N -l N -x 0 -y 700 -W 935 -H 200` |
| Study-notes PDF has sentences with holes in them | Its formulas are inline images (520 of them) | Render the pages at 100 DPI and read them as images |
| `x'^2` would have set the exponent on the prime | The prime is a smashed box, not a superscript | `(x')^2` |
| The reviewer could not be waited for without stalling | A second reader takes about half an hour | Start it as soon as the text is complete; do the layout proof, the print sheets and the playbook notes meanwhile |

## 3.0 pt variant of the final card (2026-12-09)

| Symptom | Cause | Fix |
|---|---|---|
| Stacked integral limits touch each other at 3.0 pt | Scripts held at 2.25 PDF pt are 0.82 of the body: the pair needs 1.15 em and the pitch is 0.944 em | `\scriptratio{0.745}` below 3.2 pt. Check with `solid_collisions.sh` and a 2400 DPI crop |
| A 10-character rewording put the card on to a second page | TeX re-broke the paragraph. The section's last line was 79% full before and after | `try_edits.py` before every edit to a full card |
| Four edit files were applied when only three had been tried together | The fourth was tried in the same command and its result was not read before applying | Read the try output, then apply exactly that set (`--apply` refuses a result that is not one clean page) |
| A text diff of the old and new PDFs was 127 KB of noise | `pdftotext` without `-layout` reads the four columns in a different order for each build | Diff the sources: `srcdiff.py old.tex new.tex` |
| The layout check reported 52 moved words on an identical layout | Positions were compared after rounding to 0.01 pt | Compare with a tolerance; `same_layout.py` uses 0.05 pt |
| The first collision count looked alarming: 118 on a card that looks clean | Integral signs, radicals and stacked limits touch their neighbours on every solid card | Compare with the printed Unit 3 card (92) and read the contact sheet |

## ECEN 350 final card (2026-12-14)

| Symptom | Cause | Fix |
|---|---|---|
| Sources are `.docx`, `.pptx` and `.html`; no pandoc, no LibreOffice | A different course | `tools/ooxml_text.py`, `tools/html_text.py`; pictures from the unzipped `word/media` or `ppt/media` |
| An equation sheet's text dump is 1 KB for a 950 KB file | The sheet is pictures with a few typed lines | Read every picture; the dump only gives their order |
| Quick Look thumbnail of the sheet shows "Average AC Power P = θ = 0" | Its Office renderer drops equations and moves floating pictures | Do not use it for content or positions. The instructor's deck had screenshots of one sheet |
| Homework PDFs contain no answers | They are the blank assignments | Solve everything; the lesson pages' answer keys are the cross-check |
| One homework has no file at all | It was only ever a lesson page | Take the statements, the values and the circuit from the lesson page's text and its drawing script |
| Helpers' notes as long as the lessons they summarized | "Be exhaustive" with no cap | Cap the length and rank the sections |
| `_\symup{BE}` raises "Missing \endgroup" | The active `_` takes one argument: `\symup` | `_{\symup{BE}}` |
| A macro's subscript sits low and italic | `_` inside a preamble `\newcommand` is not the active one | Call `\subx{...}` in the macro |
| A line of text looks underlined | `\overline` or `\bar` on the line below | Write NOT A |
| Wide gaps on a header's line | A long header followed by a label and a tag that cannot break | Shorter header, and a sentence first |
| The text dump has "the mitter", "a mall base" | `pdftotext` on overlapping line boxes | Tiles for spelling |
| "Ex HW HW1:" | The marker already says HW | Name the assignment: "Ex HW amplifier 1:" |
| A lesson page and the sheet give different saturation voltages | Textbook 0.2 V against the instructor's 0.3 V | The sheet attached to the test wins; say so on the card and to the user |
| A review slide's answer is 100 times too small | The slide squared 2.375 mA for 23.75 mA | Recompute the instructor's examples as well |

## Column rules and review, from the ECEN 350 card (2026-12-14)

| Symptom | Cause | Fix |
|---|---|---|
| A hairline runs through the last character of every full line in column 3; the centre rule sits on the ends of column 2's lines | Rule positions computed from `432pt`: 6 in is 433.62 TeX pt, and 432 is PDF points. Every solid card before 2026-12-14 | Positions from `\paperwidth` and `\paperheight` (fixed in the template). `tools/rule_check.py` on every build, `tools/rule_ink.py` on the last |
| Twenty tiles read clean while a rule crossed the text | A rule on the line ends looks like the column's edge | Measure it. Do not rely on looking |
| `solid_collisions.sh` stops because `same_layout.py` reports one moved word, on text that did not change | `pdftotext` dropped a letter in one of the two builds ("to" came out as "o") | Compare the word boxes yourself (`pdftotext -bbox`: same count, same positions), then run `collisions.py` on the parity render by hand |
| One homework problem has three candidate answers on the card | Its rule, two examples and a shortcut each used a different saturation voltage | Work every edge case through each statement that touches it (README rule 31) |
| A printed quotient does not come out on a calculator | The divisor was rounded for print after the result was computed | Print the digits that reproduce the result (README rule 32) |
| A "When:" sends a problem to the wrong method | It was keyed on a word ("switch") or on a quantity that is small only in one topology | Key it on the task and on the voltage across the part (README rule 33) |
| "Closest standard value" picks a resistor that breaks a limit | The number was the end of a window, not a target | A limit rounds into its window; say so beside the rule |
