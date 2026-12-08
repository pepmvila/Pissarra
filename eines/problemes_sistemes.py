"""Solucions dels bancs de problemes de sistemes (3r ESO i 1r Batx), plantilla per plantilla."""
import re
from fractions import Fraction as F

from algebra import MINUS, linear_system, lin, num, poly, quadratic, show_value, wrap


def numbers(markup):
    """Primer nombre de cada fórmula de l'enunciat, en ordre."""
    out = []
    for m in re.findall(r"<math.*?</math>", markup, flags=re.S):
        n = re.search(r"<mn>([\d.,]+)</mn>", m)
        if n:
            out.append(F(n[1].replace(".", "").replace(",", ".")))
    return out


def title(markup):
    return re.search(r"<strong>(.*?)</strong>", markup)[1]


def solution(result, steps):
    return [{"result": result, "steps": steps}]


def plain(text):
    return re.sub(r"<[^>]+>", "", text)


def lsys(intro, e1, e2, answer, check=None):
    steps, x, y = linear_system(e1, e2)
    lines = intro + steps
    if check:
        lines += ["# Comprovació: " + check(x, y)]
    res = answer(x, y)
    return solution(res, lines + [res]), x, y


def need_int(*vals):
    for v in vals:
        if F(v) < 0:
            raise ValueError("solució negativa")


# ----------------------------------------------------------------- lineals
def counting(n, total, a, b, name_x, name_y, what, unit_total):
    intro = [f"# x = {name_x}, y = {name_y}",
             f"# Hi ha {num(n)} {what} en total: x + y = {num(n)}",
             f"# Comptem {unit_total}: {lin([(a, 'x'), (b, 'y')])} = {num(total)}"]
    return lsys(intro, (1, 1, n), (a, b, total),
                lambda x, y: f"{num(x)} {name_x} i {num(y)} {name_y}",
                lambda x, y: f"{num(x)} + {num(y)} = {num(n)};  {num(a)} · {num(x)} + {num(b)} · {num(y)} = {num(total)} ✓")


