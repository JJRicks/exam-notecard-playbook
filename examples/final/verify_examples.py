"""Re-derive every worked example on the Math 215 final (Lessons 28-36) notecard with sympy.

Each check() line is one number or formula printed on the card. Run: python3 verify_examples.py
"""
import sympy as sp
from sympy import Rational as R, sqrt, pi, sin, cos, exp, log, integrate, diff, simplify, Matrix, symbols, E

x, y, z, t, u, v, r, th, ph, rho, w = symbols('x y z t u v r theta phi rho w', real=True)
ok = bad = 0


def check(name, got, want):
    global ok, bad
    try:
        good = simplify(sp.sympify(got) - sp.sympify(want)) == 0
    except Exception:
        good = (got == want)
    if not good and isinstance(got, (list, tuple, sp.Matrix)):
        good = all(simplify(a - b) == 0 for a, b in zip(list(got), list(want)))
    if good:
        ok += 1
    else:
        bad += 1
        print(f'BAD  {name}: got {got}, card says {want}')


def vcheck(name, got, want):
    global ok, bad
    got, want = list(got), list(want)
    if len(got) == len(want) and all(simplify(sp.sympify(a) - sp.sympify(b)) == 0 for a, b in zip(got, want)):
        ok += 1
    else:
        bad += 1
        print(f'BAD  {name}: got {got}, card says {want}')


def grad(f, vs):
    return [diff(f, s) for s in vs]


def div(F, vs=(x, y, z)):
    return sum(diff(sp.sympify(c), s) for c, s in zip(F, vs))


def curl(F):
    P, Q, Rr = [sp.sympify(c) for c in F]
    return [diff(Rr, y) - diff(Q, z), diff(P, z) - diff(Rr, x), diff(Q, x) - diff(P, y)]


def curl2(F):
    return diff(sp.sympify(F[1]), x) - diff(sp.sympify(F[0]), y)


def dbl(f, xl, yl):
    return integrate(integrate(f, (y, *yl)), (x, *xl))


def trp(f, xl, yl, zl):
    return integrate(integrate(integrate(f, (x, *xl)), (y, *yl)), (z, *zl))


def line_scalar(f, rr, a, b):
    f = sp.sympify(f); rr = [sp.sympify(c) for c in rr]
    sub = dict(zip((x, y, z), rr))
    speed = sqrt(sum(diff(c, t) ** 2 for c in rr))
    return integrate(simplify(f.subs(sub) * speed), (t, a, b))


def work(F, rr, a, b):
    F = [sp.sympify(c) for c in F]; rr = [sp.sympify(c) for c in rr]
    sub = dict(zip((x, y, z), rr))
    return integrate(simplify(sum(c.subs(sub) * diff(q, t) for c, q in zip(F, rr))), (t, a, b))


def flux2(F, rr, a, b):
    F = [sp.sympify(c) for c in F]; rr = [sp.sympify(c) for c in rr]
    sub = {x: rr[0], y: rr[1]}
    n = [diff(rr[1], t), -diff(rr[0], t)]
    return integrate(simplify(F[0].subs(sub) * n[0] + F[1].subs(sub) * n[1]), (t, a, b))


def cross(a, b):
    return list(Matrix(a).cross(Matrix(b)))


def surf_normal(rr):
    rr = [sp.sympify(c) for c in rr]
    return cross([diff(c, u) for c in rr], [diff(c, v) for c in rr])


# ---------------- L28 ----------------
rho1 = 3 * y * sqrt(x)
check('L28 mass 3y sqrt x', dbl(rho1, (0, 2), (0, 3)), 18 * sqrt(2))
check('L28 My rho=y', dbl(x * y, (3, 4), (4, 5)), R(63, 4))
d = x * y ** 3
m = dbl(d, (0, 3), (0, 4)); My = dbl(x * d, (0, 3), (0, 4)); Mx = dbl(y * d, (0, 3), (0, 4))
check('L28 com m', m, 288); check('L28 com My', My, 576); check('L28 com Mx', Mx, R(4608, 5))
check('L28 com xbar', My / m, 2); check('L28 com ybar', Mx / m, R(16, 5))
check('Q7 Mx', dbl(y * 2 * x ** 3 * y ** 3, (0, 4), (0, 2)), R(4096, 5))
check('Q7 Mx pieces', 2 * integrate(x ** 3, (x, 0, 4)) * integrate(y ** 4, (y, 0, 2)), 2 * 64 * R(32, 5))
check('L28 Ix', dbl(y ** 2 * x ** 2 * y ** 2, (0, 2), (0, 2)), R(256, 15))
check('L28 practice Iy', dbl(x ** 2 * rho1, (0, 6), (0, 2)), 2592 * sqrt(6) / 7)
check('L28 6^(7/2)', sp.Integer(6) ** R(7, 2), 216 * sqrt(6))
# polar moment for the Ix example (extra)
check('L28 I0 extra', dbl((x ** 2 + y ** 2) * x ** 2 * y ** 2, (0, 2), (0, 2)), R(512, 15))
# 3D
d3 = 4 * x + 6 * y + 5 * z
B = ((0, 3), (0, 6), (0, 6))
m3 = trp(d3, *B)
check('L28 3D m', m3, 4212)
check('L28 3D x^2', trp(x ** 2, *B), 324); check('L28 3D xy', trp(x * y, *B), 486); check('L28 3D xz', trp(x * z, *B), 486)
check('L28 3D Myz', trp(x * d3, *B), 6642)
vcheck('L28 3D com', [trp(x * d3, *B) / m3, trp(y * d3, *B) / m3, trp(z * d3, *B) / m3], [R(41, 26), R(45, 13), R(44, 13)])
check('L28 3D shortcut x', R(3, 2) + 4 * 9 / (12 * sp.Integer(39)), R(41, 26))
check('L28 3D shortcut y', 3 + 6 * 36 / (12 * sp.Integer(39)), R(45, 13))
check('L28 3D shortcut z', 3 + 5 * 36 / (12 * sp.Integer(39)), R(44, 13))
d3b = x + 6 * y + 4 * z
B2 = ((0, 5), (0, 3), (0, 4))
m3b = trp(d3b, *B2)
check('L28 pr2 m', m3b, 1170)
vcheck('L28 pr2 com', [trp(x * d3b, *B2) / m3b, trp(y * d3b, *B2) / m3b, trp(z * d3b, *B2) / m3b], [R(305, 117), R(45, 26), R(266, 117)])
check('L28 pr2 shortcut x', R(5, 2) + 25 / (12 * R(39, 2)), R(305, 117))
check('L28 pr2 shortcut y', R(3, 2) + 6 * 9 / (12 * R(39, 2)), R(45, 26))
check('L28 pr2 shortcut z', 2 + 4 * 16 / (12 * R(39, 2)), R(266, 117))
# power-density shortcut, general
a, b, p, q, k = symbols('a b p q k', positive=True)
dd = k * x ** p * y ** q
mm = integrate(integrate(dd, (y, 0, b)), (x, 0, a))
check('power density xbar', simplify(integrate(integrate(x * dd, (y, 0, b)), (x, 0, a)) / mm), a * (p + 1) / (p + 2))
check('power density ybar', simplify(integrate(integrate(y * dd, (y, 0, b)), (x, 0, a)) / mm), b * (q + 1) / (q + 2))
check('power density m', simplify(mm), k * a ** (p + 1) * b ** (q + 1) / ((p + 1) * (q + 1)))
check('power density ex xbar', 3 * R(2, 3), 2); check('power density ex ybar', 4 * R(4, 5), R(16, 5))
# triangle lamina (star): vertices (0,0),(3,0),(0,3), rho = xy
tri = lambda f: integrate(integrate(f, (y, 0, 3 - x)), (x, 0, 3))
check('tri m', tri(x * y), R(27, 8)); check('tri My', tri(x * x * y), R(81, 20))
check('tri xbar', tri(x * x * y) / tri(x * y), R(6, 5)); check('tri ybar', tri(y * x * y) / tri(x * y), R(6, 5))
# inertia of the 3D box (extra check of formulas only)

