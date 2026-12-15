# Math 215 equation sheet map

Tag format: page, then `L` or `R` for the column, then the formula's position from the top. Check this against the current sheet before relying on it. Pages 4 to 6 were used on the Unit 2 card. The Unit 3 tags (the `6U` block and all of page 7) were used on the Unit 3 card and checked against the rendered sheet on 2026-11-16. The page 8 tags were used on the final-exam card and checked against the rendered sheet on 2026-12-08.

**The sheet changes.** The copy handed out for the final (`Math 215 Exam Allowed Equation Sheet-1.pdf`, created 2026-11-16) has the same pages 1 to 7 as the Exam 3 copy and a different page 8: the mass and moment formulas were added and the two `grad f` rows were dropped. Compare page by page before trusting this map:

```bash
for p in 1 2 3 4 5 6 7 8; do cmp -s <(pdftotext -f $p -l $p -layout old.pdf -) <(pdftotext -f $p -l $p -layout new.pdf -) || echo "page $p changed"; done
```

## Page 1: trig identities (cite by name)

Left: Pythagorean, even-odd, reciprocal, quotient, sum and difference. Right: double-angle, half-angle, power-reducing, product-to-sum.

## Page 2

Sum-to-product, law of sines, law of cosines, unit circle.

## Page 3: derivative | integral table

Sixteen rows below the header.

| Row | Derivative of | Integral of |
|---|---|---|
| 1 | k | k |
| 2 | xⁿ | xⁿ |
| 3 | ln\|x\| | 1/x |
| 4 | eˣ | eˣ |
| 5 | e^(bx) | e^(bx) |
| 6 | sin x | cos x |
| 7 | sin(bx) | cos(bx) |
| 8 | cos x | sin x |
| 9 | cos(bx) | sin(bx) |
| 10 | tan x | sec² x |
| 11 | csc x | csc x cot x |
| 12 | sec x | sec x tan x |
| 13 | cot x | csc² x |
| 14 | sin⁻¹ x | 1/√(1−x²) |
| 15 | tan⁻¹ x | 1/(1+x²) |
| 16 | sec⁻¹\|x\| | 1/(x√(x²−1)) |

Missing, so the toolkit covers them: product, quotient and chain rules, `aˣ`, `log`, `cos⁻¹`, `∫tan`, `∫cot`, `∫sec`, `∫csc`, `∫ln`, u-substitution, integration by parts.

Row tags, used from Unit 3 on: `3L7` is row 7's derivative cell and `3R7` its integral cell, so `∫cos(bx) dx` is `3R7`, `∫e^(bx) dx` is `3R5`, and `∫(1/x) dx` is `3R3`.

## Page 4: Unit 1

| Tag | Formula | Tag | Formula |
|---|---|---|---|
| 4L1 | dy/dx parametric | 4R1 | cos θ from dot product |
| 4L2 | d²y/dx² parametric | 4R2 | proj_u v |
| 4L3 | Parametric area | 4R3 | ‖proj_u v‖ |
| 4L4 | Parametric arc length | 4R4 | Work |
| 4L5 | cos θ = x/r, sin θ = y/r | 4R5 | ‖u × v‖ = ‖u‖‖v‖ sin θ |
| 4L6 | r² = x²+y², tan θ = y/x | 4R6 | Parallelogram area |
| 4L7 | Polar area | 4R7 | Triangle area |
| 4L8 | Polar arc length | 4R8 | Triple scalar product |
| 4L9 | Vector addition | 4R9 | Parallelepiped volume |
| 4L10 | Scalar multiple | 4R10 | Torque |
| 4L11 | Magnitude | 4R11 | Torque magnitude |
| 4L12 | Unit vector | 4R12 | Parametric line |
| 4L13 | Vector from length and angle | 4R13 | Vector line |
| 4L14 | Distance | 4R14 | Symmetric line |
| 4L15 | Sphere | 4R15 | Distance, point to line |
| 4L16 | Dot product, components | 4R16 | Plane |
| 4L17 | Dot product, geometric | 4R17 | Distance, point to plane |

## Page 5: Unit 2

`5top` is the cross-product determinant, above the Unit 2 heading. Centered conversion rows:

| Tag | Conversion |
|---|---|
| 5C1 | Rectangular to cylindrical |
| 5C2 | Cylindrical to rectangular |
| 5C3 | Rectangular to spherical |
| 5C4 | Spherical to rectangular |
| 5C5 | Spherical to cylindrical |
| 5C6 | Cylindrical to spherical |

| Tag | Formula | Tag | Formula |
|---|---|---|---|
| 5L1 | r(t), i j k form | 5R1 | d/dt [r × u] |
| 5L2 | r(t), component form | 5R2 | Chain rule |
| 5L3 | Limit | 5R3 | T(t) |
| 5L4 | r′(t) | 5R4 | κ = ‖dT/ds‖ |
| 5L5 | d/dt [c r] | 5R5 | κ = ‖T′‖/‖r′‖ |
| 5L6 | d/dt [r ± u] | 5R6 | κ = ‖r′ × r″‖/‖r′‖³ |
| 5L7 | d/dt [f u] | 5R7 | κ for y = f(x) |
| 5L8 | d/dt [r · u] | 5R8 | N(t) |

## Page 6: Unit 2, then the Unit 3 block

| Tag | Formula | Tag | Formula |
|---|---|---|---|
| 6L1 | B = T × N | 6R1 | a_N |
| 6L2 | v = r′ | 6R2 | a = a_T T + a_N N |
| 6L3 | a = v′ = r″ | 6R3 | Tangent plane |
| 6L4 | Speed = ds/dt | 6R4 | Linearization L(x, y) |
| 6L5 | a = v′T + v²κN | 6R5 | Total differential dz |
| 6L6 | a_T | | |

