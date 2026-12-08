"""Solucions del banc temes/3r/sistemes-equacions.js (per posició)."""
from algebra import num
from sistemes_llibre import M, MANY, SYS, W

n = num
S = {}
S[1] = [M("x + y = 43; per exemple (20; 23), (30; 13), (40; 3)",
          ["2x + 2y = 86", "x + y = 43", "Per exemple: x = 20, y = 23;  x = 30, y = 13;  x = 40, y = 3"])]
S[2] = [M("(4; 1) i (0; −2)", ["(4; 1): 12 − 4 = 8 ✓", "(3; 2): 9 − 8 = 1 ✗", "(0; −2): 0 + 8 = 8 ✓",
                               "(1; −1): 3 + 4 = 7 ✗", "(4; 1) i (0; −2)"])]
S[3] = [M("Per exemple (0; −5), (1; −3), (3; 1)", ["y = 2x − 5", "x = 0 → y = −5;  x = 1 → y = −3;  x = 3 → y = 1"])]
S[4] = [M("(0; 12) (1; 9) (3; 3) (4; 0) (5; −3) (−1; 15) (−2; 18) (−3; 21)",
          ["y = 12 − 3x  i  x = (12 − y) : 3", "(0; 12) (1; 9) (3; 3) (4; 0)", "(5; −3) (−1; 15) (−2; 18) (−3; 21)"])]
S[5] = [M("2x − y = 5 · x + 2y = −3 · x − 2y = −1",
          ["2x − 5 = y → 2x − y = 5", "x − 3 = 2x + 2y → −x − 2y = 3 → x + 2y = −3", "2y = x + 1 → x − 2y = −1"])]
S[6] = [M("Passa per (0; −2), (2; −1) i (4; 0)", ["y = (x − 4) : 2", "x = 0 → y = −2;  x = 2 → y = −1;  x = 4 → y = 0"])]
S[7] = [M("Es tallen a (−2; −2)", ["x − y = 0: (0; 0), (1; 1), (2; 2)", "x − 2y = 2: (0; −1), (2; 0), (4; 1)",
                                   "# On es tallen: x = y → x − 2x = 2 → x = −2", "Es tallen a (−2; −2)"])]
S[8] = [M("Rectes per (0; −1)-(1; 1), (0; 1)-(1; −1) i (0; 3)-(2; 4)",
          ["2x − y = 1 → y = 2x − 1: (0; −1), (1; 1)", "2x + y = 1 → y = 1 − 2x: (0; 1), (1; −1)",
           "y = x/2 + 3: (0; 3), (2; 4), (−2; 2)"])]
S[9] = [M("2x + 3y = 8", ["x = hamburguesa, y = aigua", "2x + 3y = 8", "Punts: (4; 0), (1; 2), (−2; 4)"])]
S[10] = [M("Totes es compleixen a (4; 3)", ["5 · 4 + 4 · 3 = 32 ✓;  4 − 3 = 1 ✓", "4 − 4 · 3 = −8 ✓;  3 · 4 + 3 = 15 ✓"])]
S[11] = [M("Tots tres tenen la solució (6; 3)", ["a) x + y = 9 i x − y = 3 → 2x = 12 → x = 6, y = 3",
                                                 "b) 2x = 12 → x = 6; y = 9 − 6 = 3", "c) x = 6, y = 3",
                                                 "# Totes les parelles de rectes es tallen al punt (6; 3)."])]
S[12] = [SYS("x - 4y = -8; 3x + y = 15", note="Les rectes es tallen: compatible determinat (SCD).")]
S[13] = [SYS("2x + 3y = 15; 4x + 6y = 30")]
S[14] = [SYS("2x + 3y = 15; 4x + 6y = 18")]
S[15] = [M("SI", ["Mateixos coeficients, termes diferents: rectes paral·leles", "SI"], "a"),
         M("SCD", ["2/(−2) ≠ 1/5: les rectes es tallen", "SCD"], "b"),
         M("SCI", ["La 2a és el doble de la 1a: mateixa recta", "SCI"], "c"),
         M("SCD (x = 2, y = 3)", ["Sumant: 4x = 8 → x = 2, y = 3", "SCD (x = 2, y = 3)"], "d")]
