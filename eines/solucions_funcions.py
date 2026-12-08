"""Solucions del banc temes/bx/funcions-elementals.js (per posició)."""
import sympy as sp

from funcions import (E, L, M, P, abs_piecewise, domain, general3, hyperbola, lin_interp, newton3, parabola,
                      radical, x)
from mathml import num, pretty

S = {}

S[1] = L(M("Fals", ["Fals: per exemple, el domini de y = x² és ℝ."]),
         M("Cert", ["Cert: cal x ≥ 0."]),
         M("Cert", ["Cert: cal −x ≥ 0, és a dir, x ≤ 0."]))
S[2] = L(domain("x**3-2*x+3", ["Polinomi: existeix per a tot x."]),
         domain("1/x", ["Denominador ≠ 0: x ≠ 0"]),
         domain("1/x**2", ["x² ≠ 0: x ≠ 0"]),
         domain("1/(x**2-4)", ["x² − 4 ≠ 0: x ≠ ±2"]),
         M("Dom = ℝ", ["L’arrel cúbica existeix per a qualsevol nombre: Dom = ℝ"]),
         domain("1/sqrt(x**2-1)", ["x² − 1 > 0 (no pot ser 0 perquè és al denominador)", "x < −1 o x > 1"]),
         domain("(x**2-4*x+3)/(x**3-4*x**2+3*x)", ["x³ − 4x² + 3x = x(x − 1)(x − 3) ≠ 0", "x ≠ 0, 1, 3"]),
         domain("(x-3)/(x**2+x+1)", ["x² + x + 1 no s’anul·la mai (discriminant 1 − 4 < 0)"]),
         domain("sqrt(x**3-2*x**2+x-2)", ["x³ − 2x² + x − 2 = (x − 2)(x² + 1) ≥ 0", "x² + 1 > 0 sempre → x − 2 ≥ 0"]),
         domain("log(x**3-2*x**2+x-2)", ["(x − 2)(x² + 1) > 0 → x > 2"]),
         domain("(x**2-4*x+3)/(x**2+1)", ["x² + 1 no s’anul·la mai"]),
         domain("log(x**3-6*x**2+8*x)", ["x³ − 6x² + 8x = x(x − 2)(x − 4) > 0", "Estudi del signe: positiu a (0, 2) i a (4, +∞)"]),
         domain("log(x-3)/sqrt(x**2-7*x+10)", ["x − 3 > 0 → x > 3", "x² − 7x + 10 = (x − 2)(x − 5) > 0 → x < 2 o x > 5",
                                               "Les dues alhora: x > 5"]),
         M("Dom = [5, +∞)", ["x − 3 > 0 → x > 3", "log(x − 3) ≠ 0 → x ≠ 4", "(x − 2)(x − 5) ≥ 0 → x ≤ 2 o x ≥ 5",
                             "Totes alhora: x ≥ 5"]))
S[3] = [M("Segment de (1, 5) (buit) a (4, −1) (ple)", ["y = −2x + 7 és una recta de pendent −2",
                                                       "x = 1 → y = 5 (punt buit, l’1 no hi és)", "x = 4 → y = −1 (punt ple)"])]
S[4] = [M("f(x) = −9x/4 + 47/4, x ∈ [0, 10]", ["Pendent: m = (−4 − 5)/(7 − 3) = −9/4", "f(x) = 5 − (9/4)(x − 3)",
                                                 "f(x) = −9x/4 + 47/4", "Extrems: f(0) = 47/4 = 11,75 i f(10) = −43/4 = −10,75"])]
_s, _r = lin_interp((2014, 15200), (2019, 18000), [2015, 2017, 2012, 2022, 2052])
S[5] = L(*[M(r, _s if k == 0 else [_s[1], _s[2 + k]]) for k, r in enumerate(_r)])
_s, _r = lin_interp((60, sp.Rational(57, 10)), (90, sp.Rational(72, 10)), [80, 100, 200], unit=" L")
S[6] = L(*[M(r, _s if k == 0 else [_s[1], _s[2 + k]]) for k, r in enumerate(_r)])
S[7] = L(*[parabola(f) for f in ["x**2-2*x+3", "-x**2-2*x-3", "x**2-6*x+5", "2*x**2-10*x+8", "x**2/3-x+3", "x**2/4+x-2"]])
S[8] = L(parabola("x**2-6*x+1", (2, 5, True, False)), parabola("-x**2+3*x", (0, 4, True, True)),
         M("Paràbola y = x² − 4 sense el tros [−2, 2]", ["Vèrtex (0, −4); talla l’eix X a (±2, 0)",
                                                          "Només es dibuixen les branques amb x < −2 i x > 2 (punts buits a (±2, 0))"]))
_g, _f = general3([(-1, 0), (2, 12), (8, -72)])
_n, _ = newton3([(-1, 0), (2, 12), (8, -72)])
S[9] = L(M(f"y = {pretty(_f)}", _g), M(f"y = {pretty(_f)}", _n))
_n, _f = newton3([(0, 5), (3, 32), (5, 60)])
S[10] = [M(f"(0, 5), (3, 32), (5, 60) → y = {pretty(_f)}", ["f(0) = 5, f(3) = 9 + 18 + 5 = 32, f(5) = 25 + 30 + 5 = 60"] + _n
           + ["És la mateixa paràbola ✓"])]
_n, _f = newton3([(2015, 12300), (2017, 14100), (2020, 15600)])
def _gi(v):
    return f"{round(float(v)):,}".replace(",", ".")


S[11] = [M(f"2016 ≈ {_gi(_f.subs(x, 2016))}; 2018 ≈ {_gi(_f.subs(x, 2018))}; 2012 ≈ {_gi(_f.subs(x, 2012))}; 2022 ≈ {_gi(_f.subs(x, 2022))}",
           _n[:4] + [f"f(2016) ≈ {_gi(_f.subs(x, 2016))} (interpolació)", f"f(2018) ≈ {_gi(_f.subs(x, 2018))} (interpolació)",
                     f"f(2012) ≈ {_gi(_f.subs(x, 2012))} (extrapolació, poc fiable)",
                     f"f(2022) ≈ {_gi(_f.subs(x, 2022))} (extrapolació, poc fiable)"])]
