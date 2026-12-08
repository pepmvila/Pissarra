"""Llegeix el MathML dels bancs i el converteix en expressions de sympy, i escriu sympy com a classe."""
import re
import xml.etree.ElementTree as ET

import sympy as sp
from sympy.parsing.sympy_parser import (convert_xor, implicit_multiplication_application, parse_expr,
                                        standard_transformations)

TRANS = standard_transformations + (implicit_multiplication_application, convert_xor)
RELS = {"<": "<", "&lt;": "<", ">": ">", "&gt;": ">", "≤": "<=", "≥": ">=", "=": "=", "≠": "!="}
SUP = str.maketrans("0123456789-−", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁻")
MINUS = "−"


def formulas(markup):
    """Fórmules MathML de l'enunciat (només les que no són text pla de condicions)."""
    return re.findall(r"<math.*?</math>", markup, flags=re.S)


def _tree(m):
    m = m.replace("&nbsp;", " ").replace("&lt;", "<").replace("&gt;", ">")
    m = m.replace("<", "\x00").replace("\x00", "<")
    # escapem els operadors < > que hi ha dins de <mo>
    m = re.sub(r"<mo([^>]*)><</mo>", r"<mo\1>&lt;</mo>", m)
    m = re.sub(r"<mo([^>]*)>></mo>", r"<mo\1>&gt;</mo>", m)
    return ET.fromstring(m)


def to_text(node):
    """MathML → text lineal per a sympy (amb ^, /, sqrt, root, log)."""
    tag = node.tag
    kids = list(node)
    if tag in ("math", "mrow", "mstyle", "mtd", "mpadded"):
        return "".join(to_text(k) for k in kids)
    if tag == "mn":
        return node.text.replace(".", "").replace(",", ".")
    if tag == "mi":
        t = (node.text or "").strip()
        return {"log": " log", "ln": " ln"}.get(t, " " + t + " ")
    if tag == "mtext":
        return " "
    if tag == "mo":
        t = (node.text or "").strip()
        return {"−": "-", "⋅": "*", "·": "*", "×": "*", ":": "/", "⁡": "", "(": "(", ")": ")",
                "<": " < ", ">": " > ", "≤": " <= ", "≥": " >= ", "=": " = ", "≠": " != ", ",": " , ",
                "{": "", "}": ""}.get(t, t)
    if tag == "mfrac":
        return f"(({to_text(kids[0])})/({to_text(kids[1])}))"
    if tag == "msup":
        base = to_text(kids[0])
        if base.strip().endswith(")") and kids[0].tag == "mo":
            return f"{base}^({to_text(kids[1])})"
        return f"({base})^({to_text(kids[1])})"
    if tag == "msub":
        base = to_text(kids[0]).strip()
        if base.endswith("log"):
            return f" logb{to_text(kids[1]).strip()} "
        return base
    if tag == "msqrt":
        return f"sqrt({''.join(to_text(k) for k in kids)})"
    if tag == "mroot":
        return f"root({to_text(kids[0])},{to_text(kids[1])})"
    if tag == "mtable":
        return " ;; ".join(to_text(r) for r in kids)
    if tag == "mtr":
        return "".join(to_text(k) for k in kids)
    return "".join(to_text(k) for k in kids)


def fix_powers(text):
    """«(x+2)^(2)» llegit com a parèntesis que tanquen dins d'msup: la base és el grup anterior."""
    return text


def parse_side(text, symbols=None, evaluate=True):
    text = text.strip()
    # logb2 (x) → log(x, 2)
    text = re.sub(r"logb(\d+)\s*\(", lambda m: f"logbase{m[1]}(", text)
    text = re.sub(r"logb(\d+)\s*([a-z])", lambda m: f"logbase{m[1]}({m[2]})", text)
    text = re.sub(r"logb(\d+)\s+(\d+)", lambda m: f"logbase{m[1]}({m[2]})", text)
    local = {"sqrt": sp.sqrt, "root": lambda a, n: sp.root(a, n), "log": lambda a: sp.log(a, 10), "ln": sp.log}
    for b in range(2, 11):
        local[f"logbase{b}"] = (lambda bb: (lambda a: sp.log(a, bb)))(b)
    for name in "xyzabcmnt":
        local[name] = sp.Symbol(name, positive=True) if symbols and name in symbols else sp.Symbol(name)
    return parse_expr(text, local_dict=local, transformations=TRANS, evaluate=evaluate)


def relation(markup_math, symbols=None, evaluate=True):
    """Retorna llista de (lhs, op, rhs) per a cada línia (una o més, si és un sistema)."""
    text = to_text(_tree(markup_math))
    out = []
    for line in text.split(";;"):
        m = re.search(r"(<=|>=|!=|<|>|=)", line)
        if not m:
            out.append((parse_side(line, symbols, evaluate), None, None))
            continue
        lhs, op, rhs = line[:m.start()], m[1], line[m.end():]
        out.append((parse_side(lhs, symbols, evaluate), op, parse_side(rhs, symbols, evaluate)))
    return out


# ------------------------------------------------------------------ escriptura
def num(v):
    v = sp.nsimplify(v)
    if v.is_Integer:
        n = int(v)
        s = str(abs(n)) if abs(n) < 10000 else f"{abs(n):,}".replace(",", ".")
        return (MINUS if n < 0 else "") + s
    if v.is_Rational:
        return (MINUS if v < 0 else "") + f"{abs(v.p)}/{v.q}"
    return pretty(v)


def pretty(e):
    """Expressió de sympy en text de pissarra: 3x² − 2x + 1, √(x + 1), log₂ x…"""
    s = _p(sp.sympify(e))
    return s


def _needs_paren(e):
    return isinstance(e, sp.Add) or (e.is_Number and e < 0) or (isinstance(e, sp.Mul) and e.could_extract_minus_sign())


def _p(e):
    if e.is_Integer or e.is_Rational:
        return num(e)
    if e is sp.oo:
        return "+∞"
    if e is sp.S.NegativeInfinity:
        return MINUS + "∞"
    if e.is_Symbol:
        return e.name
    if isinstance(e, sp.Add):
        terms = sp.Add.make_args(e)
        # polinomi ordenat per grau
        try:
            terms = sorted(terms, key=lambda t: -sp.Poly(t, *sorted(e.free_symbols, key=str)).total_degree() if e.free_symbols else 0)
        except Exception:
            terms = list(terms)
        out = ""
        for t in terms:
            neg = t.could_extract_minus_sign()
            body = _p(-t if neg else t)
            if not out:
                out = (MINUS if neg else "") + body
            else:
                out += (f" {MINUS} " if neg else " + ") + body
        return out
    if isinstance(e, sp.Mul):
        if e.could_extract_minus_sign():
            return MINUS + _p(-e)
        num_, den = sp.fraction(e)
        if den != 1:
            n, d = _p(num_), _p(den)
            if isinstance(num_, (sp.Add,)):
                n = f"({n})"
            if isinstance(den, (sp.Add, sp.Mul)):
                d = f"({d})"
            return f"{n}/{d}"
        coeff, rest = e.as_coeff_Mul()
        factors = sp.Mul.make_args(rest)
        parts = []
        for f in factors:
            s = _p(f)
            if isinstance(f, sp.Add):
                s = f"({s})"
            parts.append(s)
        body = "".join(parts) if all(not p[:1].isdigit() for p in parts[1:]) else " · ".join(parts)
        if coeff == 1:
            return body
        c = num(coeff)
        if isinstance(coeff, sp.Rational) and not coeff.is_Integer:
            return f"({c}){body}"
        return c + body
    if isinstance(e, sp.Pow):
        b, x = e.args
        if x == sp.Rational(1, 2):
            inner = _p(b)
            return f"√{inner}" if (b.is_Symbol or b.is_Integer) else f"√({inner})"
        if x == -1:
            return f"1/{_wrap(b)}"
        if x.is_Rational and not x.is_Integer and x.q > 2 and x.p == 1:
            return f"∛{_wrap(b)}" if x.q == 3 else f"{x.q}√{_wrap(b)}"
        if x.is_Integer and x > 0:
            return _wrap(b) + str(int(x)).translate(SUP)
        if x.is_Integer and x < 0:
            return _wrap(b) + ("−" + str(int(-x))).translate(SUP)
        return f"{_wrap(b)}^({_p(x)})"
    if isinstance(e, sp.log):
        return f"ln {_wrap(e.args[0])}"
    return str(e).replace("**", "^").replace("*", "·").replace("-", MINUS)


def _wrap(e):
    s = _p(e)
    if isinstance(e, (sp.Add, sp.Mul)) or (e.is_Number and (e < 0 or not e.is_Integer)):
        return f"({s})"
    return s


def interval_text(sol):
    """Conjunt solució de sympy → notació d'intervals."""
    x = sp.Symbol("x")
    if isinstance(sol, sp.Union):
        return " ∪ ".join(interval_text(a) for a in sol.args)
    if sol == sp.Interval(-sp.oo, sp.oo):
        return "ℝ (tots els nombres reals)"
    if isinstance(sol, sp.Interval):
        a, b = sol.start, sol.end
        left = "(" if sol.left_open or a is sp.S.NegativeInfinity else "["
        right = ")" if sol.right_open or b is sp.oo else "]"
        return f"{left}{_p(a)}, {_p(b)}{right}"
    if isinstance(sol, sp.FiniteSet):
        return "{" + ", ".join(_p(a) for a in sol) + "}"
    if sol is sp.S.EmptySet:
        return "∅ (cap solució)"
    if sol is sp.S.Reals:
        return "ℝ (tots els nombres reals)"
    if isinstance(sol, sp.Complement):
        return f"ℝ − {interval_text(sol.args[1])}"
    return str(sol)


def display(markup_math):
    """MathML → text de pissarra tal com està escrit (sense simplificar)."""
    return _d(_tree(markup_math)).replace("  ", " ").strip()


def _d(node):
    tag, kids = node.tag, list(node)
    if tag in ("math", "mrow", "mstyle", "mtd", "mpadded"):
        return "".join(_d(k) for k in kids)
    if tag == "mn":
        return node.text
    if tag == "mi":
        return node.text or ""
    if tag == "mtext":
        return (node.text or "").replace("\xa0", " ")
    if tag == "mo":
        t = (node.text or "").strip()
        if t in ("(", ")", "⁡", "{", "}"):
            return {"⁡": " ", "{": "", "}": ""}.get(t, t)
        if t == ",":
            return ", "
        return f" {t} "
    if tag == "mfrac":
        a, b = _d(kids[0]), _d(kids[1])
        b = b.strip()
        den = b if re.fullmatch(r"[0-9]+|[A-Za-z][⁰¹²³⁴⁵⁶⁷⁸⁹⁻]*", b) or (b.startswith("(") and b.endswith(")") and b.count("(") == 1) else f"({b})"
        return f"{_wrap_top(a.strip())}/{den}"
    if tag == "msup":
        base, exp = _d(kids[0]), _d(kids[1]).replace(" ", "")
        if re.fullmatch(r"[−-]?\d+", exp):
            return base + exp.translate(SUP)
        return f"{base}^({exp})" if len(exp) > 1 else f"{base}^{exp}"
    if tag == "msub":
        base, sub = _d(kids[0]).strip(), _d(kids[1]).strip()
        return base + sub.translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉"))
    if tag == "msqrt":
        inner = "".join(_d(k) for k in kids)
        return f"√{inner.strip()}" if re.fullmatch(r"[A-Za-z0-9]+", inner.strip()) else f"√({inner.strip()})"
    if tag == "mroot":
        inner, n = _d(kids[0]).strip(), _d(kids[1]).strip()
        idx = {"3": "∛", "4": "∜"}.get(n, n.translate(SUP) + "√")
        return f"{idx}{inner}" if re.fullmatch(r"[A-Za-z0-9]+", inner) else f"{idx}({inner})"
    if tag == "mtable":
        return " ;; ".join(_d(r) for r in kids)
    return "".join(_d(k) for k in kids)


def _wrap_top(s):
    """Parèntesis només si hi ha una suma o resta fora de parèntesis."""
    depth = 0
    for i, c in enumerate(s):
        depth += c in "([" 
        depth -= c in ")]"
        if depth == 0 and c in "+−" and i > 0:
            return f"({s})"
    return s
