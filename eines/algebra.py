"""Eines comunes: escriure nombres i expressions com a classe i resoldre sistemes pas a pas."""
from fractions import Fraction as F
import math

MINUS = "−"
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def group(n):
    """Enter amb punt de milers (2.496)."""
    return f"{n:,}".replace(",", ".") if n >= 1000 else str(n)


def num(v, money=False):
    """Nombre amb coma decimal i punt de milers; fracció si no és decimal exacte."""
    v = F(v)
    sign = MINUS if v < 0 else ""
    v = abs(v)
    if v.denominator == 1 and not money:
        return sign + group(v.numerator)
    d = v.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1 or money:
        txt = f"{float(v):.2f}" if money else f"{float(v):.6f}".rstrip("0").rstrip(".")
        whole, _, dec = txt.partition(".")
        return sign + group(int(whole)) + ("," + dec if dec else "")
    return sign + f"{v.numerator}/{v.denominator}"


def term(c, var, first):
    """Un terme c·var amb signe, com s'escriu a mà: 2x, −y, + 3y."""
    c = F(c)
    if c == 0:
        return ""
    sign = MINUS if c < 0 else "+"
    a = abs(c)
    body = (num(a) if (a != 1 or not var) else "") + var
    if first:
        return (MINUS if c < 0 else "") + body
    return f" {sign} {body}"


def lin(coeffs, const=0):
    """coeffs: [(c, 'x'), (c, 'y')] → «2x − y + 3»."""
    out = ""
    for c, v in coeffs:
        out += term(c, v, out == "")
    if const or not out:
        out += term(const, "", out == "")
    return out


def poly(cs, var="x"):
    """[a, b, c] → «ax² + bx + c»."""
    n = len(cs) - 1
    out = ""
    for k, c in enumerate(cs):
        p = n - k
        v = var + (str(p).translate(SUP) if p > 1 else "") if p else ""
        out += term(c, v, out == "")
    return out or "0"


def eq(a, b, c, x="x", y="y"):
    return f"{lin([(a, x), (b, y)])} = {num(c)}"


def wrap(text):
    return f"({text})"


def times(c, inner):
    """c·(inner) com s'escriu: 2(42 − y), −(42 − y), (42 − y)."""
    c = F(c)
    if c == 1:
        return wrap(inner)
    if c == -1:
        return MINUS + wrap(inner)
    return num(c) + wrap(inner)


class Steps(list):
    def add(self, line):
        if not self or self[-1] != line:
            self.append(line)
        return self


def solve_linear_1(coef, const, rhs, var, steps):
    """coef·var + const = rhs  →  passos fins a var = valor."""
    coef, const, rhs = F(coef), F(const), F(rhs)
    if const:
        steps.add(f"{lin([(coef, var)])} = {num(rhs)}{term(-const, '', False)}")
    value_rhs = rhs - const
    steps.add(f"{lin([(coef, var)])} = {num(value_rhs)}")
    value = value_rhs / coef
    if coef == -1:
        steps.add(f"{var} = {num(value)}")
    elif coef != 1:
        steps.add(f"{var} = {num(value_rhs)} : {num(coef) if coef > 0 else wrap(num(coef))}")
    steps.add(f"{var} = {num(value)}")
    return value


def nice_iso(k_const, k_y, y):
    """Expressió aïllada amb la incògnita primer si la constant és negativa: 2y − 70."""
    if k_const < 0 and k_y > 0:
        return lin([(k_y, y)], k_const)
    return lin([], k_const) + term(k_y, y, False) if k_const else lin([(k_y, y)])


def show_value(v):
    return wrap(num(v)) if v < 0 else num(v)


def linear_system(e1, e2, x="x", y="y"):
    """Resol a1x + b1y = c1, a2x + b2y = c2 pas a pas. Retorna (passos, x, y)."""
    (a1, b1, c1), (a2, b2, c2) = [tuple(F(v) for v in e) for e in (e1, e2)]
    steps = Steps(["# Sistema:", eq(a1, b1, c1, x, y), eq(a2, b2, c2, x, y)])
    if a1 * b2 - a2 * b1 == 0:
        raise ValueError("Sistema sense solució única")
    choice = None
    for i, (a, b, c) in enumerate(((a1, b1, c1), (a2, b2, c2))):
        if abs(a) == 1:
            choice = (i, "x")
            break
        if abs(b) == 1:
            choice = (i, "y")
            break
    if choice is None:
        return reduction(a1, b1, c1, a2, b2, c2, x, y, steps)
    i, var = choice
    (a, b, c), (p, q, r) = ((a1, b1, c1), (a2, b2, c2)) if i == 0 else ((a2, b2, c2), (a1, b1, c1))
    nth, other_nth = ("1a", "2a") if i == 0 else ("2a", "1a")
    X, Y = (x, y) if var == "x" else (y, x)
    if var == "y":
        a, b, p, q = b, a, q, p
    k_const, k_y = c / a, -b / a          # X = k_const + k_y·Y
    iso = nice_iso(k_const, k_y, Y)
    steps.add(f"# Aïllem {X} de la {nth} equació:")
    steps.add(f"{X} = {iso}")
    steps.add(f"# Substituïm a la {other_nth} equació:")
    sub = (iso if p == 1 else times(p, iso)) + term(q, Y, False)
    steps.add(f"{sub} = {num(r)}")
    cc, cy = p * k_const, p * k_y + q
    if p != 1:
        expanded = (num(cc) if cc else "") + term(p * k_y, Y, cc == 0) + term(q, Y, False)
        steps.add(f"{expanded} = {num(r)}")
    yv = solve_linear_1(cy, cc, r, Y, steps)
    xv = k_const + k_y * yv
    yt = show_value(yv) if abs(k_y) == 1 else f"{num(abs(k_y))} · {show_value(yv)}"
    if k_y == 0:
        shown = num(k_const)
    elif k_const < 0 and k_y > 0:
        shown = f"{yt} − {num(-k_const)}"
    elif k_const:
        shown = f"{num(k_const)} {'+' if k_y > 0 else MINUS} {yt}"
    else:
        shown = (MINUS if k_y < 0 else "") + yt
    steps.add(f"{X} = {shown} = {num(xv)}" if shown != num(xv) else f"{X} = {num(xv)}")
    if var == "y":
        xv, yv = yv, xv
    return list(steps), xv, yv


