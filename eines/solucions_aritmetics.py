"""Solucions del banc temes/4t/problemes-aritmetics.js (per posició).

Les funcions calculen amb fraccions exactes i escriuen els passos com a classe.
"""
from fractions import Fraction as F
import math

from algebra import num


def D(s):
    """«1.250» o «12,5» → Fraction."""
    return F(str(s).replace(".", "").replace(",", ".")) if isinstance(s, str) else F(s)


def r2(v):
    """Arrodoniment a 2 decimals (cèntims)."""
    q = (F(v) * 100).__round__()
    return F(q, 100)


def sol(result, steps):
    if steps[-1] != result:
        steps = steps + [result]
    return [{"result": result, "steps": steps}]


def parts(*pairs):
    return [{"part": k, "result": v[0]["result"], "steps": v[0]["steps"]} for k, v in pairs]


def frac(v):
    v = F(v)
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def idx(p):
    """Índex de variació: 1 + p/100."""
    return 1 + F(p) / 100


# ---------------------------------------------------------- percentatges
def pct_of(p, n, unit="", answer=None):
    p, n = D(p), D(n)
    v = p / 100 * n
    u = f" {unit}" if unit else ""
    return sol(answer or f"{num(v)}{u}", [f"{num(p)} % de {num(n)} = {num(p / 100)} · {num(n)}", f"= {num(v)}{u}"])


def total_from(p, part, unit="", answer=None):
    p, part = D(p), D(part)
    t = part / (p / 100)
    u = f" {unit}" if unit else ""
    return sol(answer or f"{num(t)}{u}",
               [f"{num(p / 100)} · x = {num(part)}", f"x = {num(part)} : {num(p / 100)}", f"x = {num(t)}{u}"])


def pct_rel(a, b, answer=None):
    a, b = D(a), D(b)
    v = a / b * 100
    return sol(answer or f"{num(v)} %", [f"{num(a)} : {num(b)} = {num(a / b)}", f"{num(a / b)} · 100 = {num(v)} %"])


def increase(n, p, unit="", round2=False):
    n, p = D(n), D(p)
    v = n * idx(p)
    shown = r2(v) if round2 else v
    u = f" {unit}" if unit else ""
    steps = [f"# Índex de variació: 1 + {num(p / 100)} = {num(idx(p))}", f"{num(n, round2)} · {num(idx(p))} = {num(v)}{u}"]
    if round2 and shown != v:
        steps.append(f"≈ {num(shown, True)}{u}")
    return sol(f"{num(shown, round2)}{u}", steps)


def decrease(n, p, unit=""):
    n, p = D(n), D(p)
    v = n * idx(-p)
    u = f" {unit}" if unit else ""
    return sol(f"{num(v)}{u}", [f"# Índex de variació: 1 − {num(p / 100)} = {num(idx(-p))}",
                                f"{num(n)} · {num(idx(-p))} = {num(v)}{u}"])


def initial(final, p, unit=""):
    """Valor inicial si després d'una variació p % (pot ser negativa) val final."""
    final, p = D(final), D(p)
    i = idx(p)
    v = final / i
    u = f" {unit}" if unit else ""
    return sol(f"{num(v)}{u}", [f"# Índex de variació: {num(i)}", f"x · {num(i)} = {num(final)}",
                                f"x = {num(final)} : {num(i)} = {num(v)}{u}"])


def change(a, b):
    a, b = D(a), D(b)
    i = b / a
    p = (i - 1) * 100
    word = "augment" if p > 0 else "disminució"
    return sol(f"{word} del {num(abs(p))} %", [f"Índex de variació: {num(b)} : {num(a)} = {num(i)}",
                                               f"{num(i)} − 1 = {num(i - 1)} → {num(p)} %", f"{word} del {num(abs(p))} %"])


def chain(n, ps, unit="", round2=False):
    n = D(n)
    ps = [D(p) for p in ps]
    total = math.prod([idx(p) for p in ps], start=F(1))
    steps = ["# Multipliquem els índexs de variació:",
             " · ".join(num(idx(p)) for p in ps) + f" = {num(total)}"]
    res = []
    if n:
        v = n * total
        u = f" {unit}" if unit else ""
        steps.append(f"{num(n)} · {num(total)} = {num(v)}{u}")
        res.append(f"{num(r2(v) if round2 else v)}{u}")
    g = (total - 1) * 100
    steps.append(f"Variació global: {num(total)} − 1 = {num(total - 1)} → {num(g)} %")
    res.append(f"variació global {'+' if g > 0 else ''}{num(g)} %")
    return sol(res[0] + (f" ({res[1]})" if len(res) > 1 else ""), steps)


