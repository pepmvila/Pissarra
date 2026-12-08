"""Eines per resoldre els sistemes del banc del llibre (3r ESO) a partir del text de les equacions."""
import math
from fractions import Fraction as F

import sympy as sp
from sympy.parsing.sympy_parser import (convert_xor, implicit_multiplication_application, parse_expr, rationalize,
                                        standard_transformations)

from algebra import MINUS, Steps, eq, lin, linear_system, num, reduction, show_value, solve_linear_1, wrap

TRANS = standard_transformations + (implicit_multiplication_application, convert_xor, rationalize)
X, Y = sp.symbols("x y")


def pretty_eq(s):
    return (s.replace("-", MINUS).replace("*", "·").replace("^2", "²").replace(" / ", "/")
            .replace(".", ","))


def coeffs(s):
    lhs, rhs = s.split("=")
    e = sp.expand(parse_expr(lhs.replace(",", "."), {"x": X, "y": Y}, transformations=TRANS)
                  - parse_expr(rhs.replace(",", "."), {"x": X, "y": Y}, transformations=TRANS))
    a, b, k = (sp.Rational(e.coeff(X, 1)), sp.Rational(e.coeff(Y, 1)), sp.Rational(e.subs({X: 0, Y: 0})))
    a, b, c = F(a.p, a.q), F(b.p, b.q), F(-k.p, k.q)
    den = math.lcm(a.denominator, b.denominator, c.denominator)
    a, b, c = a * den, b * den, c * den
    g = math.gcd(math.gcd(int(a), int(b)), int(c)) or 1
    if a < 0 or (a == 0 and b < 0):
        g = -g
    return a / g, b / g, c / g


def classify(e1, e2):
    (a1, b1, c1), (a2, b2, c2) = e1, e2
    if a1 * b2 - a2 * b1 != 0:
        return "SCD"
    if a1 * c2 - a2 * c1 == 0 and b1 * c2 - b2 * c1 == 0:
        return "SCI"
    return "SI"


def equalization(e1, e2, x="x", y="y"):
    (a1, b1, c1), (a2, b2, c2) = [tuple(F(v) for v in e) for e in (e1, e2)]
    steps = Steps(["# Sistema:", eq(a1, b1, c1), eq(a2, b2, c2), f"# Aïllem {x} de les dues equacions i les igualem:"])

    def numer(b, c):
        return lin([], c) + (f" {'+' if -b > 0 else MINUS} " + (num(abs(b)) if abs(b) != 1 else "") + y if c else "") \
            if c else lin([(-b, y)])

    def iso(a, b, c):
        n = numer(b, c)
        return n if a == 1 else f"({n})/{num(a) if a > 0 else wrap(num(a))}"
    steps.add(f"{x} = {iso(a1, b1, c1)}")
    steps.add(f"{x} = {iso(a2, b2, c2)}")
    steps.add(f"{iso(a1, b1, c1)} = {iso(a2, b2, c2)}")
    if a1 != 1 or a2 != 1:
        steps.add("# Multipliquem en creu:")
        left = numer(b1, c1) if a2 == 1 else f"{num(a2) if a2 != -1 else MINUS}({numer(b1, c1)})"
        right = numer(b2, c2) if a1 == 1 else f"{num(a1) if a1 != -1 else MINUS}({numer(b2, c2)})"
        steps.add(f"{left} = {right}")
        steps.add(f"{lin([], a2 * c1)}{lin([(-a2 * b1, y)]) if False else ''}".strip() and
                  f"{num(a2 * c1)} {'+' if -a2 * b1 > 0 else MINUS} {num(abs(a2 * b1)) if abs(a2 * b1) != 1 else ''}{y}"
                  f" = {num(a1 * c2)} {'+' if -a1 * b2 > 0 else MINUS} {num(abs(a1 * b2)) if abs(a1 * b2) != 1 else ''}{y}")
    # a2(c1 − b1 y) = a1(c2 − b2 y)  →  (a1 b2 − a2 b1) y = a1 c2 − a2 c1
    coef_y = a1 * b2 - a2 * b1
    const = a1 * c2 - a2 * c1
    steps.add(f"{lin([(a1 * b2, y)])}{lin([(-a2 * b1, y)]).join(['', ''])} = {num(a1 * c2)}{lin([], -a2 * c1)}"
              .replace("y" + lin([(-a2 * b1, y)]), "y") if False else f"{lin([(coef_y, y)])} = {num(const)}")
    yv = const / coef_y
    if coef_y != 1:
        steps.add(f"{y} = {num(const)} : {num(coef_y) if coef_y > 0 else wrap(num(coef_y))}")
    steps.add(f"{y} = {num(yv)}")
    xv = (c1 - b1 * yv) / a1
    sub = f"{num(c1)} {MINUS if b1 > 0 else '+'} {num(abs(b1)) + ' · ' if abs(b1) != 1 else ''}{show_value(yv)}"
    steps.add(f"{x} = ({sub})/{num(a1)} = {num(xv)}" if a1 != 1 else f"{x} = {sub} = {num(xv)}")
    return list(steps), xv, yv


