# Typesetting

All settings below are live in `template/notecard.tex`. This file explains why they are what they are.

## Units

TeX `pt` is 1/72.27 in, and PDF `pt` is 1/72 in, so `\fontsize{3.55}` lands in the PDF as 3.537. Measurements here are PDF points read from the `Tf` operators with `tools/card_stats.py`. Don't infer sizes from `pdftotext -bbox` heights, which come from font ascent and descent rather than type size or ink.

## Geometry

| Item | Value |
|---|---|
| Page | 6 × 5 in (432 × 360 pt) |
| Margins | 0.06 in all round |
| Columns | 4, each 1.38 in wide, separated by 0.12 in |
| Column height | 4.88 in |
| Gap centers | 1.5, 3.0, 4.5 in |

The center gap straddles the cut line, so each face keeps a 0.06 in margin after cutting. Rules are drawn with `eso-pic` instead of `\columnseprule` so the center one can be dashed. A faint box 0.01 in inside the page edge marks the trim.

Use `multicols*`, not `multicols`. It fills columns in order instead of balancing them, which is what puts spare space at the bottom of column 4.

## Type against the Unit 1 card

| | Unit 1 | Unit 2 |
|---|---|---|
| Body font | DejaVu Sans Condensed | Bell Centennial Std Address |
| Body size | 3.92 | 3.54 |
| Baseline spacing | 4.0 | 3.76 |
| x-height | about 2.14 | 1.72 |
| Math font | DejaVu Math TeX Gyre, 3.37 | Fira Math, 3.25 |
| Main script size | 2.69 | 2.28 |
| Extractable characters | about 16,100 | about 25,400 |

Unit 2 has about 80% of Unit 1's x-height and about 1.6 times its text. Bell's narrowness supplies most of that gain.

In print, the user said the Unit 2 text "was great" and that there was room to spare, so these sizes aren't the limit. Capacity scales with the inverse square of body size, so a 3.2 pt body should hold about 23% more. That figure is calculated, not tested.

## Bell Centennial

Only the Address weight is available, so bold and italic are synthesized with `AutoFakeBold=1.8` and `AutoFakeSlant=0.18`. Both looked fine at this size.

- Metrics: 1000 units per em, x-height 485, cap height 653, average lowercase advance 0.40 em.
- Has: `∂ √ ∫ × · ≤ ≥ ≠ ∞ ± − ² ³ π μ ∑ ° • ≈ … – —`
- Lacks: Greek except π and μ, `‖ ⟨ ⟩ → ⇒ ↔ ′ ″ ∈ ℝ ▸ ✓ ∥ ⊥`. Use math mode for these. `▸ ⚠ ★` come from DejaVu Sans through `\symf`.
- Its `½` and `¼` glyphs look wrong. Write `(1/2)`.

## Math font comparison

Swatches were set at 3.6 pt and viewed at 1200 DPI.

| Font | Bundle file | Verdict |
|---|---|---|
| Fira Math | `FiraMath-Regular.otf` | Chosen: sans, sturdy, compact, has bold, matches Bell |
| DejaVu Math TeX Gyre | `texgyredejavu-math.otf` | Too wide |
| STIX Two Math | `STIXTwoMath-Regular.otf` | Legible, but serif and wider than Fira |
| Latin Modern Math | `latinmodern-math.otf` | Hairlines too thin |

`LeteSansMath.otf` and `NewCMSansMath-Regular.otf` aren't in the Tectonic bundle. `Scale=0.92` matches Fira's x-height to Bell's.

## Math style

- **Fractions:** slashes, with parentheses as needed: `x^2/a^2`, `(v_0\sin\theta)^2/(2g)`, `(1/2)gt^2`. Stacked fractions shrink numerators to about 2.2 pt and collide with neighboring lines.
- **Roots:** prefix `\rt`, with parentheses unless the radicand is a single plain atom: `\rt2`, `\rt t`, `\rt(x^2+y^2)`, `\rt(t^2)`. A vinculum reaches the line above and reads as an underline.
- **Vectors:** `\vb r`, which is `\symbf`. `\mathbf` isn't visibly bold under `unicode-math`.
- **Parenthesize** function arguments and any numerator containing a function: `\tan^{-1}(y/x)`, `(\sin u)/u`.
- **Text-mode arrows:** always `\then`, which wraps `\ensuremath`.

