"""Eines per a les solucions del banc de funcions elementals (1r Batx)."""
from fractions import Fraction as F

import sympy as sp
from sympy.calculus.util import continuous_domain

from mathml import interval_text, num, pretty

x = sp.Symbol("x", real=True)
R = sp.Rational


def E(s):
    """Text tipus python → expressió de sympy amb x real."""
    return sp.sympify(s, locals={"x": x, "sqrt": sp.sqrt, "log": lambda a: sp.log(a, 10), "ln": sp.log,
                                 "cbrt": lambda a: sp.real_root(a, 3), "Abs": sp.Abs})


def M(result, steps, part=None):
    steps = list(steps)
    if not steps or steps[-1] != result:
        steps.append(result)
    d = {"result": result, "steps": steps}
    if part:
        d["part"] = part
    return d


def L(*parts):
    """Assigna lletres a, b, c… a una llista de solucions."""
    out = []
    for k, p in enumerate(parts):
        p = dict(p)
        p.setdefault("part", "abcdefghijklmn"[k])
        out.append(p)
    return out


def P(v):
    """Punt (a, b) amb nombres de pissarra."""
    return f"({num(v[0])}, {num(v[1])})"


def domain(expr, conditions):
    """Domini calculat amb sympy; conditions = línies del raonament."""
    d = continuous_domain(E(expr), x, sp.S.Reals)
    return M(f"Dom = {interval_text(d)}", list(conditions) + [f"Dom = {interval_text(d)}"])


def parabola(expr, interval=None, part=None):
    f = sp.expand(E(expr))
    a, b, c = [sp.nsimplify(v) for v in sp.Poly(f, x).all_coeffs()]
    xv = -b / (2 * a)
    yv = f.subs(x, xv)
    steps = [f"y = {pretty(f)}", f"Vèrtex: x = −b/(2a) = {num(xv)};  y = {num(yv)}  →  V = {P((xv, yv))}",
             f"Obertura: cap {'amunt' if a > 0 else 'avall'} (a = {num(a)})", f"Tall amb l’eix Y: (0, {num(c)})"]
    roots = sorted(sp.solve(sp.Eq(f, 0), x), key=lambda r: float(r))
    real = [r for r in roots if r.is_real]
    if real:
        steps.append("Talls amb l’eix X: " + ", ".join(f"({num(r) if r.is_Rational else pretty(r)}, 0)" for r in real))
    else:
        steps.append("No talla l’eix X.")
    pts = [xv - 2, xv - 1, xv + 1, xv + 2]
    if interval:
        lo, hi, lo_c, hi_c = interval
        pts = [lo, hi]
        steps.append(f"Interval: {'[' if lo_c else '('}{num(lo)}, {num(hi)}{']' if hi_c else ')'}:  "
                     f"f({num(lo)}) = {num(f.subs(x, lo))} ({'punt ple' if lo_c else 'punt buit'}),  "
                     f"f({num(hi)}) = {num(f.subs(x, hi))} ({'punt ple' if hi_c else 'punt buit'})")
    else:
        steps.append("Altres punts: " + ", ".join(P((p, f.subs(x, p))) for p in pts))
    return M(f"Vèrtex {P((xv, yv))}, cap {'amunt' if a > 0 else 'avall'}", steps, part)


def hyperbola(k, part=None):
    k = sp.nsimplify(k)
    quad = "1r i 3r" if k > 0 else "2n i 4t"
    pts = [(d, k / d) for d in (1, 2, 4) if (k / d).is_integer] or [(1, k), (2, k / 2)]
    steps = [f"y = {num(k)}/x", "Asímptotes: els eixos (x = 0 i y = 0).", f"Branques als quadrants {quad}.",
             "Punts: " + ", ".join(P(p) for p in pts) + " i els simètrics respecte de l’origen."]
    return M(f"Hipèrbola als quadrants {quad}", steps, part)


def radical(expr, pts, part=None):
    f = E(expr)
    d = continuous_domain(f, x, sp.S.Reals)
    steps = [f"Domini: {interval_text(d)}", "Punts: " + ", ".join(P((p, f.subs(x, p))) for p in pts)]
    return M(f"Dom = {interval_text(d)}; passa per " + ", ".join(P((p, f.subs(x, p))) for p in pts[:2]), steps, part)


def line_through(p1, p2):
    (x1, y1), (x2, y2) = [(R(a), R(b)) for a, b in (p1, p2)]
    m = (y2 - y1) / (x2 - x1)
    n = y1 - m * x1
    return m, n