S[16] = [M("x − 4y = 10 i 2x − y = 13", ["6 − 4 · (−1) = 10", "2 · 6 − (−1) = 13 → 2x − y = 13"], "SCD"),
         M("4x + 2y = qualsevol nombre ≠ 16 (p. ex. 10)", ["La 2a ha de ser el doble de la 1a als coeficients però no al terme: ≠ 16"], "SI"),
         M("4x + 2y = 16", ["Doble de la 1a equació: 4x + 2y = 16"], "SCI 1"),
         M("5x + 11y = 3 i 15x + 33y = 9", ["La 2a és el triple de la 1a: 33 = 3 · 11 → 15x; 9 = 3 · 3"], "SCI 2")]
S[17] = [SYS("x - 3y = -5; 3x + 2y = 18")]
S[18] = [SYS("5x + y = -2; 3x + 2y = 3", check=True)]
S[19] = MANY("auto", "x + 3y = 5; 5x + 7y = 13", "6x + 3y = 0; 3x - y = 3", "3x + 9y = 4; 2x + 3y = 1", "x - 4y = 11; 5x + 7y = 1")
S[20] = [SYS("3x + 2y = 18; x - 3y = -5", "igualació")]
S[21] = [SYS("5x + 12y = 6; 3x + 2y = 2", "igualació")]
S[22] = MANY("igualació", "3x + 8y = 5; 2x - 2y = 7", "5x + 3y = 28; 7x + 2y = -7", "3x - 5y = -1; 7x + 10y = 2",
             "2x + 9y = -1; 3x + 15y = -1")
S[23] = [SYS("3x + 2y = 7; 4x - 3y = 15", "reducció")]
S[24] = MANY("reducció", "5x + 7y = -1; 3x - 7y = 33", "2x + 5y = 10; 7x + 10y = 20")
S[25] = MANY("reducció", "3x + 5y = 11; 4x - 5y = 38", "x + 3y = 5; 5x + 7y = 13", "x - 4y = 11; 5x + 7y = 1",
             "6x + 3y = 0; 3x - y = 3")
S[26] = [SYS("(x - 1)/5 - (x - y)/3 = (2x + 9y)/15 - 5; -5(x + y - 8) + 13 = -3y - 7")]
S[27] = [SYS("3x + 7y = 14; 5x - 8y = -9", "reducció")]
S[28] = [SYS("5(x + 3) - 2(y - 1) = 3(5x - y) - 8x; (x + 1)/7 - y/5 = 2")]
S[29] = [SYS("7x + 5y = 11; 35x - 12y = 129", "reducció")]
S[30] = [M("(1; 2) i (−2; −1)", ["y = x + 1", "x² + (x + 1)² = 5", "2x² + 2x + 1 = 5", "x² + x − 2 = 0",
                                "x = [−1 ± √9] : 2 → x₁ = 1, x₂ = −2", "x = 1 → y = 2;  x = −2 → y = −1"])]
S[31] = [M("(7; 3), (7; −3), (−7; 3), (−7; −3)", ["# Sumem les dues equacions:", "2x² = 98 → x² = 49 → x = ±7",
                                                 "y² = 58 − 49 = 9 → y = ±3"])]
S[32] = [M("(4; 2) i (2; 4)", ["y = 6 − x", "x² + (6 − x)² = 20", "2x² − 12x + 16 = 0 → x² − 6x + 8 = 0",
                               "x = 4 o x = 2", "x = 4 → y = 2;  x = 2 → y = 4"], "a"),
         M("(±5; ±4): 4 solucions", ["Sumem: 2x² = 50 → x² = 25 → x = ±5", "y² = 41 − 25 = 16 → y = ±4"], "b"),
         M("No té solució real", ["y = 16 − x", "x² + (16 − x)² = 64", "2x² − 32x + 192 = 0 → x² − 16x + 96 = 0",
                                  "Discriminant: 256 − 384 = −128 < 0", "No té solució real"], "c"),
         M("(10; 6)", ["x² − y² = (x − y)(x + y) = 64", "4(x + y) = 64 → x + y = 16", "x − y = 4 → 2x = 20",
                       "x = 10, y = 6"], "d")]
S[33] = [W(["x = desenes, y = unitats", "(10x + y) − (10y + x) = 3x → 6x − 9y = 0", "x + y = 15"],
           "6x - 9y = 0; x + y = 15", lambda x, y: f"El nombre és {n(10 * x + y)}")]
S[34] = [W(["x = desenes, y = unitats", "2(10x + y) − (10y + x) = 31 → 19x − 8y = 31", "y = x + 3"],
           "19x - 8y = 31; -x + y = 3", lambda x, y: f"El nombre és {n(10 * x + y)}")]
