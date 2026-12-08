"""Solucions dels bancs d'inequacions (4t ESO i 1r Batx)."""
from fractions import Fraction as F

import sympy as sp

from algebra import quadratic
from mathml import MINUS, display, formulas, interval_text, num, pretty, relation

x = sp.Symbol("x")
FLIP = {"<": ">", ">": "<", "<=": ">=", ">=": "<="}
SIGN = {"<": "<", ">": ">", "<=": "≤", ">=": "≥"}


def rel(lhs, op, rhs):
    return f"{lhs} {SIGN[op]} {rhs}"


def solution_set(expr, op):
    return sp.solve_univariate_inequality(sp.sympify(f"0 {op} 0").func(expr, 0) if False else
                                          {"<": sp.Lt, ">": sp.Gt, "<=": sp.Le, ">=": sp.Ge}[op](expr, 0),
                                          x, relational=False)


def times_terms(side, l):
    """Multiplica cada terme d'un membre per l i l'escriu sense desenvolupar: 3(x − 2) + 2(x + 3)."""
    out = ""
    for t in sp.Add.make_args(side):
        n, d = sp.fraction(t)
        k = sp.Rational(l, d) if d.is_Integer else l
        neg = n.could_extract_minus_sign() and not isinstance(n, sp.Add)
        if neg:
            n, k = -n, -k
        body = pretty(sp.expand(n)) if not isinstance(n, sp.Add) else f"({pretty(n)})"
        piece = (num(abs(k)) if abs(k) != 1 or not isinstance(n, sp.Add) else "") + body if isinstance(n, sp.Add) else pretty(abs(k) * n)
        if not out:
            out = (MINUS if k < 0 else "") + piece
        else:
            out += (f" {MINUS} " if k < 0 else " + ") + piece
    return out


def first_degree(raw_lhs, op, raw_rhs, shown, steps):
    """Inequació de primer grau: passos fins a x op valor. Retorna el conjunt."""
    lhs, rhs = sp.expand(raw_lhs), sp.expand(raw_rhs)
    dens = [sp.fraction(t)[1] for t in sp.Add.make_args(raw_lhs) + sp.Add.make_args(raw_rhs)]
    l = sp.ilcm(*[int(d) for d in dens if d.is_Integer]) if dens else 1
    if l != 1:
        steps.append(f"# Multipliquem els dos membres per {l} (m.c.m. dels denominadors):")
        steps.append(rel(times_terms(raw_lhs, l), op, times_terms(raw_rhs, l)))
        lhs, rhs = sp.expand(l * lhs), sp.expand(l * rhs)
        steps.append(rel(" + ".join(pretty(sp.expand(t * l)) for t in sp.Add.make_args(raw_lhs)).replace(f"+ {MINUS}", MINUS),
                         op, pretty(rhs)))
    elif "(" in shown:
        steps.append("# Traiem parèntesis:")
        steps.append(rel(pretty(lhs), op, pretty(rhs)))
    a = lhs.coeff(x, 1) - rhs.coeff(x, 1)
    c = rhs.coeff(x, 0) - lhs.coeff(x, 0)
    steps.append("# Les x a l’esquerra i els nombres a la dreta:")
    left = pretty(lhs.coeff(x, 1) * x) + (f" {MINUS} {pretty(rhs.coeff(x, 1) * x)}" if rhs.coeff(x, 1) > 0 else
                                          f" + {pretty(-rhs.coeff(x, 1) * x)}" if rhs.coeff(x, 1) < 0 else "")
    right = pretty(rhs.coeff(x, 0)) + (f" {MINUS} {pretty(lhs.coeff(x, 0))}" if lhs.coeff(x, 0) > 0 else
                                       f" + {pretty(-lhs.coeff(x, 0))}" if lhs.coeff(x, 0) < 0 else "")
    for line in (rel(left, op, right), rel(pretty(a * x), op, num(c))):
        if steps[-1] != line:
            steps.append(line)
    if a == 0:
        raise ValueError("coeficient 0")
    value = sp.Rational(c) / a
    if a < 0:
        op = FLIP[op]
        steps.append(f"# Dividim per {num(a)}: com que és negatiu, la desigualtat canvia de sentit.")
    elif a != 1:
        steps.append(f"# Dividim per {num(a)}:")
    if a != 1:
        steps.append(rel("x", op, num(value)))
    return {"<": sp.Interval.open(-sp.oo, value), "<=": sp.Interval(-sp.oo, value),
            ">": sp.Interval.open(value, sp.oo), ">=": sp.Interval(value, sp.oo)}[op]