`6B` is the three projectile bullets. Their "position" is labeled `x(t)`, and the `x₀` in its j part is the launch height.

Full-width rows below the bullets:

| Tag | Formula |
|---|---|
| 6M1 | Indefinite ∫r dt |
| 6M2 | Definite ∫r dt |
| 6M3 | Arc length, 2D |
| 6M4 | Arc length, 3D |
| 6M5 | Arc-length function s(t) |

Tags for the Unit 3 block at the bottom of the page (`U` = under the "Unit 3 Equations" heading). The sheet writes `f` for the one-sided expression in the three implicit formulas:

| Tag | Formula | Tag | Formula |
|---|---|---|---|
| 6UL1 | dz/dt chain rule | 6UR1 | ∂z/∂x implicit |
| 6UL2 | ∂z/∂u chain rule | 6UR2 | ∂z/∂y implicit |
| 6UL3 | ∂z/∂v chain rule | 6UR3 | D_u f, angle form |
| 6UL4 | dy/dx implicit | 6UR4 | ∇f, two variables |
| | | 6UR5 | D_u f = ∇f · u |

## Page 7: Unit 3 continued

| Tag | Formula | Tag | Formula |
|---|---|---|---|
| 7L1 | ∇f, three variables | 7R1 | Area A(R) |
| 7L2 | D_u f, three variables | 7R2 | Average value, 2D |
| 7L3 | Critical point: f_x = f_y = 0 | 7R3 | Polar area |
| 7L4 | Second derivative test D | 7R4 | Average value, 3D |
| 7L5 | Lagrange: ∇f = λ∇g, g = 0 | 7R5 | Volume V(E) |

Full-width integral rows:

| Tag | Formula |
|---|---|
| 7M1 | Double integral over a rectangle |
| 7M2 | Type I region |
| 7M3 | Type II region |
| 7M4 | Polar, rectangular bounds |
| 7M5 | Polar, general region |
| 7M6 | Triple integral over a box |
| 7M7 | Triple integral, general region |
| 7M8 | Cylindrical, box |
| 7M9 | Cylindrical, general region |
| 7M10 | Spherical, box |
| 7M11 | Spherical, general region |

7M8 has `g(x, y, z)` on the left and `f(r, θ, z)` on the right. 7M6 uses `e` and `f` as the z-limits, so `f` is a number there. 7M10 runs θ from α to β, φ from γ to ψ, ρ from a to b. 7M11 is printed in the order dφ dρ dθ, with φ innermost between `u₁(ρ, θ)` and `u₂(ρ, θ)`. 7L5 is two lines: `∇f = λ∇g` and `g = 0`.

## Page 8: Unit 4 (sheet dated 2026-11-16)

Two columns under the heading "Unit 4 Equations". Count every row from the top of its column. The left column has three groups separated by gaps (mass and moments, cross-partials, line integrals); the count runs straight through them.

| Tag | Formula | Tag | Formula |
|---|---|---|---|
| 8L1 | Mass m = ∬ ρ dA | 8R1 | ∮ F · T ds = ∮ F · dr (circulation) |
| 8L2 | M_x = ∬ yρ (the sheet omits dA) | 8R2 | Fundamental theorem for line integrals |
| 8L3 | M_y = ∬ xρ dA | 8R3 | P_y = Q_x, P_z = R_x, Q_z = R_y |
| 8L4 | x̄ = M_y/m and ȳ = M_x/m (one row) | 8R4 | Green's theorem, circulation |
| 8L5 | I_x = ∬ y²ρ dA | 8R5 | Green's theorem, flux |
| 8L6 | I_y = ∬ x²ρ dA | 8R6 | div F, components |
| 8L7 | I_0 = I_x + I_y | 8R7 | div F = ∇ · F |
| 8L8 | ∂P/∂y = ∂Q/∂x (2D) | 8R8 | curl F, components |
| 8L9 | The three cross-partial equalities (3D) | 8R9 | curl F = ∇ × F |
| 8L10 | ∫ f ds | 8R10 | curl F = (Q_x − P_y)k, 2D |
| 8L11 | ∫ F · T ds = ∫ F(r(t)) · r′(t) dt = ∫ F · dr | 8R11 | div curl F = 0 |
| 8L12 | ∫ F · dr = ∫ P dx + Q dy + r dz | 8R12 | Surface area |
| 8L13 | ∫ F · N ds = ∫ F(r(t)) · n(t) dt | 8R13 | ∬ f dS |
| | | 8R14 | ∬ F · N dS |
| | | 8R15 | Stokes' theorem |
| | | 8R16 | Divergence theorem |

Misprints and gaps on this page, all stated on the final-exam card:

- 8L2 has no `dA`.
- 8L12 prints a lowercase `r` where `R` is meant.
- 8R14 has an unmatched opening bracket: `(F(r(u, v)) · (t_u × t_v) dA`.
- 8L13 uses `n(t)` without defining it. It is `⟨y′(t), −x′(t)⟩`, the normal to the right of travel.
- Not on the sheet at all: the 3D mass, moment and inertia formulas, the surface parametrizations, `t_u` and `t_v`, and `grad f` on this page (it is still at 6UR4 and 7L1).

The 2026-03-13 copy used for Exam 3 had a different page 8: `grad f` (two rows) at the top of the left column, no mass or moment formulas, and the right column starting with Green's theorem. Its tags are not valid for the newer sheet.
