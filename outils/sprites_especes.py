#!/usr/bin/env python3
"""Faune et flore de l'île en pixel art (Victor, 2026-12-16) : une image par espèce de packs/ile › especes.

Les dessins sont dans outils/especes/ : moteur.py (la toile et son rendu), faune.py (34 animaux), flore.py (28 plantes),
chacun refait d'après les photos et planches des pages Wikipédia de l'espèce.
Écrit data/sprites_especes.json, chargé par l'interface : { id: [largeur, hauteur, png en base64] }.

    python3 outils/sprites_especes.py            # écrit data/sprites_especes.json
    python3 outils/sprites_especes.py --verifier # échoue si une espèce du jeu n'a pas de dessin
"""
import base64, io, json, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "outils" / "especes"))
from faune import FAUNE  # noqa: E402
from flore import FLORE  # noqa: E402


def main():
    ile = json.loads((RACINE / "packs" / "ile" / "donnees" / "ile.json").read_text(encoding="utf-8"))
    ids = [e["id"] for e in ile.get("especes", [])]
    dessins = {**FAUNE, **FLORE}
    manque = [i for i in ids if i not in dessins]
    if manque:
        print("Espèces sans dessin :", ", ".join(manque)); sys.exit(1)
    if "--verifier" in sys.argv:
        print(len(ids), "espèces dessinées"); return
    d = {}
    for i in ids:
        im = dessins[i]().rendu(); t = io.BytesIO(); im.save(t, "PNG", optimize=True)
        d[i] = [im.width, im.height, base64.b64encode(t.getvalue()).decode()]
    (RACINE / "data" / "sprites_especes.json").write_text(json.dumps(d, separators=(",", ":")), encoding="utf-8")
    print("data/sprites_especes.json :", len(d), "espèces")


if __name__ == "__main__":
    main()