_n, _f = newton3([(60, sp.Rational(57, 10)), (70, 6), (90, sp.Rational(72, 10))])
S[12] = L(*[M(f"{float(_f.subs(x, v)):.2f} L".replace(".", ","), _n + [f"f({v}) = {float(_f.subs(x, v)):.2f} L".replace(".", ",")])
            for v in (80, 100, 200)])
S[13] = L(*[hyperbola(k) for k in (-1, 8, -6, 12, -16)])
S[14] = L(radical("sqrt(4*x)", [0, 1, 4]), radical("sqrt(9*x)", [0, 1, 4]), radical("-sqrt(9*x)", [0, 1, 4]),
          radical("sqrt(-9*x)", [0, -1, -4]),
          M("Dom = ℝ; passa per (0, 0), (1, 2), (−1, −2)", ["y = ∛(8x) = 2∛x", "Punts: (−8, −4), (−1, −2), (0, 0), (1, 2), (8, 4)"]))
S[16] = L(M("D (Q₄: y = πx², x > 0)", ["S = πr²: paràbola des de l’origen"]),
          M("E (PI₂: y = 2/(2 − x))", ["L’augment creix molt quan l’objecte s’acosta al focus."]),
          M("F (R₄: y = √(4x), x > 0)", ["El període creix com l’arrel de la longitud."]),
          M("H (L₃: y = 25πx)", ["V = π · 5² · h = 25πh"]),
          M("A (L₄: y = (3/4)x + 1)", ["1 dm i 0,75 dm per quilo"]),
          M("J (PI₄: y = 6/x, x > 0)", ["llarg · ample = 6"]))
S[17] = [M("Tres trams: recta, paràbola i recta horitzontal",
           ["[−3, 0): y = x + 1, de (−3, −2) (ple) a (0, 1) (buit)",
            "[0, 3]: y = x² − 2x + 1 = (x − 1)², vèrtex (1, 0), de (0, 1) a (3, 4)",
            "(3, 7): y = 4, de (3, 4) (buit) a (7, 4) (buit)"])]
S[18] = [M("Recta fins a x = 1 i paràbola des d’x = 1", ["x < 1: y = 2x + 1, punts (−1, −1), (0, 1); a x = 1 punt buit (1, 3)",
                                                         "x ≥ 1: y = x² − 1, punts (1, 0) (ple), (2, 3), (3, 8)",
                                                         "Hi ha un salt a x = 1."])]
S[21] = L(M("Escala que puja 1 a cada enter, desplaçada 2 amunt", ["y = Ent(x) + 2: a [0, 1) val 2, a [1, 2) val 3, a [−1, 0) val 1…"]),
          M("Escala amb els salts a x = …, −0,5, 0,5, 1,5…", ["y = Ent(x + 0,5): a [−0,5; 0,5) val 0, a [0,5; 1,5) val 1…"]))
S[23] = L(M("Dents de serra entre −0,5 i 0,5", ["y = Mant(x) − 0,5: a cada [n, n + 1) va de −0,5 (ple) a 0,5 (buit)"]),
          M("Ziga-zaga entre 0 i 0,5", ["y = |Mant(x) − 0,5|: val 0,5 a cada enter, baixa fins a 0 a n + 0,5 i torna a pujar"]))
S[24] = L(M("V amb vèrtex a (6, 0), de (−2, 4) a (7, 0,5)", ["x/2 − 3 = 0 → x = 6", "y = 3 − x/2 si −2 ≤ x < 6;  y = x/2 − 3 si 6 ≤ x ≤ 7",
                                                             "Extrems: (−2, 4) i (7, 0,5)"]),
          abs_piecewise("-x**2+4*x+5"),
          M("y = −4 si x < 0; 2x − 4 si 0 ≤ x < 4; 4 si x ≥ 4", ["Canvis a x = 0 i x = 4",
                                                                 "x < 0: −x − (4 − x) = −4", "0 ≤ x < 4: x − (4 − x) = 2x − 4",
                                                                 "x ≥ 4: x − (x − 4) = 4"]),
          M("y = −2x + 1 si x < −2; 5 si −2 ≤ x < 3; 2x − 1 si x ≥ 3", ["Canvis a x = −2 i x = 3",
                                                                        "x < −2: −(x + 2) − (x − 3) = −2x + 1",
                                                                        "−2 ≤ x < 3: (x + 2) − (x − 3) = 5", "x ≥ 3: 2x − 1"]))
S[25] = L(domain("2/(x+5)**2", ["(x + 5)² ≠ 0 → x ≠ −5"]), domain("(3*x+2)/(x**3+x)", ["x³ + x = x(x² + 1) ≠ 0 → x ≠ 0"]),
          domain("x/(x**2-x+2)", ["x² − x + 2 no s’anul·la (discriminant 1 − 8 < 0)"]),
          domain("1/x+1/(x+2)", ["x ≠ 0 i x ≠ −2"]))
S[26] = L(domain("sqrt(2*x+5)", ["2x + 5 ≥ 0 → x ≥ −5/2"]), domain("1/sqrt(x**2+1)", ["x² + 1 > 0 sempre"]),
          domain("sqrt(x**2+3*x+4)", ["x² + 3x + 4 > 0 sempre (discriminant 9 − 16 < 0)"]),
          M("Dom = ℝ − {−3, 3}", ["L’arrel cúbica existeix sempre, però al denominador: 9 − x² ≠ 0 → x ≠ ±3", "Dom = ℝ − {−3, 3}"]))
S[27] = L(domain("log(x**2-4*x)", ["x² − 4x = x(x − 4) > 0 → x < 0 o x > 4"]), domain("log(x+3)", ["x + 3 > 0 → x > −3"]),
          domain("log(2-x)", ["2 − x > 0 → x < 2"]), domain("log(1/(x**2+3))", ["1/(x² + 3) > 0 sempre"]))
S[29] = [M("Dom = [0, 5]", ["h(t) = 0 → −16t² + 64t + 80 = 0 → t² − 4t − 5 = 0 → t = 5 (o t = −1)",
                            "El temps va des del llançament fins que torna a terra: t ∈ [0, 5]"])]
