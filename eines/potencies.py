"""Solucions del banc de potències i arrels (1r Batx)."""
import math
import re
from fractions import Fraction as F

from mathml import display, formulas

SUP = str.maketrans("0123456789-−", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁻")
UNSUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
ROOTS = {"√": 2, "∛": 3, "∜": 4}


def e(s):
    """Exponent en superíndex → enter (buit = 1)."""
    return int(s.translate(UNSUP)) if s else 1


def p(base, k):
    """base^k ben escrit (k pot ser fracció)."""
    k = F(k)
    if k == 0:
        return "1"
    if k == 1:
        return base
    if k.denominator == 1:
        return base + str(k.numerator).translate(SUP)
    return f"{base}^({k.numerator}/{k.denominator})"


def mono(*pairs):
    return "".join(p(b, k) for b, k in pairs if k != 0) or "1"


def positive(pairs):
    """Escriu amb exponents positius: a⁵/b³."""
    top = [(b, k) for b, k in pairs if k > 0]
    bot = [(b, -k) for b, k in pairs if k < 0]
    t = mono(*top) if top else "1"
    return t if not bot else f"{t}/{mono(*bot) if len(bot) == 1 else '(' + mono(*bot) + ')'}"


def root_of(n, inner):
    idx = {2: "√", 3: "∛", 4: "∜"}.get(n, str(n).translate(SUP) + "√")
    return f"{idx}{inner}" if len(inner) == 1 else f"{idx}({inner})"


def radical_form(pairs):
    """p^(a/n)·q^(b/n) amb una sola arrel: part entera fora i la resta dins."""
    den = math.lcm(*[k.denominator for _, k in pairs])
    outside, inside = [], []
    for b, k in pairs:
        whole = math.floor(k)
        outside.append((b, F(whole)))
        inside.append((b, (k - whole) * den))
    out = mono(*[(b, k) for b, k in outside if k])
    ins = mono(*[(b, k) for b, k in inside if k])
    if ins == "1":
        return out
    return (out if out != "1" else "") + root_of(den, ins)


def ch1(t):
    m = re.fullmatch(r"\(([a-z])([⁰¹²³⁴⁵⁶⁷⁸⁹]*)([a-z])⁻([⁰¹²³⁴⁵⁶⁷⁸⁹]+)\)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)/\(([a-z])([⁰¹²³⁴⁵⁶⁷⁸⁹]*)([a-z])([⁰¹²³⁴⁵⁶⁷⁸⁹]*)\)", t)
    a_, a, b_, b, c, _, d, _, ee = m.groups()
    a, b, c, d, ee = e(a), -e(b), e(c), e(d), e(ee)
    ac, bc = a * c, b * c
    steps = [t, f"= {mono((a_, ac), (b_, bc))}/({mono((a_, d), (b_, ee))})",
             f"# Restem exponents: {a_}^({ac} − {d}), {b_}^({bc} − {ee})".replace("(-", "(−").replace("− -", "+ "),
             f"= {mono((a_, ac - d), (b_, bc - ee))}"]
    res = positive([(a_, ac - d), (b_, bc - ee)])
    if res != steps[-1][2:]:
        steps.append(f"= {res}")
    return res, steps


def ch2(t):
    m = re.fullmatch(r"\(([a-z])([⁰¹²³⁴⁵⁶⁷⁸⁹]*)/([a-z])([⁰¹²³⁴⁵⁶⁷⁸⁹]*)\)⁻([⁰¹²³⁴⁵⁶⁷⁸⁹]+) ⋅ ([a-z])([⁰¹²³⁴⁵⁶⁷⁸⁹]*)/([a-z])([⁰¹²³⁴⁵⁶⁷⁸⁹]*)", t)
    a_, a, b_, b, c, _, d, _, ee = m.groups()
    a, b, c, d, ee = e(a), e(b), e(c), e(d), e(ee)
    steps = [t, "# Un exponent negatiu inverteix la fracció:",
             f"= ({mono((b_, b))}/{mono((a_, a))}){str(c).translate(SUP)} ⋅ {mono((a_, d))}/{mono((b_, ee))}",
             f"= {mono((b_, b * c))}/{mono((a_, a * c))} ⋅ {mono((a_, d))}/{mono((b_, ee))}",
             f"= {mono((a_, d - a * c), (b_, b * c - ee))}"]
    res = positive([(a_, d - a * c), (b_, b * c - ee)])
    if res != steps[-1][2:]:
        steps.append(f"= {res}")
    return res, steps


def parse_root(t):
    m = re.fullmatch(r"([⁰¹²³⁴⁵⁶⁷⁸⁹]*)([√∛∜])\(?((?:[a-z][⁰¹²³⁴⁵⁶⁷⁸⁹]*)+)\)?", t)
    n = e(m[1]) if m[1] else ROOTS[m[2]]
    pairs = [(b, F(e(k))) for b, k in re.findall(r"([a-z])([⁰¹²³⁴⁵⁶⁷⁸⁹]*)", m[3])]
    return n, pairs


def ch3(t):
    m = re.fullmatch(r"\((.*)\)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)", t)
    n, pairs = parse_root(m[1])
    k = e(m[2])
    res = mono(*[(b, a * k / n) for b, a in pairs])
    steps = [t, f"# Una arrel és una potència d’exponent fraccionari: {root_of(n, 'a')} = a^(1/{n})",
             f"= ({mono(*pairs)})^({k}/{n})" + (f" = ({mono(*pairs)})^({F(k, n).numerator}/{F(k, n).denominator})" if math.gcd(k, n) > 1 and F(k, n).denominator > 1 else (f" = ({mono(*pairs)}){str(F(k, n).numerator).translate(SUP)}" if F(k, n).denominator == 1 else "")),
             f"= {res}"]
    return res, steps


def ch4(t):
    n, pairs = parse_root(t)
    outside = [(b, F(int(a) // n)) for b, a in pairs]
    inside = [(b, F(int(a) % n)) for b, a in pairs]
    split = "·".join(f"{p(b, (int(a) // n) * n)}{'·' + p(b, int(a) % n) if int(a) % n else ''}" for b, a in pairs)
    steps = [t, f"# Separem cada exponent en múltiples de {n} i la resta:", f"= {root_of(n, split)}"]
    out = mono(*outside)
    ins = mono(*[(b, k) for b, k in inside if k])
    res = (out if out != "1" else "") + (root_of(n, ins) if ins != "1" else "")
    steps.append(f"= {res}")
    return res, steps


def ch5(t):
    left, right = [s.strip() for s in t.split("⋅")]
    n1, p1 = parse_root(left)
    n2, p2 = parse_root(right)
    b = p1[0][0]
    k = p1[0][1] / n1 + p2[0][1] / n2
    steps = [t, f"= {p(b, p1[0][1] / n1)} ⋅ {p(b, p2[0][1] / n2)}",
             f"# Sumem exponents: {p1[0][1] / n1} + {p2[0][1] / n2} = {k}".replace("/", "/"),
             f"= {p(b, k)}"]
    res = radical_form([(b, k)])
    if res != p(b, k):
        steps.append(f"= {res}")
    return res, steps


def simple_sqrt(k):
    """√k = a√b amb b lliure de quadrats."""
    a, b = 1, k
    for f in range(int(math.isqrt(k)), 1, -1):
        if k % (f * f) == 0:
            a, b = f, k // (f * f)
            break
    return a, b


def ch6(t):
    terms = re.findall(r"([+−]?)\s*√(\(?[^ ]+\)?)", t)
    steps = [t]
    pieces, total = [], F(0)
    common = None
    for sign, inner in terms:
        inner = inner.strip("()")
        m = re.fullmatch(r"(\d+)(?:\(([a-z])²([a-z])\))?", inner.replace("(", "", 0))
        if not m:
            m = re.fullmatch(r"(\d+)\(([a-z])²([a-z])\)", inner + ")") or re.fullmatch(r"(\d+)\(([a-z])²([a-z])", inner)
        k = int(m[1])
        if m.lastindex and m.lastindex >= 3 and m[2]:
            r = math.isqrt(k)
            coef, rad = r, f"{m[2]}√{m[3]}"
            common = rad
        else:
            coef, b = simple_sqrt(k)
            rad = f"√{b}"
            common = rad
        s = -1 if sign == "−" else 1
        total += s * coef
        pieces.append((s, coef, rad))
    line = ""
    for s, c, rad in pieces:
        txt = f"{c if c != 1 else ''}{rad}"
        line += (txt if not line and s > 0 else (f" − {txt}" if s < 0 else f" + {txt}"))
    steps.append(f"= {line}")
    res = f"{num_coef(total)}{common}" if total else "0"
    steps.append(f"= {res}")
    return res, steps


def num_coef(c):
    c = int(c)
    return "" if c == 1 else ("−" if c == -1 else str(c).replace("-", "−"))


def solve(markup, chapter):
    t = [display(m) for m in formulas(markup)]
    t = [s for s in t if "≠" not in s and ">" not in s and len(s) > 1]
    t = t[-1].replace(" ", "").replace("⋅", " ⋅ ").replace("+", " + ").replace("−", " − ") if chapter == "Suma i resta de radicals" else t[-1].replace(" ", "").replace("⋅", " ⋅ ")
    t = t.strip()
    fn = {"Potències amb exponents enters": ch1, "Potència d’un quocient": ch2,
          "Arrels i exponents fraccionaris": ch3, "Extracció de factors": ch4,
          "Arrels amb índexs diferents": ch5, "Suma i resta de radicals": ch6}[chapter]
    res, steps = fn(t)
    if steps[-1] != res and not steps[-1].endswith(res):
        steps.append(res)
    return [{"result": res, "steps": steps}]
