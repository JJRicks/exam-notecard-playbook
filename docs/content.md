# Content

## What the user asked for

- Highest comprehensible information density. "You can go extremely small", "almost gnat sized".
- Organized by high-level topic, then problem type or objective, then the relevant equations.
- Every problem type seen must be covered.
- For each equation: what it does, how to use it, and what every variable means. It's a memory jogger, not a textbook, so skip basic algebra.
- Crash courses for everything needed by hand: derivative and integral rules missing from the sheet, dot and cross product, coordinate conversion.
- Referring to the equation sheet is fine, provided the card says exactly where to look, what the equation does, and how to use it.
- Comprehensiveness first. The user trims later if needed, and the Unit 2 card needed no trimming.

## Structure

One black `\hd` bar per lesson, in lesson order, with the legend first and the by-hand toolkit last. The text simply flows through the four columns, so a lesson can span the fold. Unit 2 ran L10 to L14 on the front and L14 to L18 plus the toolkit on the back.

Each problem type is one dense paragraph:

```latex
\pt{Unit tangent} $\vb T(t)=\vb r'(t)/\nm{\vb r'(t)}$ \sh{5R3}: unit (length 1) vector in the
direction of motion. \how $\vb r'$ \then\ (plug in $t_0$ if given) \then\ ... Needs $\vb r'\ne\vb0$.
\ex $\vb r=-2t\vb i+t\vb j$, $t=3$: $\vb r'=\ip{-2,1}$, ... $\vb T=\ip{-2\rt5/5,\rt5/5}$.
```

That is label, formula, sheet tag, meaning, steps, conditions, then a worked example with its answer.

| Marker | Use |
|---|---|
| `\pt` ▸ | Problem type |
| `\how` | Steps |
| `\ex` | Worked example with answer. Label real ones, such as `(Quiz 4)` |
| `\warn` ⚠ | Pitfall. Put the user's own past misses here |
| `\shc` ★ | Shortcut or extra beyond the lessons |
| `\sh` | Gray equation-sheet tag |

## Sheet tags

`5R6` means page 5, right column, 6th formula down. Write short formulas inline with the tag, because seeing the formula confirms the lookup. Use the tag alone for long ones, like the conversion rows. The legend at the top of the card explains the scheme.

Name a formula's parameters on the card even when the sheet has the formula. Saying what each symbol means, and when to pick which form, is what the sheet doesn't give. The four curvature forms are the model: each entry says which situation it fits.

## What earned its space

- **Decision procedures** over lists. "Count the minus signs" identifies a quadric faster than a table of shapes.
- **Worked examples from the real quizzes and lessons**, because they show the exact format.
- **Past misses.** Quiz 3 lost points for changing θ = −π/2 to 3π/2, and for typing `3i` into a coefficient box. Both are on the card.
- **Things missing from the sheet**: `∫tan`, `∫sec`, product, quotient and chain rules, θ quadrant fixes, completing the square.
- **Block-solving tricks.** Solve `s = 7e^(2t) − 7` for `e^(2t)`, not for `t`.
- **Avoiding hard steps by hand.** Find `a_N` from the root form to skip a cross product. Plug in `t` before crossing, so the vectors are numbers.

## Mining sources

For each lesson, capture every numbered example, the objectives list, and the practice problems. For each quiz, capture the question type, the required answer format, and anything the user got wrong.

Extra problem types the lessons skipped are worth adding as ★ once the core is in. Unit 2 added line segments, curves of intersection, osculating and normal plane equations, contour families, implicit partials, estimating partials from a table, horizontal tangent planes, 3-variable linearization, and differential error.

## Scope and source errors

Check everything against the exam's lesson range. The ChatGPT compilation covered Lessons 19 to 21, which were out of scope for Exam 2 and were left out.

Sources contain errors, so verify before copying:

- A screenshot in the collage said φ is measured from the y-axis. It is the z-axis.
- The sheet's projectile bullet labels position `x(t)`, and its "x₀" in the j part is the launch height. The card warns about this.
- The Lesson 16 practice answer for a level curve appeared to have a sign different from the correct `y = −x − π/14 + 2kπ/7`. The PDF text extraction was ambiguous, so this is unconfirmed. The card uses the derived answer.
- Lesson 11 uses φ = 5π/4, outside the 0 to π range. The formulas still work.