# ---------------- L29 ----------------
F = [4 * x / y, (-5 * x - 4 * y) / (x - 2 * y)]
vcheck('L29 eval', [c.subs({x: 1, y: -2}) for c in F], [-2, R(3, 5)])
vcheck('L29 grad1', grad(5 * x ** 4 * y ** 3 + x * y ** 4, (x, y)), [20 * x ** 3 * y ** 3 + y ** 4, 15 * x ** 4 * y ** 2 + 4 * x * y ** 3])
vcheck('L29 grad2', grad(3 * cos(x) * sin(y), (x, y)), [-3 * sin(x) * sin(y), 3 * cos(x) * cos(y)])
vcheck('Q7 grad a', grad(x ** 2 * y ** 5 + x * y ** 3, (x, y)), [2 * x * y ** 5 + y ** 3, 5 * x ** 2 * y ** 4 + 3 * x * y ** 2])
vcheck('Q7 grad b', grad(7 * y ** 4 * exp(5 * x * z), (x, y, z)), [35 * y ** 4 * z * exp(5 * x * z), 28 * y ** 3 * exp(5 * x * z), 35 * x * y ** 4 * exp(5 * x * z)])
vcheck('L29 pr grad', grad(-8 * y ** 3 * exp(-5 * x * z), (x, y, z)), [40 * y ** 3 * z * exp(-5 * x * z), -24 * y ** 2 * exp(-5 * x * z), 40 * x * y ** 3 * exp(-5 * x * z)])
vcheck('L29 potential check', grad(x ** 2 * y * z - sin(x * y), (x, y, z)), [2 * x * y * z - y * cos(x * y), x ** 2 * z - x * cos(x * y), x ** 2 * y])
check('L29 cp1 Py', diff(3 * x ** 4 * y ** 5, y), 15 * x ** 4 * y ** 4); check('L29 cp1 Qx', diff(3 * x ** 5 * y ** 4, x), 15 * x ** 4 * y ** 4)
check('L29 cp2 Py', diff(x ** 3 * cos(y), y), -x ** 3 * sin(y)); check('L29 cp2 Qx', diff(3 * y * cos(x), x), -3 * y * sin(x))
check('Q7 cp', diff(x * y ** 2, y) - diff(x ** 2 * y, x), 0)
check('L29 pr2 Py', diff(4 * x * y, y), 4 * x); check('L29 pr2 Qx', diff(sp.Integer(4), x), 0)
vcheck('L29 pr3 curl', curl([3 * z, 3 * y ** 2, 3 * x]), [0, 0, 0])
check('L29 unit no', simplify(sqrt(y ** 2 + 16 * x ** 2) - 1) == 0, False)
check('L29 unit yes', simplify((y / sqrt(x ** 2 + y ** 2)) ** 2 + (x / sqrt(x ** 2 + y ** 2)) ** 2), 1)

# ---------------- L30 ----------------
check('Q7 scalar', line_scalar(3 * x - 9, [t, 3 * t - 9, 0], -4, 2), -72 * sqrt(10))
check('Q7 scalar endpoint avg', (R(-21 - 3, 2)) * 6 * sqrt(10), -72 * sqrt(10))
check('L30 scalar1', line_scalar(-3 * x - 10, [t, -3 * t - 10, 0], 2, 4), -38 * sqrt(10))
check('L30 scalar1 endpoint avg', R(-16 - 22, 2) * 2 * sqrt(10), -38 * sqrt(10))
val = line_scalar(4 * x * cos(y), [sin(t), t, 0], pi / 6, pi / 3)
check('L30 scalar2', val, (7 * sqrt(7) - 5 * sqrt(5)) / 6)
check('L30 scalar2 usub', R(4, 3) * (R(7, 4) ** R(3, 2) - R(5, 4) ** R(3, 2)), (7 * sqrt(7) - 5 * sqrt(5)) / 6)
check('Q7 arc', line_scalar(sp.Integer(1), [2 * t ** 2 - 8, 6 * t ** 2 - 6, 5], 1, 2), 6 * sqrt(10))
check('Q7 arc endpoints', sqrt((0 - (-6)) ** 2 + (18 - 0) ** 2), 6 * sqrt(10))
check('L30 arc', line_scalar(sp.Integer(1), [R(5, 2) * t ** 2 - 4, 2 * t ** 2 - 10, 5], 0, 6), 18 * sqrt(41))
check('L30 arc endpoints', sqrt(90 ** 2 + 72 ** 2), 18 * sqrt(41))
check('Q7 work', work([x ** 3, -3 * y, 0], [t, t ** 3, 0], 1, 3), -1072)
fq = x ** 4 / 4 - 3 * y ** 2 / 2
check('Q7 work by potential', fq.subs({x: 3, y: 27}) - fq.subs({x: 1, y: 1}), -1072)
check('Q7 work pieces', (R(81, 4) - R(2187, 2)) - (R(1, 4) - R(3, 2)), -1072)
check('L30 work1', work([-3 * x ** 2, y, 0], [t, t ** 2, 0], 0, 1), R(-1, 2))
rr = [2 * t ** 2, -5 * t ** 2, 0]
Fr = [x / (x ** 2 + y ** 2) ** R(3, 2), y / (x ** 2 + y ** 2) ** R(3, 2), 0]
tt = symbols('tt', positive=True)
integrand = simplify(sum(sp.sympify(c).subs({x: 2 * tt ** 2, y: -5 * tt ** 2}) * diff(sp.sympify(q).subs(t, tt), tt) for c, q in zip(Fr, rr)))
check('L30 work2 integrand', integrand, 2 / (sqrt(29) * tt ** 3))
check('L30 work2', integrate(integrand, (tt, 1, 2)), 3 / (4 * sqrt(29)))
check('L30 work2 rationalized', 3 / (4 * sqrt(29)), 3 * sqrt(29) / 116)
check('L30 expanded', work([z, x, y], [t ** 2, sqrt(t), t], 1, 4), R(793, 15))
check('L30 practice1 (key says 9)', work([-24 * x ** 2 * y * z, -5 * z, -8 * x * y], [t, t ** 2, t ** 3], 0, 1), -9)
check('Q7 flux', flux2([-3 * y, -5 * x], [t, t ** 2], 0, 3), -99)
check('L30 practice2 flux', flux2([-5 * y, 2 * x], [t, t ** 2], 0, 2), -44)
check('L30 flux circle', flux2([-x, -y], [-3 * cos(t), -3 * sin(t)], 0, 2 * pi), -18 * pi)
check('L30 circulation', work([2 * y, -2 * x, 0], [cos(t), sin(t), 0], 0, 2 * pi), -4 * pi)
check('L30 practice3', work([-y, x, 0], [cos(t), sin(t), 0], 0, 2 * pi), 2 * pi)