S[35] = [W(["x = nois d’ahir, y = noies d’ahir", "x = y + 10", "Avui: x = 2(y + 1)"],
           "x - y = 10; x - 2y = 2", lambda x, y: f"Ahir hi havia {n(x)} nois i {n(y)} noies")]
S[36] = [W(["x = litres a 3 €/L, y = litres a 2,20 €/L", "x + y = 16", "3x + 2,2y = 2,5 · 16 = 40"],
           "x + y = 16; 3x + 2,2y = 40", lambda x, y: f"{n(x)} L del de 3 € i {n(y)} L del de 2,20 €")]
S[37] = [W(["x = preu de l’abric de Valentina, y = preu del de Jordi", "y = x + 25",
            "Jordi paga 8 € més: 0,80y = 0,85x + 8"], "-x + y = 25; -0,85x + 0,8y = 8",
           lambda x, y: f"Valentina {n(x)} € i Jordi {n(y)} €")]
S[38] = [M("Costats de 24 m i 10 m", ["x + y = 34", "x² + y² = 26² = 676", "y = 34 − x → x² + (34 − x)² = 676",
                                       "2x² − 68x + 480 = 0 → x² − 34x + 240 = 0", "x = [34 ± √196] : 2 = [34 ± 14] : 2",
                                       "x = 24 → y = 10"])]
S[39] = [W(["x = litres al 3,50 %, y = litres al 2 %", "x + y = 50", "0,035x + 0,02y = 0,0308 · 50 = 1,54"],
           "x + y = 50; 0,035x + 0,02y = 1,54", lambda x, y: f"{n(x)} L al 3,50 % i {n(y)} L al 2 %")]
S[40] = [W(["x = camisa, y = jersei", "x + y = 110", "0,80x + 0,85y = 90,50"], "x + y = 110; 0,8x + 0,85y = 90,5",
           lambda x, y: f"Camisa {n(x)} € i jersei {n(y)} €")]
S[41] = [M("Costats iguals de 13 cm (base de 10 cm)", ["x = costat igual, b = base: 2x + b = 36 → b/2 = 18 − x",
                                                      "Pitàgores: x² = 12² + (18 − x)²", "x² = 144 + 324 − 36x + x²",
                                                      "36x = 468 → x = 13", "b = 36 − 26 = 10"])]
S[42] = [W(["x = preu per dia, y = preu per km", "4x + 580y = 151", "3x + 650y = 145,50"],
           "4x + 580y = 151; 3x + 650y = 145,5", lambda x, y: f"{n(x)} €/dia i {n(y)} €/km: 6 dies i 350 km → {n(6 * x + 350 * y, True)} €",
           "reducció")]
S[43] = [W(["x = persones al principi, y = preu inicial del regal", "12x = y", "10(x + 3) = y + 14"],
           "12x - y = 0; 10x - y = -16", lambda x, y: f"Són {n(x + 3)} persones i el regal costa {n(y + 14)} €")]
S[44] = [W(["x = boles blanques, y = negres", "x + 1 = 0,25(x + y + 1) → 3x − y = −3",
            "x − 1 = 0,20(x + y − 1) → 4x − y = 4"], "3x - y = -3; 4x - y = 4",
           lambda x, y: f"{n(x)} blanques i {n(y)} negres")]
S[45] = [M("Altura 4 m i costat oblic 5 m", ["B = base gran, h = altura, c = costat oblic",
                                             "Diagonal curta = √(3² + h²) = c = √((B − 3)² + h²) → B − 3 = 3 → B = 6",
                                             "3 + 6 + h + c = 18 → c = 9 − h", "(9 − h)² = 9 + h² → 81 − 18h = 9 → h = 4",
                                             "c = 5"])]
S[46] = [M("Diagonals de 16 cm i 12 cm", ["Semidiagonals: p + q = 14 i p² + q² = 10² = 100",
                                          "q = 14 − p → p² + (14 − p)² = 100 → p² − 14p + 48 = 0",
                                          "p = 8, q = 6", "Diagonals: 16 cm i 12 cm"])]
S[47] = [M("És solució del primer, però no del segon", ["1r: 7(−2) + 4 = −10 ✓;  3(−2) − 2 = −8 ✓",
                                                        "2n: −2 + 2 = 0 ✓;  −4 + 6 = 2 ≠ 1 ✗"])]
S[48] = [M("Sí: tots dos tenen la solució (−3; 2)", ["1r: x = 1 − 2y → 2 − 4y + 5y = 4 → y = 2, x = −3",
                                                    "2n: x = 3 − 3y → 15 − 15y + 8y = 1 → y = 2, x = −3"])]