def solve(markup):
    t = title(markup)
    v = numbers(markup)
    text = plain(markup)
    if t == "Habitacions d’hotel":
        n, l = v
        return counting(n, l, 1, 2, "habitacions individuals", "habitacions dobles", "habitacions", "els llits")[0]
    if t == "Bicicletes i tricicles":
        n, r = v
        return counting(n, r, 2, 3, "bicicletes", "tricicles", "vehicles", "les rodes")[0]
    if t == "Cotxes i motos":
        n, r = v
        return counting(n, r, 4, 2, "cotxes", "motos", "vehicles", "les rodes")[0]
    if t == "Pollastres i vaques":
        n, p = v
        return counting(n, p, 2, 4, "pollastres", "vaques", "animals", "les potes")[0]
    if t == "Piles de joguina":
        n, a, b, p = v
        return counting(n, p, a, b, "joguines de tipus A", "joguines de tipus B", "joguines", "les piles")[0]
    if t == "Monedes":
        n, e = v
        return counting(n, e, 1, 2, "monedes d’1 €", "monedes de 2 €", "monedes", "els euros")[0]
    if t == "Aranyes i vespes":
        n, p = v
        return counting(n, p, 8, 6, "aranyes", "vespes", "animals", "les potes (aranya 8, vespa 6)")[0]
    if t == "Les edats de Maria i Alfons":
        s, d = v
        intro = ["# x = edat de Maria, y = edat d’Alfons", f"x + y = {num(s)}", f"y − x/2 = {num(d)}",
                 f"# Multipliquem la 2a per 2: −x + 2y = {num(2 * d)}"]
        return lsys(intro, (1, 1, s), (-1, 2, 2 * d), lambda x, y: f"Maria té {num(x)} anys i Alfons {num(y)}")[0]
    if t == "Les edats de Pere i Raquel":
        k, s = v
        intro = ["# x = edat d’en Pere, y = edat de na Raquel", "x = 2y  →  x − 2y = 0",
                 f"(x + {num(k)}) + (y + {num(k)}) = {num(s)}  →  x + y = {num(s - 2 * k)}"]
        return lsys(intro, (1, -2, 0), (1, 1, s - 2 * k), lambda x, y: f"En Pere té {num(x)} anys i na Raquel {num(y)}")[0]
    if t == "Les edats de Mariló i Xavier":
        s, k, d = v
        intro = ["# x = edat de na Mariló, y = edat d’en Xavier", f"x + y = {num(s)}",
                 f"y + {num(k)} = x + {num(k)} + {num(d)}  →  −x + y = {num(d)}",
                 "# Els anys que passen se sumen a tots dos: la diferència d’edat no canvia."]
        return lsys(intro, (1, 1, s), (-1, 1, d), lambda x, y: f"Na Mariló té {num(x)} anys i en Xavier {num(y)}")[0]
    if t == "Suma i diferència":
        s, d = v
        intro = ["# x = nombre gran, y = nombre petit"]
        return lsys(intro, (1, 1, s), (1, -1, d), lambda x, y: f"Els nombres són {num(x)} i {num(y)}")[0]
    if t == "Doble i triple":
        s, k = v
        intro = ["# x = primer nombre, y = segon nombre"]
        return lsys(intro, (1, 1, s), (2, 3, k), lambda x, y: f"Els nombres són {num(x)} i {num(y)}")[0]
    if t == "Intercanvi de xifres":
        s, d = v
        smaller = "més petit" in text
        intro = ["# x = xifra de les desenes, y = xifra de les unitats",
                 "# El nombre és 10x + y; amb les xifres intercanviades, 10y + x.", f"x + y = {num(s)}"]
        if smaller:
            intro += [f"10y + x = 10x + y − {num(d)}  →  9x − 9y = {num(d)}  →  x − y = {num(d / 9)}"]
            e2 = (1, -1, d / 9)
        else:
            intro += [f"10y + x = 10x + y + {num(d)}  →  9y − 9x = {num(d)}  →  −x + y = {num(d / 9)}"]
            e2 = (-1, 1, d / 9)
        return lsys(intro, (1, 1, s), e2, lambda x, y: f"El nombre és {num(10 * x + y)}")[0]
    if t == "Els discos de Rosa i Beatriu":
        tot, g = v
        intro = ["# x = discos de na Rosa, y = discos de na Beatriu", f"x + y = {num(tot)}",
                 f"x − {num(g)} = 3(y + {num(g)})  →  x − 3y = {num(4 * g)}"]
        return lsys(intro, (1, 1, tot), (1, -3, 4 * g), lambda x, y: f"Na Rosa té {num(x)} discos i na Beatriu {num(y)}")[0]
    if t == "Els sacs de l’ase i la mula":
        intro = ["# x = sacs de la mula, y = sacs de l’ase",
                 "x + 1 = 2(y − 1)  →  x − 2y = −3", "x − 1 = y + 1  →  x − y = 2"]
        return lsys(intro, (1, -2, -3), (1, -1, 2), lambda x, y: f"La mula duu {num(x)} sacs i l’ase {num(y)}")[0]
    if t == "Perímetre d’un rectangle":
        p, d = v
        intro = ["# x = llarg, y = ample", f"2x + 2y = {num(p)}  →  x + y = {num(p / 2)}", f"x = y + {num(d)}  →  x − y = {num(d)}"]
        return lsys(intro, (1, 1, p / 2), (1, -1, d), lambda x, y: f"Fa {num(x)} m de llarg i {num(y)} m d’ample")[0]
    if t == "Les bases d’un trapezi":
        h, a = v
        intro = ["# x = base gran, y = base petita", "x = 3y  →  x − 3y = 0",
                 f"(x + y) · {num(h)} : 2 = {num(a)}  →  x + y = {num(2 * a / h)}"]
        return lsys(intro, (1, -3, 0), (1, 1, 2 * a / h), lambda x, y: f"Base gran {num(x)} cm i base petita {num(y)} cm")[0]
    if t == "Triangle isòsceles":
        p, d = v
        intro = ["# x = cada costat igual, y = costat desigual", f"2x + y = {num(p)}", f"x = 2y + {num(d)}  →  x − 2y = {num(d)}"]
        return lsys(intro, (2, 1, p), (1, -2, d), lambda x, y: f"Costats iguals {num(x)} cm i costat desigual {num(y)} cm")[0]
    if t == "Mescla de farines":
        p1, p2, q, pm = v
        intro = [f"# x = kg de farina de {num(p1)} €/kg, y = kg de farina de {num(p2)} €/kg",
                 f"x + y = {num(q)}", f"{lin([(p1, 'x'), (p2, 'y')])} = {num(pm)} · {num(q)} = {num(pm * q)}"]
        return lsys(intro, (1, 1, q), (p1, p2, pm * q),
                    lambda x, y: f"{num(x)} kg de {num(p1)} €/kg i {num(y)} kg de {num(p2)} €/kg")[0]
    if t == "Entrepans i refrescos":
        a, b = v
        intro = ["# x = preu d’un entrepà, y = preu d’un refresc"]
        return lsys(intro, (2, 1, a), (3, 2, b), lambda x, y: f"Entrepà {num(x)} € i refresc {num(y)} €")[0]
    if t == "Un concurs de preguntes":
        e, p, n, f = v
        intro = ["# x = encerts, y = errors", f"x + y = {num(n)}", f"{num(e)}x − {num(p)}y = {num(f)}"]
        return lsys(intro, (1, 1, n), (e, -p, f), lambda x, y: f"N’ha encertat {num(x)} (i n’ha fallat {num(y)})")[0]
    if t == "Un vianant i una ciclista":
        if len(v) == 3:
            v1, v2, d = v
            m = F(0)
        else:
            v1, m, v2, d = v
        h = m / 60
        steps = ["# t = temps que camina el vianant (h). La ciclista va " +
                 (f"{num(m)} min = {num(h)} h menys: t − {num(h)}." if m else "el mateix temps."),
                 "# Quan es troben, entre tots dos han fet tot el camí:"]
        if m:
            steps += [f"{num(v1)}t + {num(v2)}(t − {num(h)}) = {num(d)}",
                      f"{num(v1 + v2)}t − {num(v2 * h)} = {num(d)}", f"{num(v1 + v2)}t = {num(d + v2 * h)}"]
        else:
            steps += [f"{num(v1)}t + {num(v2)}t = {num(d)}", f"{num(v1 + v2)}t = {num(d)}"]
        tt = (d + v2 * h) / (v1 + v2)
        dist_b = v2 * (tt - h)
        steps += [f"t = {num(tt)} h = {num(tt * 60)} min",
                  f"# Distància a B: la que ha fet la ciclista: {num(v2)} · {num(tt - h)} = {num(dist_b)} km",
                  f"Camina {num(tt * 60)} min i es troben a {num(dist_b)} km de B"]
        return solution(steps[-1], steps)
    if t == "Dos cotxes en el mateix sentit":
        v1, m, v2 = v
        h = m / 60
        steps = [f"# t = temps del segon cotxe (h). El primer ha corregut {num(h)} h més: t + {num(h)}.",
                 "# Quan l’atrapa, han recorregut la mateixa distància:",
                 f"{num(v2)}t = {num(v1)}(t + {num(h)})", f"{num(v2)}t = {num(v1)}t + {num(v1 * h)}",
                 f"{num(v2 - v1)}t = {num(v1 * h)}"]
        tt = v1 * h / (v2 - v1)
        steps += [f"t = {num(tt)} h = {num(tt * 60)} min", f"# Distància: {num(v2)} · {num(tt)} = {num(v2 * tt)} km",
                  f"Tarda {num(tt * 60)} min i l’atrapa a {num(v2 * tt)} km d’A"]
        return solution(steps[-1], steps)
    # ------------------------------------------------------------- segon grau
    if t == "Àrea i perímetre d’un rectangle":
        a, p = v
        s = p / 2
        return sum_product(s, a, ["# x, y = costats del rectangle", f"x · y = {num(a)}",
                                  f"2x + 2y = {num(p)}  →  x + y = {num(s)}"],
                           lambda x, y: f"Fa {num(x)} cm × {num(y)} cm")
    if t == "Dues qualificacions":
        s, prod = v
        return sum_product(s, prod, ["# x = nota de Matemàtiques, y = nota de Llengua", f"x + y = {num(s)}", f"x · y = {num(prod)}"],
                           lambda x, y: f"Un {num(x)} i un {num(y)} (en qualsevol ordre)", both=True)
    if t == "Catets d’un triangle rectangle":
        hyp, s = v
        return sum_squares(s, hyp * hyp, ["# x, y = catets", f"x + y = {num(s)}", f"x² + y² = {num(hyp)}² = {num(hyp * hyp)}"],
                           lambda x, y: f"Catets {num(x)} i {num(y)} cm; àrea = {num(x)} · {num(y)} : 2 = {num(x * y / 2)} cm²",
                           result=lambda x, y: f"{num(x * y / 2)} cm²")
    if t == "La diagonal d’un rectangle":
        d, p = v
        return sum_squares(p / 2, d * d, ["# x, y = costats", f"x² + y² = {num(d)}² = {num(d * d)}",
                                          f"2x + 2y = {num(p)}  →  x + y = {num(p / 2)}"],
                           lambda x, y: f"Els costats fan {num(x)} cm i {num(y)} cm")
    if t == "Dos nombres naturals":
        d, s2 = v
        return diff_squares(d, s2)
    if t == "Cartell amb marge":
        p, m, a = v
        s = p / 2
        # (x − 2m)(s − x − 2m) = a
        intro = ["# x, y = costats del cartell", f"2x + 2y = {num(p)}  →  y = {num(s)} − x",
                 f"# Sense el marge, cada costat fa {num(2 * m)} cm menys:",
                 f"(x − {num(2 * m)})(y − {num(2 * m)}) = {num(a)}",
                 f"(x − {num(2 * m)})({num(s - 2 * m)} − x) = {num(a)}"]
        k = s - 2 * m
        # −x² + (k + 2m)x − 2mk − a = 0  →  x² − (k+2m)x + (2mk + a) = 0
        b, c = -(k + 2 * m), 2 * m * k + a
        intro.append(f"{poly([1, b, c])} = 0")
        return finish_quadratic(intro, 1, b, c, lambda x: s - x, lambda x, y: x > 2 * m and y > 2 * m,
                                lambda x, y: f"Els costats fan {num(x)} cm i {num(y)} cm")
    raise KeyError(t)