## Spacing

| Setting | Value | Why |
|---|---|---|
| Baseline ratio | 1.063 | Looser than Unit 1's 1.02, which the user read easily |
| `\lineskiplimit` | `-0.5pt` | Superscripts don't push lines apart. At `-0.9pt` with stacked fractions, lines collided |
| `\thickmuskip` and friends | 3, 2, 2 mu | Tighter than TeX's defaults for density |
| `\tolerance`, `\emergencystretch` | 3000, 0.8em | Keeps narrow justified columns free of overfull lines (zero on the final card) |
| `\needspace` before headers | 4 lines | 5 stranded too many lines at column bottoms |

## Macros

| Macro | Output |
|---|---|
| `\hd{...}` | Black header bar, white bold text |
| `\pt{...}` | Bold ▸ problem-type label |
| `\sh{5R6}` | Gray tag. Separate neighbors with `\,` |
| `\ex`, `\how`, `\warn`, `\shc` | *Ex*, **How:**, ⚠, ★ |
| `\vb`, `\nm`, `\ip` | Bold vector, norm, angle brackets |
| `\rt`, `\then` | Prefix radical, text-safe ⇒ |

Sheet tags use 22% gray with bold text. Outlined, inverted, and bracketed tags were tried. Gray was distinct without being heavy.

## STAMP HERE

The block sits in the flow at the end of the card, and `\vfill` pushes it to the bottom of column 4.

- **Face:** Helvetica 95 Black, which embeds as `HelveticaNeue-Black`. Fake-bold Bell was narrower and weaker.
- **Layout:** two lines. The 1.38 × 0.42 in space favors stacking, which gives larger letters than one line.
- **Size:** `\resizebox{!}{\stampheight}{...}`, scaled to fill. Set `\stampheight` from `card_stats.py`.
- **Hollow letters:** a fake-bold font renders with fill and stroke, so setting a white fill and black stroke leaves an outline. The stamp's ink then shows through:

```latex
\special{pdf:bc [1] [0]} ...text in the FakeBold font... \special{pdf:ec}
```

`FakeBold` sets the outline weight. 1.5 was too light, 4 closed up the counters in A and P, and 2.5 shipped. Change `[1]` to `[0.85]` for a light gray fill.

## Letter sheet

`template/letter-sheet.tex` places the card PDF at 1.25 in, 3 in from the page's lower-left corner, which centers it. Around it are corner crop marks, fold marks, a print-setting caption, and a 1-inch scale bar. It embeds the built card, so build the card first.

## Iterated integrals

Settled on the Unit 3 card: see "Integrals" under the solid layout below. Limits like `\int_{g_1(x)}^{g_2(x)}` did need their own macros. Unit 4's line and surface integrals are still untested.

## Solid layout (Unit 3 onward)

Everything above describes the Unit 2 card. After seeing it in print the user asked for more: smaller type, lines "SMOOSHED up against each other, no spacing, no page split spacing, and absolutely no margins. Every available square millimeter should be used." `template/notecard-solid.tex` is that layout, as shipped for Unit 3 on 2026-11-16. The figures here are measured from that card.

### Geometry

| Item | Unit 2 | Unit 3 (solid) |
|---|---|---|
| Margins | 0.06 in all round | 0 top and bottom, 0.3 pt left and right |
| Column gap | 0.12 in (8.64 pt) | 1.4 pt, with a solid black 0.2 pt rule down its middle |
| Column width | 99.4 pt | 106.8 pt |
| Center line | dashed, in a 0.12 in gap | solid black 0.35 pt rule in the same 1.4 pt gap |
| Trim box | faint frame 0.01 in inside the edge | none: the text itself reaches the edge |
| Body | 3.55 pt (3.537 PDF) | 3.3 pt (3.288 PDF) |
| Line pitch | 3.774 pt, ratio 1.063 | 3.129 pt, ratio 0.948 |
| Lines per column | about 93 | 115 exactly |
| Math, scripts | 3.25, 2.28 PDF pt | 3.02, 2.25 PDF pt |
| Characters (pdftotext, with spaces) | 25,367 | 40,736 |

The side inset of 0.3 pt only keeps edge glyphs inside the page box. The card is cut from the letter sheet, so text at the trim edge prints fine. What is at risk is the cut: the first line's ascenders are 0.2 pt inside the top edge. If a printed card comes back clipped, `\edgemargin` insets all four sides. It is 0 pt as shipped, and 1 pt costs about five lines of text, so re-fit after changing it.