# ---------------- L31 ----------------
f1 = x ** 2 * log(y) + y * z ** 2
vcheck('L31 ftli grad', grad(f1, (x, y, z)), [2 * x * log(y), x ** 2 / y + z ** 2, 2 * y * z])
check('L31 ftli', f1.subs({x: E ** 2, y: E, z: E}) - f1.subs({x: 1, y: 1, z: 1}), E ** 4 + E ** 3 - 1)
f2 = -5 / (x * y ** 2)
vcheck('Q7 ftli grad', grad(f2, (x, y)), [5 / (x ** 2 * y ** 2), 10 / (x * y ** 3)])
check('Q7 ftli', f2.subs({x: -3, y: 1}) - f2.subs({x: -5, y: 3}), R(14, 9))
f3 = 3 * x ** 2 * y / z
vcheck('L31 7.1 grad', grad(f3, (x, y, z)), [6 * x * y / z, 3 * x ** 2 / z, -3 * x ** 2 * y / z ** 2])
check('L31 7.1', f3.subs({x: 1, y: -2, z: 2}) - f3.subs({x: -2, y: -2, z: 1}), 21)
vcheck('L31 pr3 grad', grad(4 * x ** 2 * y, (x, y)), [8 * x * y, 4 * x ** 2]); check('L31 pr3', 4, 4)
vcheck('L31 pot 2D', grad(x ** 2 * y ** 3 + sin(y), (x, y)), [2 * x * y ** 3, 3 * x ** 2 * y ** 2 + cos(y)])
vcheck('L31 pot 3D', grad(x ** 2 * y + y ** 2 * z ** 3 + z ** 2, (x, y, z)), [2 * x * y, x ** 2 + 2 * y * z ** 3, 3 * y ** 2 * z ** 2 + 2 * z])
vcheck('Q7 pot', grad(-7 * x * y + 6 / z, (x, y, z)), [-7 * y, -7 * x, -6 / z ** 2])
vcheck('L31 pr1 pot', grad(7 * exp(x * y ** 4), (x, y)), [7 * y ** 4 * exp(x * y ** 4), 28 * x * y ** 3 * exp(x * y ** 4)])
vcheck('Gold pot', grad(x ** 2 * y + 3 * x * z + y ** 2 * z + 4 * z ** 2, (x, y, z)), [2 * x * y + 3 * z, x ** 2 + 2 * y * z, 3 * x + y ** 2 + 8 * z])
check('L31 test1 Py', diff(-17 * x ** 7 * y ** 9 / 9, y), -17 * x ** 7 * y ** 8)
check('L31 test1 Qx', diff(-5 * x ** 8 * y ** 8 / 2, x), -20 * x ** 7 * y ** 8)
G = [-6 * y ** 3 * z ** 5, -18 * x * y ** 2 * z ** 5, -30 * x * y ** 3 * z ** 4]
vcheck('L31 test2 curl', curl(G), [0, 0, 0]); vcheck('L31 test2 f', grad(-6 * x * y ** 3 * z ** 5, (x, y, z)), G)
check('L31 test2 Py', diff(G[0], y), -18 * y ** 2 * z ** 5); check('L31 test2 Pz', diff(G[0], z), -30 * y ** 3 * z ** 4); check('L31 test2 Qz', diff(G[1], z), -90 * x * y ** 2 * z ** 4)
G = [4 * x ** 3 * y ** 3 * z ** 7, 3 * x ** 4 * y ** 2 * z ** 7, 7 * x ** 4 * y ** 3 * z ** 6]
vcheck('Q7 test curl', curl(G), [0, 0, 0]); vcheck('Q7 test f', grad(x ** 4 * y ** 3 * z ** 7, (x, y, z)), G)
check('Q7 test Py', diff(G[0], y), 12 * x ** 3 * y ** 2 * z ** 7); check('Q7 test Pz', diff(G[0], z), 28 * x ** 3 * y ** 3 * z ** 6); check('Q7 test Qz', diff(G[1], z), 21 * x ** 4 * y ** 2 * z ** 6)
G = [-48 * x ** 5 * y ** 4 * z ** 3, -32 * x ** 6 * y ** 3 * z ** 3, -24 * x ** 6 * y ** 4 * z ** 2]
vcheck('L31 pr2 f', grad(-8 * x ** 6 * y ** 4 * z ** 3, (x, y, z)), G)
# hole trap
H = [-y / (x ** 2 + y ** 2), x / (x ** 2 + y ** 2), 0]
check('hole trap curl', simplify(curl2(H)), 0); check('hole trap loop', work(H, [cos(t), sin(t), 0], 0, 2 * pi), 2 * pi)
# union shortcut on the L31 3D example
check('union pieces P', integrate(2 * x * y, x), x ** 2 * y)
check('union pieces Q', integrate(x ** 2 + 2 * y * z ** 3, y), x ** 2 * y + y ** 2 * z ** 3)
check('union pieces R', integrate(3 * y ** 2 * z ** 2 + 2 * z, z), y ** 2 * z ** 3 + z ** 2)