def second_degree(expr, op, steps):
    """expr op 0 amb expr de segon grau."""
    p = sp.Poly(sp.expand(expr), x)
    a, b, c = [sp.Rational(v) for v in p.all_coeffs()]
    g = sp.gcd_list([a, b, c]) if all(v.is_Integer for v in (a, b, c)) else 1
    disc = b * b - 4 * a * c
    if disc == 0:
        r = -b / (2 * a)
        factor = f"{num(a)}(x {MINUS if r > 0 else '+'} {num(abs(r))})²" if a != 1 else f"(x {MINUS if r > 0 else '+'} {num(abs(r))})²"
        if r == 0:
            factor = f"{num(a)}x²" if a != 1 else "x²"
        steps.append(f"# És un quadrat perfecte: {pretty(expr)} = {factor}")
        steps.append(f"# Un quadrat mai és negatiu i val 0 només a x = {num(r)}.")
        pos = a > 0
        if (op in (">=",) and pos) or (op == "<=" and not pos):
            return sp.S.Reals
        if (op == ">" and pos) or (op == "<" and not pos):
            return sp.Union(sp.Interval.open(-sp.oo, r), sp.Interval.open(r, sp.oo))
        if (op == "<=" and pos) or (op == ">=" and not pos):
            return sp.FiniteSet(r)
        return sp.S.EmptySet
    steps.append(f"# Arrels de {pretty(expr)} = 0:")
    qsteps, roots = quadratic(F(int(a)), F(int(b)), F(int(c)))
    steps.extend(qsteps)
    if not roots:
        sign_pos = a > 0
        steps.append(f"# No té arrels: el signe és sempre el de a = {num(a)}.")
        ok = (op in ("<", "<=")) != sign_pos
        return sp.S.Reals if ok else sp.S.EmptySet
    r1, r2 = [sp.Rational(r.numerator, r.denominator) for r in roots]
    steps.append(f"# Estudi del signe (provem un valor a cada interval):")
    tests = [(sp.Interval.open(-sp.oo, r1), r1 - 1), (sp.Interval.open(r1, r2), (r1 + r2) / 2), (sp.Interval.open(r2, sp.oo), r2 + 1)]
    chosen = []
    want_pos = op in (">", ">=")
    for interval, t in tests:
        t = sp.Rational(int(t)) if (r2 - r1) > 1 or t.is_Integer else t
        if not interval.contains(t):
            t = (interval.start + interval.end) / 2 if interval.end != sp.oo and interval.start != -sp.oo else t
        v = expr.subs(x, t)
        sign = "+" if v > 0 else MINUS
        steps.append(f"{interval_text(interval)}: x = {num(t)} → {num(v)} → {sign}")
        if (v > 0) == want_pos:
            chosen.append(interval)
    sol = sp.Union(*chosen)
    if op in ("<=", ">="):
        sol = sp.Union(sol, sp.FiniteSet(r1, r2))
        steps.append(f"# Com que és {SIGN[op]}, les arrels {num(r1)} i {num(r2)} també hi són.")
    return sol


def solve(markup):
    maths = [m for m in formulas(markup)]
    rels = relation(maths[-1])
    raws = relation(maths[-1], evaluate=False)
    shown = display(maths[-1]).split(" ;; ")
    steps = []
    sets = []
    for k, ((lhs, op, rhs), (rl, _, rr), text) in enumerate(zip(rels, raws, shown)):
        if len(rels) > 1:
            steps.append(f"# Inequació {k + 1}: {text.strip()}")
        else:
            steps.append(text.strip())
        expr = sp.expand(lhs - rhs)
        deg = sp.Poly(expr, x).degree()
        if deg == 1:
            sol = first_degree(rl, op, rr, text, steps)
        else:
            if rhs != 0:
                steps.append(rel(pretty(expr), op, "0"))
            sol = second_degree(expr, op, steps)
        check = solution_set(expr, op)
        if sp.simplify(sol.symmetric_difference(check)) != sp.S.EmptySet:
            raise ValueError(f"no coincideix: {sol} vs {check}")
        steps.append(f"Solució: {interval_text(sol)}" if len(rels) == 1 else f"# Solució {k + 1}: {interval_text(sol)}")
        sets.append(sol)
    if len(sets) > 1:
        both = sp.Intersection(*sets)
        steps.append("# La solució del sistema és la intersecció de les dues:")
        steps.append(f"Solució: {interval_text(both)}")
        res = interval_text(both)
    else:
        res = interval_text(sets[0])
    return [{"result": res, "steps": steps}]