## Reuse

The `BY-HAND TOOLKIT` section in `template/notecard.tex` is reusable as written: derivative and integral rules, vector arithmetic, algebra and trig, and answer checks. Its Unit 2 tags for pages 3 and 4 still apply. Trim whatever a later unit doesn't need.

## Unit 3 (Exam 3, Lessons 19 to 27, 2026-11-16)

### What the user asked for this time

- "We can get even more information density." Smaller type, no line spacing, no gap at the fold, no margins. See [typesetting.md](typesetting.md), "Solid layout".
- Push the sheet-tag trick further: "if a formula appears on the allowed equation sheet it can be referenced with the sheet tags instead."
- Top priority, in their order: every topic explained; every equation explained in plain language, with what it means; every variable in every equation explained; then clear worked examples "including common shortcuts and how to use them (super duper bonus for shortcuts)".
- Problems are done by hand, so any derivative or integral rule that is needed but missing from the sheet goes in the by-hand toolkit, explained.
- "A little bit of extra care and attention towards u substitution and implicit differentiation, those still confuse me sometimes."
- Mid-build, on exponents: "where spacing gets weird with exponents im okay with parentheses and ^ instead", then "but its your call".

### How that changed the entries

A tag now replaces the formula. An entry for a sheet formula gives the tag, a name, what it does in plain words, every letter the sheet prints, the steps, then examples. The formula itself is not typed out unless it is a few symbols long and the explanation needs it (`dy/dx = −F_x/F_y`). Compare the two cards' Lagrange entries: Unit 3 says what the objective, the constraint and λ are, and never prints `∇f = λ∇g` in display form.

```latex
\pt{Type I} \sh{7M2} (vertical strips, $dy\,dx$): the region lies between the vertical lines
$x=a$ and $x=b$ (numbers); $g_1(x)$ = bottom curve, $g_2(x)$ = top curve = the inner limits.
```

Where the sheet's own lettering is odd, the card says so: 7M6 uses `f` as a limit, 7M8 has `g(x,y,z)` on one side and `f(r,θ,z)` on the other, and 7M11 is printed in the order dφ dρ dθ.

Counts on the shipped card: 46 problem-type entries, 106 worked examples, 33 ★ shortcuts, 15 ⚠ pitfalls, every one of the 30 Unit 3 sheet formulas tagged at least once, 40,736 characters.

### The two weak spots

Each got a long entry instead of a line in the toolkit.

- **Implicit differentiation** (in L19): the formula way and the Calc 1 way side by side on the same equation, the four traps (minus sign, which letter goes on the bottom, nonzero bottom, constants on the right vanish), a mixed product-rule term, a slope at a point, and the `z(x,y)` version.
- **u-substitution** (in the toolkit): when it applies, five steps, the missing-constant rule, converting limits versus substituting back, a leftover `x` (`u = 1 − x` so `x = 1 − u`), the linear-inside shortcut, guess-and-check, when it cannot work, and the difference between a nickname (`a = 1 − x` inside a `y`-integral) and a real substitution. That last point came from the user's own study notes.

### Sources for this unit, and what each was good for