# ---------------- L32 ----------------
P, Q = 2 * x * y ** 2 - 3 * x + 8 * y - 4, -x * y + 2
check('Q8 green integrand', sp.expand(diff(Q, x) - diff(P, y)), -4 * x * y - y - 8)
check('Q8 green', dbl(diff(Q, x) - diff(P, y), (1, 2), (-1, 0)), R(-9, 2))
check('Q8 green inner', integrate(-4 * x * y - y - 8, (y, -1, 0)), 2 * x - R(15, 2))
check('Q8 green midpoint', (-4 * x * y - y - 8).subs({x: R(3, 2), y: R(-1, 2)}) * 1, R(-9, 2))
P, Q = x ** 2 * y, y - 3
check('L32 circ1', dbl(diff(Q, x) - diff(P, y), (1, 4), (1, 5)), -84)
P, Q = 5 * x - 5 * y - 9, -2 * x - y ** 2 + y - 1
check('L32 circ2 integrand', diff(Q, x) - diff(P, y), 3); check('L32 circ2', -3 * pi, -3 * pi)
P, Q = sqrt(-3 * x ** 3 + 9), -8 * x * y
check('L32 pr1', integrate(integrate(diff(Q, x) - diff(P, y), (y, 0, 3 * x)), (x, 0, 1)), -12)
check('L32 pr1 centroid', -8 * 1 * R(3, 2), -12)
P, Q = 9 * x + 2 * y - 6, -3 * x ** 2 - 8 * x - 2 * y - 4
check('Q8 flux div', diff(P, x) + diff(Q, y), 7); check('Q8 flux', -7 * 25 * pi, -175 * pi)
P, Q = -9 * x + y ** 3, -6 * x ** 3 + y
check('L32 flux1 div', diff(P, x) + diff(Q, y), -8); check('L32 flux1', -(dbl(diff(P, x) + diff(Q, y), (-2, -1), (-5, -1))), 32)
P, Q = 9 * x ** 2 - x - 4 * y - 4, 8 * x ** 2 + 8 * x + 4 * y + 6
check('L32 flux2 div', diff(P, x) + diff(Q, y), 18 * x + 3)
check('L32 flux2', -integrate(integrate(18 * x + 3, (y, 0, 7 - 7 * x / 8)), (x, 0, 8)), -1428)
check('L32 flux2 centroid', (18 * R(8, 3) + 3) * 28, 1428)
P, Q = -3 * x - 9 * y ** 3 + 3 * y ** 2 + 3, 3 * x ** 3 - 5 * y - 4
check('L32 pr2 div', diff(P, x) + diff(Q, y), -8); check('L32 pr2', -8 * 9 * pi, -72 * pi)
# star: non-constant on a disk
check('green disk star', integrate(integrate(3 * r ** 2 * r, (r, 0, 2)), (th, 0, 2 * pi)), 24 * pi)

# ---------------- L33 ----------------
check('Q8 div a', div([-9 * x + 4 * y, 4 * x + 6 * y], (x, y)), -3)
check('L33 div1', div([-x + y, -8 * x - y], (x, y)), -2)
dv = div([6 * sin(8 * x), 5 * cos(2 * y)], (x, y))
check('Q8 div b formula', dv, 48 * cos(8 * x) - 10 * sin(2 * y)); check('Q8 div b', dv.subs({x: 3 * pi / 4, y: 0}), 48)
dv = div([-cos(6 * x), sin(6 * y)], (x, y))
check('L33 div2 formula', dv, 6 * sin(6 * x) + 6 * cos(6 * y)); check('L33 div2', dv.subs({x: 2 * pi, y: pi / 2}), -6)
dv = div([8 * exp(x ** 2 * y ** 2), 6 * exp(x * z), -4 * exp(y * z)])
check('L33 div3 formula', dv, 16 * x * y ** 2 * exp(x ** 2 * y ** 2) - 4 * y * exp(y * z))
check('L33 div3', dv.subs({x: -1, y: -1, z: -2}), -16 * E + 4 * E ** 2)
dv = div([7 * x ** 3 * y ** 3 * z ** 3, -8 * x * z ** 3, -2 * x * y ** 3 * z])
check('L33 pr1 formula', dv, 21 * x ** 2 * y ** 3 * z ** 3 - 2 * x * y ** 3); check('L33 pr1', dv.subs({x: 3, y: -2, z: 1}), -1464)
check('L33 mag1', div([2 * x, y, 2 * z]), 5); check('L33 mag2', div([4 * y + 2 * z, 3 * x - 4 * y + 4 * z, x + y + 4 * z]), 0)
check('L33 sf1', div([3 * x ** 3 * y ** 2, -3 * x ** 2 * y ** 3], (x, y)), 0)
check('L33 sf2', div([cos(8 * x) + 8 * x * sin(2 * y), 8 * y * sin(4 * x) + cos(8 * y)], (x, y)), -8 * sin(8 * x) + 8 * sin(2 * y) + 8 * sin(4 * x) - 8 * sin(8 * y))
dv = div([-4 * x, -6 * x * y], (x, y)); check('L33 flow formula', dv, -4 - 6 * x); check('L33 flow', dv.subs({x: 1, y: -2}), -10)
dv = div([-2 * x ** 2 + 2 * x * y - x, -4 * x * y + 3 * y ** 2 + 9 * y], (x, y)); check('L33 pr2 div', sp.expand(dv), -8 * x + 8 * y + 8)
check('L33 pr2 line', sp.solve(dv, y)[0], x - 1)
check('Q8 curl formula', curl2([9 * x ** 2 * y ** 3, 5 * x * y]), 5 * y - 27 * x ** 2 * y ** 2)
check('Q8 curl', curl2([9 * x ** 2 * y ** 3, 5 * x * y]).subs({x: -1, y: -3}), -258)
check('L33 curl 2D', curl2([6 * y ** 2, 7 * x * y ** 2]), 7 * y ** 2 - 12 * y)
vcheck('L33 pr3 curl', curl([z ** 3, 9 * x * y ** 2, 2 * x ** 2 * z ** 3]), [0, 3 * z ** 2 - 4 * x * z ** 3, 9 * y ** 2])
vcheck('Q8 Q10 curl', curl([4 * y * z, 4 * x * y, 4 * y]), [4, 4 * y, 4 * y - 4 * z])
check('L33 can be curl', div([sp.Integer(4), -3 * x ** 3 * z, -2 * y ** 3 - 4]), 0); check('Gold not a curl', div([8 * x, 4 * y, 5 * z]), 17)
check('L33 curl test', curl2([-6 * x + y, -6 * x - 8 * y]), -7); check('Q8 curl test', curl2([y ** 3, 4 * y]), -3 * y ** 2)