def finish_quadratic(intro, a, b, c, other, valid, answer, result=None, both=False):
    steps, roots = quadratic(a, b, c)
    lines = intro + steps
    good = []
    for r in roots or []:
        o = other(r)
        if valid(r, o):
            good.append((r, o))
    if not good:
        raise ValueError("sense solució vàlida")
    x, y = max(good[0], good[-1]) if not both else good[0]
    x, y = max(x, y), min(x, y)
    if len(roots) == 2 and len(good) == 2 and {good[0][0], good[0][1]} == {good[1][0], good[1][1]}:
        lines.append(f"# Les dues solucions donen els mateixos valors: {num(x)} i {num(y)}.")
    for r in roots:
        if all(r != g[0] for g in good):
            lines.append(f"# x = {num(r)} no serveix (dona un valor negatiu o no vàlid).")
    final = answer(x, y)
    lines.append(final)
    return solution(result(x, y) if result else final, lines)


def sum_product(s, prod, intro, answer, both=False):
    # y = s − x  →  x(s − x) = prod  →  x² − s x + prod = 0
    intro = intro + ["# Aïllem y = " + f"{num(s)} − x i substituïm:", f"x({num(s)} − x) = {num(prod)}",
                     f"{poly([1, -s, prod])} = 0"]
    return finish_quadratic(intro, 1, -s, prod, lambda x: s - x, lambda x, y: x > 0 and y > 0, answer, both=both)