| Source | Use |
|---|---|
| Lessons 19 to 27 (PDF) | Scope and every problem statement. They are guided notes: the examples are blank |
| Quiz 5 with explanations | Real question formats for L19 to L22. Scored 11/11, so no misses to record |
| Two HTML lessons (AI-written, interactive) | Worked solutions for L22 to L27. Every answer re-derived before use |
| "Notecard Gold" PDF (AI summary of the user's study sessions) | The user's own homework problems and the shortcuts that had clicked: zero branches in Lagrange, centroid averages, `abc/6`, enter and exit rays, the nickname point |
| Equation sheet | Tags. Read as images |

No quiz covered L23 to L27, so those sections lean on the lesson examples and the Gold problems.

### Source errors found

- Lesson 19, practice 2: the printed key has `−4x` in both denominators where `∂/∂z(−2z²) = −4z` belongs, and `4y³z³ − 10y` in the `∂z/∂y` numerator where `−4y³z³ − 10y` belongs. Confirmed on the rendered page. The card gives the derived answers.
- Lesson 27 says θ = α "makes a constant angle α with the xy-plane". It is a vertical half-plane. One HTML lesson had already caught this.
- Lesson 26 prints the box as `[a,b] × [c,e] × [e,f]`. The middle interval is `[c,d]`.

### Shortcuts worth reusing in Unit 4 and the final

Linear `f` on a circle: `±R√(a²+b²)`. Tetrahedron under a plane: `abc/6`. Linear function over a triangle: its value at the centroid. Product integrand with number limits: multiply single integrals. Corner tetrahedron: `∭ x^p y^q z^s = p! q! s! / (p+q+s+3)!`. One rose petal: `πa²/(4n)`. Integrand without `z`: multiply by the stick length.

## Final exam (Lessons 28 to 36, 2026-12-08)

### What the user asked for this time

- "Let's take all the learnings from the last card and pour them into this one for the final exam."
- "Question types and variants which appear in the quizzes tend to appear on the exams, but i wanna make sure we can cover as many example variants from the lessons as we can as well. Worked examples, shortcuts."
- "Last time, the shortcuts and worked examples combined with the references to the equation sheet and plain language explanations of what and how were really successful."
- The stamp block "was only something put in as a placeholder because one time we had blank space. Not needed anymore really—that is, if we can cram extra information in by ditching it."
- Smaller type "just a tiny bit", "maximum space usage". See [typesetting.md](typesetting.md).

### How that changed the entries

The structure is the Unit 3 one, which the user called "literally perfect": a section per lesson, an entry per problem type, and in each entry the plain-language meaning, the tag with every letter explained, the steps, then examples and shortcuts. Two things are new.

**Every source problem is an example.** All 22 quiz questions and all the lesson examples and practice problems (about 80) are on the card, each with its answer and the one or two steps that decide it. Quiz ones are marked:

```latex
\exq7 $f=3x-9$, $C$: $x=t$, $y=3t-9$, $-4\le t\le2$: $\vb r'=\ip{1,3}$, speed $\rt10$ \then\ ...
```

One-step problems (classify a field, could it be conservative, divergence at a point) are run together, several to a line.

**A shortcut sits next to the example it shortens, and is checked against it.** The pattern is example by the lesson's method, then ★ shortcut, then the same number with a ✓:

```latex
... $=\I{1}{2}(2x-15/2)\,dx=3-15/2=-9/2$. \shc Rectangle and an integrand without squares ...:
value at the CENTER × area: at $(3/2,-1/2)$: $(3+1/2-8)(1)=-9/2$ \ok.
```

Counts on the shipped card: 58 problem-type entries, 120 worked examples (23 of them marked as quiz types), 33 ★, 19 ⚠, all 29 formulas of the sheet's Unit 4 page tagged at least once, 44,851 characters.

### Sources, and what each was good for

| Source | Use |
|---|---|
| Lessons 28 to 36 (PDF) | Scope and every problem statement. Guided notes: examples blank, practice answers given. `pdftotext` drops exponents inside exponents; crop the problem as an image when the text looks odd |
| Quiz 7 and Quiz 8 (Knewton, with explanations) | The 22 question types and the answer-box formats ("set up" questions want limits and integrand only). `pdftotext` without `-layout` reads in order well enough to take every question and answer from the text. Both scored 100%, so no misses to record |
| "Notecard Gold" PDF (AI summary of the user's study sessions) | The shortcuts that had worked in homework: midpoint rule on boxes, centroid rule on triangles, flatten the dome, constant divergence × volume, power-density center of mass, close and subtract. Its formulas are inline images, so read the pages as PNGs at 100 DPI |
| Equation sheet | Tags. Page 8 had changed since Exam 3 |

Lesson 36 had no quiz, so its section leans on the lesson and on Gold's homework problems.

### Scope

The folder held Lessons 28 to 36 only, so the card covers only them, and the hand-over message said so. Earlier-unit skills that these lessons use (limits of double and triple integrals, polar and spherical volume elements, cross product, parametrizing curves) are in the toolkit with their sheet tags.

### Source errors found

- Lesson 30, practice 1: the key prints 9 for `∫ −24x²yz dx − 5z dy − 8xy dz` along `⟨t, t², t³⟩`, `0 ≤ t ≤ 1`. It is −9. The card gives −9 and says the key's minus sign is missing.
- Lesson 28, practice 1 asks for "the moment of inertia I_y about the x-axis". `I_y` is about the y-axis, and the key's value is `I_y`.
- Lesson 35, example 2 gives a triangle by its vertices and no direction of travel. The card gives 45/2 for the order listed (counterclockwise seen from above) and says the reverse is −45/2.
- The sheet: 8L2 has no `dA`, 8L12 has `r` for `R`, 8R14 has an unmatched bracket, and 8L13 uses `n(t)` without defining it.
- Lesson 34 calls `⟨u cos v, u sin v, u²⟩` an elliptic paraboloid. It is a circular one; the elliptic examples need the `a`, `b` factors, which the card gives.

### Shortcuts on this card, by how often they paid

- **Constant integrand × size.** Green with constant `Q_x − P_y` or `P_x + Q_y`: times the area. Divergence theorem with constant divergence: times the volume. Seven of the source problems fall to it.
- **Center or centroid.** Rectangle or box with sides parallel to the axes, integrand with every letter to the first power at most (`xy` is fine): value at the center × size. Triangle, linear integrand: value at the centroid × area.
- **Flatten the dome** (Stokes): replace the surface by the flat disk with the same edge; only `Q_x − P_y` is needed, with `z` set to the disk's height, and with the sign changed if the surface's normal points down. All four "surface integral of a curl" problems are one line this way.
- **Product density on a rectangle.** `ρ = k x^p y^q` on `[0, a] × [0, b]`: `x̄ = a(p+1)/(p+2)`. Linear density on a box: `x̄` = center + coefficient × side²/(12 ρ_center).
- **Conservative first.** Check `P_y = Q_x` before parametrizing; then end minus start.
- **Straight path.** A linear `f` along a segment: average of the end values × length. Components of the form `a t² + b`: the path is a segment, so its length is the distance between the ends (needs `t ≥ 0`).
- **Cross products to copy.** Cylinder `⟨R cos u, R sin u, 0⟩`, graph `⟨−g_x, −g_y, 1⟩`, sphere `R sin φ ⟨x, y, z⟩`, flat piece `⟨0, 0, x_u y_v − x_v y_u⟩`.
- **Potential by union.** Integrate each component in its own variable and write each different term once, then check `∇f = F`.

Every one of these has a condition. The second reader's list of the ones first written without it is in [workflow.md](workflow.md).

## Final exam, 3.0 pt variant (2026-12-09): what it is, when, how

### What the user asked for

"What if we tried going to 3.0, and used the extra space to improve the base explanations of each concept; one that reads more naturally and gives more easy to understand 'what it is'/'how it's used and when' detail."

So the room gained (61 lines, about 6,100 characters) went to explanations only. No example, number or tag changed: `tools/srcdiff.py old.tex new.tex` lists every changed word, and the sympy script is the 3.2 pt card's.

### How the entries changed

**Each lesson opens with what the lesson is about**, before its first topic:

> **L30 LINE INTEGRALS** An ordinary integral adds things up along the x-axis. A line integral adds things up along a curve C. Two kinds: add up a NUMBER that lives at each point of the path (how much in total), or add up how hard a vector field pushes ALONG the path (work) or flows ACROSS it (flux). Each is worked the same way: describe the path with one variable t, rewrite everything in t, do an ordinary integral in t.

**Each topic says what it is in sentences, then `\when`, then `\how`.** `\when` prints a bold "When:" and names the wording or notation that identifies the problem. The legend explains it. Before and after:

```latex
% 3.2 pt card
\pt{Scalar line integral} \sh{8L10} $\Ic f\,ds$: (value of $f$) × (tiny length), added up along $C$ = area of the
curtain hanging between $C$ and the graph of $f$ (negative where $f<0$) = mass of a wire of density $f$.
% 3.0 pt variant
\pt{Scalar line integral} \sh{8L10} $\Ic f\,ds$: walk along $C$ and add up (value of $f$ where you stand) × (tiny
length of path). Two pictures: the area of a fence built along $C$ whose height at each point is $f$ (negative
where $f<0$), or the mass of a wire bent into the shape of $C$ with density $f$. \when the integral ends in $ds$;
``mass of a wire''.
```

What made a passage read naturally:

- Sentences with verbs, where the old text chained three "=" signs.
- One picture per concept, from ordinary life: seesaw (moment), fingertip (center of mass), wind map (vector field), height map and uphill arrows (potential and gradient), fence and wire (scalar line integral), net in a stream (flux, both kinds), hill and trail (path independence), paddle wheel (curl), latitude and longitude (parametrized surface), soap film on a wire loop (Stokes), the skin of a solid (Divergence Theorem).
- "Why you want it" for each theorem, as work saved: four line integrals become one double integral; six flux integrals become one triple integral.
- A link to what the reader already knows: a line integral is an ordinary integral along a curve; a surface integral is "L30 one dimension up"; Stokes is Green lifted into space; the Divergence Theorem is the 3D version of Green's flux form.
- "When:" lists what the problem will literally show: `ds`, `F · dr`, "work done by", "flux across", "any curve from A to B", `curl F · dS`.

Counts on the delivered variant: 51,367 characters (the 3.2 pt card: 44,851), 12,504 words against 11,275, 13 "When:" lines, and the same 58 topics and 120 worked examples.

### Fitting it

The first draft was 19 lines too long. What was cut, in this order, and nothing else: reasons for why a rule works (equal mixed partials behind the cross-partial property), cues that only repeated the topic's name ("When: the words 'moment of inertia'"), a second picture for one concept, and a closing warning in L33 that the new "When:" lines had made redundant. See "Prose on a full card" in [typesetting.md](typesetting.md).

### What the second reader found

No statement was mathematically wrong and every picture was safe for signs. It read 43 changed passages and passed 37. Four of the 13 "When:" cues, one new check and one phrase needed tighter wording:

| Card said | Problem | Fixed to |
|---|---|---|
| Green: "When: the curve is closed and flat (rectangle, triangle, circle, ...)" | A triangle in space is flat too. The card's own Stokes example, a triangle with 3D corners, matched the cue word for word, and Green's recipe gives 0 there where the answer is 45/2 | "When: C is closed, in the xy-plane (...)" |
| Divergence Theorem: "..., 'outward flux', any closed surface" | "Outward" alone is not a cue. Quiz 8 puts an outward normal on an open hemisphere (a Stokes problem), and on the card's open dome the theorem alone gives 16π against a true 20π | "any CLOSED surface (outward flux)" |
| Flux through a surface: "..., an 'oriented' surface" | No Lesson 34 question says "oriented". The Lesson 36 questions do: "outward-oriented surface of the solid E" | "... on an OPEN surface (closed: L36)" |
| Scalar line integral: "When: the integral ends in ds; 'mass of a wire'" | All three Lesson 30 integrals end in ds (`f ds`, `F · T ds`, `F · N ds`), and the quiz says "the line integral of f over the curve C" with no ds in sight | "When: 'line integral of f' (no F); ends in f ds" |
| Last checks: "a length or an area is never negative" | The new Lesson 30 text calls `∫ f ds` the area of a fence, "negative where f < 0", and its quiz answer is −72√10 | "arc length and surface area are never negative" |
| "the work of a conservative field needs no integration" | Finding `f` takes integration. What is saved is the parametrization | "needs no parametrization" |

It also pointed at something outside the rewrite: Lesson 28 asks for "the moment of inertia I_y about the x-axis" and its key is `I_y`. The variant now ends L28 with "A question may say 'I_y about the x-axis' (the lesson does): go by the symbol, I_y uses x²", paid for by trimming three of the new phrases in the same section. The 3.2 pt card does not have this line.

The lesson: a "When:" is a classifier. Test each cue against the problems it must NOT catch, on the card and in the quizzes, and not only against its own examples. Three of the four bad cues matched a problem from a later lesson.

## ECEN 350 final exam (2026-12-14): a circuits course

### What the user asked for

"Last one this semester!!" with three files (the instructor's `Final Exam Review.pptx` and two equation sheets as `.docx`) and "every learning homework for this class since october 24th". Mid-build: "most of the homework assignments should have solutions and shortcuts and whatnot in our learning webpages". No word on size or structure, so the 3.0 pt variant's structure was used: what it is, **When:**, **How:**, examples.

### The brief came from the instructor's review deck

Slide 5 of the deck: 27 multiple-choice questions on paper; material after the midterm, "which started with Bipolar Junction Transistors and includes the homework assignments and labs after the midterm along with the Power Supply Project"; a personal calculator; a 3 × 5 note card; both equation sheets "included at the end of the test"; and "If you understand how to do the HWs, along with lab concepts, you should do well on this test." That one slide settled the calculator question (numeric answers, no by-hand tricks), the scope (labs and project too, which the user had not named) and the tagging (two sheets to point at).

### Sources, and what each was good for

| Source | Use |
|---|---|
| Review deck (`.pptx`, 41 slides) | The brief. Five worked MOSFET examples, 18 "test" questions with answers, latch-up and ESD. Its slides 6 to 9 are the instructor's own screenshots of Equation Sheet 2: the only faithful view of that sheet |
| Equation Sheets 1 and 2 (`.docx`) | Tags. 11 and 7 pictures with a few typed lines between them: read the pictures |
| Ten homework assignments (PDF and `.docx`) | Every problem became an example. The files were the blank assignments: no answers in them |
| Twelve lesson pages (HTML, 800 KB each, AI-written, the user's "learning webpages") | Answer keys for the homework, the shortcuts, and the pictures the user had already learned from. One homework (BJT Calculations) existed only as its lesson page |
| Four lab reports and the project hand-out, with the user's own answers | Lab concepts. The user's discussion answers are in their words: the blink rate "components", why a 3.3 V pin cannot switch a 12 V high-side gate, the junction temperature with no current limit |

### Entry structure

Unchanged from the 3.0 pt variant, with three differences.

- **Examples carry their source**: `\exh` (Ex HW), `\exr` (Ex R, review slides), `\exl` (Ex Lab). The instructor said the homework and lab concepts predict the test, so the mark says how much weight an example deserves.
- **A formula sits beside its tag.** These formulas are short (`A_v = −r_c/(r'e + r_e)`), the exam is timed multiple choice, and flipping to the sheet costs more than the eight characters. The tag still tells where it is; the card adds what the sheet does not: the solved-backwards forms (`β = 2I_D/(V_GS − V_T)²`, `V_GS = V_T + √(2I_D/β)`, `R_DS(on) ≈ 1/[β(V_GS − V_T)]`).
- **Trends as shortcuts.** Multiple-choice questions ask "what happens if": a bigger load resistance raises the gain, removing the bypass capacitor collapses it, twice the tail current doubles a differential gain, 5 V to 3.3 V leaves 44% of the dynamic power.

Pictures came from the lesson pages the user had studied, one per concept: a crowd crossing a lobby past a coffee stand (base current), a doorbell button (a switch decides when, the supply provides how much), water hammer (flyback), weighing a squirming cat (swamping), a waterfall (MOSFET saturation), a siphon (weak logic level), a sink with a tap and a drain (CMOS). Reusing theirs beats inventing new ones.

Counts on the delivered card: 49,864 characters, 10,151 words, 65 topics, 66 marked examples (36 homework, 17 review, 11 lab), 17 "When:" cues, 14 ★, 16 ⚠, 37 sheet tags.

### Conventions, and what to do when sources disagree

The course's rules are on its sheets and in its homework wording: `V_BE = 0.7 V`, `I_C ≈ I_E`, `r'e = 25 mV/I_E`, "simplified analysis", plain β where the exact formula has β + 1, `0.66 V/R` for the current limit, MOSFETs by "Sah's equations". The lesson pages follow them, with one exception that mattered: the lesson drew BJT saturation at 0.2 V and called a homework answer of `V_CE = 0.22 V` "active (just barely)"; Equation Sheet 2 says saturation is `V_CE ≤ 0.3 V`. The sheet is attached to the test, so the card names the region by the sheet's 0.3 V, gives `V_out` as computed (0.220 V), prints what the answer becomes if a question fixes the saturation voltage, and names the 0.2 V rule beside the example. The hand-over message tells the user to check the graded homework: no instructor key for that assignment was among the sources.

### Source errors found

- Review slide 18 computes a MOSFET's power as 59.2 µW. It is 5.94 mW: the slide squared 2.375 mA where the current is 23.75 mA.
- The LED and relay homework says "White LED model" and "2N3904" in the part about the green LED and the 2N3906, and calls the relay figure Figure 5 (it is Figure 4). The lesson page had flagged these.
- The same MOSFET is "AOTFL296L" in MOSFET HW 3 and "AOTF296L" in the project parts list, with 45 °C/W at 25 °C in one and 62.5 °C/W at 50 °C in the other. Each example uses its own problem's numbers.
- Sheet 2 writes the thermal voltage and the MOSFET threshold with the same symbol, `V_T`. The card warns about it.
- Sheet 2's differential-amplifier drawing labels the tail current source `I_E`, beside `A_V = R_C/2r'e` and `r'e = V_T/I_E`. The homework wants half the tail in `r'e` (it asks for the tail, then one side, then `r'e`). The whole tail gives 321.7 where the answer is 160.8. The card warns about it.

### What the second readers found

Two readers worked in parallel on the frozen text, each with the homework pages as images, the sheet pictures, the review deck, the compiled PDF and a macro glossary, and without the author's notes or check script. Front (legend and sections 1 to 6): 37 examples re-derived, 18 tags, 11 review answers, 43 minutes. Back (sections 7 to 12): 25 examples (about 120 printed numbers), 18 tags, 31 minutes. **Neither found a wrong final answer**, and every homework hint range was met. What they did find:

| Kind | Card said | Fixed to |
|---|---|---|
| Rule, examples and shortcut disagree | Saturation: "`V_CE` stays at the saturation value". One example then printed the unpinned 0.220 V under the word SATURATION, the next pinned its output with 0.2 V, and a star tested against "what the load allows", which read as `V_CC/R` calls the first example active | Region by the sheet's 0.3 V; `V_out` is the computed value unless a question fixes `V_CE(sat)`; both pinned values printed; star: saturated when `βI_B ≥ (V_CC − 0.3 V)/R_2` |
| "When:" keyed on words | "the words driver, switch, turns on or saturates: use `β_min` and `V_CE = 0`", which also matches analysis problems where β is given | "you must CHOOSE the resistors so that a BJT switch surely saturates … Resistors and β GIVEN: Which region?" |
| "When:" keyed on the wrong quantity | "a switch that is ON, with a small `V_out` or `V_DS` given: the ohmic equation". A high-side switch has `V_out` near the supply | "only a small voltage ACROSS it (low side `V_DS = V_out`; high side `V_SD = V_DD − V_out`), less than the overdrive" |
| "When:" lost an order | "forward and reverse = active". The review offers both "Forward, Reverse" and "Reverse, Forward" | "BE first, then CB: forward, reverse = active" |
| The sheet's own picture misleads | `I_E = I_T/2` with no warning, while Sheet 2 labels the tail source `I_E` | ⚠ added: the whole tail would give 321.7 (50.1 dB), not 160.8 |
| Two recipes, no rule for choosing | `R_DS(on)` from the full ohmic equation in one example and from `1/[β(V_GS − V_T)]` in the next. The estimate (6.25 Ω) falls outside the homework's own range (6.3 to 6.6 Ω) | `V_DS` given: the full equation. Not given: the estimate, which reads a few percent low |
| Rounding rule without its exception | "resistor to the closest value" beside a window of 17.8k to 88k. The closest value to 88k is 91k, which breaks the limit | "a limit rounds INTO its window": any 5% value from 18k to 82k |
| Condition missing | Differential gain `R_C/(2r'e)` (the no-load case); CMOS widths (only for `µn/µp = 2`); rectifier peaks (2nd approximation only); mirror current from "the whole supply span" (the resistor must run rail to rail); follower `Z_in` (it was `Z_in(base)`) | Each carries its condition; the CMOS rule is given for any ratio and any number of inputs |
| Says more than the source | Latch-up: a pin above the supply or below ground "can turn Q1 on". The slide's Q1 turns on only for a pin above `V_DD` | "can trigger it: Q1 turns on, which turns Q2 on" |
| Which input does it | pnp switch: "off: 0.0 V; on: within 0.3 V of 5 V", two topics after "pin LOW = on". In the review's circuit 0 V in is OFF | The input source's position and "0 V in = OFF" added |
| Two numbers under one name | "amplifier 1: … 239" beside its answer, −232.6 | "amplifier 1 with `R_L` removed: 239 (232.6 with its 100k load)" |
| Ranges that contradict each other through the card's own formula | α "0.95 to 0.99" with β "50 to 400" | α 0.98 to 0.998 for β 50 to 400 |
| Sign | "`V_BC ≥ 0.4 V`, which is … `V_EC ≤ 0.3 V` for a pnp" | The npn and pnp conditions separated |
| Symbol differs from the tagged sheet | `T_J = T_A + Pθ_JA`. Sheet 1 prints `R_θJA` | `R_θJA` |
| Digits do not reproduce | `0.2/0.0644 = 3.10`; `19.64 V × 0.140 A = 2.76 W`; `(2.204 − 0.7)/680 = 2.212 mA`; `R_5 = 4.50 Ω`, "so the closest is 4.7 Ω" | 0.06444; 0.1404 A; 2.2038 V and 2.2115 mA; 4.501 Ω (4.3 Ω is 0.002 Ω farther) |
| Where a part connects | "the LED can light only when the input exceeds…". The LED string hangs from `V_filtered` | `V_filtered`, with the hand-out's 13 to 14 V window |
| Template | Column rules up to 1.2 pt left of their gaps, on the line ends | Fixed in the template (typesetting.md); `tools/rule_check.py` |

They also raised: a tag whose words were the homework's abbreviation and not the sheet's heading ("VDB", now "Voltage Divider Bias"); designators that differ between a figure and the sheet (R3 and R4 against `R_C` and `R_E`); and 20 things in the sources that the card did not carry, among them the instructor's own terms "linear region" and "circuit saturation", the hand-out's part designators, the stocked capacitor values and the percent-error formula. Most went in. The room came from Thevenin's theorem, the resistor color code and a list of typical values.

Not settled by any source: which saturation voltage the instructor's key uses for two homework problems, and whether the reference resistor's current counts the rectifier's diode drop (456 or 474 µA). Both are on the card and in the hand-over message.

The lesson for the next card is the one from Unit 3, again: the numbers were right, and the conditions, the cues and the edge cases were where the faults were.

### Checked against a practice quiz (2026-12-14, after hand-over)

The user then asked how much of an extra-credit review quiz the card covered: 10 multiple-choice questions, 18 points, circuits as pictures in a browser-printed PDF (render the pages; the text layer has only the wording). Nine questions had their method and a worked example on the card: base and collector currents and V_out of npn and pnp switches, the ohmic drain current of a low-side switch, a follower's r_e and Z_in(base), a swamped amplifier's I_E and gain. The tenth asked for the minimum output of an adjustable regulator (op-amp, n-channel pass transistor, a 500 Ω trim pot between the two divider resistors). The card had the divider formula but not where the pot goes.

Every wrong choice was a specific slip: no 0.7 V, the square law where the ohmic equation applies, r′e dropped, the unbypassed resistor ignored. One was a homework answer printed on the card (23 µA, from a different circuit), so the card's numbers are for method, not for matching. The report gave coverage per question and left the answers out, so the quiz could still serve as a dry run with the card.

The gap was closed with one ★ after the formula in section 5, "Pot in the divider: lowest V_out with all of it in R_bot, highest with all in R_top", paid for by five wording-only trims in the same section: "simply", "just", "drives … up or down" → "adjusts", "itself receives" → "gets", "(feedback R)/(grounded R)" → "feedback/grounded". Section 5 kept its 41 lines, and every word outside it is where it was (word boxes compared line by line). It took the trims to do it: section 5's last line was 69% full, but with the star alone TeX set 42 looser lines rather than 41 tight ones. Two sets of trims of the same length gave different results, so try each set (`tools/try_edits.py`).