# ---------------- L34 ----------------
check('L34 plane param', (-10 * u + 14 * v + 2 * (9 + 5 * u - 7 * v)), 18)
check('L34 ell paraboloid', simplify((2 * u * cos(v)) ** 2 / 4 + (3 * u * sin(v)) ** 2 / 9), u ** 2)
check('L34 pr1 ell paraboloid', simplify((4 * u * cos(v)) ** 2 / 16 + (u * sin(v)) ** 2), u ** 2)
n = surf_normal([-5 * u - 8 * v, -8 * u + 4 * v, 4 * u - 5 * v]); vcheck('L34 area normal', n, [24, -57, -84])
check('L34 area norm', sum(c ** 2 for c in n), 10881); check('L34 area value', 2 * sqrt(10881), 6 * sqrt(1209))
n = surf_normal([-5 * u - 3 * v, -3 * u + 10 * v, 10 * u - 5 * v]); vcheck('L34 pr2 normal', n, [-85, -55, -59]); check('L34 pr2 norm', sum(c ** 2 for c in n), 13731)
rr = [2 * v, 2 * u ** 2 + v ** 2, 4]; n = surf_normal(rr); vcheck('Q8 scalar normal', n, [0, 0, -8 * u])
check('Q8 scalar', integrate(integrate((5 * rr[0] ** 2 + 3 * rr[2] ** 2) * 8 * u, (u, 0, 1)), (v, 0, 1)), R(656, 3))
rr = [u, 2 * u ** 2 + v ** 2, 5]; n = surf_normal(rr); vcheck('L34 scalar normal', n, [0, 0, 2 * v])
check('L34 scalar', integrate(integrate((2 * rr[0] + rr[2] ** 3) * 2 * v, (u, 0, 2)), (v, 0, 1)), 254)
rr = [2 * v * cos(u), 2 * v * sin(u), v ** 2]; n = [simplify(c) for c in surf_normal(rr)]
vcheck('L34 pr3 normal', n, [4 * v ** 2 * cos(u), 4 * v ** 2 * sin(u), -4 * v])
check('L34 pr3 norm^2', simplify(sum(c ** 2 for c in n)), sp.expand(16 * v ** 2 * (v ** 2 + 1)))
i1 = integrate(sin(u) ** 2, (u, 0, pi / 3)); i2 = integrate(v ** 3 * sqrt(v ** 2 + 1), (v, 0, 1))
check('L34 pr3 sin^2', i1, pi / 6 - sqrt(3) / 8); check('L34 pr3 radial', i2, 2 * (sqrt(2) + 1) / 15)
check('L34 pr3 value', round(float(80 * i1 * i2), 2), 7.91)
check('Gold scalar', simplify(48 * (pi / 4) * integrate(v ** 3 * sqrt(v ** 2 + 1), (v, 0, 3))), 200 * pi * sqrt(10) + 8 * pi / 5)
check('Gold easy scalar', integrate(integrate(u + 15, (u, 0, 2)), (v, 0, 1)), 32)
rr = [4 * cos(u) - 16, 4 * sin(u) - 4, v]; n = surf_normal(rr); vcheck('Q8 flux normal', n, [4 * cos(u), 4 * sin(u), 0])
Fv = [z, 3 * z ** 2, 2 * x * y ** 2]; sub = dict(zip((x, y, z), rr))
dot = sp.expand(sum(sp.sympify(c).subs(sub) * q for c, q in zip(Fv, n))); check('Q8 flux dot', dot, 4 * v * cos(u) + 12 * v ** 2 * sin(u))
check('Q8 flux', integrate(integrate(dot, (u, 0, pi / 2)), (v, 3, 5)), 424)
rr = [3 * cos(u) - 3, 3 * sin(u) - 6, v]; n = surf_normal(rr); vcheck('L34 flux2 normal', n, [3 * cos(u), 3 * sin(u), 0])
Fv = [z ** 2, 2 * z, 2 * x ** 2 * y]; sub = dict(zip((x, y, z), rr))
dot = sp.expand(sum(sp.sympify(c).subs(sub) * q for c, q in zip(Fv, n))); check('L34 flux2 dot', dot, 3 * v ** 2 * cos(u) + 6 * v * sin(u))
check('L34 flux2', integrate(integrate(dot, (u, 0, pi / 2)), (v, 1, 4)), 108)
rr = [v, u, u * v]; n = surf_normal(rr); vcheck('L34 flux1 normal', n, [u, v, -1])
Fv = [-4 * y * z, 2 * x * y, -4 * x * y]; sub = dict(zip((x, y, z), rr))
dot = sp.expand(sum(sp.sympify(c).subs(sub) * q for c, q in zip(Fv, n))); check('L34 flux1 dot', dot, -4 * u ** 3 * v + 2 * u * v ** 2 + 4 * u * v)
check('L34 flux1 inner', integrate(dot, (u, 0, 2)), 4 * v ** 2 - 8 * v); check('L34 flux1', integrate(integrate(dot, (u, 0, 2)), (v, 0, 4)), R(64, 3))
# standard normals
Rr = symbols('Rr', positive=True)
vcheck('cyl normal', [simplify(c) for c in surf_normal([Rr * cos(u) + 3, Rr * sin(u) - 2, v])], [Rr * cos(u), Rr * sin(u), 0])
g = symbols('g', cls=sp.Function)
vcheck('graph normal', surf_normal([u, v, g(u, v)]), [-diff(g(u, v), u), -diff(g(u, v), v), 1])
sph = [Rr * sin(u) * cos(v), Rr * sin(u) * sin(v), Rr * cos(u)]   # u = phi, v = theta
vcheck('sphere normal', [simplify(c - Rr * sin(u) * s) for c, s in zip(surf_normal(sph), sph)], [0, 0, 0])
vcheck('cone normal', [simplify(c) for c in surf_normal([u * cos(v), u * sin(v), u])], [-u * cos(v), -u * sin(v), u])
vcheck('paraboloid normal', [simplify(c) for c in surf_normal([u * cos(v), u * sin(v), u ** 2])], [-2 * u ** 2 * cos(v), -2 * u ** 2 * sin(v), u])
check('sphere area', integrate(integrate(Rr ** 2 * sin(u), (u, 0, pi)), (v, 0, 2 * pi)), 4 * pi * Rr ** 2)
check('cone norm^2', simplify(2 * u ** 2), 2 * u ** 2)