def chain_initial(final, ps, unit=""):
    final = D(final)
    total = math.prod([idx(D(p)) for p in ps], start=F(1))
    v = final / total
    u = f" {unit}" if unit else ""
    return sol(f"{num(v)}{u}", ["# Índex total: " + " · ".join(num(idx(D(p))) for p in ps) + f" = {num(total)}",
                                f"x · {num(total)} = {num(final)}", f"x = {num(final)} : {num(total)} = {num(v)}{u}"])


# ---------------------------------------------------------- proporcionalitat
def rule3(a, b, c, inverse=False, unit=""):
    """a → b; c → ?"""
    a, b, c = D(a), D(b), D(c)
    u = f" {unit}" if unit else ""
    if inverse:
        v = a * b / c
        return sol(f"{num(v)}{u}", ["# Proporcionalitat inversa: el producte es manté.",
                                    f"x = {num(a)} · {num(b)} : {num(c)} = {num(v)}{u}"])
    v = b * c / a
    return sol(f"{num(v)}{u}", ["# Proporcionalitat directa: el quocient es manté.",
                                f"x = {num(b)} · {num(c)} : {num(a)} = {num(v)}{u}"])


def share(total, ws, inverse=False, unit="", round2=False):
    total = D(total)
    ws = [D(w) for w in ws]
    u = f" {unit}" if unit else ""
    steps = []
    if inverse:
        inv = [1 / w for w in ws]
        steps.append("# Inversament proporcional a " + ", ".join(num(w) for w in ws) +
                     " = directament proporcional a " + ", ".join(frac(i) for i in inv))
        ws = inv
    s = sum(ws)
    k = total / s
    show = frac if inverse else num
    steps += [f"Suma: {' + '.join(show(w) for w in ws)} = {show(s)}", f"Constant: {num(total)} : {show(s)} = {num(k)}"]
    vals = [k * w for w in ws]
    shown = [r2(v) if round2 else v for v in vals]
    for w, v, sv in zip(ws, vals, shown):
        steps.append(f"{show(w)} · {num(k)} = {num(v)}{u}" + (f" ≈ {num(sv, True)}{u}" if sv != v else ""))
    return sol(", ".join(num(v, round2 and v.denominator != 1) + u for v in shown), steps)


S = {}
S[0] = sol("60", ["0,25 · 80 = 20", "80 − 20 = 60"])
S[1] = sol("15", ["3 + 7 = 10", "150 ÷ 10 = 15"])
S[2] = sol("60 places", ["25 % de 80 = 0,25 · 80 = 20 reservades", "80 − 20 = 60 places lliures"])
S[3] = sol("15 llibres per alumne", ["3 + 7 = 10 alumnes", "150 ÷ 10 = 15 llibres per alumne"])
S[4] = sol("0,35 i 7/20", ["35 % = 35/100 = 0,35", "35/100 = 7/20 (dividim per 5)"])
S[5] = sol("12,5 % i 37,5 %", ["0,125 · 100 = 12,5 %", "3/8 = 0,375 → 37,5 %"])
S[6] = sol("9", ["10 % de 60 = 6;  5 % de 60 = 3", "15 % de 60 = 6 + 3 = 9"])
S[7] = pct_rel(3, 8)
S[8] = pct_of(10, 250, "GB")
for i, (p, n) in zip(range(9, 33), [("24", "300"), ("112", "560"), ("3", "83.200"), ("0,5", "840"), ("75", "64"),
                                     ("150", "48"), ("8", "250"), ("0,2", "1.750"), ("42", "150"), ("205", "320"),
                                     ("1", "275"), ("0,75", "2.400"), ("18", "450"), ("325", "80"), ("6", "375"),
                                     ("0,04", "25.000"), ("99", "360"), ("101", "875"), ("9", "1.240"),
                                     ("0,08", "3.750"), ("37", "625"), ("180", "1.250"), ("2", "460"), ("0,6", "275")]):
    S[i] = pct_of(p, n)
