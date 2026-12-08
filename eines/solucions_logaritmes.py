"""Solucions escrites a mà del banc temes/bx/logaritmes.js (per posició)."""


def M(result, steps):
    return [{"result": result, "steps": steps + [result] if steps[-1] != result else steps}]


S = {
    0: M("3 log a + log b − 2 log c", [
        "log (a³b/c²) = log (a³b) − log c²", "= log a³ + log b − log c²", "= 3 log a + log b − 2 log c"]),
    1: M("log (x²/y)", ["2 log x − log y = log x² − log y", "= log (x²/y)"]),
    2: M("1", ["log (a²/b) = 2 log a − log b", "= 2 · 2 − 3", "= 1"]),
    3: M("x = 11", ["log₃(x − 2) = 2", "x − 2 = 3²", "x − 2 = 9", "x = 11",
                    "# Comprovem: x − 2 = 9 > 0 ✓", "x = 11"]),
    4: M("És falsa: log x + log y = log (xy)", [
        "# El logaritme d’una suma no és la suma de logaritmes.", "log x + log y = log (xy)",
        "# Per exemple, x = y = 1: log 2 ≠ log 1 + log 1 = 0.",
        "# Només és certa quan x + y = xy, és a dir, per a parelles concretes (com x = y = 2).",
        "És falsa: log x + log y = log (xy)"]),
    5: M("2 log x − ½ log y", ["log (x²/√y) = log x² − log √y", "= 2 log x − log y^(1/2)", "= 2 log x − ½ log y"]),
    6: M("log (b³√a / c)", ["½ log a + 3 log b − log c = log √a + log b³ − log c", "= log (√a · b³) − log c",
                            "= log (b³√a / c)"]),
    7: M("8", ["log (√a/b³) = ½ log a − 3 log b", "= ½ · 4 − 3 · (−2)", "= 2 + 6", "= 8"]),
    8: M("x = 4", ["log₂x + log₂(x − 2) = 3", "log₂[x(x − 2)] = 3", "x(x − 2) = 2³ = 8", "x² − 2x − 8 = 0",
                   "x = [2 ± √(4 + 32)] : 2 = [2 ± 6] : 2", "x₁ = 4   x₂ = −2",
                   "# x = −2 no serveix: log₂(−2) no existeix.", "x = 4"]),
    9: M("(1, 5)", ["# Cada argument ha de ser positiu:", "x − 1 > 0 → x > 1", "5 − x > 0 → x < 5",
                    "Domini: (1, 5)"]),
    10: M("1 + 4 log₅m − log₅n", ["log₅(5m⁴/n) = log₅5 + log₅m⁴ − log₅n", "= 1 + 4 log₅m − log₅n"]),
    11: M("log₂(2x²/√y)", ["1 + 2 log₂x − ½ log₂y = log₂2 + log₂x² − log₂√y", "= log₂(2x²/√y)"]),
    12: M("−5", ["log₃(9b/a³) = log₃9 + log₃b − 3 log₃a", "= 2 + (−1) − 3 · 2", "= 2 − 1 − 6", "= −5"]),
    13: M("x = 1", ["log₅(x + 4) − log₅x = 1", "log₅[(x + 4)/x] = 1", "(x + 4)/x = 5", "x + 4 = 5x",
                    "4 = 4x", "x = 1", "# Comprovem: x = 1 > 0 i x + 4 = 5 > 0 ✓", "x = 1"]),
    14: M("3", ["# Canvi de base: log₄a = log₂a / log₂4", "log₄a = 6 / 2", "= 3"]),
    15: M("3 log₃x + (17/3) log₃y", ["log₃((xy²)³/∛y) = log₃(x³y⁶) − log₃y^(1/3)", "= 3 log₃x + 6 log₃y − ⅓ log₃y",
                                      "= 3 log₃x + (17/3) log₃y"]),
    16: M("log (x³/y⁵)", ["3(log x − 2 log y) + log y = 3 log x − 6 log y + log y", "= 3 log x − 5 log y",
                          "= log x³ − log y⁵", "= log (x³/y⁵)"]),
    17: M("log a = 4, log b = 3", ["log (ab) = log a + log b = 7", "log (a/b) = log a − log b = 1",
                                    "# Sumem les dues igualtats:", "2 log a = 8 → log a = 4",
                                    "log b = 7 − 4 = 3", "log a = 4, log b = 3"]),
    18: M("x = 11/3", ["log₂(x − 1) = log₂(5 − x) + 1", "log₂(x − 1) = log₂(5 − x) + log₂2", "log₂(x − 1) = log₂[2(5 − x)]",
                       "x − 1 = 10 − 2x", "3x = 11", "x = 11/3",
                       "# Comprovem: x − 1 = 8/3 > 0 i 5 − x = 4/3 > 0 ✓", "x = 11/3"]),
    19: M("No: (2, +∞) i (−∞, −2) ∪ (2, +∞)", [
        "log (x − 2) + log (x + 2): x − 2 > 0 i x + 2 > 0 → x > 2", "Domini: (2, +∞)",
        "log (x² − 4): x² − 4 > 0 → x < −2 o x > 2", "Domini: (−∞, −2) ∪ (2, +∞)",
        "# Són iguals només on totes dues existeixen (x > 2).", "No: (2, +∞) i (−∞, −2) ∪ (2, +∞)"]),
    20: M("3 + (3/2) log₂x − ½ log₂y", ["log₂(8√(x³/y)) = log₂8 + ½ log₂(x³/y)", "= 3 + ½(3 log₂x − log₂y)",
                                         "= 3 + (3/2) log₂x − ½ log₂y"]),
    21: M("log (∛b / 10a²)", ["−2 log a + ⅓ log b − 1 = −log a² + log ∛b − log 10", "= log (∛b / (10a²))",
                              "log (∛b / 10a²)"]),
    22: M("14", ["log a + log b = 6", "log a − log b = 2", "# Sumant: 2 log a = 8 → log a = 4; log b = 2",
                 "log (a³b) = 3 log a + log b", "= 3 · 4 + 2", "= 14"]),
    23: M("x = 3", ["2 log₃x = log₃(x + 6)", "log₃x² = log₃(x + 6)", "x² = x + 6", "x² − x − 6 = 0",
                    "x = [1 ± √(1 + 24)] : 2 = [1 ± 5] : 2", "x₁ = 3   x₂ = −2",
                    "# x = −2 no serveix: log₃(−2) no existeix.", "x = 3"]),
    24: M("log (a/b · b/a) = log 1 = 0", ["log (a/b) + log (b/a) = log (a/b · b/a)", "= log 1", "= 0",
                                         "# També: (log a − log b) + (log b − log a) = 0."]),
}