# ---------------- L35 ----------------
Fv = [4 * y * z, 4 * x * y, 4 * y]; c = curl(Fv); zz = 2 - 2 * x - 2 * y
dot = sp.expand(sum(sp.sympify(a).subs(z, zz) * b for a, b in zip(c, [2, 2, 1]))); check('Q8 stokes integrand', dot, 8 * x + 20 * y)
check('Q8 stokes value', integrate(integrate(dot, (y, 0, 1 - x)), (x, 0, 1)), R(14, 3))
check('Q8 stokes centroid', R(1, 2) * (R(8, 3) + R(20, 3)), R(14, 3))
Fv = [3 * y ** 2, 3 * z, 3 * x * z]; c = curl(Fv); vcheck('L35 setup curl', c, [-3, -3 * z, -6 * y]); zz = 2 - 3 * x - 3 * y
dot = sp.expand(sum(sp.sympify(a).subs(z, zz) * b for a, b in zip(c, [3, 3, 1]))); check('L35 setup integrand', dot, 27 * x + 21 * y - 27)
check('L35 setup centroid', (27 * R(2, 9) + 21 * R(2, 9) - 27) * R(2, 9), R(-98, 27))
check('L35 setup value (extra)', integrate(integrate(dot, (y, 0, R(2, 3) - x)), (x, 0, R(2, 3))), R(-98, 27))
Fv = [2 - 2 * x, 2 * z + 2, -3 * y - 2]; c = curl(Fv); vcheck('L35 tri curl', c, [-5, 0, 0])
A, Bp, C = Matrix([0, 0, 1]), Matrix([0, -3, -2]), Matrix([3, 0, 4])
av = (Bp - A).cross(C - A) / 2; vcheck('L35 tri area vector', list(av), [R(-9, 2), R(-9, 2), R(9, 2)])
check('L35 tri', Matrix(c).dot(av), R(45, 2))
# direct line integral around A->B->C->A
tot = 0
for p0, p1 in ((A, Bp), (Bp, C), (C, A)):
    seg = list(p0 + t * (p1 - p0)); tot += work(Fv, seg, 0, 1)
check('L35 tri direct', tot, R(45, 2))
Fv = [-3 * z, x, 3 * y]; check('Q8 stokes hemi', work(Fv, [3 * cos(t), 3 * sin(t), 0], 0, 2 * pi), 9 * pi); check('Q8 flatten', curl(Fv)[2] * 9 * pi, 9 * pi)
Fv = [-y, y, -3 * z]; check('L35 hemi', work(Fv, [5 * cos(t), 5 * sin(t), 0], 0, 2 * pi), 25 * pi); check('L35 flatten', curl(Fv)[2] * 25 * pi, 25 * pi)
Fv = [-3 * z, 3 * x - 2 * z, -2 * x - 3 * y]
sub = {x: 2 * cos(t), y: 2 * sin(t), z: 0}
check('L35 paraboloid integrand', simplify(sum(sp.sympify(a).subs(sub) * b for a, b in zip(Fv, [-2 * sin(t), 2 * cos(t), 0]))), 12 * cos(t) ** 2)
check('L35 paraboloid', work(Fv, [2 * cos(t), 2 * sin(t), 0], 0, 2 * pi), 12 * pi); check('L35 paraboloid flatten', curl(Fv)[2] * 4 * pi, 12 * pi)
Fv = [sp.Integer(1), x, x]
sub = {x: 2 * cos(t), y: 2 * sin(t), z: -3}
check('L35 pr integrand', simplify(sum(sp.sympify(a).subs(sub) * b for a, b in zip(Fv, [-2 * sin(t), 2 * cos(t), 0])) - (-2 * sin(t) + 4 * cos(t) ** 2)), 0)
check('L35 pr', work(Fv, [2 * cos(t), 2 * sin(t), -3], 0, 2 * pi), 4 * pi); vcheck('L35 pr curl', curl(Fv), [0, -1, 1])

# ---------------- L36 ----------------
Fv = [-4 * y ** 2, 8 * x ** 2 * y ** 2 * z ** 2 + 10 * x ** 2 * y * z, 8 * y ** 2 - 4 * y * z ** 2]
check('L36 box setup div', sp.expand(div(Fv)), 16 * x ** 2 * y * z ** 2 + 10 * x ** 2 * z - 8 * y * z)
check('L36 box setup pieces', 512 + 320 - 72, 760)
check('L36 box setup value (extra)', trp(div(Fv), (0, 4), (0, 3), (0, 1)), 760)
Fv = [sp.Integer(0), -9 * x * y + 5 * y, -3 * x ** 2 * y ** 2 * z ** 2]
check('L36 box div', sp.expand(div(Fv)), -9 * x + 5 - 6 * x ** 2 * y ** 2 * z); check('L36 box', trp(div(Fv), (0, 2), (0, 3), (0, 6)), -2736)
check('L36 box pieces', -9 * 2 * 3 * 6 + 5 * 36 - 6 * R(8, 3) * 9 * 18, -2736)
check('Gold box midpoint', trp(12 * x + 7 * y + 16 * y * z, (0, 2), (0, 9), (0, 2)), 4158)
Fv = [9 * x * y ** 3, -4 * x ** 2 * z ** 2, 9 * x ** 2 * y * z]
check('L36 cyl setup div', sp.factor(div(Fv)), 9 * y * (x ** 2 + y ** 2))
check('L36 cyl setup value (extra)', integrate(integrate(integrate(9 * r ** 3 * sin(th) * r, (z, 0, r * cos(th) + 2)), (r, 0, 9)), (th, 0, 2 * pi)), 0)
Fv = [7 * x + cos(3 * y ** 2 * z ** 2), 6 * y + cos(2 * x ** 2 * z), 6 * z + cos(4 * x * y ** 3)]
check('L36 cyl div', div(Fv), 19); check('L36 cyl', 19 * pi * 81 * 8 / 2, 6156 * pi)
Fv = [9 * x + 7 * y + 4 * z + 5, 2 * x + 2 * y + 7 * z + 2, 8 * x + 2 * y + 3 * z + 1]
check('L36 sphere div', div(Fv), 14); check('L36 sphere', 14 * R(4, 3) * pi * 8, 448 * pi / 3)
Fv = [x + 2 * y + 8 * z + 7, 5 * x + 6 * y + 8 * z + 9, 6 * x + y + z + 1]
check('L36 pr1 div', div(Fv), 8)
check('L36 pr1 value', integrate(integrate(integrate(8 * rho ** 2 * sin(ph), (rho, 0, 7)), (ph, 0, pi)), (th, 0, 2 * pi)), 10976 * pi / 3)
Fv = [4 * x + y * z, 4 * y + sin(4 * x * z ** 3), 2 * x * y ** 2 - 5 * z]
check('L36 pr2 div', div(Fv), 3); check('L36 pr2', 3 * R(2, 3) * pi * 8, 16 * pi)
check('Gold const div', 13 * R(4, 3) * pi * 27, 468 * pi)
check('ball rho^2', integrate(integrate(integrate(rho ** 4 * sin(ph), (rho, 0, Rr)), (ph, 0, pi)), (th, 0, 2 * pi)), 4 * pi * Rr ** 5 / 5)
check('ball x^2', integrate(integrate(integrate((rho * sin(ph) * cos(th)) ** 2 * rho ** 2 * sin(ph), (rho, 0, Rr)), (ph, 0, pi)), (th, 0, 2 * pi)), 4 * pi * Rr ** 5 / 15)
check('cyl x^2+y^2', integrate(integrate(integrate(r ** 2 * r, (z, 0, 1)), (r, 0, Rr)), (th, 0, 2 * pi)), pi * Rr ** 4 / 2)