def lin_interp(p1, p2, xs, labels=None, unit="", money=False):
    (x1, y1), (x2, y2) = [(sp.nsimplify(a), sp.nsimplify(b)) for a, b in (p1, p2)]
    m = (y2 - y1) / (x2 - x1)
    steps = [f"Pendent: m = ({num(y2)} − {num(y1)}) / ({num(x2)} − {num(x1)}) = {num(m)}",
             f"f(x) = {num(y1)} + {num(m)}(x − {num(x1)})"]
    res = []
    for k, xv in enumerate(xs):
        xv = sp.nsimplify(xv)
        v = y1 + m * (xv - x1)
        tag = "interpolació" if min(x1, x2) <= xv <= max(x1, x2) else "extrapolació"
        val = fmt(v, money)
        steps.append(f"f({num(xv)}) {'' if val.startswith('≈') else '= '}{val}{unit}  ({tag})")
        res.append(f"{fmt(v, money)}{unit}")
    return steps, res


def fmt(v, money=False):
    v = sp.nsimplify(v)
    if v.is_Rational and v.q in (1, 2, 4, 5, 8, 10, 20, 25, 50, 100, 1000):
        return num(v) if not money else f"{float(v):.2f}".replace(".", ",")
    return f"{float(v):.2f}".replace(".", ",") if money else f"≈ {float(v):.2f}".replace(".", ",")


def newton3(pts, var="x"):
    """Paràbola per tres punts pel mètode de Newton. Retorna (passos, expressió)."""
    (x1, y1), (x2, y2), (x3, y3) = [(sp.nsimplify(a), sp.nsimplify(b)) for a, b in pts]
    p = y1
    m = (y2 - y1) / (x2 - x1)
    n = ((y3 - y1) - m * (x3 - x1)) / ((x3 - x1) * (x3 - x2))
    f = sp.expand(p + m * (x - x1) + n * (x - x1) * (x - x2))
    def sh(v):
        return f"(x {'−' if v > 0 else '+'} {num(abs(v))})" if v != 0 else "x"
    steps = [f"y = p + m{sh(x1)} + n{sh(x1)}{sh(x2)}",
             f"x = {num(x1)}: p = {num(p)}",
             f"x = {num(x2)}: {num(y2)} = {num(p)} + m · {num(x2 - x1)} → m = {num(m)}",
             f"x = {num(x3)}: {num(y3)} = {num(p)} + {num(m)} · {num(x3 - x1)} + n · {num(x3 - x1)} · {num(x3 - x2)} → n = {num(n)}",
             f"y = {pretty(f)}"]
    return steps, f


def general3(pts):
    (x1, y1), (x2, y2), (x3, y3) = [(sp.nsimplify(a), sp.nsimplify(b)) for a, b in pts]
    a, b, c = sp.symbols("a b c")
    sol = sp.solve([a * x1 ** 2 + b * x1 + c - y1, a * x2 ** 2 + b * x2 + c - y2, a * x3 ** 2 + b * x3 + c - y3], [a, b, c])
    f = sp.expand(sol[a] * x ** 2 + sol[b] * x + sol[c])
    rows = [f"{num(xi ** 2)}a {'+' if xi >= 0 else '−'} {num(abs(xi))}b + c = {num(yi)}".replace("+ 0b ", "").replace("− 0b ", "")
            for xi, yi in ((x1, y1), (x2, y2), (x3, y3))]
    steps = ["Substituïm els punts a y = ax² + bx + c:"] + rows + \
            [f"a = {num(sol[a])}, b = {num(sol[b])}, c = {num(sol[c])}", f"y = {pretty(f)}"]
    return steps, f


def abs_piecewise(inner, part=None):
    """y = |inner|: trossos segons el signe de inner."""
    g = sp.expand(E(inner))
    roots = sorted([r for r in sp.solve(sp.Eq(g, 0), x) if r.is_real], key=float)
    steps = [f"y = |{pretty(g)}|", "Arrels de l’interior: " + (", ".join(num(r) for r in roots) if roots else "cap")]
    if not roots:
        sign = "positiu" if g.subs(x, 0) > 0 else "negatiu"
        steps.append(f"L’interior és sempre {sign}: y = {pretty(g if sign == 'positiu' else -g)}")
        return M(f"y = {pretty(g if sign == 'positiu' else -g)}", steps, part)
    cuts = [-sp.oo] + roots + [sp.oo]
    pieces = []
    for lo, hi in zip(cuts, cuts[1:]):
        t = (lo + hi) / 2 if lo != -sp.oo and hi != sp.oo else (hi - 1 if lo == -sp.oo else lo + 1)
        val = g if g.subs(x, t) >= 0 else -g
        cond = (f"x < {num(hi)}" if lo == -sp.oo else f"x ≥ {num(lo)}" if hi == sp.oo else f"{num(lo)} ≤ x < {num(hi)}")
        pieces.append(f"{pretty(sp.expand(val))} si {cond}")
    steps.append("y = { " + " ;  ".join(pieces) + " }")
    if sp.Poly(g, x).degree() == 2:
        a, b, c = sp.Poly(g, x).all_coeffs()
        xv = -b / (2 * a)
        steps.append(f"El tros entre arrels és la paràbola girada: vèrtex en ({num(xv)}, {num(abs(g.subs(x, xv)))})")
    return M("y = { " + " ;  ".join(pieces) + " }", steps, part)