S[30] = [M("A(x) = x(8 − x); Dom = (0, 8); Rec = (0, 16]", ["Base x, altura 8 − x (perímetre 16)", "A(x) = 8x − x²",
                                                             "0 < x < 8", "Màxim al vèrtex x = 4: A = 16 → Rec = (0, 16]"])]
S[31] = [M("Dom = [0, 12]; Rec = [37, 40,6]", ["T = 37 → −0,1t² + 1,2t = 0 → t = 0 o t = 12", "Dom = [0, 12]",
                                                "Vèrtex: t = 1,2 : 0,2 = 6 → T = −3,6 + 7,2 + 37 = 40,6 °C"])]
S[32] = L(M("y = 16x/9 − 61/9", ["m = (11 − (−5))/(10 − 1) = 16/9", "y = −5 + (16/9)(x − 1)"]),
          M("y = −0,75x − 3,25", ["y = 2 − 0,75(x + 7)", "y = −0,75x − 3,25"]),
          M("y = (10/7)x − 5", ["m = (−5 − 0)/(0 − 3,5) = 10/7", "Ordenada a l’origen −5"]),
          M("y = 3x + 3", ["3x − y + 1 = 0 → pendent 3", "y = −3 + 3(x + 2) = 3x + 3"]))
S[34] = L(M("y(0,5) ≈ 1,42", ["m = (0,25 − 2)/(0,6 − 0,45) = −35/3", "y(0,5) = 2 − (35/3) · 0,05 ≈ 1,42"]),
          M("y(120) ≈ 39,34", ["m = (37 − 18)/(112 − 47) = 19/65", "y(120) = 37 + (19/65) · 8 ≈ 39,34"]))
_n, _f = newton3([(1, sp.Rational(52, 10)), (3, sp.Rational(148, 10)), (5, sp.Rational(212, 10))])
S[35] = [M(f"2 t → {float(_f.subs(x, 2)):.2f} M€; 4 t → {float(_f.subs(x, 4)):.2f} M€".replace(".", ","), _n
           + [f"f(2) = {float(_f.subs(x, 2)):.2f}; f(4) = {float(_f.subs(x, 4)):.2f}".replace(".", ",")])]
S[36] = L(*[parabola(f) for f in ["x**2+2*x+1", "x**2/2+3*x+1", "-x**2+3*x-5", "x**2/3+3*x+6", "-4*x**2+1", "-2*x**2-3*x+1/2"]])
_g, _f = general3([(-2, -9), (2, -5), (4, 0)])
_n, _ = newton3([(-2, -9), (2, -5), (4, 0)])
S[37] = L(M(f"y = {pretty(_f)}", _g), M(f"y = {pretty(_f)}", _n))
_g1, _f1 = general3([(1, -1), (3, 3), (5, -1)])
_g2, _f2 = general3([(0, -4), (1, -6), (3, -4)])
S[38] = L(M(f"y = {pretty(_f1)}; f(4) = {num(_f1.subs(x, 4))}, f(−3) = {num(_f1.subs(x, -3))}",
            _g1 + [f"f(4) = {num(_f1.subs(x, 4))};  f(−3) = {num(_f1.subs(x, -3))}"]),
          M(f"y = {pretty(_f2)}; f(4) = {num(_f2.subs(x, 4))}, f(−3) = {num(_f2.subs(x, -3))}",
            _g2 + [f"f(4) = {num(_f2.subs(x, 4))};  f(−3) = {num(_f2.subs(x, -3))}"]))
S[40] = L(parabola("2*x**2-4", (0, 2, True, True)),
          M("Mitja paràbola cap avall des de (−1, −1,5)", ["Vèrtex (0, 0)", "x = −1 → y = −1,5 (punt ple); x = 2 → y = −6"]),
          M("Branca de la hipèrbola del 3r quadrant", ["y = 1/x per a x < 0: (−1, −1), (−2, −0,5), (−0,5, −2)"]),
          M("Segment de (−5, −9) a (5, −3)", ["y = 0,6x − 6", "f(−5) = −9, f(5) = −3"]))
S[41] = L(radical("sqrt(2*x)", [0, 2, 8]), radical("-sqrt(x)", [0, 1, 4]), radical("2*sqrt(x)", [0, 1, 4]),
          radical("sqrt(-x)", [0, -1, -4]), hyperbola(-1), hyperbola(2))
S[42] = L(M("k = 1/2", ["1/4 = k/2 → k = 1/2", "y = 1/(2x)"]), M("k = 2", ["2 = √(2k) → 4 = 2k → k = 2", "y = √(2x)"]),
          M("y = 1/(2x) (hipèrbola) i y = √(2x) (des de (0, 0))", ["y = 1/(2x): (1; 0,5), (0,5; 1)…", "y = √(2x): (0, 0), (2, 2), (8, 4)"]))
S[44] = L(M("−2, després recta x − 2, després 2", ["x < 0: y = −2", "0 ≤ x < 4: y = x − 2, de (0, −2) a (4, 2) (buit)", "x ≥ 4: y = 2"]),
          M("Recta y = −2x − 1 fins a (1, −3) i y = x + 1 des de (1, 2) (buit)", ["x ≤ 1: (0, −1), (1, −3)", "x > 1: (2, 3), (3, 4)"]),
          M("Paràbola x² − 2x fins a x = 2 i recta 2x − 4 des de x = 2", ["x < 2: vèrtex (1, −1), (0, 0), (2, 0) buit",
                                                                           "x ≥ 2: (2, 0), (3, 2), (4, 4)"]),
          M("Paràbola −x²/2 + 2 fins a x = 3 i recta 2x − 5 després", ["x ≤ 3: vèrtex (0, 2), (2, 0), (3, −2,5)",
                                                                        "x > 3: (3, 1) buit, (4, 3)"]))
S[45] = L(M("Tres trams", ["x < 2: y = −x², vèrtex (0, 0)", "2 ≤ x < 7: y = −x + 6, de (2, 4) a (7, −1) (buit)", "x ≥ 7: y = 3"]),
          M("Tres trams", ["x ≤ −1: y = −x − 1, (−1, 0)", "−1 < x < 1: y = 2x² − 2, vèrtex (0, −2)", "x ≥ 1: y = x − 1, (1, 0)"]),
          M("Branca d’1/x per a x < 0 i √x per a x ≥ 0", ["x < 0: (−1, −1), (−2, −0,5), (−0,5, −2)", "x ≥ 0: (0, 0), (1, 1), (4, 2)"]),
          M("√(−x) per a x ≤ 0 i −√x per a x > 0", ["x ≤ 0: (−4, 2), (−1, 1), (0, 0)", "x > 0: (1, −1), (4, −2)"]))