def sum_squares(s, q, intro, answer, result=None):
    # y = s − x  →  x² + (s − x)² = q  →  2x² − 2s x + s² − q = 0
    intro = intro + [f"# Aïllem y = {num(s)} − x i substituïm:", f"x² + ({num(s)} − x)² = {num(q)}",
                     f"x² + {num(s * s)} − {num(2 * s)}x + x² = {num(q)}", f"{poly([2, -2 * s, s * s - q])} = 0"]
    return finish_quadratic(intro, 2, -2 * s, s * s - q, lambda x: s - x, lambda x, y: x > 0 and y > 0, answer, result)


def diff_squares(d, q):
    intro = ["# x = nombre gran, y = nombre petit", f"x − y = {num(d)}", f"x² + y² = {num(q)}",
             f"# Aïllem x = y + {num(d)} i substituïm:", f"(y + {num(d)})² + y² = {num(q)}",
             f"y² + {num(2 * d)}y + {num(d * d)} + y² = {num(q)}", f"{poly([2, 2 * d, d * d - q], 'y')} = 0"]
    steps, roots = quadratic(2, 2 * d, d * d - q, "y")
    good = [r for r in roots if r > 0 and r.denominator == 1]
    if not good:
        raise ValueError("sense solució natural")
    y = good[0]
    lines = intro + steps
    for r in roots:
        if r not in good:
            lines.append(f"# y = {num(r)} no és natural.")
    final = f"Els nombres són {num(y + d)} i {num(y)}"
    lines += [f"x = {num(y)} + {num(d)} = {num(y + d)}", final]
    return solution(final, lines)


def fix_markup(markup):
    """Dos cartells del banc tenien una àrea útil de 0 cm²: hi posem una àrea amb solució."""
    if title(markup) != "Cartell amb marge":
        return markup
    p, m, a = numbers(markup)
    if a != 0:
        return markup
    area = {34: 40, 20: 8}.get(int(p))
    return re.sub(r"(<mn>)0(</mn>)", lambda g: f"{g[1]}{area}{g[2]}", markup, count=1) if area else markup