S[33] = pct_of(18, "1.250", "còmics")
S[34] = pct_of("12,5", 480, "alzines")
S[35] = pct_of(150, 8, "km")
S[36] = pct_of("0,5", "6.000", "entrades")
S[37] = total_from(40, 28)
S[38] = total_from("12,5", "37,5")
S[39] = total_from(125, 85)
S[40] = total_from("0,8", "14,4")
S[41] = total_from(30, 18, "persones")
S[42] = total_from(12, 42, "L")
S[43] = initial(96, -25, "€")
S[44] = pct_rel(45, 225)
S[45] = pct_rel("6.160", "56.000")
S[46] = pct_rel("6.000", "4.000")
S[47] = pct_rel("3,5", 280)
S[48] = pct_rel(124, 160)
S[49] = pct_rel(270, 240)
S[50] = pct_rel(9, 600)
S[51] = pct_rel(21, 35)
S[52] = sol("30 alumnes; 18 suspesos", ["0,40 · x = 12", "x = 12 : 0,4 = 30 alumnes", "30 − 12 = 18 suspesos"])
S[53] = sol("84 butaques buides", ["Buides: 100 % − 65 % = 35 %", "0,35 · 240 = 84 butaques"])
S[54] = pct_rel(18, 24)
S[55] = sol("35 alumnes; 21 suspesos", ["Aprovats: 100 % − 60 % = 40 %", "0,4 · x = 14 → x = 14 : 0,4 = 35 alumnes",
                                         "Suspesos: 35 − 14 = 21"])
S[56] = pct_of(15, 320, "ous")
S[57] = sol("12 %", ["No han acabat: 150 − 132 = 18", "18 : 150 = 0,12 → 12 %"])
S[58] = sol("180 llibres; 117 sense prestar", ["0,35 · x = 63", "x = 63 : 0,35 = 180 llibres", "180 − 63 = 117 sense prestar"])
S[59] = sol("45 gossos", ["Gossos: 100 % − 37,5 % = 62,5 %", "0,625 · 72 = 45 gossos"])
S[60] = sol("15 plançons", ["Han sobreviscut el 75 %: 0,75 · x = 45", "x = 45 : 0,75 = 60 plançons en total",
                            "No han sobreviscut: 60 − 45 = 15"])
S[61] = sol("63 %", ["100 % − 37 % = 63 %"])
S[62] = sol("42,5 %", ["Vots de B: 160 − 92 = 68", "68 : 160 = 0,425 → 42,5 %"])
S[63] = total_from(70, 210, "kg")
S[64] = increase(240, 15)
S[65] = increase(64, "12,5")
S[66] = initial(450, 25)
S[67] = change(320, 376)
S[68] = increase(48, "12,5", "€")
S[69] = initial(783, 35, "€")
S[70] = change(320, 356)
S[71] = increase("12.500", "3,2", "habitants")
S[72] = initial("1.680", 12, "L")
S[73] = increase("13,70", 35, "€", round2=True)
S[74] = change(240, 282)
S[75] = decrease(360, 15)
S[76] = decrease(640, "12,5")
S[77] = initial(492, -18)
S[78] = change(240, 198)
S[79] = initial(96, -25, "€")
S[80] = decrease(480, "17,5", "€")
S[81] = change(320, 272)
S[82] = decrease("69.580", 15, "persones")
S[83] = initial(615, -18, "hm³")
S[84] = change(640, 560)
S[85] = decrease("6.000", 8, "mAh")
S[86] = chain(500, [20, -20])
S[87] = chain(960, [-25, 10])
S[88] = chain_initial(540, [25, -10])
S[89] = chain(0, [-10, -5, 20])
S[90] = chain(250, [-20, 10], "€")
S[91] = chain_initial("102,60", [-10, -5], "€")
S[92] = chain(0, [25, -12])
S[93] = chain("1.000", [60, 25], "€")
S[94] = chain_initial("13.680", [20, -5], "habitants")
S[95] = chain(800, [-10, -5, -20], "€")
S[96] = change(240, 198)
S[97] = sol("4.080 L al dia (+2 % respecte de l’inicial)", [
    "4.000 · 0,85 = 3.400 L després de la reforma", "3.400 · 1,20 = 4.080 L durant la setmana de calor",
    "Índex global: 0,85 · 1,20 = 1,02 → augment del 2 %", "4.080 L al dia (+2 % respecte de l’inicial)"])