def solve_system(text, method="auto", check=False, note=None):
    """text: «x + 3y = 5; 5x + 7y = 13». Retorna (passos, resultat)."""
    eqs = [s.strip() for s in text.split(";")]
    steps = [pretty_eq(s) for s in eqs]
    e1, e2 = coeffs(eqs[0]), coeffs(eqs[1])
    normal = [eq(*e1), eq(*e2)]
    if normal != steps:
        steps += ["# Traiem denominadors, decimals i parèntesis, i ordenem:"] + normal
    kind = classify(e1, e2)
    if kind != "SCD":
        msg = ("Els coeficients són proporcionals però els termes independents no: rectes paral·leles."
               if kind == "SI" else "Les dues equacions són proporcionals: és la mateixa recta.")
        res = "Incompatible (SI): no té solució" if kind == "SI" else "Compatible indeterminat (SCI): infinites solucions"
        return steps + ["# " + msg, res], res
    if method == "reducció":
        s, xv, yv = reduction(*[F(v) for v in e1], *[F(v) for v in e2], "x", "y", Steps(["# Sistema:", eq(*e1), eq(*e2)]))
    elif method == "igualació":
        s, xv, yv = equalization(e1, e2)
    else:
        s, xv, yv = linear_system(e1, e2)
    steps += s[3:] if s[:3] == ["# Sistema:", eq(*e1), eq(*e2)] else s
    res = f"x = {num(xv)}, y = {num(yv)}"
    if check:
        steps.append(f"# Comprovació: {normal[0].replace('x', wrap(num(xv)) if xv < 0 else num(xv))} ✓")
    if note:
        steps.append("# " + note)
    steps.append(res)
    return steps, res


def SYS(text, method="auto", label=None, **kw):
    steps, res = solve_system(text, method, **kw)
    d = {"result": res, "steps": steps}
    if label:
        d["part"] = label
    return d


def MANY(method, *texts, labels="abcd"):
    return [SYS(t, method, label=l) for t, l in zip(texts, labels)]


def M(result, steps, part=None):
    if steps[-1] != result:
        steps = steps + [result]
    d = {"result": result, "steps": steps}
    if part:
        d["part"] = part
    return d


def W(intro, text, answer, method="auto", part=None):
    """Problema: plantejament (línies), sistema i resposta a partir de (x, y)."""
    eqs = [s.strip() for s in text.split(";")]
    e1, e2 = coeffs(eqs[0]), coeffs(eqs[1])
    steps, res = solve_system(text, method)
    xs, ys = res.replace("x = ", "").split(", y = ")
    from fractions import Fraction as Fr

    def val(s):
        s = s.replace(MINUS, "-").replace(".", "").replace(",", ".")
        return Fr(s) if "/" not in s else Fr(s)
    final = answer(val(xs), val(ys))
    d = {"result": final, "steps": ["# " + l if not l.startswith("#") else l for l in intro] + steps[:-1] + [final]}
    if part:
        d["part"] = part
    return d