S[49] = [SYS(t, label=l, note="Gràficament: és el punt on es tallen les dues rectes.") for t, l in
         [("3x - y = 1; x + 2y = 5", "a"), ("3x - y = 0; 3x + y = -6", "b"), ("x + 3y = -5; 2x - y = 4", "c"),
          ("2x - 3y = -4; x + 8y = -2", "d")]]
S[50] = MANY("auto", "x + 3y = 0; 2x + y = -5", "8x - 3y = -25; x - 5y = -17", "7x - y = -6; 4x + 3y = 3",
             "2x + 16 = 2y; 2y - 3x = 16")
S[51] = MANY("igualació", "3x - y = 1; 2x + y = -1", "x + 3y = -4; x - 2y = 6", "y = 6x; 7x = 2y - 5",
             "3x - 4y = -4; 2x + y = -1")
S[52] = MANY("reducció", "4x - 3y = 2; 2x + y = -4", "x + 2y = 1; 3x - y = 7", "2x + 3y = 1; 4x - 5y = -9",
             "3x - 2y = 19; 4x + 3y = -3")
S[53] = [M("x = 2, y = 3", ["# Substitució directa: 3x = 6 → x = 2", "10 + 4y/3 = 14 → 4y/3 = 4 → y = 3"], "a"),
         SYS("6x - 3y = 3; 3x + 6y = 9", "reducció", label="b"), SYS("5x + y = 6; 3x - 2y = 14", label="c"),
         SYS("1,2x + 0,7y = 13; x - 0,5y = 0", label="d")]
S[54] = [SYS("0,6x + 0,3y = 1,5; 4,2x - 2,8y = 5,6", label="a", check=True),
         SYS("0,2x - 0,3y = 1,2; 0,4x + 1,4y = -1,6", label="b", check=True)]
S[55] = [SYS("x - 2y = -6; x - 2y = 2", label="a"), SYS("x + 3y = 6; 2x + 6y = 12", label="b"),
         SYS("x - 2y = -6; y = 0", label="c"), SYS("x - 2y = 2; x = 0", label="d")]
S[56] = MANY("auto", "2x - 5y = -2; 3,25x - 2,5y = 8", "0,2x - 1,7y = 6,1; 1,23x + 0,8y = 3,75",
             "3(x - 1) + y = 0; 3(x + 1) + y = -5", "x + y = 4 - y; 3x - 5 = 7 - 6y")
S[57] = MANY("reducció", "3x + 2y = 10; 2x + 3y = 5", "-4x + 5y = -14; 3x + 7y = -11")
S[58] = MANY("auto", "2x - y = 1; 4x - 2y = 8", "x - 2y = 5; 2x - 4y = 10", "5x + 2y = -1; 4x - y = 7",
             "x - 2y = 5; 2x - 4y = -3")
S[59] = MANY("auto", "2x + y = 0; 5x - 3 = 9y - 3", "2(3x - 2) = y - 1; 3(x + y) + 2(x - y) = 8",
             "x/3 - y/2 = 4; x/2 + y/4 = 2", "3(x + 1) + 2(y - 3) = 8; 4(7 - 2x) - (2y - 5) = -3")
S[60] = MANY("auto", "x/7 = y/5; 3x - y = 24", "2x/3 = 3y/4; x + 2y = 50",
             "(2 - x)/3 + (3 + y)/6 = 2; (8 - 3x)/6 - (2 + y)/9 = 2",
             "(x - 1)/2 + (y + 1)/4 = 1; (2x - 1)/2 - (2y + 1)/6 = 1")
S[61] = MANY("auto", "7x/3 + 3y/4 = 41; -3x/5 + 5y/2 = 11", "x/5 - 0,3y = 6/5; 0,4x + 7y/5 = -1,6",
             "(x + 15)/8 + 3(y + 1)/16 = 3; (7 - x)/2 - (1 + y)/12 = 3",
             "(3x + 11)/4 - (y + 1)/3 = 23/6; (2x - 1)/2 - (y + 3)/4 = 1/4")
S[62] = [W(["x = ampolles d’1,5 L, y = de 2 L", "x + y = 1.100", "1,5x + 2y = 2.000"], "x + y = 1100; 1,5x + 2y = 2000",
           lambda x, y: f"{n(x)} d’1,5 L i {n(y)} de 2 L")]