S[47] = [M("V amb vèrtex a (5, 0)", ["x < 5: x − 5 < 0 → y = −(x − 5) = −x + 5", "x ≥ 5: y = x − 5"])]
S[48] = L(abs_piecewise("4-x"), abs_piecewise("3*x+6"), abs_piecewise("(x-3)/2"), abs_piecewise("-x-1"))
S[49] = L(abs_piecewise("x**2-1"), abs_piecewise("x**2-4*x"), abs_piecewise("x**2+2*x-3"),
          M("y = x² − 2x + 1 = (x − 1)²", ["L’interior ja és sempre ≥ 0: la gràfica és la mateixa paràbola, vèrtex (1, 0)"]))
S[50] = L(M("y = −1/x si x < 0; 1/x si x > 0", ["Les dues branques queden per sobre de l’eix X"]),
          M("y = 1 − x si x < 0; 1 + x si x ≥ 0", ["V amb vèrtex (0, 1)"]),
          M("y = −1 si x < 0; 1 si x > 0", ["No existeix a x = 0"]),
          M("y = −x si x < 0; 3x si x ≥ 0", ["x < 0: 2(−x) + x = −x", "x ≥ 0: 2x + x = 3x"]))
_s, _r = lin_interp((2006, sp.Rational(805, 10)), (2009, sp.Rational(882, 10)), [2008], unit=" %")
S[52] = [M(_r[0], _s)]
_s, _r = lin_interp((57, sp.Rational(285, 100)), (168, sp.Rational(134, 10)), [100], unit=" €", money=True)
S[53] = [M(_r[0], _s)]
_s, _r = lin_interp((3000, 28000), (5000, 39000), [4000], unit=" €")
_n, _f = newton3([(3000, 28000), (5000, 39000), (6000, 40000)])
S[54] = L(M(_r[0], _s), M(f"{num(_f.subs(x, 4000))} €", _n + [f"f(4.000) = {num(_f.subs(x, 4000))} €"]))
S[55] = [M("≈ 5,56 °C; T(h) = 10 − h/180", ["Baixa 1 °C cada 180 m: T(h) = 10 − h/180", "T(800) = 10 − 800/180 ≈ 5,56 °C"])]
_n, _f = newton3([(2, 30), (4, 50), (8, 50)])
S[56] = [M(f"{num(_f.subs(x, 5))} comensals", _n + [f"f(5) = {num(_f.subs(x, 5))}"])]
_n, _f = newton3([(4, 4), (8, 7), (12, 9)])
_v = _f.subs(x, 10)
_vd = f"{float(_v):.3f}".rstrip("0").replace(".", ",")
S[57] = [M(f"{_vd} pàgines/dia → {sp.ceiling(3100 / _v)} dies", _n + [f"f(10) = {_vd} pàgines al dia",
                                                                    f"3.100 : {_vd} ≈ {float(3100 / _v):.1f} → {sp.ceiling(3100 / _v)} dies".replace(".", ",")])]
S[58] = L(M("Puja de 10 a 20 mg (dies 0–5), es manté 15 dies i baixa 4 mg/dia", [
    "f(x) = 10 + 2x si 0 ≤ x ≤ 5", "f(x) = 20 si 5 < x ≤ 20", "f(x) = 20 − 4(x − 20) si 20 < x ≤ 25"]),
          M("Dom = [0, 25]; Rec = [0, 20]", ["La dosi arriba a 0 el dia 25."]))
S[59] = L(M("x = 100 €, 150.000 unitats", ["2,5x − 100 = 300 − 1,5x", "4x = 400 → x = 100 €", "o(100) = 150 (milers)"]),
          M("A 80 €: escassetat; a 120 €: excés", ["o(80) = 100 < d(80) = 180 → falta producte", "o(120) = 200 > d(120) = 120 → en sobra"]),
          M("x = 30 €, 125.000 unitats", ["0,25x² − 100 = 185 − 2x → 0,25x² + 2x − 285 = 0 → x² + 8x − 1.140 = 0",
                                          "x = [−8 + √(64 + 4.560)] : 2 = [−8 + 68] : 2 = 30", "d(30) = 185 − 60 = 125 (milers)"]))
S[60] = L(M("B(x) = −x²/2 + 15x − 25", ["Ingressos: x(50 − x/4) = 50x − x²/4", "B = 50x − x²/4 − (x²/4 + 35x + 25)",
                                         "B(x) = −x²/2 + 15x − 25"]),
          M("15 unitats (B = 87,50 €)", ["Vèrtex: x = −15/(2 · (−1/2)) = 15", "B(15) = −112,5 + 225 − 25 = 87,5 €"]))
S[61] = L(M("80 €", ["5 kg = 2 kg + 3 kg addicionals", "50 + 3 · 10 = 80 €"]),
          M("f(x) = 50 si 0 < x ≤ 2;  60 si 2 < x ≤ 3; … ; 110 si 7 < x ≤ 8", ["Cada quilo o fracció de més suma 10 €"]),
          M("Escala amb graons de 10 € a cada quilo", ["Punt buit a l’esquerra i ple a la dreta de cada graó"]))
S[62] = [M("A(x) = x√(100 − x²)/2; Dom = (0, 10)", ["OH = x, HM = √(100 − x²) (Pitàgores)", "A = x · √(100 − x²) / 2",
                                                     "0 < x < 10"])]
S[63] = L(M("40.500 €", ["Preu 450 €, en vendrà 100 − 10 = 90", "450 · 90 = 40.500 €"]),
          M("I(x) = (400 + x)(100 − x/5)", ["x = pujada en €", "Per cada 10 € en ven 2 menys: 100 − 0,2x"]),
          M("Pujada de 50 €", ["I(x) = −0,2x² + 20x + 40.000", "Vèrtex: x = 20 : 0,4 = 50 €"]))
