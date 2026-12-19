#!/usr/bin/env python3
"""Personnages en pied, pixel art 48 x 88 (Victor, 2026-12) : savants, personnages secondaires, ennemis et narrateurs.

Les dessins sont décrits dans outils/sprites/ : sprite.py (moteur et personnages dessinés à la main), gab.py (gabarit
paramétrique), sav1..sav5.py (un personnage par ligne, redessiné face à son portrait de référence).
Écrit data/sprites.json, chargé par l'interface : { l, h, persos, ennemis, narrateurs, survivants }, chaque entrée [haut, png] où
« haut » est la première rangée dessinée (pour cadrer le buste) et « png » l'image 48 x 88 en base64.

    python3 outils/sprites_personnages.py            # écrit data/sprites.json
    python3 outils/sprites_personnages.py --verifier # échoue si un personnage du jeu n'a pas de dessin
"""
import base64, io, json, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "outils" / "sprites"))
import sprite, sav1, sav2, sav3, sav4, sav5, survivants  # noqa: E402

MAIN = {"hypatie": "hypatie", "galilee": "galilee", "newton": "newton", "du-chatelet": "chatelet", "ada-lovelace": "lovelace",
        "darwin": "darwin", "nightingale": "nightingale", "pasteur": "pasteur", "marie-curie": "curie", "einstein": "einstein",
        "ramanujan": "ramanujan", "turing": "turing", "socrate": "socrate", "tesla": "tesla"}
NARRATEURS = {"alyca": "alyca", "hoshi": "hoshi", "ananke": "ananke", "kouyate": "kouyate"}


def entree(im):
    im = im.convert("RGBA")
    boite = im.getchannel("A").getbbox()
    t = io.BytesIO()
    im.save(t, "PNG", optimize=True)
    return [boite[1] if boite else 0, base64.b64encode(t.getvalue()).decode()]


def dessin(i, modules):
    if i in MAIN:
        return getattr(sprite, MAIN[i])().rendu()
    for m in modules:
        if i in m.S:
            return m.S[i]().rendu()
    return None


def construire():
    a = json.loads((RACINE / "data" / "avatar.json").read_text(encoding="utf-8"))
    en = json.loads((RACINE / "data" / "ennemis.json").read_text(encoding="utf-8"))
    persos, manquants = {}, []
    for p in a["savants"] + a.get("portraits", []):
        if p["id"] in persos:
            continue
        im = dessin(p["id"], (sav1, sav2, sav3, sav4))
        if im is None:
            manquants.append(p["id"])
        else:
            persos[p["id"]] = entree(im)
    ennemis = {}
    for x in en["ennemis"]:
        if x["id"] in sav5.S:
            ennemis[x["id"]] = entree(sav5.S[x["id"]]().rendu())
        else:
            manquants.append("ennemi:" + x["id"])
    narrateurs = {k: entree(getattr(sprite, f)().rendu()) for k, f in NARRATEURS.items()}
    # Les survivants de l'île (Victor, 2026-12-17) : un dessin par survivant de ile.json › survivants (même id).
    ile = RACINE / "data" / "ile.json"
    surv = {}
    di = json.loads(ile.read_text(encoding="utf-8")) if ile.exists() else {}
    # … et les nouveaux habitants de chaque âge (Victor, 2026-12-19), même famille : ile.json › arrivants.
    for x in di.get("survivants", []) + di.get("arrivants", []):
        if x["id"] in survivants.S:
            surv[x["id"]] = entree(survivants.S[x["id"]]().rendu())
        else:
            manquants.append("survivant:" + x["id"])
    return {"l": sprite.W, "h": sprite.H, "persos": persos, "ennemis": ennemis, "narrateurs": narrateurs, "survivants": surv}, manquants


if __name__ == "__main__":
    d, manquants = construire()
    if manquants:
        print("Sans dessin en pied (l'ancien portrait reste affiché) :", ", ".join(manquants))
        if "--verifier" in sys.argv:
            sys.exit(1)
    if "--verifier" not in sys.argv:
        (RACINE / "data" / "sprites.json").write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print("data/sprites.json :", len(d["persos"]), "personnages,", len(d["ennemis"]), "ennemis,", len(d["narrateurs"]), "narrateurs,", len(d["survivants"]), "survivants")