The rules are solid black. A 55% gray hairline was tried first and dropped on reasoning, not on a test print: gray has to be halftoned, and a halftoned 0.2 pt line can break into dots. A dashed center line was also dropped, because on screen a dash 0.5 pt from the end of a line of text read as `|` or `1`.

### The line grid

Nothing on the page stretches or shrinks. `\parskip` is 0, `\lineskiplimit` is `-\maxdimen` so no line is ever pushed away from its neighbour, and every header is exactly one line slot tall. A column therefore holds a whole number of lines, and two knobs set everything:

```latex
\newcommand\bodysize{3.3}   % pt
\newcommand\nlines{115}     % lines per column;  pitch = (360pt - 1em) / (nlines - 1)
```

The first baseline sits 0.78 em below the top edge (`\topskip`) and the last 0.22 em above the bottom edge. `multicols*` rounds the column height to `\topskip` plus a whole number of baselines, which is why the fit is exact.

Measured fit for the final Unit 3 text, from `tools/solid_fit.sh`. The stamp needs 9 lines free in column 4:

| Size : lines | Pitch | Ratio | Column 4 free |
|---|---|---|---|
| 3.3 : 114 | 3.157 | 0.957 | 5.3 lines (stamp overlaps text) |
| 3.3 : 115 | 3.129 | 0.948 | 9.3 lines (shipped) |
| 3.35 : 115 | 3.129 | 0.934 | 0.3 lines (stamp overlaps text) |
| 3.25 : 115 | 3.129 | 0.963 | 14.3 lines |

One more line per column is worth four lines of text, about 350 characters. 0.05 pt of body size is worth about nine lines.

Because nothing can shrink, an overfull last column does not start a second page: the stamp is simply set on top of the last lines of text, or pushed off the bottom edge. Check column 4 with `solid_stats.py` after every edit.

### Why the pitch is 0.95 em

Glyph extents, as fractions of the body size (XeTeX box measurements at 10 pt):