S[64] = L(parabola("-x**2/10+5*x/2-10"), M("5 tones", ["−0,1x² + 2,5x − 10 = 0 → x² − 25x + 100 = 0 → x = 5 o x = 20",
                                                       "Cal vendre entre 5 i 20 tones; el mínim és 5 t"]),
          M("12,5 t i 5,625 milers d’euros", ["Vèrtex: x = 2,5 : 0,2 = 12,5", "f(12,5) = −15,625 + 31,25 − 10 = 5,625"]))
S[65] = L(parabola("80*x-10*x**2"), M("A les 2 de la matinada", ["Vèrtex: t = 80 : 20 = 4 h → 22 h + 4 h = 2 h", "N(4) = 160 clients"]),
          M("A les 6 del matí", ["N(t) = 0 → t(80 − 10t) = 0 → t = 8 h", "22 h + 8 h = 6 h"]))
S[66] = [M("a = 8, b = −48, c = 100", ["P(0) = c = 100", "P(1) = a + b + 100 = 60 → a + b = −40",
                                       "P(3) = 9a + 3b + 100 = 28 → 3a + b = −24", "a = 8, b = −48"])]
S[67] = L(parabola("-2*x**2+20*x+5"), M("Als 5 anys (55 milions)", ["Vèrtex: t = 20 : 4 = 5", "B(5) = −50 + 100 + 5 = 55"]))
S[68] = [M("Fins a 40 min de més convé B; de 40 a 50 min, A; més de 50 min, C", [
    "A = 30 + 0,5t, B = 20 + 0,75t, C = 40 + 0,25t (t = minuts de més)",
    "A = B → 0,25t = 10 → t = 40", "A = C → 0,25t = 10 → t = 40;  B = C → 0,5t = 20 → t = 40",
    "Totes tres coincideixen a t = 40 min (50 €)", "t < 40: B és la més barata; t > 40: C és la més barata"])]
S[70] = L(M("t = 2 i t = 16", ["−0,5t² + 17t = 0,5t² − t + 32", "t² − 18t + 32 = 0 → t = 2 o t = 16"]),
          M("B(t) = −t² + 18t − 32", ["B = I − C"]),
          M("Als 9 anys: 49 milers d’euros", ["Vèrtex: t = 9", "B(9) = −81 + 162 − 32 = 49"]))
S[71] = L(abs_piecewise("2*x+5"), abs_piecewise("4-x**2"), abs_piecewise("3*x/2-3"), abs_piecewise("-x**2+2*x+3"))
S[73] = L(M("Fals", ["Existeix per a x ≤ a, sigui quin sigui a."]),
          M("Cert", ["Per a x = 0 només hi ha un valor."]),
          M("Fals", ["√(x + 3) és un desplaçament de 3 cap a l’esquerra."]),
          M("Fals", ["És una paràbola (si m ≠ 0)."]),
          M("Cert", ["Com més gran és |a|, més estreta."]),
          M("Cert", ["L’arrel cúbica existeix sempre."]))
S[74] = L(M("0, 1 o 2", ["Una recta pot no tallar la paràbola, ser-hi tangent o tallar-la en dos punts."]),
          M("0, 1 o 2", ["Per exemple, y = x/4 talla √x a (0, 0) i (16, 4)."]),
          M("0, 1 o 2", ["y = x talla 1/x a (1, 1) i (−1, −1); y = −x no la talla."]))
S[76] = L(M("y = 4 si x < 0; 4 − 2x si 0 ≤ x < 4; −4 si x ≥ 4", ["Canvis a x = 0 i x = 4"]),
          M("y = −2x + 2 si x < −1; 4 si −1 ≤ x < 3; 2x − 2 si x ≥ 3", ["Canvis a x = −1 i x = 3"]),
          M("y = −x + 3 si x < 1; −3x + 5 si 1 ≤ x < 2; x − 3 si x ≥ 2", ["Canvis a x = 1 i x = 2",
                                                                         "x < 1: (4 − 2x) − (1 − x) = 3 − x",
                                                                         "1 ≤ x < 2: (4 − 2x) − (x − 1) = 5 − 3x",
                                                                         "x ≥ 2: (2x − 4) − (x − 1) = x − 3"]))
S[77] = L(M("Dom = (−∞, −3] ∪ (2, +∞)", ["(x + 3)/(x − 2) ≥ 0 i x ≠ 2", "Signe: + a (−∞, −3], − a (−3, 2), + a (2, +∞)"]),
          M("Dom = (−∞, 0) ∪ [9, +∞)", ["(x − 9)/x ≥ 0 i x ≠ 0"]))
S[95] = [M("T(t) = 2t − 20 (0–10); 0 (10–20); (20/3)t − 400/3 (20–35); 100 (35–50)", [
    "1r tram: de −20 °C a 0 °C en 10 min → pendent 2", "2n tram: el gel es fon a 0 °C", "3r tram: de 0 a 100 °C en 15 min → pendent 100/15 = 20/3",
    "4t tram: bull a 100 °C"])]
S[78] = L(M("a = 50", ["f(0) = a = 50"]),
          M("Màxim al mes 3 (59 socis); mínim al mes 10 (46 socis)", ["−x² + 6x + 50: vèrtex x = 3 → 59",
                                                                       "x² − 20x + 146: vèrtex x = 10 → 46"]),
          M("Entre els mesos 9 i 11", ["x² − 20x + 146 < 47 → x² − 20x + 99 < 0 → 9 < x < 11"]))
S[79] = L(M("Recta 40x fins a 20 t i paràbola fins a 30 t", ["0 ≤ x ≤ 20: I = 40x", "20 < x ≤ 30: preu per tona 40 − (x − 20) = 60 − x"]),
          M("I(x) = 40x si 0 ≤ x ≤ 20;  x(60 − x) si 20 < x ≤ 30", ["I(20) = 800, I(30) = 900"]))
S[80] = L(domain("x**3-x**2", ["Polinomi"]), domain("3*x/(2*x-6)**2", ["2x − 6 ≠ 0 → x ≠ 3"]),
          domain("sqrt(4-2*x)", ["4 − 2x ≥ 0 → x ≤ 2"]), domain("sqrt(5*x-x**2)", ["x(5 − x) ≥ 0 → 0 ≤ x ≤ 5"]))