# ---------------- toolkit ----------------
for (lo, hi, s1, c1, sq, sc) in ((0, 2 * pi, 0, 0, pi, 0), (0, pi, 2, 0, pi / 2, 0), (0, pi / 2, 1, 1, pi / 4, R(1, 2))):
    check(f'trig sin {hi}', integrate(sin(t), (t, lo, hi)), s1); check(f'trig cos {hi}', integrate(cos(t), (t, lo, hi)), c1)
    check(f'trig sin^2 {hi}', integrate(sin(t) ** 2, (t, lo, hi)), sq); check(f'trig cos^2 {hi}', integrate(cos(t) ** 2, (t, lo, hi)), sq)
    check(f'trig sincos {hi}', integrate(sin(t) * cos(t), (t, lo, hi)), sc)
check('sin^3 0..pi', integrate(sin(t) ** 3, (t, 0, pi)), R(4, 3)); check('sin^3 0..pi/2', integrate(sin(t) ** 3, (t, 0, pi / 2)), R(2, 3))
check('cos^3 0..pi/2', integrate(cos(t) ** 3, (t, 0, pi / 2)), R(2, 3))
check('usub paraboloid antiderivative', simplify(diff((1 + v ** 2) ** R(5, 2) / 5 - (1 + v ** 2) ** R(3, 2) / 3, v) - v ** 3 * sqrt(1 + v ** 2)), 0)
check('usub r sqrt', integrate(r * sqrt(4 - r ** 2), (r, 0, 2)), R(8, 3))
check('usub sincos root', simplify(diff(-R(2, 3) * (1 + cos(t) ** 2) ** R(3, 2), t) - 2 * sin(t) * cos(t) * sqrt(1 + cos(t) ** 2)), 0)
check('power 3/2', integrate(t ** R(3, 2), (t, 1, 4)), R(62, 5)); check('power 1/2', integrate(sqrt(t), (t, 1, 4)), R(14, 3))
check('cross formula', Matrix([1, 2, 3]).cross(Matrix([4, 5, 6])).T.tolist()[0] == [2 * 6 - 3 * 5, 3 * 4 - 1 * 6, 1 * 5 - 2 * 4], True)
check('sqrt160', sqrt(160), 4 * sqrt(10)); check('triangle xy', integrate(integrate(x * y, (y, 0, 1 - x)), (x, 0, 1)), R(1, 24))
# triangle monomial formula a^(p+1) b^(q+1) p! q!/(p+q+2)!
check('tri monomial', integrate(integrate(x ** 2 * y, (y, 0, 3 - x)), (x, 0, 3)), 3 ** 3 * 3 ** 2 * 2 * 1 / sp.factorial(5))
check('linear inside', simplify(diff((2 * u + v) ** 4 / 2, u) - 4 * (2 * u + v) ** 3), 0)


