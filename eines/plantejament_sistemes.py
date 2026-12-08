"""Genera temes/3r/plantejament-sistemes.js: la fitxa de plantejament de problemes de sistemes (30 problemes).

La solució de cada problema dona primer el sistema (1r clic) i després les incògnites,
d'on surt cada equació i la solució final (2n clic)."""
import json
import re
from pathlib import Path

# (apartat, enunciat, incògnites, [(explicació, equació), (explicació, equació)], solució)
PROBLEMES = [
    ("Nombres", "Dos nombres sumen 50 i la seva diferència és 14. Quins són aquests nombres?",
     ["x = nombre gran", "y = nombre petit"], [("Sumen 50", "x + y = 50"), ("La diferència és 14", "x − y = 14")], "32 i 18"),
    ("Nombres", "Un nombre és el triple d'un altre i entre tots dos sumen 48. Quins són aquests nombres?",
     ["x = nombre gran", "y = nombre petit"], [("Un és el triple de l'altre", "x = 3y"), ("Sumen 48", "x + y = 48")], "36 i 12"),
    ("Nombres", "La suma de dos nombres és 30. Si al doble del primer li restem el segon, obtenim 24. Quins són aquests nombres?",
     ["x = primer nombre", "y = segon nombre"], [("La suma és 30", "x + y = 30"), ("El doble del primer menys el segon", "2x − y = 24")], "18 i 12"),
    ("Nombres", "El doble d'un nombre més el triple d'un altre és 31, i el primer supera el segon en 3 unitats. Quins són aquests nombres?",
     ["x = primer nombre", "y = segon nombre"], [("El doble del primer més el triple del segon", "2x + 3y = 31"), ("El primer supera el segon en 3", "x = y + 3")], "8 i 5"),
    ("Nombres", "El doble d'un nombre augmentat en 2 unitats és 2 unitats menys que el triple d'un altre. A més, els dos nombres sumen 13. Quins són aquests nombres?",
     ["x = primer nombre", "y = segon nombre"], [("El doble del primer augmentat en 2 = el triple del segon menys 2", "2x + 2 = 3y − 2"), ("Sumen 13", "x + y = 13")], "7 i 6"),
    ("Nombres", "Si al doble d'un nombre li sumem la meitat d'un altre, obtenim 22. Entre tots dos sumen 17. Quins són aquests nombres?",
     ["x = primer nombre", "y = segon nombre"], [("El doble del primer més la meitat del segon", "2x + y/2 = 22"), ("Sumen 17", "x + y = 17")], "9 i 8"),
    ("Nombres", "La tercera part d'un nombre més la meitat d'un altre és 9, i el primer supera el segon en 2 unitats. Quins són aquests nombres?",
     ["x = primer nombre", "y = segon nombre"], [("Un terç del primer més la meitat del segon", "x/3 + y/2 = 9"), ("El primer supera el segon en 2", "x = y + 2")], "12 i 10"),
    ("Nombres", "La meitat de la suma de dos nombres és 11, i la tercera part de la seva diferència és 2. Quins són aquests nombres?",
     ["x = nombre gran", "y = nombre petit"], [("La meitat de la suma", "(x + y)/2 = 11"), ("La tercera part de la diferència", "(x − y)/3 = 2")], "14 i 8"),
    ("Nombres", "Si a un nombre li sumem 3, obtenim el triple d'un altre menys 1. A més, la meitat del primer menys la quarta part del segon és 3. Quins són aquests nombres?",
     ["x = primer nombre", "y = segon nombre"], [("El primer més 3 = el triple del segon menys 1", "x + 3 = 3y − 1"), ("La meitat del primer menys la quarta part del segon", "x/2 − y/4 = 3")], "8 i 4"),
    ("Xifres", "Les dues xifres d'un nombre sumen 9. Si n'intercanviem l'ordre, el nombre que obtenim és 27 unitats més gran. Quin és el nombre?",
     ["x = xifra de les desenes", "y = xifra de les unitats", "El nombre és 10x + y; invertit és 10y + x"],
     [("Les xifres sumen 9", "x + y = 9"), ("Invertit és 27 més gran", "10y + x = 10x + y + 27")], "El nombre és 36"),
    ("Xifres", "En un nombre de dues xifres, la xifra de les desenes és el doble que la de les unitats. Si les intercanviem, el nombre disminueix 36 unitats. Quin és el nombre?",
     ["x = xifra de les desenes", "y = xifra de les unitats", "El nombre és 10x + y; invertit és 10y + x"],
     [("Les desenes són el doble de les unitats", "x = 2y"), ("Invertit disminueix 36", "10y + x = 10x + y − 36")], "El nombre és 84"),
    ("Recompte", "En una granja hi ha gallines i conills. En total es compten 20 caps i 56 potes. Quantes gallines i quants conills hi ha?",
     ["x = gallines", "y = conills"], [("Comptem caps", "x + y = 20"), ("Comptem potes", "2x + 4y = 56")], "12 gallines i 8 conills"),
    ("Recompte", "En un aparcament hi ha cotxes i motos. En total hi ha 25 vehicles i 80 rodes. Quants cotxes i quantes motos hi ha?",
     ["x = cotxes", "y = motos"], [("Comptem vehicles", "x + y = 25"), ("Comptem rodes", "4x + 2y = 80")], "15 cotxes i 10 motos"),
    ("Recompte", "En una capsa hi ha aranyes (8 potes) i escarabats (6 potes). En total hi ha 14 animals i 100 potes. Quants n'hi ha de cada?",
     ["x = aranyes", "y = escarabats"], [("Comptem animals", "x + y = 14"), ("Comptem potes", "8x + 6y = 100")], "8 aranyes i 6 escarabats"),
    ("Recompte", "A la guardiola tinc 20 monedes, unes d'1 € i altres de 2 €. En total tinc 32 €. Quantes monedes de cada tipus tinc?",
     ["x = monedes d'1 €", "y = monedes de 2 €"], [("Comptem monedes", "x + y = 20"), ("Comptem diners", "x + 2y = 32")], "8 monedes d'1 € i 12 de 2 €"),
    ("Recompte", "Un hotel té 30 habitacions, unes dobles i altres triples. Quan està ple s'hi allotgen 72 persones. Quantes habitacions de cada tipus té?",
     ["x = habitacions dobles", "y = habitacions triples"], [("Comptem habitacions", "x + y = 30"), ("Comptem persones", "2x + 3y = 72")], "18 dobles i 12 triples"),
    ("Recompte", "Un examen té 30 preguntes i les has de contestar totes. Cada encert suma 2 punts i cada error en resta 1. La Laia ha tret 39 punts. Quantes n'ha encertat i quantes n'ha fallat?",
     ["x = encerts", "y = errors"], [("Comptem preguntes", "x + y = 30"), ("Comptem punts", "2x − y = 39")], "23 encerts i 7 errors"),
    ("Recompte", "Un botiguer barreja cafè de 12 €/kg amb cafè de 8 €/kg per obtenir 20 kg de mescla que vendrà a 9 €/kg. Quants kg de cada cafè ha de posar?",
     ["x = kg de cafè de 12 €/kg", "y = kg de cafè de 8 €/kg"], [("Comptem quilos", "x + y = 20"), ("Comptem euros: 20 · 9 = 180", "12x + 8y = 180")], "5 kg del de 12 €/kg i 15 kg del de 8 €/kg"),
    ("Compres", "Per 2 entrades d'adult i 3 d'infant hem pagat 34 €. Una altra família ha pagat 20 € per 1 entrada d'adult i 2 d'infant. Quant costa cada tipus d'entrada?",
     ["x = preu d'una entrada d'adult (€)", "y = preu d'una entrada d'infant (€)"], [("Primera família", "2x + 3y = 34"), ("Segona família", "x + 2y = 20")], "Adult 8 € i infant 6 €"),
    ("Geometria", "Un rectangle té 36 cm de perímetre i el costat llarg mesura el doble que el curt. Quant mesura cada costat?",
     ["x = costat llarg (cm)", "y = costat curt (cm)"], [("Perímetre", "2x + 2y = 36"), ("El llarg és el doble del curt", "x = 2y")], "12 cm i 6 cm"),
    ("Geometria", "Una finca rectangular té 140 m de perímetre. Si la llargada fos 10 m més curta i l'amplada 10 m més llarga, la finca seria quadrada. Quines són les dimensions de la finca?",
     ["x = llargada (m)", "y = amplada (m)"], [("Perímetre", "2x + 2y = 140"), ("Els costats nous serien iguals", "x − 10 = y + 10")], "45 m × 25 m"),
    ("Geometria", "Una finca rectangular toca a un riu per un dels costats llargs, i només cal tancar els altres tres costats. Hi hem fet servir 100 m de tanca, i el costat llarg mesura el triple que el curt. Quines són les dimensions de la finca?",
     ["x = costat llarg (m)", "y = costat curt (m)"], [("Tanca: un costat llarg i dos de curts", "x + 2y = 100"), ("El llarg és el triple del curt", "x = 3y")], "60 m × 20 m"),
    ("Geometria", "Un triangle isòsceles té 40 cm de perímetre. Cadascun dels dos costats iguals mesura 5 cm més que el costat desigual. Quant mesura cada costat?",
     ["x = cadascun dels costats iguals (cm)", "y = costat desigual (cm)"], [("Perímetre", "2x + y = 40"), ("Els iguals fan 5 cm més", "x = y + 5")], "Costats iguals de 15 cm i desigual de 10 cm"),
    ("Geometria", "Tenim dos quadrats. Entre tots dos perímetres sumen 56 cm, i el costat del gran mesura 4 cm més que el del petit. Quant mesura el costat de cada quadrat?",
     ["x = costat del quadrat gran (cm)", "y = costat del quadrat petit (cm)"], [("Suma de perímetres", "4x + 4y = 56"), ("El gran fa 4 cm més", "x = y + 4")], "9 cm i 5 cm"),
    ("Edats", "Un pare té el triple d'edat que el seu fill. D'aquí a 10 anys, el pare tindrà el doble d'edat que el fill. Quina edat té cadascun ara?",
     ["x = edat actual del pare", "y = edat actual del fill"], [("Ara", "x = 3y"), ("D'aquí a 10 anys", "x + 10 = 2(y + 10)")], "Pare 30 anys i fill 10 anys"),
    ("Edats", "Les edats d'una mare i la seva filla sumen 50 anys. D'aquí a 5 anys, la mare tindrà el triple d'edat que la filla. Quina edat té cadascuna ara?",
     ["x = edat actual de la mare", "y = edat actual de la filla"], [("Ara", "x + y = 50"), ("D'aquí a 5 anys", "x + 5 = 3(y + 5)")], "Mare 40 anys i filla 10 anys"),
    ("Edats", "La Marta té 6 anys més que el seu germà. Fa 4 anys, ella tenia el doble d'edat que ell. Quants anys té cadascun ara?",
     ["x = edat actual de la Marta", "y = edat actual del germà"], [("Ara", "x = y + 6"), ("Fa 4 anys", "x − 4 = 2(y − 4)")], "Marta 16 anys i germà 10 anys"),
    ("Edats", "Fa 5 anys, l'edat d'en Pau era el doble que la de la seva germana. D'aquí a 5 anys, entre tots dos sumaran 50 anys. Quants anys té cadascun ara?",
     ["x = edat actual d'en Pau", "y = edat actual de la germana"], [("Fa 5 anys", "x − 5 = 2(y − 5)"), ("D'aquí a 5 anys", "(x + 5) + (y + 5) = 50")], "Pau 25 anys i germana 15 anys"),
    ("Mòbils", "Dos ciclistes surten a la mateixa hora de dues ciutats separades 90 km i van l'un cap a l'altre. Es troben al cap de 2 hores. Si un va 5 km/h més ràpid que l'altre, a quina velocitat va cadascun?",
     ["x = velocitat del ràpid (km/h)", "y = velocitat del lent (km/h)"], [("En 2 h fan entre tots dos 90 km", "2x + 2y = 90"), ("Un va 5 km/h més ràpid", "x = y + 5")], "25 km/h i 20 km/h"),
    ("Mòbils", "Una barca fa 24 km riu avall en 2 hores, i el mateix trajecte riu amunt en 3 hores. Quina és la velocitat de la barca en aigua quieta i quina la del corrent del riu?",
     ["x = velocitat de la barca (km/h)", "y = velocitat del corrent (km/h)"], [("Riu avall les velocitats se sumen", "2(x + y) = 24"), ("Riu amunt es resten", "3(x − y) = 24")], "Barca 10 km/h i corrent 2 km/h"),
]