S[81] = L(parabola("-x**2/2+2*x-2"), abs_piecewise("5+2*x"),
          M("Paràbola 1 − x² fins a 0 i recta x + 3 des de 0", ["x ≤ 0: vèrtex (0, 1), (−1, 0), (−2, −3)", "x > 0: (0, 3) buit, (1, 4)"]),
          radical("-sqrt(-x)", [0, -1, -4]))
_s, _r = lin_interp((6, 246), (15, 570), [12], unit=" €")
S[83] = [M(_r[0], _s)]
S[84] = [M("T(t) = 10 + 18t si 0 ≤ t ≤ 5;  100 si 5 < t ≤ 35", ["Puja 90 °C en 5 min: 18 °C/min", "Després es manté a 100 °C durant 30 min"])]
S[85] = L(M("5.000 centenars d’euros (500.000 €)", ["p(500) = 15 − 5 = 10", "I = 500 · 10 = 5.000"]),
          M("I(x) = 15x − 0,01x² (paràbola cap avall)", ["Talla l’eix a x = 0 i x = 1.500; vèrtex (750, 5.625)"]),
          M("750 articles", ["Vèrtex: x = 15 : 0,02 = 750"]))
S[86] = [M("Dom = (1, 5)", ["x − 1 > 0 → x > 1", "5x − x² > 0 → 0 < x < 5"])]
S[87] = [M("y = x/2 + 4; y = 2x/3; y = −4/3(x − 2) + 7", ["# Resolt al llibre."])]
S[88] = L(M("18 mm", ["f(x) = 12 + (2/5)(x − 40)", "f(55) = 18"]), M("36 mm", ["f(100) = 36"]),
          M("1.996 mm (no fiable)", ["f(5.000) = 1.996: massa lluny de les dades"]))
S[89] = L(*[parabola(f) for f in ["x**2-4*x+6", "x**2-1", "-x**2/2+2*x+5", "2*x**2-8*x+4"]])
S[90] = [M("y = x²/2 − 5x + 7", general3([(2, -1), (6, -5), (10, 7)])[0])]
S[91] = [M("y = x²/2 − 5x + 7", newton3([(2, -1), (6, -5), (10, 7)])[0])]
S[92] = [M("2014: 23,43 %; 2018: 16,55 %; 2010: 36,39 %", ["P(x) = 26,10 − 2,10x + 0,19x(x − 4), x = anys des del 2013"])]
S[93] = L(hyperbola(6), hyperbola(-4))
S[94] = L(radical("sqrt(-4*x)", [0, -1, -4]), M("Dom = ℝ", ["(−8, 6), (−1, 3), (0, 0), (1, −3), (8, −6)"]))
S[96] = [M("y = 4 − 2x si −1 ≤ x < 2; 2x − 4 si 2 ≤ x ≤ 5", ["El signe canvia a x = 2"])]
S[97] = [abs_piecewise("x**2-5*x+4")]
S[98] = [M("y = 4 − 2x si x < 0; 4 si 0 ≤ x ≤ 4; 2x − 4 si x > 4", ["Canvis a x = 0 i x = 4"])]
_g, _f = general3([(0, 3), (2, -3), (6, 9)])
S[99] = [M(f"y = {pretty(_f)}", _g)]
_n, _ = newton3([(0, 3), (2, -3), (6, 9)])
S[100] = [M(f"y = {pretty(_f)}", _n + ["És la mateixa ✓"])]
_n, _f = newton3([(1994, sp.Rational(241, 10)), (1997, sp.Rational(206, 10)), (2000, sp.Rational(139, 10))])
S[101] = [M("1998 ≈ " + f"{float(_f.subs(x, 1998)):.2f}" .replace(".", ",") + " %; 2001 ≈ " + f"{float(_f.subs(x, 2001)):.2f}".replace(".", ",")
            + " %; 2003 ≈ " + f"{float(_f.subs(x, 2003)):.2f}".replace(".", ",") + " %",
            _n + ["Reals: 18,6 %, 10,63 %, 11,37 %: l’extrapolació del 2003 s’allunya molt."])]
S[102] = [M("6, −4, −8, 7, −12", ["Ent(x) és l’enter més gran que no supera x", "Ent(6,48) = 6; Ent(−3,9) = −4; Ent(−8) = −8; Ent(7) = 7; Ent(−11,3) = −12"])]
S[103] = [M("0,791; 0; 0,06; 0,196", ["Mant(x) = x − Ent(x)", "Mant(3,791) = 0,791; Mant(2) = 0",
                                      "Mant(−6,94) = −6,94 − (−7) = 0,06; Mant(−4,804) = −4,804 − (−5) = 0,196"])]
S[104] = [domain("sqrt(x**2-4*x-5)", ["x² − 4x − 5 = (x + 1)(x − 5) ≥ 0", "x ≤ −1 o x ≥ 5"])]
_s, _r = lin_interp((2000, 23442), (2012, 26087), [2005, 2013])
S[105] = [M(f"2005 ≈ {_gi(23442 + (26087 - 23442) / 12 * 5)} habitants; 2013 ≈ {_gi(23442 + (26087 - 23442) / 12 * 13)} habitants", _s)]
S[106] = [parabola("-x**2+12*x-31", (4, 7, True, True))]
S[107] = [M("y = (x − 2)² − 4 = x² − 4x", ["y = a(x − 2)² − 4", "−3 = a(3 − 2)² − 4 → a = 1", "y = x² − 4x"])]
S[108] = [M("Escala amb graons de longitud 0,5", ["Ent(2x) = n si n/2 ≤ x < (n + 1)/2", "A [0; 0,5) val 0, a [0,5; 1) val 1…"])]
S[109] = L(abs_piecewise("x**2-x-6"), M("y = 2x si x < 0; 0 si x ≥ 0", ["x < 0: x − (−x) = 2x", "x ≥ 0: x − x = 0"]),
           M("y = −1/x si x < 0; 1/x si x > 0", ["Dues branques per sobre de l’eix X"]))
S[110] = L(M("Dom = (−∞, −2) ∪ (−2, 2) ∪ (2, 5)", ["x ≠ ±2 i 5 − x > 0"]),
           M("Dom = (−∞, −4) ∪ (1/2, +∞)", ["2x² + 7x − 4 > 0; arrels −4 i 1/2"]))