def reduction(a1, b1, c1, a2, b2, c2, x, y, steps):
    """Reducció: si una incògnita té coeficients oposats, sumem; si no, eliminem la x."""
    if b1 == -b2 and b1 != 0:
        steps.add(f"# Els coeficients de la {y} són oposats: sumem les equacions.")
        xv = solve_linear_1(a1 + a2, 0, c1 + c2, x, steps)
        steps.add(f"# Substituïm {x} = {num(xv)} a la 1a equació:")
        steps.add(f"{num(a1) if a1 != 1 else ''}{'· ' if a1 != 1 else ''}{show_value(xv)}{term(b1, y, False)} = {num(c1)}"
                  if False else f"{lin([(a1, '')])}{' · ' if abs(a1) != 1 else ''}{show_value(xv)}{term(b1, y, False)} = {num(c1)}")
        yv = solve_linear_1(b1, a1 * xv, c1, y, steps)
        return list(steps), xv, yv
    if a1.denominator == a2.denominator == 1:
        l = abs(a1 * a2) // math.gcd(int(a1), int(a2))
    else:
        l = abs(a1 * a2)
    m1, m2 = l / a1, -l / a2
    steps.add(f"# Reducció: multipliquem la 1a per {num(m1)} i la 2a per {num(m2)} i sumem:")
    steps.add(eq(a1 * m1, b1 * m1, c1 * m1, x, y))
    steps.add(eq(a2 * m2, b2 * m2, c2 * m2, x, y))
    cy, rhs = b1 * m1 + b2 * m2, c1 * m1 + c2 * m2
    yv = solve_linear_1(cy, 0, rhs, y, steps)
    steps.add(f"# Substituïm {y} = {num(yv)} a la 1a equació:")
    steps.add(f"{lin([(a1, x)])}{term(b1, '', False)} · {show_value(yv)} = {num(c1)}")
    xv = solve_linear_1(a1, b1 * yv, c1, x, steps)
    return list(steps), xv, yv


def quadratic(a, b, c, var="x"):
    """Passos de la fórmula de segon grau. Retorna (passos, arrels reals ordenades)."""
    a, b, c = F(a), F(b), F(c)
    g = math.gcd(math.gcd(int(a), int(b)), int(c)) if all(v.denominator == 1 for v in (a, b, c)) else 1
    if a < 0:
        g = -g
    steps = []
    if g not in (1, 0):
        a, b, c = a / g, b / g, c / g
        steps.append(f"# Dividim per {num(g)}:")
        steps.append(f"{poly([a, b, c], var)} = 0")
    disc = b * b - 4 * a * c
    if c == 0 and b != 0:
        steps.append(f"# Traiem factor comú {var}:")
        steps.append(f"{var}({poly([a, b], var)}) = 0")
        r = -b / a
        steps.append(f"{var} = 0  o bé  {poly([a, b], var)} = 0 → {var} = {num(r)}")
        return steps, sorted([F(0), r])
    if b == 0 and c != 0:
        v = -c / a
        if a != 1:
            steps.append(f"{num(a)}{var}² = {num(-c)}")
        steps.append(f"{var}² = {num(v)}")
        if v < 0:
            steps.append(f"# Un quadrat no pot ser negatiu: no hi ha solució.")
            return steps, []
        r = math.isqrt(v.numerator) if v.denominator == 1 else None
        if r is not None and r * r == v:
            steps.append(f"{var} = ±√{num(v)} = ±{num(r)}")
            return steps, [F(-r), F(r)]
        steps.append(f"{var} = ±√{num(v)}")
        return steps, None
    bb = wrap(num(b)) if b < 0 else num(b)
    steps.append(f"{var} = [{num(-b)} ± √({bb}² − 4 · {num(a)} · {wrap(num(c)) if c < 0 else num(c)})] : {num(2 * a)}")
    if disc < 0:
        steps.append(f"# El discriminant és {num(disc)} < 0: no hi ha solució.")
        return steps, []
    r = math.isqrt(int(disc)) if disc.denominator == 1 and disc >= 0 else None
    if r is not None and r * r == disc:
        steps.append(f"{var} = [{num(-b)} ± √{num(disc)}] : {num(2 * a)} = [{num(-b)} ± {num(r)}] : {num(2 * a)}")
        roots = sorted({(-b + r) / (2 * a), (-b - r) / (2 * a)})
        steps.append(f"{var}₁ = {num(roots[-1])}   {var}₂ = {num(roots[0])}" if len(roots) == 2 else f"{var} = {num(roots[0])}")
        return steps, roots
    steps.append(f"{var} = [{num(-b)} ± √{num(disc)}] : {num(2 * a)}")
    return steps, None
