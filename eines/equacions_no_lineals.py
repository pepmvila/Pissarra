"""Solucions del banc d'equacions no lineals (1r Batx)."""
import math
import re
from fractions import Fraction as F

import sympy as sp

from algebra import MINUS, lin, num, poly, quadratic, wrap
from mathml import display, formulas, relation

x = sp.Symbol("x")
INT = r"(\d+)"


def n(s):
    return F(int(s))


def sign_num(sign, value):
    return -value if sign in ("−", "-") else value


def coeffs(text):
    """«x³ − 3x² + 2x» → coeficients per grau, a partir del text de pissarra."""
    text = text.replace(" ", "")
    if not text[0] in "+−":
        text = "+" + text
    out = {}
    for sgn, c, var, exp in re.findall(r"([+−])(\d*)(x?)([⁰¹²³⁴⁵⁶⁷⁸⁹]*)", text):
        if not c and not var:
            continue
        deg = 0 if not var else (int(exp.translate(str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789"))) if exp else 1)
        val = F(int(c)) if c else F(1)
        out[deg] = out.get(deg, F(0)) + (-val if sgn == "−" else val)
    top = max(out)
    return [out.get(d, F(0)) for d in range(top, -1, -1)]


def answer(sols):
    sols = sorted(set(sols))
    if not sols:
        return "No té solució"
    return ("x = " + num(sols[0])) if len(sols) == 1 else "x = " + ", ".join(num(v) for v in sols)


def check(markup, sols):
    (lhs, op, rhs), = relation(formulas(markup)[0])
    for v in sols:
        val = sp.simplify((lhs - rhs).subs(x, sp.Rational(v.numerator, v.denominator)))
        if val != 0:
            raise ValueError(f"x = {v} no compleix l'equació ({val})")


def roots_or_raise(steps, roots):
    if roots is None:
        raise ValueError("arrels irracionals")
    return roots


def biquadratic(text, steps):
    a, _, b, _, c = coeffs(text.split("=")[0])
    steps += ["# Canvi de variable: t = x², i x⁴ = t²", f"{poly([a, b, c], 't')} = 0"]
    qs, ts = quadratic(a, b, c, "t")
    steps += qs
    sols = []
    for t in roots_or_raise(steps, ts):
        if t < 0:
            steps.append(f"t = {num(t)}: x² = {num(t)} no té solució.")
            continue
        r = math.isqrt(t.numerator)
        if r * r != t or t.denominator != 1:
            raise ValueError("arrel no exacta")
        steps.append(f"t = {num(t)}: x² = {num(t)} → x = ±{r}")
        sols += [F(r), F(-r)] if r else [F(0)]
    return sols


def ruffini_root(cs):
    c0 = int(cs[-1])
    for d in sorted({d for k in range(1, abs(c0) + 1) if c0 % k == 0 for d in (k, -k)}, key=abs):
        if sum(c * d ** (len(cs) - 1 - i) for i, c in enumerate(cs)) == 0:
            return F(d)
    raise ValueError("sense arrel entera")


def polynomial(text, steps):
    cs = coeffs(text.split("=")[0])
    sols = []
    if cs[-1] == 0:
        steps += ["# Traiem factor comú x:", f"x({poly(cs[:-1])}) = 0", "x = 0  o bé  " + f"{poly(cs[:-1])} = 0"]
        sols.append(F(0))
        qs, rs = quadratic(*cs[:-1])
        steps += qs
        return sols + list(roots_or_raise(steps, rs))
    r = ruffini_root(cs)
    q = [cs[0]]
    for c in cs[1:-1]:
        q.append(c + q[-1] * r)
    steps += [f"# Busquem una arrel entre els divisors de {num(cs[-1])}: x = {num(r)} ho és.",
              f"# Ruffini amb {num(r)}:  {'  '.join(num(c) for c in cs)}  →  {'  '.join(num(c) for c in q)}  (residu 0)",
              f"(x {MINUS if r > 0 else '+'} {num(abs(r))})({poly(q)}) = 0"]
    qs, rs = quadratic(*q)
    steps += qs
    return [r] + list(roots_or_raise(steps, rs))


def rational(markup, text, steps):
    m = re.fullmatch(r"\(x² ([+−]) (\d*)x ([+−]) (\d+)\)/\(x − (\d+)\) = 0", text)
    if m:
        b, c, k = sign_num(m[1], n(m[2] or 1)), sign_num(m[3], n(m[4])), n(m[5])
        steps += [f"# Una fracció val 0 quan el numerador és 0 (i x ≠ {num(k)}):", f"{poly([1, b, c])} = 0"]
        qs, rs = quadratic(1, b, c)
        steps += qs
        sols = []
        for r in roots_or_raise(steps, rs):
            if r == k:
                steps.append(f"# x = {num(k)} anul·la el denominador: no és solució.")
            else:
                sols.append(r)
        return sols
    m = re.fullmatch(r"(\d+)/\(x − (\d+)\) \+ 1/x = (\d+)/\(x\(x − (\d+)\)\)", text)
    a, k, c = n(m[1]), n(m[2]), n(m[3])
    steps += [f"# Multipliquem per x(x − {num(k)}), amb x ≠ 0 i x ≠ {num(k)}:",
              f"{num(a)}x + (x − {num(k)}) = {num(c)}", f"{num(a + 1)}x = {num(c)} + {num(k)}",
              f"{num(a + 1)}x = {num(c + k)}"]
    v = (c + k) / (a + 1)
    steps.append(f"x = {num(c + k)} : {num(a + 1)} = {num(v)}")
    if v in (0, k):
        steps.append("# Aquest valor anul·la un denominador: no és solució.")
        return []
    return [v]


def radical(text, steps):
    m = re.fullmatch(r"√\(x \+ (\d+)\) = x − (\d+)", text)
    a, b = n(m[1]), n(m[2])
    steps += ["# Elevem els dos membres al quadrat:", f"x + {num(a)} = (x − {num(b)})²",
              f"x + {num(a)} = x² − {num(2 * b)}x + {num(b * b)}", f"{poly([1, -(2 * b + 1), b * b - a])} = 0"]
    qs, rs = quadratic(1, -(2 * b + 1), b * b - a)
    steps += qs
    sols = []
    steps.append("# Comprovem a l’equació inicial (en elevar al quadrat poden aparèixer solucions falses):")
    for r in roots_or_raise(steps, rs):
        left = math.isqrt(int(r + a)) if r + a >= 0 else None
        ok = left is not None and left == r - b
        steps.append(f"x = {num(r)}: √{num(r + a)} = {left if left is not None else '—'}  i  {num(r)} − {num(b)} = {num(r - b)}"
                     + ("  ✓" if ok else "  ✗ no és solució"))
        if ok:
            sols.append(r)
    return sols


def logarithmic(text, steps):
    m = re.fullmatch(r"log(.)x \+ log.\(x \+ (\d+)\) = (\d+)", text)
    if m:
        base = int(m[1].translate(str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")))
        k, e = n(m[2]), int(m[3])
        steps += ["# log a + log b = log (a · b):", f"log{m[1]}[x(x + {num(k)})] = {e}",
                  f"x(x + {num(k)}) = {base}{str(e).translate(str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹'))} = {base ** e}",
                  f"{poly([1, k, -base ** e])} = 0"]
        qs, rs = quadratic(1, k, -base ** e)
        steps += qs
        sols = []
        for r in roots_or_raise(steps, rs):
            if r > 0:
                sols.append(r)
            else:
                steps.append(f"# x = {num(r)} no serveix: no existeix el logaritme d’un nombre negatiu.")
        return sols
    m = re.fullmatch(r"log(.)\(x − (\d+)\) \+ log.(\d+) = log.\(?x(?: ([+−]) (\d+))?\)?", text)
    sub = m[1]
    p, q = n(m[2]), n(m[3])
    r = sign_num(m[4], n(m[5])) if m[4] else F(0)
    right = "x" + (f" {'+' if r > 0 else MINUS} {num(abs(r))}" if r else "")
    steps += ["# log a + log b = log (a · b):", f"log{sub}[{num(q)}(x − {num(p)})] = log{sub}({right})",
              "# Si els logaritmes són iguals, els arguments també:", f"{num(q)}(x − {num(p)}) = {right}",
              f"{num(q)}x − {num(q * p)} = {right}", f"{num(q - 1)}x = {num(r + q * p)}"]
    v = (r + q * p) / (q - 1)
    steps.append(f"x = {num(v)}")
    if v - p <= 0 or v + r <= 0:
        steps.append("# No compleix el domini dels logaritmes: no és solució.")
        return []
    steps.append(f"# Comprovem: x − {num(p)} = {num(v - p)} > 0 ✓")
    return [v]


SUPD = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def exponential(text, steps):
    m = re.fullmatch(r"(\d+)\^x − (\d+) = 0", text)
    if m:
        a, c = int(m[1]), int(m[2])
        e = round(math.log(c, a))
        steps += [f"{a}^x = {c}", f"{a}^x = {a}{str(e).translate(SUPD)}" if e != 1 else f"{a}^x = {a}¹", f"x = {e}"]
        return [F(e)]
    m = re.fullmatch(r"(\d+)\^x ([+−]) (?:(\d+) ⋅ )?(\d+)\^x − (\d+) = 0", text)
    if m:
        big, sgn, k, small, c = int(m[1]), m[2], int(m[3] or 1), int(m[4]), int(m[5])
        b = -k if sgn == "−" else k
        steps += [f"# {big}^x = ({small}²)^x = ({small}^x)². Canvi t = {small}^x:", f"{poly([1, b, -c], 't')} = 0"]
        qs, ts = quadratic(1, b, -c, "t")
        steps += qs
        sols = []
        for t in roots_or_raise(steps, ts):
            if t <= 0:
                steps.append(f"t = {num(t)}: {small}^x = {num(t)} no té solució (una potència és sempre positiva).")
                continue
            e = round(math.log(int(t), small))
            steps.append(f"t = {num(t)}: {small}^x = {num(t)} = {small}{str(e).translate(SUPD)} → x = {e}")
            sols.append(F(e))
        return sols
    m = re.fullmatch(r"(\d+)\^\(x\+(\d+)\) \+ \1\^x = (\d+)", text)
    a, k, c = int(m[1]), int(m[2]), int(m[3])
    f = a ** k + 1
    v = c // f
    e = round(math.log(v, a))
    steps += [f"# {a}^(x+{k}) = {a}{str(k).translate(SUPD)} · {a}^x. Traiem factor comú {a}^x:",
              f"{a}^x({a}{str(k).translate(SUPD)} + 1) = {c}", f"{f} · {a}^x = {c}", f"{a}^x = {c} : {f} = {v}",
              f"{a}^x = {a}{str(e).translate(SUPD)}", f"x = {e}"]
    return [F(e)]


def solve(markup, chapter):
    text = display(formulas(markup)[0]).strip()
    text = re.sub(r"\s+", " ", text)
    steps = [text]
    if chapter == "Biquadrada":
        sols = biquadratic(text, steps)
    elif chapter == "Polinòmica":
        sols = polynomial(text, steps)
    elif chapter == "Racional":
        sols = rational(markup, text, steps)
    elif chapter == "Radical":
        sols = radical(text, steps)
    elif chapter == "Logarítmica":
        sols = logarithmic(text, steps)
    elif chapter == "Exponencial":
        sols = exponential(text, steps)
    else:
        raise KeyError(chapter)
    check(markup, sols)
    res = answer(sols)
    steps.append(res)
    return [{"result": res, "steps": steps}]