S[111] = [M("≈ 36.824 L", ["m ≈ 11,9 L/km", "f(3.044) ≈ 13.143 + 11,9 · 1.990 ≈ 36.824 L"])]
S[112] = [M("B = 680, C = −4.280", ["Vèrtex: t = −B/(2 · (−20)) = 17 → B = 680", "N(17) = 1.500 → C = −4.280"])]
S[113] = L(M("y = −x² + 2x + 8", ["y = a(x − 1)² + 9; per (0, 8): a = −1"]), M("Arrels −2 i 4, vèrtex (1, 9)", ["Paràbola cap avall"]),
           M("Dom = ℝ; Rec = (−∞, 9]", ["El màxim és el vèrtex"]))
S[114] = L(M("1.060 € i 2.000 €", ["1.200: impost 0,2 · 700 = 140 → 1.060 €", "2.500: 0,2 · 1.500 + 0,4 · 500 = 500 → 2.000 €"]),
           M("I(x) = 0,2x − 100 si 500 < x ≤ 2.000;  0,4x − 500 si x > 2.000", ["Tram 2: 300 + 0,4(x − 2.000)"]),
           M("Més de 10.000/3 ≈ 3.333,33 €", ["x − (0,4x − 500) > 2.500 → 0,6x > 2.000 → x > 3.333,33"]))
S[115] = [M("f(x) = 2 · Ent(x/10), x ≥ 0", ["Graons de 2 € cada 10 € de despesa"])]
S[116] = L(M("f(x) = −4x − x² si x < 0; 4x − x² si x ≥ 0", ["Dues paràboles amb vèrtexs (−2, 4) i (2, 4)"]),
           M("f(x) = 4 si x < 0; 4 − 2x si 0 ≤ x < 4; −4 si x ≥ 4", ["Canvis a x = 0 i x = 4"]),
           M("f(x) = √(−x) si x < 0; √x si x ≥ 0", ["Simètrica respecte de l’eix Y"]))
S[117] = [M("Fins a 200 km convé B; a partir de 200 km, A", ["A(x) = 50 + 0,25x; B(x) = 0,5x", "A = B → 0,25x = 50 → x = 200 km"])]
S[118] = L(M("B(q) = −q² + 500q − 40.000", ["B = 520q − (40.000 + 20q + q²)"]),
           M("250 unitats (22.500 €)", ["Vèrtex: q = 500 : 2 = 250", "B(250) = −62.500 + 125.000 − 40.000 = 22.500 €"]))
S[119] = [M("10 arbres més: 25.000 pomes", ["p(x) = (40 + x)(600 − 10x) = −10x² + 200x + 24.000", "Vèrtex: x = 10",
                                             "p(10) = 50 · 500 = 25.000"])]
S[120] = [M("V(x) = π(225x − x³)/3; Dom = (0, 15)", ["R² = 15² − x² = 225 − x²", "V = (1/3)πR²x = π(225 − x²)x/3"])]


def _check():
    """Comprovacions ràpides de resultats escrits a mà."""
    assert abs(float(E("-x**2/10+5*x/2-10").subs(x, 5))) < 1e-9
    assert float((400 + 50) * (100 - 50 / 5)) == 40500


_check()

S[0] = L(M("1 – III – C", part="1", steps= ["y = x² − 4x: paràbola amb vèrtex (2, −4)"]),
         M("2 – I – E", part="2", steps=["Funció arrel: comença en un punt i creix lentament.",
                         "# Atenció: la gràfica E correspon a y = √(x − 3), no pas a y = √(−x)."]),
         M("3 – V – A", part="3", steps=["y = 2/(x − 3): hipèrbola amb asímptota vertical x = 3"]),
         M("4 – II – D", part="4", steps=["y = 4^x: passa per (0, 1) i (1,5, 8)"]),
         M("5 – IV – B", part="5", steps=["y = log₂x: passa per (1, 0) i té asímptota vertical x = 0"]))
S[15] = [M("A–L₄, B–R₃, C–L₂, D–Q₄, E–PI₂, F–R₄, G–Q₁, H–L₃, I–L₁, J–PI₄, K–PI₃, L–R₂", [
    "A: recta per (0, 1) i (4, 4) → L₄", "B: arrel que acaba a (4, 0) i val 6 a x = −5 → R₃",
    "C: recta per (1, 5) i (7, 1) → L₂", "D: paràbola des de l’origen per (4; 50,27) → Q₄",
    "E: hipèrbola amb asímptota x = 2, per (0, 1) i (1, 2) → PI₂", "F: arrel per (10; 6,32) → R₄",
    "G: paràbola amb vèrtex (4, −1) → Q₁", "H: recta per l’origen molt inclinada → L₃",
    "I: recta per l’origen de pendent 3/2 → L₁", "J: branca per (2, 3) i (3, 2) → PI₄",
    "K: hipèrbola per (0,4; 5) → PI₃", "L: arrel des de (−4, 0) per (−3, 1) → R₂",
    "No s’utilitzen: Q₂, Q₃, PI₁ i R₁"])]
S[19] = [M("y = x/2 + 1 (−8 ≤ x ≤ −4); −1 (−4 < x < −2); −x − 2 (−2 ≤ x ≤ 1); −3 (1 < x ≤ 8)", [
    "1r tram: de (−8, −3) a (−4, −1) → pendent 1/2 → y = x/2 + 1",
    "2n tram: horitzontal y = −1 (punt buit a x = −2)", "3r tram: de (−2, 0) a (1, −3) → y = −x − 2",
    "4t tram: horitzontal y = −3"])]
S[20] = L(M("Cert", ["Ent(x/4) val 0 a [0, 4), 1 a [4, 8), 2 a [8, 12) ✓"]),
          M("Fals", ["La verda val 5, 4, 3…: és y = 5 − Ent(x/4)."]))
S[22] = L(M("Cert", ["Puja de 0 a 3 a cada interval de longitud 4: 3 · Mant(x/4) ✓"]),
          M("Fals", ["3 · Mant(4x) es repetiria cada 1/4 d’unitat."]),
          M("Cert", ["Baixa de 5 a 4 a cada interval de longitud 4: 5 − Mant(x/4) ✓"]))