# ---------------- extra variants added to fill the card ----------------
check('L28 Iy same plate', dbl(x ** 2 * x ** 2 * y ** 2, (0, 2), (0, 2)), R(256, 15))
check('L28 I0 same plate', R(256, 15) + R(256, 15), R(512, 15))
check('L28 separable xbar', dbl(x * y, (3, 4), (4, 5)) / dbl(y, (3, 4), (4, 5)), R(7, 2))
check('L28 separable ybar', dbl(y * y, (3, 4), (4, 5)) / dbl(y, (3, 4), (4, 5)), R(122, 27))
check('L28 separable ybar pieces', R(61, 3) / R(9, 2), R(122, 27))
mq = integrate(integrate(r ** 2 * r, (r, 0, 3)), (th, 0, pi / 2))
Mxq = integrate(integrate(r * sin(th) * r ** 2 * r, (r, 0, 3)), (th, 0, pi / 2))
Myq = integrate(integrate(r * cos(th) * r ** 2 * r, (r, 0, 3)), (th, 0, pi / 2))
check('L28 polar m', mq, 81 * pi / 8); check('L28 polar Mx', Mxq, R(243, 5)); check('L28 polar ybar', Mxq / mq, 24 / (5 * pi)); check('L28 polar xbar', Myq / mq, 24 / (5 * pi))
check('L30 helix', line_scalar(x ** 2 + y ** 2 + z, [cos(t), sin(t), t], 0, 2 * pi), sqrt(2) * (2 * pi + 2 * pi ** 2))
check('L30 segment work', work([-y, x, 0], [1 - t, 2 * t, 0], 0, 1), 2)
check('L32 between curves integrand', diff(3 * x * y, x) - diff(y ** 2, y), y)
check('L32 between curves', integrate(integrate(y, (y, x ** 2, x)), (x, 0, 1)), R(1, 15))
check('L32 area by green ellipse', work([-y / 2, x / 2, 0], [3 * cos(t), 2 * sin(t), 0], 0, 2 * pi), 6 * pi)
check('L33 radial div', div([x, y, z]), 3); vcheck('L33 radial curl', curl([x, y, z]), [0, 0, 0])
check('L33 rot div', div([-y, x, 0]), 0); vcheck('L33 rot curl', curl([-y, x, 0]), [0, 0, 2])
check('L34 paraboloid area', integrate(integrate(u * sqrt(4 * u ** 2 + 1), (u, 0, 2)), (v, 0, 2 * pi)), pi * (17 * sqrt(17) - 1) / 6)
check('L34 cone area', integrate(integrate(u * sqrt(2), (u, 0, 3)), (v, 0, 2 * pi)), 9 * sqrt(2) * pi)
check('L34 cyl scalar', integrate(integrate(4 * cos(u) ** 2 * v * 2, (u, 0, 2 * pi)), (v, 0, 3)), 36 * pi)
check('L34 graph flux', integrate(integrate((4 + r ** 2) * r, (r, 0, 2)), (th, 0, 2 * pi)), 24 * pi)
gg = 4 - x ** 2 - y ** 2
check('L34 graph flux integrand', sp.expand(-x * diff(gg, x) - y * diff(gg, y) + gg), 4 + x ** 2 + y ** 2)
check('L34 sphere radial flux', integrate(integrate(Rr * Rr ** 2 * sin(u), (u, 0, pi)), (v, 0, 2 * pi)), 4 * pi * Rr ** 3)
check('L34 sphere z^2', integrate(integrate((Rr * cos(u)) ** 2 * Rr ** 2 * sin(u), (u, 0, pi)), (v, 0, 2 * pi)), 4 * pi * Rr ** 4 / 3)
check('L36 cyl nonconstant div', div([x ** 3, y ** 3, z ** 2]), 3 * x ** 2 + 3 * y ** 2 + 2 * z)
check('L36 cyl nonconstant', integrate(integrate(integrate((3 * r ** 2 + 2 * z) * r, (z, 0, 3)), (r, 0, 2)), (th, 0, 2 * pi)), 108 * pi)
check('L36 cyl nonconstant inner', sp.expand(integrate((3 * r ** 2 + 2 * z) * r, (z, 0, 3))), 9 * r ** 3 + 9 * r)
check('L36 cube', trp(2 * x + 2 * y + 2 * z, (0, 1), (0, 1), (0, 1)), 3)
# open dome, close and subtract: F = <x, y, z+1>, radius 2
sphd = [2 * sin(u) * cos(v), 2 * sin(u) * sin(v), 2 * cos(u)]
nd = surf_normal(sphd)
Fd = [sphd[0], sphd[1], sphd[2] + 1]
check('L36 dome direct', integrate(integrate(simplify(sum(a * b for a, b in zip(Fd, nd))), (u, 0, pi / 2)), (v, 0, 2 * pi)), 20 * pi)
check('L36 dome by closing', 3 * R(2, 3) * pi * 8 - (-1 * pi * 4), 20 * pi)
check('radial collapse', integrate(integrate(integrate(rho ** 2 * rho ** 2 * sin(ph), (rho, 0, 2)), (ph, 0, pi)), (th, 0, 2 * pi)), 4 * pi * integrate(rho ** 4, (rho, 0, 2)))
check('parts x e^x', simplify(diff(x * exp(x) - exp(x), x) - x * exp(x)), 0)
check('parts x cos x', simplify(diff(x * sin(x) + cos(x), x) - x * cos(x)), 0)
check('parts x sin x', simplify(diff(-x * cos(x) + sin(x), x) - x * sin(x)), 0)
check('powers', [2 ** 5, 2 ** 6, 2 ** 7, 3 ** 4, 3 ** 5, 3 ** 6, 4 ** 4, 5 ** 4, 6 ** 3, 7 ** 3] == [32, 64, 128, 81, 243, 729, 256, 625, 216, 343], True)
check('Stokes ellipse', curl([-y, x, 0])[2] * pi * 3 * 2 / 2, 6 * pi)


# triangle with corners (0,0), (a,0), (0,b): monomial formula and its three listed cases
aa, bb = symbols('aa bb', positive=True)
trg = lambda f: integrate(integrate(f, (y, 0, bb - bb * x / aa)), (x, 0, aa))
check('tri formula 1', trg(1), aa * bb / 2); check('tri formula x', trg(x), aa ** 2 * bb / 6); check('tri formula xy', trg(x * y), aa ** 2 * bb ** 2 / 24)
check('tri formula x^2 y', trg(x ** 2 * y), aa ** 3 * bb ** 2 * 2 / sp.factorial(5))
check('odd over disk', integrate(integrate(r * sin(th) * r, (r, 0, 4)), (th, 0, 2 * pi)), 0)


# conditions added after the second reader's report
# Stokes orientation: bowl below its edge, outward normal points down: ccw line integral times -1
Fb = [-3 * z, x, 3 * y]
bowl = [3 * sin(u) * cos(v), 3 * sin(u) * sin(v), 3 * cos(u)]       # u = phi from pi/2 to pi, v = theta; t_u x t_v is outward
nb = surf_normal(bowl); cb = curl(Fb)
subb = dict(zip((x, y, z), bowl))
check('bowl outward curl flux', integrate(integrate(simplify(sum(sp.sympify(a).subs(subb) * b for a, b in zip(cb, nb))), (u, pi / 2, pi)), (v, 0, 2 * pi)), -9 * pi)
check('bowl ccw line integral', work(Fb, [3 * cos(t), 3 * sin(t), 0], 0, 2 * pi), 9 * pi)
# flatten: put the disk's height into Q_x - P_y first
Ff = [-y * z, x * z, 0]
check('flatten needs z', curl(Ff)[2], 2 * z)
check('flatten with z=-3', work(Ff, [2 * cos(t), 2 * sin(t), -3], 0, 2 * pi), (2 * (-3)) * pi * 4)
# the one-term guess can fail on a conservative field whose potential has a part without x
vcheck('one-term caveat field is conservative', curl([-7 * y, -7 * x, -6 / z ** 2]), [0, 0, 0])
check('one-term caveat guess misses', diff(-7 * x * y, z) == -6 / z ** 2, False)
# t^2 paths double back if t changes sign
check('t^2 path crossing 0', line_scalar(sp.Integer(1), [2 * t ** 2 - 8, 6 * t ** 2 - 6, 5], -1, 0) + line_scalar(sp.Integer(1), [2 * t ** 2 - 8, 6 * t ** 2 - 6, 5], 0, 2), 10 * sqrt(10))
# a product uv is not a flat piece
check('uv is not flat', surf_normal([v, u, u * v]) == [u, v, -1], True)
# a rectangle turned 45 degrees breaks the centre rule (why "sides parallel to the axes"): exact 1, centre value x area = 3/4
ss, tt2 = symbols('ss tt2')
rot = ((ss - tt2) / sqrt(2)) * ((ss + tt2) / sqrt(2))            # the integrand xy on the turned 2-by-1 rectangle
check('rotated rectangle exact', integrate(integrate(rot, (ss, 0, 2)), (tt2, 0, 1)), 1)
check('rotated rectangle centre rule', rot.subs({ss: 1, tt2: sp.Rational(1, 2)}) * 2, sp.Rational(3, 4))

print(f'{ok} OK, {bad} BAD')
