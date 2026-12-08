"""Desenvolupament pas a pas d'operacions combinades amb nombres enters.

Ús des d'un altre script:
    from pas_a_pas import desenvolupa
    passos = desenvolupa("(−20) : (10 − 6) − (−3) · (−3)")
    # ['(−20) : (10 − 6) − (−3) · (−3)', '= (−20) : 4 − (−3) · (−3)', ..., '= −14']

Ordre que segueix, com a classe:
1. Parèntesis i claudàtors (primer els de dins).
2. Potències.
3. Multiplicacions i divisions, d'esquerra a dreta.
4. Treure parèntesis amb la regla dels signes.
5. Sumes i restes (d'esquerra a dreta o agrupant positius i negatius).
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

MINUS = "−"
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
UNSUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")


class NoEnter(Exception):
    """La divisió no té quocient enter."""


def fmt(n: int) -> str:
    """Nombre amb punt de milers, com al llibre (2.401)."""
    s = f"{abs(n):,}".replace(",", ".")
    return (MINUS if n < 0 else "") + s


@dataclass
class Atom:
    v: int
    paren: bool = False      # es mostra entre parèntesis: (−3), (+5)


@dataclass
class Group:
    inner: "Sum"
    kind: str = "("          # "(" o "["


@dataclass
class Root:
    inner: "Sum"             # √(...)


@dataclass
class Abs:
    inner: "Sum"             # |...|


@dataclass
class Pow:
    base: object
    exp: int


@dataclass
class Prod:
    factors: list            # [node, ...]
    ops: list                # ["·" | ":"], len = len(factors) - 1


@dataclass
class Sum:
    terms: list              # [(signe "+"/"−", node), ...]
    explicit: bool = False   # el primer signe "+" s'ha escrit


# ---------------------------------------------------------------- lectura
TOKEN = re.compile(r"\s*(\d{1,3}(?:\.\d{3})+|\d+|[⁰¹²³⁴⁵⁶⁷⁸⁹]+|\^\d+|[()\[\]+\-−·*:/x×|√])")


def tokens(text: str):
    text = text.replace("{", "[").replace("}", "]")
    pos, out = 0, []
    while pos < len(text):
        if text[pos:].strip() == "":
            break
        m = TOKEN.match(text, pos)
        if not m:
            raise ValueError(f"No entenc '{text[pos:]}' a «{text}»")
        t = m.group(1)
        if t in "-":
            t = MINUS
        elif t in ("*", "x", "×"):
            t = "·"
        elif t == "/":
            t = ":"
        out.append(t)
        pos = m.end()
    return out


class Parser:
    def __init__(self, text):
        self.t = tokens(text)
        self.i = 0
        self.abs_depth = 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def take(self, expected=None):
        tok = self.peek()
        if expected and tok != expected:
            raise ValueError(f"S'esperava {expected} i hi ha {tok}")
        self.i += 1
        return tok

    def parse(self):
        node = self.sum()
        if self.peek() is not None:
            raise ValueError(f"Sobra {self.t[self.i:]}")
        return node

    def sum(self):
        terms, explicit = [], False
        sign = "+"
        if self.peek() in ("+", MINUS):
            sign = self.take()
            explicit = sign == "+"
        terms.append((sign, self.prod()))
        while self.peek() in ("+", MINUS):
            sign = self.take()
            terms.append((sign, self.prod()))
        return Sum(terms, explicit)

    def prod(self):
        factors, ops = [self.power()], []
        while True:
            tok = self.peek()
            if tok in ("·", ":"):
                ops.append(self.take())
            elif tok in ("(", "[", "√") or (tok == "|" and self.abs_depth == 0):
                ops.append("")          # producte implícit: 3 (4 − 1), 2√49
            else:
                break
            factors.append(self.power())
        return factors[0] if len(factors) == 1 else Prod(factors, ops)

    def power(self):
        base = self.atom()
        tok = self.peek()
        if tok and (tok[0] in "⁰¹²³⁴⁵⁶⁷⁸⁹" or tok.startswith("^")):
            self.take()
            exp = int(tok.lstrip("^").translate(UNSUP))
            return Pow(base, exp)
        return base

    def atom(self):
        tok = self.take()
        if tok in ("(", "["):
            inner = self.sum()
            self.take(")" if tok == "(" else "]")
            # (−3), (+5) o (7): nombre entre parèntesis
            if len(inner.terms) == 1 and isinstance(inner.terms[0][1], Atom) and not inner.terms[0][1].paren:
                s, a = inner.terms[0]
                if tok == "(":
                    return Atom(-a.v if s == MINUS else a.v, paren=True)
            return Group(inner, tok)
        if tok == "|":
            self.abs_depth += 1
            inner = self.sum()
            self.abs_depth -= 1
            self.take("|")
            return Abs(inner)
        if tok == "√":
            node = self.atom()
            if isinstance(node, Atom):
                return Root(Sum([("+", node)]))
            if isinstance(node, Group):
                return Root(node.inner)
            raise ValueError("Arrel mal escrita")
        if tok and tok[0].isdigit():
            return Atom(int(tok.replace(".", "")))
        raise ValueError(f"Element inesperat: {tok}")


# ---------------------------------------------------------------- escriptura
def show(node) -> str:
    if isinstance(node, Atom):
        if node.paren:
            return "(" + ("+" if node.v >= 0 else "") + fmt(node.v) + ")"
        return fmt(node.v)
    if isinstance(node, Group):
        close = ")" if node.kind == "(" else "]"
        return node.kind + show(node.inner) + close
    if isinstance(node, Root):
        return "<math><msqrt><mtext>" + show(node.inner) + "</mtext></msqrt></math>"
    if isinstance(node, Abs):
        return "|" + show(node.inner) + "|"
    if isinstance(node, Pow):
        return show(node.base) + str(node.exp).translate(SUP)
    if isinstance(node, Prod):
        out = show(node.factors[0])
        for op, f in zip(node.ops, node.factors[1:]):
            right = show(f)
            if op == "" and (right[:1] in "([|" or right.startswith("<math")):
                out += " " + right
            else:
                out += f" {op or '·'} " + right
        return out
    if isinstance(node, Sum):
        parts = []
        for k, (s, t) in enumerate(node.terms):
            body = show(t)
            if k == 0:
                parts.append((MINUS if s == MINUS else ("+" if node.explicit else "")) + body)
            else:
                parts.append(f" {s} " + body)
        return "".join(parts)
    raise TypeError(node)


# ---------------------------------------------------------------- càlcul
def is_number(sum_node: Sum):
    return len(sum_node.terms) == 1 and isinstance(sum_node.terms[0][1], Atom)


def number_value(sum_node: Sum) -> int:
    s, a = sum_node.terms[0]
    return -a.v if s == MINUS else a.v


def as_atom(v: int) -> Atom:
    return Atom(v, paren=v < 0)


def divide(a: int, b: int) -> int:
    if b == 0 or a % b:
        raise NoEnter(f"La divisió {fmt(a)} : {fmt(b)} no és exacta: no té quocient enter")
    return a // b


def walk_groups(node, fn):
    """Substitueix els grups del nivell actual (sense entrar-hi) amb fn."""
    if isinstance(node, (Group, Root, Abs)):
        return fn(node)
    if isinstance(node, Pow):
        return Pow(walk_groups(node.base, fn), node.exp)
    if isinstance(node, Prod):
        return Prod([walk_groups(f, fn) for f in node.factors], node.ops)
    if isinstance(node, Sum):
        return Sum([(s, walk_groups(t, fn)) for s, t in node.terms], node.explicit)
    return node


def has_group(node):
    found = []
    walk_groups(node, lambda g: found.append(g) if isinstance(g, Group) or not is_number(g.inner) else None or g)
    return bool(found)


def step_groups(node, sum_mode):
    def fn(g):
        if not isinstance(g, Group):
            if is_number(g.inner):
                return g
            inner = step(g.inner, sum_mode)
            return type(g)(inner if inner is not None else g.inner)
        inner = step(g.inner, sum_mode)
        if inner is None:
            inner = g.inner
        if is_number(inner):
            return as_atom(number_value(inner))
        return Group(inner, g.kind)
    return walk_groups(node, fn)


def step_powers(node):
    changed = []

    def rec(n):
        if isinstance(n, Pow) and isinstance(n.base, Atom):
            changed.append(1)
            return as_atom(n.base.v ** n.exp)
        if isinstance(n, Pow):
            return Pow(rec(n.base), n.exp)
        if isinstance(n, Root) and is_number(n.inner):
            v = number_value(n.inner)
            r = int(round(abs(v) ** .5))
            if v < 0 or r * r != v:
                raise NoEnter(f"√{fmt(v)} no és un nombre enter")
            changed.append(1)
            return Atom(r)
        if isinstance(n, Abs) and is_number(n.inner):
            changed.append(1)
            return Atom(abs(number_value(n.inner)))
        if isinstance(n, Prod):
            return Prod([rec(f) for f in n.factors], n.ops)
        if isinstance(n, Sum):
            return Sum([(s, rec(t)) for s, t in n.terms], n.explicit)
        return n
    out = rec(node)
    return out if changed else None


def step_products(node):
    changed = []

    def rec(n):
        if isinstance(n, Prod) and all(isinstance(f, Atom) for f in n.factors):
            a, b = n.factors[0].v, n.factors[1].v
            v = divide(a, b) if n.ops[0] == ":" else a * b
            changed.append(1)
            rest_f, rest_o = n.factors[2:], n.ops[1:]
            if not rest_f:
                return as_atom(v)
            return Prod([as_atom(v)] + rest_f, rest_o)
        if isinstance(n, Sum):
            terms = []
            for s, t in n.terms:
                # −4 : (−2): el signe menys va amb el primer nombre
                if (not terms and s == MINUS and isinstance(t, Prod) and all(isinstance(f, Atom) for f in t.factors)
                        and not t.factors[0].paren):
                    t = rec(Prod([Atom(-t.factors[0].v, paren=True)] + t.factors[1:], t.ops))
                    s = "+"
                    if isinstance(t, Atom) and t.v < 0 and not terms:
                        s, t = MINUS, Atom(-t.v)
                    elif isinstance(t, Atom) and t.v >= 0:
                        t = Atom(t.v)
                    terms.append((s, t))
                else:
                    terms.append((s, rec(t)))
            return Sum(terms, n.explicit)
        return n
    out = rec(node)
    return out if changed else None


def step_signs(node: Sum):
    has_paren = any(isinstance(t, Atom) and t.paren for _, t in node.terms)
    if not has_paren and not (node.explicit and len(node.terms) == 1):
        return None
    if not all(isinstance(t, Atom) for _, t in node.terms):
        return None
    terms = []
    for s, a in node.terms:
        v = -a.v if s == MINUS else a.v
        terms.append((MINUS if v < 0 else "+", Atom(abs(v))))
    return Sum(terms)


def step_sum(node: Sum, mode: str):
    if len(node.terms) < 2 or not all(isinstance(t, Atom) and not t.paren for _, t in node.terms):
        return None
    vals = [(-a.v if s == MINUS else a.v) for s, a in node.terms]
    use_group = mode == "agrupa" or (mode == "auto" and len(vals) >= 5)
    if use_group and len(vals) >= 3:
        pos = [v for v in vals if v > 0]
        neg = [v for v in vals if v < 0]
        ordered = pos + neg + [v for v in vals if v == 0]
        if ordered != vals and pos and neg:
            return Sum([(MINUS if v < 0 else "+", Atom(abs(v))) for v in ordered])
        if len(pos) > 1 or len(neg) > 1:
            p, n = sum(pos), sum(neg)
            terms = []
            if pos:
                terms.append(("+", Atom(p)))
            if neg:
                terms.append((MINUS, Atom(-n)))
            if len(terms) == 2 or len(vals) > 1 and len(terms) == 1 and (len(pos) > 1 or len(neg) > 1):
                return Sum(terms)
    v = vals[0] + vals[1]
    rest = vals[2:]
    allv = [v] + rest
    return Sum([(MINUS if x < 0 else "+", Atom(abs(x))) for x in allv])


def step(node: Sum, sum_mode="auto"):
    """Un pas de càlcul. Retorna None si ja és un nombre."""
    if is_number(node) and not node.terms[0][1].paren and not node.explicit:
        return None
    if has_group(node):
        return step_groups(node, sum_mode)
    for fn in (step_powers, step_products):
        out = fn(node)
        if out is not None:
            return out
    out = step_signs(node)
    if out is not None:
        return out
    return step_sum(node, sum_mode)


def desenvolupa(expr: str, mode="auto"):
    """Llista de línies: l'expressió i cada pas començant amb «=»."""
    node = Parser(expr).parse()
    lines = [show(node)]
    for _ in range(60):
        try:
            nxt = step(node, mode)
        except NoEnter as e:
            lines.append("# " + str(e) + ".")
            return lines, None
        if nxt is None:
            break
        text = show(nxt)
        if is_number(nxt):
            text = fmt(number_value(nxt))
            if lines[-1].lstrip("= ").strip("()+") == text.lstrip("+"):
                lines.pop() if len(lines) > 1 else None
        if text != lines[-1].lstrip("= "):
            lines.append("= " + text)
        node = nxt
    return lines, number_value(node)


def valor(expr: str) -> int:
    return desenvolupa(expr)[1]


if __name__ == "__main__":
    import sys
    for e in sys.argv[1:]:
        ls, v = desenvolupa(e)
        print("\n".join(ls), "\n  →", v, "\n")