S[98] = pct_of("7,5", 480)
S[99] = pct_rel(54, 240)
S[100] = total_from(16, 48)
S[101] = chain(960, [25, -12])
S[102] = total_from(70, 315, "kg")
S[103] = sol("14 %", ["Estalvi: 2.500 − 2.150 = 350 kWh", "350 : 2.500 = 0,14 → 14 %"])
S[104] = chain(800, [25, -10], "exemplars")
S[105] = sol("Inversa", ["2 · 12 = 24;  4 · 6 = 24;  8 · 3 = 24", "# El producte és constant: proporcionalitat inversa.", "Inversa"])
S[106] = sol("Directa", ["5 : 2 = 2,5;  10 : 4 = 2,5;  20 : 8 = 2,5", "# El quocient és constant: proporcionalitat directa.", "Directa"])
S[107] = sol("No és proporcional", ["2 km: 3 + 2 · 2 = 7 €", "4 km: 3 + 2 · 4 = 11 €",
                                    "# Si fos proporcional, el doble de km costaria el doble (14 €).", "No és proporcional"])
S[108] = rule3(3, 24, 6, inverse=True, unit="min")
S[109] = rule3(4, 18, 10)
S[110] = sol("a = 24, b = 15", ["Constant: 8 : 3", "a = 9 · 8 : 3 = 24", "b = 40 · 3 : 8 = 15"])
S[111] = rule3(5, "37,5", 8, unit="€")
S[112] = rule3(6, 450, 10, unit="g")
S[113] = rule3(6, 84, 15, unit="pàgines")
S[114] = rule3(6, 20, 15, inverse=True)
S[115] = sol("a = 12, b = 8", ["Producte constant: 4 · 18 = 72", "a = 72 : 6 = 12", "b = 72 : 9 = 8"])
S[116] = rule3(4, 18, 6, inverse=True, unit="min")
S[117] = rule3(80, 3, 120, inverse=True, unit="h")
S[118] = rule3(8, 15, 12, inverse=True, unit="dies")
S[119] = sol("288", ["z = k · x · y → k = 120 : (4 · 5) = 6", "z = 6 · 6 · 8 = 288"])
S[120] = sol("30", ["z = k · x / y → k = 60 · 3 : 9 = 20", "z = 20 · 12 : 8 = 30"])
S[121] = sol("1.600 peces", ["# Directament proporcional a màquines i a hores.",
                             "960 · (5/4) · (8/6) = 960 · 5 · 8 : (4 · 6)", "= 1.600 peces"])
S[122] = sol("160 dies", ["# Menys operaris i menys hores → més dies (inversa en tots dos).",
                          "40 · (10/4) · (8/5) = 40 · 10 · 8 : (4 · 5)", "= 160 dies"])
S[123] = sol("10 dies", ["Consum per persona i dia: 48 : (12 · 8) = 0,5 kg", "15 persones: 15 · 0,5 = 7,5 kg al dia",
                         "75 : 7,5 = 10 dies"])
S[124] = share(840, [2, 3, 7])
S[125] = share(360, ["0,5", 1, "1,5"])
S[126] = share("18.000", ["15.000", "12.000", "18.000"], unit="€")
S[127] = share("42.000", [240, 360, 480], unit="L", round2=True)
S[128] = share("1.440", [6, 9, 15], unit="€")
S[129] = share(960, [2, 3, 6], inverse=True)
S[130] = share(450, [3, 4, 6], inverse=True)
S[131] = share(840, [2, 3, 6], inverse=True, unit="punts")
S[132] = share("1.380", [4, 5, 10], inverse=True, unit="€")
S[133] = share("1.050", [2, 4, 8], inverse=True, unit="€")
S[134] = sol("50 %, 33,33 % i 16,67 %", ["Inversament a 2, 3 i 6 → directament a 1/2, 1/3 i 1/6",
                                         "Suma: 1/2 + 1/3 + 1/6 = 1", "Parts: 1/2 = 50 %, 1/3 ≈ 33,33 %, 1/6 ≈ 16,67 %"])
S[135] = share(720, [2, 3, 4])
S[136] = share(780, [2, 3, 4], inverse=True)
S[137] = share(450, [2, 3, 5], unit="llibres")
S[138] = share(660, [2, 3, 6], inverse=True, unit="punts")
S[139] = sol("10", ["3 · 12 + 2 · 7 = 36 + 14 = 50", "3 + 2 = 5", "50 ÷ 5 = 10"])
S[140] = sol("2 i 18", ["180 ÷ 90 = 2", "180 ÷ 10 = 18"])
S[141] = sol("10 punts", ["Total: 3 · 12 + 2 · 7 = 50 punts", "Mitjana: 50 ÷ 5 = 10 punts"])
S[142] = sol("Al cap de 2 h", ["# S’acosten a 20 + 25 = 45 km/h", "t = 90 : 45 = 2 h"])
S[143] = sol("10,4", ["(8 · 3 + 14 · 2) : (3 + 2)", "= (24 + 28) : 5", "= 52 : 5 = 10,4"])
S[144] = sol("x = 50 %", ["(20 · 3 + x · 2) : 5 = 32", "60 + 2x = 160", "2x = 100", "x = 50 %"])
S[145] = sol("10,40 €/kg", ["Cost: 12 · 12,40 + 8 · 7,40 = 148,80 + 59,20 = 208 €", "Quantitat: 12 + 8 = 20 kg",
                            "208 : 20 = 10,40 €/kg"])
