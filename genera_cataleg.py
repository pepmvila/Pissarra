"""Genera el catàleg que llegeix la pissarra. No necessita dependències."""
import argparse
import json
import re
from pathlib import Path

COURSES = {
    "1r": "1r ESO", "3r": "3r ESO", "4t": "4t ESO",
    "bx": "1r de Batxillerat CCSS",
}
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
BANK = re.compile(r"receivePissarraBank\s*\(\s*(\"(?:[^\"\\]|\\.)*\")\s*,\s*\[", re.S)


def build(root):
    result = []
    for course, name in COURSES.items():
        themes = []
        for file in sorted((root / "temes" / course).glob("*.js")):
            if not SLUG.fullmatch(file.stem) or file.stem == "free":
                raise ValueError(f"{file}: fes servir lletres minúscules, números i guionets.")
            with file.open(encoding="utf-8-sig") as source:
                prefix = source.read(4096).lstrip()
            title = ""
            if prefix.startswith("// Tema:"):
                header, _, prefix = prefix.partition("\n")
                title = header.removeprefix("// Tema:").strip()
            match = BANK.match(prefix.lstrip())
            if not match or json.loads(match[1]) != file.stem:
                raise ValueError(f"{file}: l'identificador del banc ha de coincidir amb el nom del fitxer.")
            themes.append({"id": file.stem, "name": title or file.stem.replace("-", " ").capitalize()})
        result.append({"id": course, "name": name, "themes": themes})
    target = root / "temes" / "cataleg.js"
    target.write_text("globalThis.pissarraCourseCatalog = " + json.dumps(result, ensure_ascii=False, indent=2) + ";\n",
                      encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arrel", nargs="?", type=Path, default=Path(__file__).resolve().parent)
    build(parser.parse_args().arrel)