S[63] = [W(["x = bicicleta, y = ordinador", "x + y = 2.500", "0,90x + 0,85y = 2.157,50"], "x + y = 2500; 0,9x + 0,85y = 2157,5",
           lambda x, y: f"Bicicleta {n(x)} € i ordinador {n(y)} €")]
S[64] = [W(["x = llibre, y = disc", "3x + 4y = 100 − 5 = 95", "4x + 4y = 100 + 10 = 110"], "3x + 4y = 95; 4x + 4y = 110",
           lambda x, y: f"Llibre {n(x)} € i disc {n(y, True) if y.denominator != 1 else n(y)} €", "reducció")]
S[65] = [W(["x = noies, y = nois", "x + y = 1.200", "0,30x + 0,25y = 333"], "x + y = 1200; 0,3x + 0,25y = 333",
           lambda x, y: f"{n(x)} noies i {n(y)} nois")]
S[66] = [W(["x = capsa petita, y = capsa gran", "y = x + 30", "3x = y/2 → 6x = y"], "-x + y = 30; 6x - y = 0",
           lambda x, y: f"Petita {n(x)} bombons i gran {n(y)}")]
S[67] = [W(["x = vàlides, y = defectuoses", "x + y = 2.100", "0,30x − 0,40y = 484,40"], "x + y = 2100; 0,3x - 0,4y = 484,4",
           lambda x, y: f"{n(x)} vàlides i {n(y)} defectuoses")]
S[68] = [W(["x = pantalons, y = sabates", "x + y = 126", "1,14x = 0,75y"], "x + y = 126; 1,14x - 0,75y = 0",
           lambda x, y: f"Pantalons {n(x)} € i sabates {n(y)} €")]
S[69] = [W(["x = encerts, y = no encertades", "x + y = 50", "4x − 3y = 0,58 · 200 = 116"], "x + y = 50; 4x - 3y = 116",
           lambda x, y: f"{n(x)} encerts i {n(y)} no encertades")]
S[70] = [W(["x = Carme, y = Martina", "x = 3y", "x + 15 = 2(y + 15)"], "x - 3y = 0; x - 2y = 15",
           lambda x, y: f"Carme {n(x)} anys i Martina {n(y)}")]
S[71] = [M("Tenia 30 monedes", ["x = monedes de 20 cèntims", "Valor: 0,20x = x − 24 (monedes d’1 €)",
                                 "0,8x = 24 → x = 30", "Tenia 30 monedes"])]
S[72] = [W(["x = grams al 60 %, y = grams al 85 %", "x + y = 300", "0,60x + 0,85y = 0,75 · 300 = 225"],
           "x + y = 300; 0,6x + 0,85y = 225", lambda x, y: f"{n(x)} g del 60 % i {n(y)} g del 85 %")]
S[73] = [W(["x = L al 6,50 %, y = L a l’11 %", "x + y = 50", "0,065x + 0,11y = 0,083 · 50 = 4,15"],
           "x + y = 50; 0,065x + 0,11y = 4,15", lambda x, y: f"{n(x)} L al 6,50 % i {n(y)} L a l’11 %")]
S[74] = [W(["x = bus més ple, y = l’altre", "x + y = 120", "x − (2/5)x = y + (2/5)x → x/5 = y"],
           "x + y = 120; x - 5y = 0", lambda x, y: f"{n(x)} i {n(y)} persones")]
S[75] = [W(["x = dies, y = testos de la comanda", "250x = y − 150", "260x = y + 80"],
           "250x - y = -150; 260x - y = 80", lambda x, y: f"{n(x)} dies i {n(y)} testos", "reducció")]
S[76] = [M("Al cap d’1 h 15 min, a 137,5 km", ["t = temps del cotxe (h)", "110t = 25 + 90t", "20t = 25 → t = 1,25 h",
                                                "Distància: 110 · 1,25 = 137,5 km"])]
S[77] = [M("Tren 75,5 km/h i bus 80,5 km/h", ["x = velocitat del tren, x + 5 = la del bus", "1,5(x + x + 5) = 234",
                                              "2x + 5 = 156 → x = 75,5"])]
S[78] = [M("A: 2 € fixos + 8 €/kg · B: 4 € fixos + 7 €/kg", [
    "x = fix d’A, y = preu per kg d’A (sense IVA)", "A, 2 kg: 1,21(x + 2y) = 21,78 → x + 2y = 18",
    "B, 1 kg: 1,21((x + 2) + (y − 1)) = 13,31 → x + y = 10", "y = 8, x = 2", "B: fix 4 €, 7 €/kg"])]