| Glyph | Height | Depth |
|---|---|---|
| Bell x-height | 0.486 | 0 |
| Bell ascenders b d h l, digits | 0.68 | 0.015 |
| Bell f | 0.695 | 0 |
| Bell descenders g p q y | 0.50 | 0.153 |
| Bell ( ) | 0.668 | 0.163 |
| Bell [ ] | 0.721 | 0.202 |
| Fira ( at 0.92 | 0.713 | 0.198 |
| Fira ∫ at 0.92 | 0.741 | 0.225 |
| Native superscript, `x^2` | 0.85 | 0 |
| Native subscript, `x_0` | 0.48 | 0.33 |
| Native subscript with a descender, `f_{xy}` | 0.69 | 0.47 |
| Nested superscript, `e^{t^2}` | 1.07 | 0 |

Plain text spans about 0.92 em from the bottom of a bracket to the top of one, so a pitch of 0.95 em sets the lines touching with no gap and no overlap. Native math does not fit: a subscript above a superscript would overlap by 0.2 em wherever they line up, and on a card with hundreds of `f_x` and `x^2` that happens constantly.

### Scripts that stay in the line

XeTeX takes script positions straight from the font's MATH table, so `\fontdimen` changes do nothing. The template keeps TeX's own attachment (so spacing, italic correction and `\sin^2` all behave) but wraps each script in a smashed box that is moved back toward the line:

```latex
\newcommand\supx[1]{\sp{\smash{\lower0.085em\hbox{$\scriptstyle#1$}}}}   % top lands at 0.76 em
\newcommand\subx[1]{\sb{\smash{\raise0.20em\hbox{$\scriptstyle#1$}}}}    % baseline 0.12 em down
```

In the body `^` and `_` are made active and mapped to these. Three consequences:

- **One script per base.** `x_0^2` puts both at the single-script positions and they overprint. Stacked pairs go through `\I{a}{b}` (integral limits) or `[F]\ev{a}{b}` (evaluation), which use a wider pair of offsets (`\supy`, `\suby`: 0.02 em and 0.10 em). For anything else write `(x_0)^2`.
- **No script inside a script.** The inner box does not shrink, so it collides. Use the caret macro: `e\cx(9t^{9/4}+8)` prints as e^(9t^(9/4)+8) with the 9/4 raised once. The user offered this ("where spacing gets weird with exponents im okay with parentheses and ^ instead", then "but its your call"). One-level exponents stay raised because they are narrower.
- **Primes** are mapped to a raised, smashed `\prime` box (`\pr`), so `f'` and `y''` work and never trigger "Double superscript".

Scripts are declared at 0.745 of the body (`\DeclareMathSizes`), not TeX's 0.7, which holds them at 2.25 PDF pt, the same absolute size as on the Unit 2 card. Integral limits are scripts, and they are the content the unit is about.

`tools/check_scripts.py` finds stacked scripts, scripts inside limits, and nested scripts. None of them raises a TeX error.

### Integrals

| Macro | Prints | Use |
|---|---|---|
| `\I{a}{b}` | ∫ with stacked limits | Limits without powers: numbers, `\pi/2`, `1-x-y`, `r\cos\theta+2` |
| `\Ia{a}{b}` | ∫[a→b] at full size | Any limit containing a power or a root, and any pair where both limits contain a slash: `\Ia{y^2-3}{y+3}`, `\Ia{0}{\rt(4-x^2)}`, `\Ia{\pi/2}{3\pi/2}` |
| `\J` | bare ∫ | Antiderivative rules |
| `\II{R}`, `\III{E}` | ∬, ∭ with a region subscript | |
| `[F]\ev{a}{b}` | evaluation limits | |

The integral sign is smashed, so limits sit at script positions instead of at the top and bottom of the tall glyph. The two stacked limits are 0.05 em apart, which is enough for `0` over `1-x` but not for two fractions (their slashes join into one stroke) or a radical (its tail reaches the lower limit). Tried and rejected: plain `\int_a^b` (limits spread 1.3 em and hit both neighbouring lines); scaling the sign to 80% (the limits then attach to the box and float); a power inside a stacked lower limit, by nesting, by caret, or with Unicode ² (each collides with the upper limit). The legend on the card explains the arrow form.

### Brackets

`\ip`, `\nm` and `\abs` smash their delimiters so tall bars do not matter, and wrap them in `\mathopen` and `\mathclose`. Without that the smashed delimiter is an ordinary atom, a leading minus becomes binary, and `⟨−7 ln(2y)⟩` prints with a gap after the bracket.

### Run-in structure

A paragraph break wastes half a line on average, and the Unit 2 card had about 80 of them. On the solid card only a lesson header starts a new line. `\hd` is a black label one slot tall at the start of that line, and the text continues on the same line. `\pt` is a bold ▸ label inside the running text. Write `\pt{Label} text` or `\pt{Label}: text`; the macro adds no space of its own.

### Stamp

Same hollow block as before, sized in lines: `\stamplines` (9 on Unit 3, giving a block 25 pt tall and 82 pt wide). Its height is `\stamplines` pitches minus 3.4 pt, with a 1 pt kern beneath so the outline clears the trim. The final-exam card has none (`\stamplines{0}`): see the end of this file.

### Using the last line of every section

Each lesson section is one paragraph, so each ends in a part-filled line: ten of them on Unit 3, about 400 characters in all. Once the card fits, fill them with one short ★ or ⚠ each. `solid_stats.py` must show the same free lines in column 4 afterwards; if it drops by one, that addition was too long.

### Duplex sheet (optional)

With no gap at the fold, the fold or cut runs through a 1.4 pt gutter. `examples/unit3/Unit3_Notecard_Letter_Duplex.tex` is an alternative print sheet for that: two letter pages, each showing one half of the 6 × 5 card (`viewport=0 0 216 360` and `216 0 432 360`, clipped) at 100% and centered, so a double-sided print flipped on the long edge puts the back exactly behind the front. Nothing has to be folded. It was offered alongside the usual letter sheet, not instead of it, and has not been printed.

### Print result

The user printed the 3.3 pt solid card at 1200 DPI and called it "the perfect size", adding that a tad smaller "might be starting to push it". Treat 3.25 pt as the floor; see the README. A 1-bit render at 600 DPI made the 2.25 pt integral limits marginal, so print at 1200 DPI.

### Untested

- Whether a hand cut can hold the zero margin, and whether a fold in a 1.4 pt gutter stays readable.
- 3.2 pt in print (see the next section).

## Final-exam card (2026-12-08): smaller body, same scripts, no stamp

The user asked for type "even further down just a tiny bit", "maximum space usage", and said the stamp block was no longer needed. Same layout as Unit 3 with three knobs changed. Measured on the shipped card:

| Item | Unit 3 | Final |
|---|---|---|
| Body | 3.3 pt (3.288 PDF) | 3.2 pt (3.188 PDF) |
| Line pitch | 3.129 pt, ratio 0.948 | 3.024 pt, ratio 0.945 |
| Lines per column | 115 | 119 |
| Math | 3.02 PDF pt | 2.93 PDF pt |
| Scripts | 2.25 PDF pt (0.745 of the body) | 2.25 PDF pt (0.768 of the body) |
| Stamp block | 9 lines | none |
| Characters (pdftotext, with spaces) | 40,736 | 44,851 |

### `\scriptratio`: shrink the body, keep the scripts

Scripts were the smallest glyphs on the Unit 3 card (2.25 PDF pt) and the user called that card "clearly legible". So the body went down 3% and the scripts stayed where they were: `\scriptratio{0.768}`, because 0.768 × 3.2 = 0.745 × 3.3. The scripts are therefore 3% larger relative to the em, and the lines are 0.3% tighter. No script touched a neighbouring line: checked on 1200 DPI crops where `M_yz`, `∭_Q` and stacked limits sit above superscripts. For another size, set `\scriptratio` to 2.4585 / body size, or back to 0.745 to scale everything together.

### Fit

For the shipped text, from `tools/solid_fit.sh`:

| Size : lines | Pitch | Ratio | Result |
|---|---|---|---|
| 3.3 : 115 (the Unit 3 setting) | 3.129 | 0.948 | 35 lines too long |
| 3.25 : 117 | 3.075 | 0.946 | 16 lines too long |
| 3.2 : 118 | 3.050 | 0.953 | 4 lines too long |
| 3.2 : 119 | 3.024 | 0.945 | full to the last line (shipped) |
| 3.15 : 121 | 2.974 | 0.944 | 13 lines free |

Going from 3.3 : 115 with a 9-line stamp to 3.2 : 119 without one bought about 4,100 characters: 16 more lines from the pitch, 9 from the stamp, and 3% more characters per line.

### No stamp block

`\stamplines{0}` leaves the block out. The fit rule changes with it. With a stamp, too much text made the stamp overprint the last lines. Without one, too much text starts a second page, and `solid_stats.py` reports "OVERFULL: about N lines". The target is one page with column 4 showing 0.3 lines blank, the same figure as columns 1 to 3.

### Section-final lines

`tools/short_lines.py card.pdf --pitch=3.0237` lists every line that is not full width. On a finished card those are only the last lines of sections. Two uses:

- A line under about 25% full: trim that many characters from the section and the whole line comes back. Shortening one phrase in the last L36 entry did that. After the second reader's conditions made the card 4 lines too long, four such trims brought it back to one page without losing an example.
- Anything else: add one short ⚠ or ★ that fits. Adding 33 characters in the middle of a section did not lengthen it, because the paragraph re-justified; adding at the end of a section is predictable, adding in the middle needs a rebuild to see.

The first version of the tool grouped words by their bottom edge and split every line at its scripts. It now groups by line slot: `int(mid-height / pitch)`.

### New macros

| Macro | Prints | Note |
|---|---|---|
| `\Ic` | ∫ with subscript C | Line integral along C |
| `\Oc` | ∮ with subscript C | Fira Math has the glyph; smashed like `\int` |
| `\exq{7}` | *Ex* **Q7** | An example of a type that was on Quiz 7. The legend explains it |
| `\dv`, `\cu` | div, curl | Upright operator names |
| `\xb`, `\yb`, `\zb` | x̄, ȳ, z̄ | `\bar` stays inside the line slot |

`ℝ` (`\mathbb R`) is in Fira Math. Long vector integrands needed nothing special: they break after their ordinary commas. Write `(x')^2`, not `x'^2`: the prime is a smashed box, and a superscript after it attaches to the box. Write `(g_x)^2`, not `g_x^2` (`check_scripts.py` catches that one).

### Headers

A section header that is nearly a full line wide leaves room for one word after it, and that word is pushed to the right margin with a gap. TeX reports it as an underfull box at the header's source line. Keep headers short: "L31 CONSERVATIVE VECTOR FIELDS", not the lesson's full title.

### Untested

- 3.2 pt in print. On screen at 1200 DPI, and in a 1-bit 1200 DPI render, it is crisp.

## 3.0 pt variant of the final card (2026-12-09): scripts scale again, collisions counted

The day after the final card shipped the user asked "what if we tried going to 3.0", with the room gained going to fuller explanations (see [content.md](content.md)). It was built as `Final_Notecard_3pt_*` beside the 3.2 pt card. Measured on the delivered variant:

| Item | Final at 3.2 pt | 3.0 pt variant |
|---|---|---|
| Body | 3.2 pt (3.188 PDF) | 3.0 pt (2.989 PDF) |
| Line pitch | 3.024 pt, ratio 0.945 | 2.833 pt, ratio 0.944 |
| Lines per column | 119 | 127 |
| Math | 2.93 PDF pt | 2.75 PDF pt |
| Scripts | 2.25 PDF pt (0.768 of the body) | 2.05 PDF pt (0.745 of the body) |
| Characters (pdftotext, with spaces) | 44,851 | 51,367 |
| Lines touching the next line at 1200 DPI | 118 | 84 |

One line holds about 100 characters at this size.

### Why the scripts are not held this time

"When the body shrinks, hold the scripts" stops working here. In ems of the body, with `s` the script ratio and 0.67 the height of a Fira digit at `Scale=0.92`:

- the top of a single superscript is at `0.346 - 0.085 + 0.67 s` (0.085 is the drop in `\supx`);
- the two stacked limits of `\I` are `0.671 - 0.02 - 0.10 - 0.67 s` apart (0.02 and 0.10 are the shifts in `\supy` and `\suby`).

| Script ratio `s` | Scripts on a 3.0 pt body | Superscript top | Gap between stacked limits |
|---|---|---|---|
| 0.745 (Unit 3's proportion) | 2.05 PDF pt | 0.760 em | 0.052 em |
| 0.768 (the 3.2 pt card's) | 2.11 | 0.776 | 0.036 |
| 0.8195 (2.25 PDF pt, held) | 2.25 | 0.810 | 0.002: the two limits touch |

The descenders of the line above come down to 0.791 em, so a held superscript also meets every `g`, `p`, `y` and parenthesis above it. A 2400 DPI crop of an integral with limits 4 and 5 showed the limits touching. The variant therefore uses 0.745: it is the printed Unit 3 card scaled by 0.909 in every dimension. The largest ratio that keeps the 3.2 pt card's clearances is 0.767, which is that card's own, so 3.2 pt is the smallest body at which 2.25 pt scripts fit.

### Counting collisions

`tools/solid_collisions.sh card.tex outdir` replaces looking for touching lines by eye:

1. `parity_tex.py` writes a copy of the card in which every section is set in a box, taken apart one line at a time with `\vsplit`, and put back with alternate lines red and blue. Tags and headers keep their own colours.
2. `same_layout.py` confirms that every word of the copy is where the card has it.
3. `collisions.py` renders the copy at 1200 DPI, counts the places where red ink is within 0, 1, 2 or 3 pixels of blue ink, and writes a contact sheet of the touching ones.

| Card | Touching | Within 1 px | 2 px | 3 px |
|---|---|---|---|---|
| Unit 3 as printed: 3.3 pt, scripts 0.745 | 92 | 137 | 244 | 411 |
| Final: 3.2 pt, scripts 0.768 | 118 | 186 | 308 | 469 |
| The 3.2 pt text at 3.0 : 127, scripts 0.8195 (held) | 152 | 210 | 355 | 635 |
| same, scripts 0.795 | 136 | 195 | 328 | 580 |
| same, scripts 0.768 | 125 | 184 | 304 | 560 |
| same, scripts 0.745 | 87 | 162 | 279 | 534 |
| The 3.0 pt variant as delivered (15% more text) | 84 | 150 | 282 | 594 |

A solid card is never free of touches. Integral signs are taller than the pitch, radical signs reach the line above, and a lower limit sits on the next line's upper limit wherever two integrals line up. The Unit 3 card has 92 and the user called its print "literally perfect", so the count is a comparison and not a pass mark. Read the contact sheet for any script that has become hard to make out. None had.

The 3.2 pt card has a quarter more touches than Unit 3. If its print shows smudged limits, set `\scriptratio{0.745}` there as well (scripts 2.19 PDF pt) and re-fit.

### Fit

The 3.2 pt card's text at 3.0 pt, scripts at 0.8195:

| Size : lines | Pitch | Ratio | Lines free |
|---|---|---|---|
| 3.0 : 126 | 2.856 | 0.952 | 55 |
| 3.0 : 127 | 2.833 | 0.944 | 59 (61 with scripts at 0.745: used) |
| 3.0 : 128 | 2.811 | 0.937 | 63, tighter than any card so far |

So the move from 3.2 : 119 to 3.0 : 127 bought 61 lines, about 6,100 characters.

### Prose on a full card

The first draft of the new explanations was 8,200 characters for 6,100 characters of room: 19 lines over. Two things about fitting sentences, as opposed to examples:

- TeX breaks a paragraph as a whole, and a section is one paragraph. An addition in the middle of a section can cost a line or nothing. In one section 26 characters cost nothing, 10 more cost a line, and its last line read 44% full both before and after 58 characters that added a line. Free room cannot be read off `short_lines.py`.
- `tools/try_edits.py card.tex edits.py` builds a scratch copy with the edits and prints the fit; `--apply` writes the card only if the result is one clean page. Try, read the result, then apply exactly the set that was tried. Additions at the very end of a section are the predictable ones.

### Untested

- A 3.0 pt body and 2.05 pt scripts in print. In a 1200 DPI render both are crisp.

## ECEN 350 final card (2026-12-14): circuits instead of calculus

The 3.0 pt variant's settings, unchanged (3.0 pt, 127 lines, scripts 0.745). A circuits card has no integrals and hundreds of subscripted names, so the additions are all about subscripts. They live in `examples/ecen350-final/ECEN350_Final_Notecard_6x5.tex` under "ECEN 350 additions".

| Item | Math 3.0 pt variant | ECEN 350 |
|---|---|---|
| Characters (pdftotext, with spaces) | 51,367 | 49,864 |
| Subscripts | Fira Math italic | Bell, upright |
| Lines touching the next line at 1200 DPI | 84 | 6 |
| Within 1, 2, 3 px | 150, 282, 594 | 12, 28, 70 |

### Subscripts in the text face

Three ways of setting `V_BE`, `R_DS(on)` and `Z_in(base)` were set at 3.0 pt and viewed at 1200 DPI: Fira italic (TeX letterspaces each letter of a multi-letter subscript: wide and thin), Fira upright, and Bell upright. Bell was the narrowest and the sturdiest, so the active `_` now wraps its argument in `\mathrm`:

```latex
\renewcommand\subx[1]{\sb{\smash{\raise0.20em\hbox{$\scriptstyle\mathrm{#1}$}}}}
```

Greek inside a subscript still comes from Fira (`\theta_{JA}` prints θ with a Bell JA), because `\mathrm` remaps only letters and digits.

### New macros

| Macro | Prints | Note |
|---|---|---|
| `\rp`, `\rpn{2}` | r′e, r′e2 | The prime sits in a zero-width box so the subscript falls under it, as the equation sheet prints it |
| `\Kp{n}` | K′n | Same construction |
| `\Om` | Ω | Bell has no Greek: `\ensuremath{\Omega}` |
| `\K` | k inside math | `2.7\K\pl100\K` = 2.7k ∥ 100k |
| `\pl` | ∥ | "in parallel with", smashed |
| `\exh`, `\exr`, `\exl` | *Ex* **HW**, *Ex* **R**, *Ex* **Lab** | `\Exh`, `\Exr`, `\Exl` are the same without the trailing space, for use inside parentheses |

Three rules that cost a rebuild each:

- **A macro that contains a subscript must call `\subx` itself.** `_` typed inside a `\newcommand` in the preamble is tokenized before the body makes it active, so it is TeX's native subscript: low, italic, and into the next line. The first `r'e` macro did this.
- **No `\overline` and no `\bar`.** The rule lands on the line above and underlines it. Logic complements are written in words: NOT A.
- **A section must not open with an unbreakable chunk after a long header.** `\hd{...}\pt{...} \sh{...}` left a header line with two stretched spaces. Open every section with a sentence, which also serves the "what this lesson is about" rule.

### Why so few touches

6 touching sites against 84: there are no integral signs, radicals over tall arguments or stacked limits. The touches that remain are the parentheses of subscripts such as `R_DS(on)`, which reach a little below the subscript.

### Text extraction lies more on this card

`pdftotext` dropped single letters and short words in the middle of lines ("stapled o the test", "a inear regulator"), not only at the crop edge. The tiles were right every time. Proof spelling on the tiles.

### Splitting the fold

`tools/where.py card.pdf card.tex` prints the column, line and length of every `\hd` section. The first full draft ended the BJT material at column 2 line 123 of 127. Moving the decibel section to the back and adding lines to the front put the first MOSFET header on column 3 line 1.

### Untested

- This card in print (3.0 pt, upright Bell subscripts at 2.24 pt).

## Column rules: a units slip in the solid template (found 2026-12-14)

The solid template drew its three rules in a `picture` with `\unitlength` 1pt, at positions computed from `432pt` and with a length of `360`. But 6 in is 433.62 TeX pt; 432 is its width in PDF points (see Units, at the top of this file). Every rule therefore landed at 72/72.27 of its place: 0.40 pt left of the first gap's centre, 0.81 pt left at the centre line, 1.21 pt left at the third gap, and 1.34 pt short of the top edge. The gap is 1.4 pt wide, so the third rule ran through the last character of column 3's full lines, 0.4 to 0.6 pt inside the text, and the centre rule lay on the ends of column 2's lines. A comma or a period at a line end vanished into the rule, and a final `1` could.

Measured on the delivered PDFs with `tools/rule_ink.py` (2400 DPI, 12,000 pixel rows per page); "touch" is the number of pixel rows in which glyph ink meets the rule:

| Card | Centre rule, touch on its left | Third rule, touch on its left and right |
|---|---|---|
| Unit 3 (3.3 pt), the printed one | 2,876 | 1,633 and 3,292 |
| Final (3.2 pt) | 2,913 | 1,884 and 2,802 |
| Final, 3.0 pt variant | 3,017 | 1,482 and 2,340 |
| ECEN 350 before the fix | 3,198 | 1,592 and 2,892 |
| ECEN 350 as delivered | 0 | 0 and 0 |

The first rule had 0.19 pt of clearance and touched nothing on any card.

The fix is four lines of the furniture block, now in `template/notecard-solid.tex` and `examples/ecen350-final/`:

```latex
\@tempdima=\dimexpr(\paperwidth-2\insetLR-3\dimexpr\colgap\relax)/4\relax   % column width
\put(\strip@pt\@tempdimb,0){\line(0,1){\strip@pt\paperheight}}%
\put(\strip@pt\dimexpr\paperwidth-\@tempdimb\relax,0){\line(0,1){\strip@pt\paperheight}}%
\linethickness{0.35pt}\put(\strip@pt\dimexpr0.5\paperwidth\relax,0){\line(0,1){\strip@pt\paperheight}}
```

It moves no text: all 11,423 word boxes of the ECEN card (`pdftotext -bbox`) were identical before and after. Afterwards each hairline sits on its gap centre (107.80, 216.00, 324.20 PDF pt) with 0.59 to 0.60 pt of clearance on both sides, the centre rule has 0.52 pt, and the nearest ink at 2400 DPI is 0.36 pt away. On the letter sheet the centre rule now lies exactly under the centre marks (306.0 pt); before, it was 0.8 pt to their left.

Why it went unseen: in a tile the rule hugs the right edge of a column and reads as that column's border. Twenty tiles per build were read on four cards. The printed Unit 3 card had it, and the user called that layout "perfect in every way", so at 1200 DPI it did not get in the way of reading. The front second reader found it by reading the line-drawing operators of the PDF. `tools/rule_check.py` makes the same measurement from word boxes in a second and exits non-zero when text reaches a rule.

Left alone: the pitch formula, `(360pt - 1em)/(nlines - 1)`, has the same slip (5 in is 361.35 TeX pt), so the text block ends 1.35 pt above the bottom edge. That is harmless, and every pitch and collision count in this file was measured with it. Using `\paperheight` there would give each line 0.011 pt more; if you change it, pass the new pitch to `solid_stats.py` and count collisions again.

The cards under `examples/unit3`, `examples/final` and `examples/final-3pt` are the delivered files and keep the old block.