S[28] = L(M("Dom = [−4, 4]; Rec = [−2, 2]", ["Va de (−4, 0) a (4, 0) amb mínim −2 i màxim 2"]),
          M("Dom = [−6, 3]; Rec = [0, 3]", ["Comença a (−6, 3) i acaba a (3, 0)"]),
          M("Dom = ℝ − {−2, 2}; Rec = ℝ", ["Asímptotes verticals x = −2 i x = 2",
                                           "Les branques de fora prenen valors positius i la del mig valors ≤ 0"]),
          M("Dom = [−3, 5]; Rec = [−3, 4]", ["Puja de (−3, 0) a (0, 4), es manté fins a (2, 4) i baixa fins a (5, −3)"]))
S[33] = [M("r: y = (3/4)x + 3/2;  s: y = 3x − 2;  t: y = −3x + 3", [
    "r passa per (−2, 0) i (4; 4,5) → m = 3/4", "s passa per (0, −2) i (2, 4) → m = 3",
    "t passa per (0, 3) i (1, 0) → m = −3"])]
S[39] = [M("a–V, b–IV, c–VII, d–I, e–II, f–VIII, g–VI, h–III", [
    "a) y = −0,5x² + 3: vèrtex (0, 3) cap avall → V", "b) y = √(x + 2): comença a (−2, 0) → IV",
    "c) y = x²/3 − 1: vèrtex (0, −1) cap amunt → VII", "d) y = 1/(x − 4): asímptota x = 4 → I",
    "e) y = 3x² + 5x − 1: vèrtex (−5/6; −3,08) → II", "f) y = 1/x + 2: asímptota y = 2 → VIII",
    "g) y = 1/2 − x/3: recta decreixent → VI", "h) y = −√(−x): passa per (−9, −3) → III"])]
S[43] = [M("1–III, 2–IV, 3–I, 4–II", [
    "1: dos trams de recta amb un replà y = 2 entre 0 i 4 que després baixa → III",
    "2: paràbola cap avall amb vèrtex (−2, 0) i recta x − 2 → IV",
    "3: paràbola amb vèrtex (2, −2) fins a x = 4 i recta decreixent → I",
    "4: recta creixent, replà y = 2 i recta creixent → II"])]
S[46] = L(M("y = (3x + 9)/7 si −4 ≤ x ≤ 4;  y = −x + 7 si 4 < x ≤ 8", ["1r tram: de (−4, −3/7) a (4, 3) → pendent 3/7",
                                                                       "2n tram: de (4, 3) a (8, −1) → pendent −1"]),
          M("y = 3x + 6 si x ≤ −1;  y = x² + 2 si x > −1", ["Recta de (−3, −3) a (−1, 3) → pendent 3",
                                                             "Paràbola amb vèrtex (0, 2) que passa per (−1, 3) i (2, 6)"]))
S[51] = L(M("y = |x + 3|  =  { −x − 3 si x < −3;  x + 3 si x ≥ −3 }", ["V amb vèrtex (−3, 0) i pendents −1 i 1"]),
          M("y = |2x − 5|  =  { 5 − 2x si x < 5/2;  2x − 5 si x ≥ 5/2 }", ["V amb vèrtex (2,5; 0) i pendents −2 i 2"]))
S[69] = L(M("y = 2x + 4 (0 ≤ x ≤ 2); 8 (2 < x ≤ 8); −4x + 40 (8 < x ≤ 10)", ["Trams per (0, 4)-(2, 8), (2, 8)-(8, 8) i (8, 8)-(10, 0)"]),
          M("y = 4 si x ≤ 0;  y = 4 − 2x/3 si x > 0", ["La recta passa per (0, 4) i (6, 0)"]),
          M("y = −x − 1 si x ≤ 3;  y = 2 si x > 3", ["Recta de (−6, 5) a (3, −4) (ple) i y = 2 (buit a x = 3)"]),
          M("y = x² si x < 2;  y = 4 si x ≥ 2", ["Paràbola amb vèrtex a l’origen fins a (2, 4) i després horitzontal"]))
S[72] = [M("m = 2, n = −3", ["El vèrtex de y = (x − m)² + n és (m, n)", "A la gràfica el vèrtex és (2, −3)"])]
S[75] = L(M("Dom = ℝ; Rec = [−4, 4]", ["y = 4 fins a x = 0, baixa fins a −4 a x = 2 i es manté"]),
          M("Dom = [0, 10]; Rec = [10, 55]", ["Paràbola de (0, 10) a (10, 10) amb màxim (5, 55)"]),
          M("Dom = ℝ; Rec = (0, +∞)", ["Exponencial creixent que passa per (0, 1)"]),
          M("Dom = (0, +∞); Rec = ℝ", ["Logarítmica: asímptota vertical x = 0"]))
S[82] = [M("y = −x − 1 (−6 ≤ x ≤ −1); 2x² − 2 (−1 < x < 1); x − 1 (1 ≤ x ≤ 6); Rec = [−2, 5]", [
    "1r tram: de (−6, 5) a (−1, 0) → y = −x − 1", "2n tram: paràbola per (−1, 0), (0, −2), (1, 0) → y = 2x² − 2",
    "3r tram: de (1, 0) a (6, 5) → y = x − 1", "Mínim −2 i màxim 5: Rec = [−2, 5]"])]


def fix_markup(markup):
    """Llistes mal copiades: «<li>… g) … h) …</li>» → un <li> per apartat."""
    import re

    def split(m):
        body = m.group(1)
        pieces = re.split(r"\n[a-z]\)\n", body)
        if len(pieces) == 1:
            return m.group(0)
        cleaned = [p.strip() for p in pieces]
        cleaned[0] = cleaned[0] + ("</p>" if cleaned[0].startswith("<p>") and not cleaned[0].endswith("</p>") else "")
        out = []
        for k, p in enumerate(cleaned):
            if not p.startswith("<p>"):
                p = "<p>" + p
            if not p.endswith("</p>"):
                p = p + "</p>"
            out.append(f"<li>{p}</li>")
        return "\n".join(out)
    return re.sub(r"<li>(.*?)</li>", split, markup, flags=re.S)