S[79] = [W(["x = desenes, y = unitats", "(10x + y) − (10y + x) = 2x → 7x − 9y = 0", "x + y = 16"],
           "7x - 9y = 0; x + y = 16", lambda x, y: f"El nombre és {n(10 * x + y)}")]
S[80] = [W(["x = desenes, y = unitats", "x + y = 9", "3(10x + y) = (10y + x) + 9 → 29x − 7y = 9"],
           "x + y = 9; 29x - 7y = 9", lambda x, y: f"El nombre és {n(10 * x + y)}")]
S[81] = [M("a = 10 cm, b = 18 cm", ["Tales: a/5 = b/9 → 9a = 5b", "Àrea del trapezi: (a + b)/2 · 4 = 56 → a + b = 28",
                                     "a = 5b/9 → 14b/9 = 28 → b = 18", "a = 10"])]
S[82] = [M("≈ 9,3 m³; amb més de 25 m³ convé B i fins a 9 m³ convé A", [
    "A(x) = B(x): 0,033x² + 0,165x − 4,4 = 0", "x² + 5x − 133,3 = 0 → x ≈ 9,31 m³",
    "A(25) = 71,78 €  i  B(25) = 51,43 € → convé B", "A(9) = 15,98 €  i  B(9) = 16,23 € → convé A"])]
S[83] = [M("≈ 1.194,67 km", ["d = distància", "Anada a 560 km/h i tornada a 640 km/h: d/560 + d/640 = 4",
                              "(8d + 7d)/4.480 = 4 → 15d = 17.920", "d ≈ 1.194,67 km"])]
S[84] = [W(["x = g al 10 %, y = g al 50 %", "x + y = 80", "0,10x + 0,50y = 0,25 · 80 = 20"], "x + y = 80; 0,1x + 0,5y = 20",
           lambda x, y: f"{n(x)} g al 10 % i {n(y)} g al 50 %")]
S[85] = [W(["x = base, y = altura", "x − 80 = y + 20 → x − y = 100", "(x − 60)(y + 20) = xy − 400 → 20x − 60y = 800 → x − 3y = 40"],
           "x - y = 100; x - 3y = 40", lambda x, y: f"Base {n(x)} cm i altura {n(y)} cm")]
S[86] = [M("749", ["Diferència d: 9 − a = (3a − b) − 9 = 2b", "a + 2b = 9  i  a − b = 3", "b = 2, a = 5, d = 4",
                   "a₁₈₇ = 5 + 186 · 4 = 749"])]
S[87] = [M("12 cm", ["Heró: s = (15 + 13 + 14) : 2 = 21", "Àrea = √(21 · 6 · 8 · 7) = √7.056 = 84 cm²",
                     "h = 2 · 84 : 14 = 12 cm"])]
S[88] = [M("a = 8, b = 3, c = 4, d = 11, e = 12, f = 7", [
    "f + b = 10, a + c = 12, b + d = 14, c + e = 16, d + f = 18, e + a = 20",
    "a + c + e = (12 + 16 + 20) : 2 = 24 → a = 8, c = 4, e = 12",
    "b + d + f = (10 + 14 + 18) : 2 = 21 → b = 3, d = 11, f = 7"])]
S[89] = [M("x = 3, y = −1, z = 1", ["x = 3", "6 − 3y = 9 → y = −1", "3 − 1 − z = 1 → z = 1"], "a"),
         M("x = 2, y = 3, z = 4", ["z = 4", "3x − 2y = 0 i x + y = 5", "x = 2, y = 3"], "b"),
         M("x = −2, y = 0, z = −2", ["Restant les dues primeres: 2y = 0 → y = 0", "x = z i x + z = −4 → x = −2, z = −2"], "c"),
         M("x = 1, y = 4, z = −2", ["De les dues primeres: z = 3 − 5 = −2", "y = 2 − (−2) = 4", "x = 5 − 4 = 1"], "d")]
S[90] = [M("rA = 9 cm, rB = 5 cm, rC = 8 cm", ["rA + rB = 14, rA + rC = 17, rB + rC = 13",
                                               "Sumant: rA + rB + rC = 22", "rA = 22 − 13 = 9, rB = 22 − 17 = 5, rC = 22 − 14 = 8"])]
