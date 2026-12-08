"""Regenera els bancs amb solucions pas a pas.

    python3 eines/construeix.py

- temes/1r/nombres-enters.js: hi afegeix les solucions (solucions_nombres_enters.py),
  hi corregeix els enunciats mal copiats i hi afegeix els que faltaven del llibre.
- temes/1r/operacions-combinades.js: banc nou amb els 120 exercicis del PDF.
"""
import base64
import gzip
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

from pas_a_pas import Parser, desenvolupa, fmt, show  # noqa: E402
import operacions_combinades as oc  # noqa: E402
import solucions_nombres_enters as sne  # noqa: E402

SUP = str.maketrans("0123456789+−-()nm", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁽⁾ⁿᵐ")


def load(path):
    text = path.read_text(encoding="utf-8-sig")
    m = re.search(r'receivePissarraBank\s*\(\s*"([^"]+)"\s*,', text)
    body = text[m.end():].rstrip().rstrip(";").rstrip()
    assert body.endswith(")")
    return text[:m.start()], m[1], json.loads(body[:-1])


def save(path, header, bank_id, entries):
    data = json.dumps(entries, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    path.write_text(f'{header}receivePissarraBank("{bank_id}",{data});\n', encoding="utf-8")


def preview_from(markup):
    """Text pla per al cercador, sense perdre arrels ni exponents."""
    def root(m):
        inner = re.sub(r"<[^>]+>", "", m[1]).strip()
        simple = re.fullmatch(r"[+−-]?\d[\d.]*", inner)
        return "√" + (inner if simple else "(" + inner + ")")
    text = re.sub(r"<msqrt>(.*?)</msqrt>", root, markup, flags=re.S)

    def sup(m):
        inner = re.sub(r"<[^>]+>", "", m[1])
        compact = inner.replace(" ", "")
        if all(c in "0123456789+−-()nm" for c in compact):
            return compact.translate(SUP)
        return "^(" + inner + ")"
    text = re.sub(r"<sup>(.*?)</sup>", sup, text, flags=re.S)
    text = re.sub(r"<br\s*/?>", " ", text)
    text = re.sub(r"</(p|li|tr|div|h\d)>", " ", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = (text.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
            .replace("&nbsp;", " "))
    return re.sub(r"[ \t]+", " ", text).strip()


def table(rows, head=None):
    out = "<div><table>"
    if head:
        out += "<thead><tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr></thead>"
    out += "<tbody>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody>"
    return out + "</table></div>"


def entry(markup, page, chapter, solution):
    return {"markup": markup, "preview": preview_from(markup), "page": page, "chapter": chapter,
            "solution": solution}


# ------------------------------------------------------------ nombres enters
def nombres_enters():
    path = ROOT / "temes" / "1r" / "nombres-enters.js"
    header, bank_id, items = load(path)
    # Torna a l'ordre original (si ja s'havia executat abans) perquè els índexs de sne.S hi coincideixin.
    added = ("<em>Problema resolt.</em>", "<strong>Quadrats màgics.</strong>", "<strong>Nous quadrats màgics.</strong>",
             "<strong>Daus.</strong>", "<strong>Utilitza un gràfic.</strong>", "<strong>Experimenta, tempteja")
    items = [x for x in items if not any(mark in x["markup"] for mark in added)]
    assert len(items) == 148, len(items)
    for item in items:
        item.pop("solution", None)
    for index, solution in sne.S.items():
        items[index]["solution"] = solution

    # Activitat 1 de «Som solidaris?»: faltaven l'ajuda, la taula i l'apartat b).
    som = items[143]
    if "Cedides" not in som["markup"]:
        som["markup"] = som["markup"].replace(
            "<p>a) Feu un inventari per esbrinar quantes peces de roba ha recollit l’Anna al final del dia.</p>",
            "<p>a) Feu un inventari per esbrinar quantes peces de roba ha recollit l’Anna al final del dia.</p>"
            "<p><em>Un inventari és una taula en què escrivim els guanys i les pèrdues que tenim.</em></p>"
            + table([["Matí", "10", "", ""], ["Tarda", "", "", ""], ["Vespre", "", "", ""], ["Total", "", "", ""]],
                    ["Peces de roba", "Recollides", "Cedides o malmeses", "Total"])
            + "<p>b) Si l’Anna no s’hagués compromès amb la Teresa, quantes peces de roba hauria recollit?</p>")

    # Previsualitzacions: abans s'hi perdien les arrels (√) i els exponents.
    for item in items:
        if "<math" in item["markup"] or "<sup" in item["markup"]:
            item["preview"] = preview_from(item["markup"])

    raquel = entry(
        "<p><strong>37.</strong> <em>Problema resolt.</em> Tempteja, assaja, posa exemples.</p>"
        "<p>La Raquel i en Toni llancen un dau. Si surt més de tres, la Raquel s’anota cinc punts i en Toni "
        "se’n treu quatre, i, en cas contrari, fan al revés. Després de deu tirades, la Raquel té 23 punts. "
        "Quants en té en Toni?</p>",
        "83", "Exercita les teves competències",
        [{"result": "En Toni té −13 punts", "steps": [
            "# Provem quantes tirades guanya la Raquel (+5) i quantes en perd (−4).",
            "6 guanyades i 4 perdudes: 6 · (+5) + 4 · (−4) = 30 − 16 = 14 (no arriba a 23)",
            "7 guanyades i 3 perdudes: 7 · (+5) + 3 · (−4) = 35 − 12 = 23 ✓",
            "Toni: 3 · (+5) + 7 · (−4) = 15 − 28 = −13"]}])

    taller = [
        entry("<p><strong>Quadrats màgics.</strong> En un quadrat màgic, la suma de qualsevol fila, columna o "
              "diagonal és sempre la mateixa. Aquest és el quadrat xinès, el més antic que es coneix:</p>"
              + table([["4", "9", "2"], ["3", "5", "7"], ["8", "1", "6"]])
              + "<p>Construeix un quadrat màgic de 3 × 3 amb els nombres enters compresos entre el −4 i el +4.</p>"
              "<p><em>Pista: quant valdrà la suma de cada línia, si restes 5 de cada casella del quadrat màgic "
              "de l’esquerra?</em></p>",
              "84", "Taller de matemàtiques",
              [{"result": "−1, 4, −3 · −2, 0, 2 · 3, −4, 1 (suma 0)", "steps": [
                  "# Restem 5 a cada casella: la suma de cada línia passa de 15 a 15 − 3 · 5 = 0.",
                  "−1 4 −3", "−2 0 2", "3 −4 1",
                  "Cada fila, columna i diagonal suma 0."]}]),
        entry("<p><strong>Nous quadrats màgics.</strong> Comprova que tots els quadrats són màgics i descriu "
              "com s’han obtingut.</p>"
              + table([["16", "3", "2", "13"], ["5", "10", "11", "8"], ["9", "6", "7", "12"], ["4", "15", "14", "1"]])
              + "<p>× 2 →</p>"
              + table([["32", "6", "4", "26"], ["10", "20", "22", "16"], ["18", "12", "14", "24"], ["8", "30", "28", "2"]])
              + "<p>− 8 →</p>"
              + table([["8", "−5", "−6", "5"], ["−3", "2", "3", "0"], ["1", "−2", "−1", "4"], ["−4", "7", "6", "−7"]])
              + "<p>Suma dels dos anteriors →</p>"
              + table([["40", "1", "−2", "31"], ["7", "22", "25", "16"], ["19", "10", "13", "28"], ["4", "37", "34", "−5"]]),
              "84", "Taller de matemàtiques",
              [{"result": "Sumes: 34, 68, 2 i 70", "steps": [
                  "Original: 16 + 3 + 2 + 13 = 34",
                  "Multiplicant per 2 cada casella: 34 · 2 = 68",
                  "Restant 8 a cada casella: 34 − 4 · 8 = 34 − 32 = 2",
                  "Sumant casella a casella els dos anteriors: 68 + 2 = 70"]}]),
        entry("<p><strong>Daus.</strong> La Sara i en Dídac tiren dos daus idèntics, amb les cares "
              "+1, +2, +3, −1, −2 i −3.</p><p>En Dídac diu: «Guanyo si sumen 1.» La Sara diu: «I jo, si sumen 2.»</p>"
              "<p>Qui té més possibilitats de guanyar? Explica per què.</p>",
              "84", "Taller de matemàtiques",
              [{"result": "En Dídac (4 casos contra 3)", "steps": [
                  "Sumen 1: (+2, −1), (−1, +2), (+3, −2), (−2, +3) → 4 casos",
                  "Sumen 2: (+1, +1), (+3, −1), (−1, +3) → 3 casos",
                  "# De 36 combinacions possibles, en Dídac en té 4 i la Sara 3.",
                  "En Dídac té més possibilitats."]}]),
        entry("<p><strong>Utilitza un gràfic.</strong> Soc la Sofia i tinc una germana més que germans. "
              "Quantes germanes més que germans té el meu bessó Eduard?</p>",
              "85", "Entrena’t i posa’t a prova",
              [{"result": "3 germanes més que germans", "steps": [
                  "# Per exemple: la Sofia té 3 germanes i 2 germans (un és l’Eduard).",
                  "Germanes de l’Eduard: les 3 + la Sofia = 4",
                  "Germans de l’Eduard: 2 − 1 (ell mateix) = 1",
                  "4 − 1 = 3"]}]),
        entry("<p><strong>Experimenta, tempteja, fes proves.</strong> L’Andrea diu que amb la balança i els "
              "tres pesos (20 kg, 15 kg i un de petit) pot aconseguir exactament un quilo d’un sac de sorra. "
              "De quants quilos és el pes petit? Com ho farà?</p>",
              "85", "Entrena’t i posa’t a prova",
              [{"result": "4 kg (o bé 6 kg)", "steps": [
                  "Amb 4 kg: 20 − 15 − 4 = 1",
                  "# 20 kg en un plat; 15 kg + 4 kg + sorra a l’altre fins que s’equilibri.",
                  "Amb 6 kg: 15 + 6 − 20 = 1",
                  "# 15 kg + 6 kg en un plat; 20 kg + sorra a l’altre."]}]),
    ]

    anchor_125, anchor_131 = items[125], items[131]
    items.insert(items.index(anchor_125), raquel)
    pos = items.index(anchor_131)
    items[pos:pos] = taller
    save(path, header, bank_id, items)
    return len(items), sum(1 for x in items if x.get("solution"))


# ------------------------------------------------------------ operacions combinades
def operacions_combinades():
    entries = []
    for n, (expr, sol) in enumerate(zip(oc.SENSE + oc.AMB, oc.SOLUCIONS), 1):
        lines, value = desenvolupa(expr)
        assert value == sol, (n, value, sol)
        pretty = show(Parser(expr).parse())
        chapter = "Sense potències ni arrels" if n <= 60 else "Amb potències i arrels"
        markup = f"<p><strong>{n}.</strong> {pretty} =</p>"
        entries.append({"markup": markup, "preview": preview_from(markup), "page": "", "chapter": chapter,
                        "solution": [{"result": fmt(value), "steps": lines}]})
    save(ROOT / "temes" / "1r" / "operacions-combinades.js", "// Tema: Operacions combinades\n",
         "operacions-combinades", entries)
    return len(entries)


def apply_solver(rel, solver, fix=None):
    """Afegeix solucions a tots els enunciats d'un banc amb un resolutor automàtic."""
    path = ROOT / "temes" / rel
    header, bank_id, items = load(path)
    failed = []
    for i, item in enumerate(items):
        if fix:
            item["markup"] = fix(item["markup"])
        try:
            sol = solver(item)
        except Exception as error:  # noqa: BLE001 — es llisten al final
            failed.append((i, f"{type(error).__name__}: {error}"))
            continue
        if sol:
            item["solution"] = sol
        else:
            item.pop("solution", None)
    save(path, header, bank_id, items)
    done = sum(1 for x in items if x.get("solution"))
    print(f"{rel}: {done}/{len(items)} amb solució", *(f"\n   sense: {i} {e}" for i, e in failed[:12]))
    return failed


def apply_table(rel, table, fix=None):
    counter = iter(range(10 ** 6))
    return apply_solver(rel, lambda item: table.get(next(counter)), fix)


def embed(bank_ids):
    """Copia els bancs dins d'index.html (s'hi recorre si no es pot llegir la carpeta temes/)."""
    path = ROOT / "index.html"
    html = path.read_text(encoding="utf-8")
    for rel in bank_ids:
        bank_id = rel.split("/")[-1]
        _, _, entries = load(ROOT / "temes" / f"{rel}.js")
        raw = json.dumps(entries, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        blob = base64.b64encode(gzip.compress(raw, 9, mtime=0)).decode("ascii")
        tag = f'<script id="bank-{bank_id}" type="application/octet-stream">{blob}</script>'
        pattern = re.compile(r'<script id="bank-' + re.escape(bank_id) + r'" type="application/octet-stream">.*?</script>', re.S)
        if pattern.search(html):
            html = pattern.sub(lambda _: tag, html, count=1)
        else:
            anchor = '<script id="bank-nombres-enters" type="application/octet-stream">'
            html = html.replace(anchor, tag + "\n" + anchor, 1)
    path.write_text(html, encoding="utf-8")


def theory():
    """Fragments de teoria per al tema d'operacions combinades (menú Insereix → Teoria)."""
    path = ROOT / "index.html"
    html = path.read_text(encoding="utf-8")
    start = html.index("const boardTheory=") + len("const boardTheory=")
    obj, length = json.JSONDecoder().raw_decode(html[start:])
    enters = obj["nombres-enters"]
    pick = [e for e in enters if e["title"].startswith(("4.", "Sumes i restes entre", "5.", "7. Potències"))]
    ordre = {"title": "Ordre de les operacions", "page": "",
             "markup": "<section class=\"box regla\"><p>Per calcular una expressió amb operacions combinades:</p>"
                       "<ol><li>Parèntesis i claudàtors, començant pels de dins.</li>"
                       "<li>Potències i arrels.</li>"
                       "<li>Multiplicacions i divisions, d’esquerra a dreta.</li>"
                       "<li>Sumes i restes.</li></ol>"
                       "<p>20 − (9 − 12) · (+4) = 20 − (−3) · (+4) = 20 − (−12) = 20 + 12 = 32</p></section>"}
    signes = {"title": "Regla dels signes (resum)", "page": "",
              "markup": "<section class=\"box regla\"><p>Producte i quocient:  (+)·(+) = +  (−)·(−) = +  "
                        "(+)·(−) = −  (−)·(+) = −</p><p>Treure parèntesis:  +(+a) = +a  +(−a) = −a  "
                        "−(+a) = −a  −(−a) = +a</p><p>Potències de base negativa: exponent parell → positiu; "
                        "exponent senar → negatiu.  (−3)² = 9, però −3² = −9.</p></section>"}
    obj["operacions-combinades"] = [ordre, signes] + pick
    text = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    html = html[:start] + text + html[start + length:]
    path.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    print("nombres-enters:", nombres_enters())
    print("operacions-combinades:", operacions_combinades())
    import problemes_sistemes as ps
    for rel in ("3r/problemes-sistemes-eso.js", "bx/problemes-sistemes-batx.js"):
        apply_solver(rel, lambda item: ps.solve(item["markup"]), ps.fix_markup)
    import inequacions as ineq
    for rel in ("4t/inequacions-eso.js", "bx/inequacions-batx.js"):
        apply_solver(rel, lambda item: ineq.solve(item["markup"]))
    import solucions_logaritmes as slog
    apply_table("bx/logaritmes.js", slog.S)
    import solucions_sistemes as sse
    apply_table("3r/sistemes-equacions.js", sse.S)
    import solucions_funcions as sfu
    apply_table("bx/funcions-elementals.js", sfu.S, sfu.fix_markup)
    import solucions_aritmetics as sar
    apply_table("4t/problemes-aritmetics.js", sar.S)
    import potencies as pot
    apply_solver("bx/potencies-arrels.js", lambda item: pot.solve(item["markup"], item["chapter"]))
    import equacions_no_lineals as enl
    apply_solver("bx/equacions-no-lineals.js", lambda item: enl.solve(item["markup"], item["chapter"]))
    embed(["bx/funcions-elementals", "3r/sistemes-equacions", "4t/problemes-aritmetics", "bx/potencies-arrels", "bx/logaritmes", "bx/equacions-no-lineals", "1r/nombres-enters", "1r/operacions-combinades", "3r/problemes-sistemes-eso", "bx/problemes-sistemes-batx",
           "4t/inequacions-eso", "bx/inequacions-batx"])
    theory()