def mathify(text):
    """Escriu els nombres de l'enunciat com a MathML, com a la resta de bancs."""
    return re.sub(r"\d+", lambda m: f"<math><mrow><mn>{m[0]}</mn></mrow></math>", text)


def entry(n, chapter, text, unknowns, equations, answer):
    system = " ; ".join(eq for _, eq in equations)
    steps = [f"# {u}" for u in unknowns] + [f"# {why}: {eq}" for why, eq in equations]
    steps += ["# Sistema:"] + [eq for _, eq in equations] + [f"Solució: {answer}"]
    title = f"Problema {n}"
    return {"chapter": chapter, "page": "",
            "markup": f"<p><strong>{title}</strong></p><div>{mathify(text)}</div>",
            "preview": f"{title}. {text}",
            "solution": [{"result": system, "steps": steps}]}


def main():
    root = Path(__file__).resolve().parent.parent
    entries = [entry(i, *p) for i, p in enumerate(PROBLEMES, 1)]
    data = json.dumps(entries, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    out = root / "temes" / "3r" / "plantejament-sistemes.js"
    out.write_text(f'// Tema: Plantejament de problemes de sistemes\nreceivePissarraBank("plantejament-sistemes",{data});\n',
                   encoding="utf-8")


if __name__ == "__main__":
    main()