S[91] = [M("72", ["10x + y = 8(x + y) → 2x = 7y", "Xifres: x = 7, y = 2", "72 = 8 · 9 ✓"])]
S[92] = [M("Es tallen a (1; −1)", ["2x − y = 3: (0; −3), (1; −1), (2; 1)", "x + y = 0 → sumant: 3x = 3 → x = 1, y = −1"])]
S[93] = [M("Per exemple: x + y = 1 i x − y = 3", ["2 + (−1) = 1 ✓", "2 − (−1) = 3 ✓"])]
S[94] = [M("m = 2", ["1r sistema: x = 5, y = 3", "2n: y = 3 i x − y = m → m = 5 − 3 = 2"])]
S[95] = [M("(3; 1) és solució d’i) però no d’ii)", ["i) 3 + 1 = 4 ✓; 3 − 2 = 1 ✓; 6 − 6 = 0 ✓",
                                                   "ii) 3 − 1 = 2 ✓; 6 − 3 = 3 ✓; 3 + 1 = 4 ≠ 5 ✗",
                                                   "Canvi possible a ii): x + 2y = 5 (3 + 2 = 5)"])]
S[96] = [M("3x + 2y = 5 i 2x − y = 8", ["9 − 4 = 5", "2 · 3 + 2 = 8"], "SCD"),
         M("2x + 2y = nombre ≠ 10 (p. ex. 7)", ["2x + 2y = 7"], "SI"),
         M("6x − 4y = 8", ["Doble de la 1a"], "SCI 1"),
         M("2x − 4y = −14", ["−2 vegades la 1a"], "SCI 2")]
S[97] = [M("F, C, C, F", ["L’equació x/3 − 1/x = 1 no és lineal (1/x) → Fals",
                          "La 2a equació és −2 vegades la 1a → SCI → Cert",
                          "Tots dos tenen la solució (4; −1) → Cert",
                          "5x + 3y = 18 té infinites solucions (p. ex. (0; 6)) → Fals"])]
S[98] = [M("i) (1; −1) SCD · ii) (5; 3) SCD · iii) SI", ["i) x + y = 0, x − y = 2 → (1; −1)",
                                                       "ii) x − y = 2, 7y − x = 16 → 6y = 18 → (5; 3)",
                                                       "iii) x + y = 0 i x + y = 8: paral·leles → SI"])]
S[99] = [M("a = 9, b = 6", ["Cal que la 2a sigui el triple de la 1a: 15 = 3 · 5", "a = 9, b = 6",
                            "Tres solucions: (1; 1), (3; −2), (−1; 4)",
                            "a = 6, b = 4: 6x + 4y = 15 i 6x + 4y = 10 → paral·leles (SI)"])]
S[100] = [M("2 càntirs de 8 dracmes i 4 de 5", ["8x + 5y = (x + y)²", "Provant amb x + y = 6: 8x + 5(6 − x) = 36 → x = 2",
                                                "x = 2, y = 4 → 16 + 20 = 36 = 6² ✓"])]
S[101] = [M("7 de xocolata i 4 de crema", ["5x + 3y = 47 amb x > y", "y = 4 → 5x = 35 → x = 7 ✓"])]
S[102] = [SYS("x + 3y = 0; 2x + y = -5")]
S[103] = [SYS("x + 3y = -4; x - 2y = 6", "reducció")]
S[104] = [SYS("4x - 3y = 2; 2x + y = -4", "igualació")]
S[105] = [SYS("x + y = 5; -3x + y = -3", label="a", note="Gràficament: les rectes es tallen a (2; 3)."),
          SYS("x - 2y = 10; -x/2 + y = 5", label="b", note="Les rectes són paral·leles.")]
S[106] = MANY("auto", "6x - 3y = 9; 2x - y = 3", "x - y = 2; 2x + y = 7", "x + 3 = 0; 2y + 6 = 0", "2x + y = 5; 4x + 2y = 9")
S[107] = [SYS("(x + 1)/3 + y = 1; (x - 3)/4 + 2y = 1", label="a"), SYS("1,5x + 0,25y = -2; 2x - 0,5y = -6", label="b")]
S[108] = [M("(1; −1) i (2; 2)", ["y = 3x − 4", "x² − (3x − 4)² = 0 → −8x² + 24x − 16 = 0 → x² − 3x + 2 = 0",
                                 "x = 1 → y = −1;  x = 2 → y = 2"], "a"),
          M("(5; 8) i (3/2; 23/2)", ["y = 13 − x → x(13 − x) − x² = 15", "2x² − 13x + 15 = 0",
                                     "x = [13 ± 7] : 4 → x = 5 o x = 3/2", "y = 8 o y = 23/2"], "b")]