S[146] = sol("84,5 % d’or", ["Or: 3.500 · 0,80 + 1.500 · 0,95 = 2.800 + 1.425 = 4.225 g",
                             "Total: 3.500 + 1.500 = 5.000 g", "4.225 : 5.000 = 0,845 → 84,5 %"])
S[147] = sol("5,80 €/L", ["Cost total: 20 · 4 = 80 €", "Oli barat: 12 · 2,80 = 33,60 €", "Oli de qualitat: 80 − 33,60 = 46,40 €",
                          "46,40 : 8 = 5,80 €/L"])
S[148] = sol("d = 180", ["d = 72 · 2,5 = 180"])
S[149] = sol("t = 3", ["540 = 180 · t", "t = 540 : 180 = 3"])
S[150] = sol("t = 3,5", ["84 = 24 · t", "t = 84 : 24 = 3,5"])
S[151] = sol("2,5 h (2 h 30 min)", ["# S’apropa a 120 − 90 = 30 km/h", "t = 75 : 30 = 2,5 h"])
S[152] = sol("2,4 h (2 h 24 min)", ["# S’apropen a 120 + 90 = 210 km/h", "t = 504 : 210 = 2,4 h"])
S[153] = sol("15 min", ["En 5 min (1/12 h) el camió fa 90 : 12 = 7,5 km", "# La moto s’apropa a 120 − 90 = 30 km/h",
                        "t = 7,5 : 30 = 0,25 h = 15 min"])
S[154] = sol("Al cap de 50 s", ["# En sentits contraris s’apropen a 5 + 3 = 8 m/s", "t = 400 : 8 = 50 s"])
S[155] = sol("36", ["26 + 22 − 8 = 40", "1.440 ÷ 40 = 36"])
S[156] = sol("x = 30", ["12x = 540 − 180", "12x = 360", "x = 30"])
S[157] = sol("x = 25", ["225 ÷ x = 15 − 6 = 9", "x = 225 ÷ 9 = 25"])
S[158] = sol("45 min", ["Cabal net: 28 − 8 = 20 L/min", "900 : 20 = 45 min"])
S[159] = sol("900 pàgines", ["Entre les dues: 45 + 30 = 75 pàgines/min", "75 · 12 = 900 pàgines"])
S[160] = sol("30 alumnes", ["240 + 7x = 15x", "240 = 8x", "x = 30 alumnes"])
S[161] = sol("1.389,15", ["1,05³ = 1,157625", "1.200 · 1,157625 = 1.389,15"])
S[162] = sol("x = 2.500", ["1,04² = 1,0816", "x = 2.704 : 1,0816 = 2.500"])
S[163] = sol("i = 6 %", ["1 + i = √1,1236 = 1,06", "i = 0,06 → 6 %"])
S[164] = sol("5.468,67 €", ["Dos anys i mig = 10 trimestres", "5.000 · 1,009¹⁰", "= 5.000 · 1,093734… ≈ 5.468,67 €"])
S[165] = sol("2.000 €", ["C · 1,04² = 2.163,20", "C · 1,0816 = 2.163,20", "C = 2.163,20 : 1,0816 = 2.000 €"])
S[166] = sol("5 %", ["2.000 · (1 + i)² = 2.205", "(1 + i)² = 2.205 : 2.000 = 1,1025", "1 + i = √1,1025 = 1,05",
                     "i = 0,05 → 5 %"])
S[167] = sol("615,13 €", ["8.000 · 1,025³ = 8.000 · 1,076890625 = 8.615,125", "Guany: 8.615,125 − 8.000 ≈ 615,13 €"])


def _check():
    assert abs(5000 * 1.009 ** 10 - 5468.67) < 0.01, 5000 * 1.009 ** 10
    assert abs(1200 * 1.05 ** 3 - 1389.15) < 0.001
    assert abs(8000 * 1.025 ** 3 - 8615.125) < 0.001


_check()