S[109] = [SYS("7x + 2y = 12; 11x - 3y = -61", "reducció")]
S[110] = [W(["x = gran, y = petit", "x − y = 24", "x + 8 = 3(y + 8) → x − 3y = 16"], "x - y = 24; x - 3y = 16",
            lambda x, y: f"Els nombres són {n(x)} i {n(y)}")]
S[111] = [W(["Fracció x/y", "(x + 1)/y = 1/2 → 2x − y = −2", "x/(y + 3) = 1/3 → 3x − y = 3"], "2x - y = -2; 3x - y = 3",
            lambda x, y: f"La fracció és {n(x)}/{n(y)}", "reducció")]
S[112] = [M("B = 38/3 ≈ 12,67 cm i b = 26/3 ≈ 8,67 cm", ["(B + b)/2 · 6 = 64 → B + b = 64/3", "B − b = 4",
                                                          "2B = 64/3 + 4 = 76/3 → B = 38/3", "b = 26/3",
                                                          "# Les dades no donen bases enteres: revisa l’enunciat del llibre."])]
S[113] = [W(["x = 1r dipòsit, y = 2n", "y = x + 10", "x + 18 = 2(y − 18) → x − 2y = −54"], "-x + y = 10; x - 2y = -54",
            lambda x, y: f"El 1r tenia {n(x)} L i el 2n {n(y)} L")]
S[114] = [W(["x = kg a 7,50 €, y = kg a 2,50 €", "x + y = 16", "7,5x + 2,5y = 3,75 · 16 = 60"], "x + y = 16; 7,5x + 2,5y = 60",
            lambda x, y: f"{n(x)} kg del de 7,50 € i {n(y)} kg del de 2,50 €")]
S[115] = [W(["x = Rubén, y = Marta", "x − 3 = 2(y − 3) → x − 2y = −3", "x + 7 = (4/3)(y + 7) → 3x − 4y = 7"],
            "x - 2y = -3; 3x - 4y = 7", lambda x, y: f"Rubén té {n(x)} anys i Marta {n(y)}")]
S[116] = [W(["x = de pernil, y = de truita", "x + y = 52", "3,5x + 2y = 149"], "x + y = 52; 3,5x + 2y = 149",
            lambda x, y: f"{n(x)} de pernil i {n(y)} de truita")]
S[117] = [W(["x = cost del collaret, y = cost de l’anell", "1,10x + 0,90y = 210", "1,05(x + y) = 210 → x + y = 200"],
            "1,1x + 0,9y = 210; x + y = 200", lambda x, y: f"Collaret {n(x)} € i anell {n(y)} €")]
S[118] = [M("37,5 km", ["d/60 = d/100 + 1/4", "5d = 3d + 75", "2d = 75 → d = 37,5 km"])]
S[119] = [W(["10 individuals; x = dobles, y = triples", "x + y = 60", "2x + 3y = 150 − 10 = 140"], "x + y = 60; 2x + 3y = 140",
            lambda x, y: f"10 individuals, {n(x)} dobles i {n(y)} triples")]
S[120] = [W(["x = gran, y = petit", "x + y = 34", "x/3 = y/4 + 2 → 4x − 3y = 24"], "x + y = 34; 4x - 3y = 24",
            lambda x, y: f"Els nombres són {n(x)} i {n(y)}")]
S[121] = [M("I = IV = 8 L; II = III = 5,52 L", ["I) 80/100 · 10 = 8", "IV) 0,80 · 10 = 8",
                                                "II) 92/100 · 6 = 5,52", "III) 0,92 · 6 = 5,52"])]
S[122] = [M("84,5 %", ["(8 + 5,52) : 16 · 100 = 84,5 %: concentració de la barreja",
                       "13,52 = (x/100) · 16 → x = 84,5 (en %)", "13,52 = x · 16 → x = 0,845 (en tant per u)"])]
S[123] = [W(["a, b = concentració (tant per u) de A i B", "100a + 80b = 0,60 · 180 = 108", "40a + 60b = 0,558 · 100 = 55,8"],
            "100x + 80y = 108; 40x + 60y = 55,8", lambda x, y: f"A: {n(x * 100)} %, B: {n(y * 100)} %")]
S[124] = [M("A 50 %, B 40 %, C 10 %", ["40a + 40b + 20c = 38", "30a + 70b = 43", "60b + 40c = 28",
                                       "c = 0,7 − 1,5b i a = (43 − 70b)/30", "Substituint a la 1a: b = 0,4",
                                       "a = 0,5, c = 0,1"])]
