#!/usr/bin/env python3
"""Les survivants de l'île, présentés par Alyca dans l'ouverture (Victor, 2026-12-17).

Victor : « présenter les survivants dès le début […] en décrivant de façon sourcée la morphologie, l'habillement ou les
blessures », « tout sourcé et à peu près plausible ». Choix sur carte : « Ouverture + fiches gardées » (un écran par
survivant dans l'ouverture, fiches consultables dans Habitants).

Vers -40 000, sur la côte atlantique, Néandertaliens et Homo sapiens se croisent : les cinq survivants nommés sont
inventés (nom, rôle), mais chacun est calqué sur un fossile réel, dont la fiche dit ce que la science en sait.
Ötzi a vécu vers 3300 av. J.-C. : il n'apparaît que dans un aparté d'Alyca.

Chaque survivant porte sa `source` ; sa fiche entière est vérifiée sur les pages citées
(outils/verifier_sources.py --inscrire "ile:<id>" URL "contrôle"). Les dessins sont dans outils/sprites/survivants.py
(même id) ; l'ordre de la liste est l'ordre de départ en exploration (le fil des expéditions l'utilise).

    python3 outils/survivants_ile.py      # réécrit ile.json › survivants et presentation_survivants
"""
import json
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
ILE = RACINE / "packs" / "ile" / "donnees" / "ile.json"


def fr(t):
    return {"fr": t}


def ligne(titre, texte):
    return {"titre": fr(titre), "texte": fr(texte)}


SURVIVANTS = [
    {
        "id": "balafre", "cadeau": "pointe-mousterienne", "espece": "neandertal",
        "nom": fr("Le Balafré"), "qui": fr("Néandertalien, jeune adulte"),
        "alyca": fr("Celui-ci, je l'appelle le Balafré. Quelqu'un lui a ouvert le haut du crâne avec une lame. Il a survécu des mois, donc quelqu'un l'a soigné. Je ne sais pas ce qui m'étonne le plus."),
        "fiche": [
            ligne("Corps", "Trapu, gros nez large, bourrelet au-dessus des yeux, presque pas de menton. Roux : un gène (MC1R) laisse penser qu'au moins 1 % des Néandertaliens d'Europe l'étaient."),
            ligne("Habit", "Des peaux drapées, bras nus. Chez les Néandertaliens, on n'a trouvé aucun outil pour coudre un vêtement ajusté."),
            ligne("Blessure", "Une entaille de 68 mm sur le haut du crâne, côté droit, faite par un objet tranchant et refermée de son vivant."),
        ],
        "modele": fr("Le Néandertalien de Saint-Césaire (La Roche-à-Pierrot, Charente-Maritime), vers 36 000 ans."),
        "source": "Zollikofer et al., PNAS 2002 (Saint-Césaire) ; Natural History Museum de Londres ; Institut Max Planck, 2007 (MC1R) ; Archaeology, 2016 (vêtements néandertaliens)",
    },
    {
        "id": "doyen", "cadeau": "lissoir-os", "espece": "neandertal",
        "nom": fr("Le Doyen"), "qui": fr("Néandertalien, la cinquantaine passée"),
        "alyca": fr("Pendant des décennies, on l'a dessiné voûté, genoux pliés, la tête en avant. Il se tient droit. C'est la science qui était de travers. Le dos, en revanche, c'est de l'arthrose."),
        "fiche": [
            ligne("Corps", "Une colonne aussi cambrée que la vôtre, mais une arthrose avancée du cou au bas du dos, et aux hanches."),
            ligne("Dents", "Il en a perdu la plupart, dont toutes ses molaires du bas. Il mâche encore : il lui reste des incisives, des canines et des prémolaires."),
            ligne("Habit", "Des peaux drapées, comme le Balafré."),
        ],
        "modele": fr("Le vieil homme de La Chapelle-aux-Saints, découvert en 1908, mort il y a 60 000 à 47 000 ans. Marcellin Boule l'a reconstitué voûté en 1911-1913 ; l'équipe de Martin Haeusler l'a redressé en 2019."),
        "source": "Haeusler et al., PNAS 2019 (La Chapelle-aux-Saints) ; Wikipédia, La Chapelle-aux-Saints 1",
    },
    {
        "id": "pionniere", "cadeau": "pointe-foliacee", "espece": "sapiens",
        "nom": fr("La Pionnière"), "qui": fr("Homo sapiens, femme"),
        "alyca": fr("Peau foncée, cheveux foncés, yeux bruns : c'est ce que disent les plus vieux génomes d'Homo sapiens d'Europe. Sa petite population n'a laissé aucun descendant. Pas de pression."),
        "fiche": [
            ligne("Corps", "Peau, cheveux et yeux foncés, d'après les variantes de ses gènes."),
            ligne("Habit", "Une tunique de peau cousue, un col de fourrure, des coquillages. Les poux de corps laissent penser que les humains s'habillent depuis environ 170 000 ans."),
            ligne("En main", "Une pointe en forme de feuille, taillée sur ses deux faces, comme celles des premiers Homo sapiens de Ranis."),
        ],
        "modele": fr("La femme de Zlatý kůň (Tchéquie), vers 45 000 ans, cousine éloignée des gens de Ranis (Allemagne)."),
        "source": "Institut Max Planck, Nature 2024 (Ranis et Zlatý kůň) ; Institut Max Planck, 2024 (pointes foliacées de Ranis) ; Toups et al. 2011 (poux et vêtements)",
    },
    {
        "id": "arriere", "cadeau": "sagaie-base-fendue", "espece": "sapiens",
        "nom": fr("Le Petit-Neveu"), "qui": fr("Homo sapiens, homme"),
        "alyca": fr("Son arrière-arrière-grand-parent, à une ou deux générations près, était néandertalien. Regardez-le à côté du Balafré : c'est une réunion de famille, et aucun des deux n'est au courant."),
        "fiche": [
            ligne("Famille", "Un ancêtre néandertalien quatre à six générations avant lui."),
            ligne("Corps", "De 6 à 9 % d'ADN néandertalien : plus qu'aucun autre humain séquencé jusqu'alors."),
            ligne("Habit", "Une tunique ajustée et des jambières lacées."),
        ],
        "modele": fr("L'homme d'Oase 1 (grotte d'Oase, Roumanie), mort il y a 37 000 à 42 000 ans."),
        "source": "Fu et al., Nature 2015 (Oase 1) ; Harvard Medical School, 2015",
    },
    {
        "id": "perliere", "cadeau": "perles-panier", "espece": "sapiens",
        "nom": fr("La Perlière"), "qui": fr("Homo sapiens, femme"),
        "alyca": fr("Pas de feu, pas de toit, mais des perles. Il faut savoir hiérarchiser."),
        "fiche": [
            ligne("Habit", "Une tunique cousue en perçant la peau à l'alêne d'os. Les alênes existent depuis au moins 73 000 ans ; l'aiguille à chas n'arrivera en Europe que vers 26 000 ans."),
            ligne("Parure", "Des perles d'ivoire en forme de petit panier, sans doute cousues sur les vêtements."),
        ],
        "modele": fr("Les perlières de l'abri Castanet (Dordogne), il y a près de 40 000 ans."),
        "source": "Archaeology, 2013 (abri Castanet) ; Université de Bergen (alênes et aiguilles)",
    },
]

PRESENTATION = {
    "id": "presentation",
    "intro": [
        fr("Je vous présente vos survivants. Ils ne parlent pas votre langue, ni aucune que je connaisse : ils montrent, ils miment, et moi je traduis. Mal, parfois."),
        fr("Sur cette côte se croisent deux humanités : des Néandertaliens, et des Homo sapiens, nouveaux venus. Vous avez les deux. Félicitations."),
    ],
    "fin": [
        fr("Vous espériez Ötzi ? Il naîtra dans près de 37 000 ans, vers 3300 av. J.-C., avec 61 tatouages et une pointe de flèche dans l'épaule gauche."),
        fr("D'ici là, ce sont eux. Les autres n'ont pas voulu poser. Tâchez de les garder en vie : quand l'un d'eux part explorer et ne revient pas, je ne le remplace pas."),
    ],
    "source": "Wikipédia (en), Ötzi : vécu vers 3275-3230 av. J.-C., 61 tatouages, pointe de flèche dans l'épaule gauche",
}


# Victor (2026-12-18) : toucher un survivant « pourrait nous offrir quelque chose à chaque fois. Une perle, un élément
# qui les définit ». Un objet par survivant (packs/ile/objets.json, condition « survivant »), donné la première fois
# qu'on ouvre sa fiche. Dessins 32 × 32 à la palette des objets (PIXELS, tracés par Claude).
CADEAUX = [
    {"id": "pointe-mousterienne", "theme": "mecanique", "citation": fr("Le biface, le racloir et la pointe moustérienne sont parmi les outils les plus courants du Moustérien."), "de": "balafre", "nom": fr("Une pointe moustérienne"),
     "notice": fr("Un éclat de silex taillé en pointe. Avec le racloir et le biface, c'est l'un des outils les plus courants du Moustérien, la culture des Néandertaliens d'Europe, nommée d'après l'abri du Moustier, en Dordogne. Certains de ces outils étaient emmanchés : on a retrouvé des traces de colle de bitume. Le Balafré vous la tend. Il en a d'autres."),
     "source": "Wikipédia, « Moustérien »"},
    {"id": "lissoir-os", "theme": "mecanique", "citation": fr("Les Néandertaliens ont été les premiers en Europe à fabriquer des outils en os standardisés et spécialisés."), "de": "doyen", "nom": fr("Un lissoir en os"),
     "notice": fr("Une côte de cerf polie au bout. Pressée contre une peau, elle la rend plus souple, plus lisse et plus imperméable. Les Néandertaliens en faisaient il y a environ 50 000 ans, à Pech-de-l'Azé et à l'abri Peyrony, en Dordogne : les premiers outils en os spécialisés d'Europe. Les maroquiniers s'en servent encore, presque sans changement."),
     "source": "Institut Max Planck, 2013 (Soressi et al., lissoirs néandertaliens)"},
    {"id": "pointe-foliacee", "theme": "mecanique", "citation": fr("Les pointes foliacées de Ranis, qu'on croyait néandertaliennes, étaient l'œuvre d'Homo sapiens."), "de": "pionniere", "nom": fr("Une pointe en feuille"),
     "notice": fr("Une pointe de pierre en forme de feuille, taillée sur ses deux faces. À Ranis, en Allemagne, on les croyait néandertaliennes ; en 2024, l'ADN a montré que des Homo sapiens les fabriquaient il y a 45 000 ans, sous un climat de steppe glacée. Ils mangeaient du renne, du rhinocéros laineux et du cheval."),
     "source": "Institut Max Planck, 2024 (Ranis, Homo sapiens au nord-ouest de l'Europe il y a plus de 45 000 ans)"},
    {"id": "sagaie-base-fendue", "theme": "mecanique", "citation": fr("Un petit coin enfoncé dans la fente élargit la base pour de bon, à l'intérieur de l'encoche du manche."), "de": "arriere", "nom": fr("Une sagaie à base fendue"),
     "notice": fr("Une pointe d'arme en bois de renne, inventée au début de l'Aurignacien, il y a 42 000 à 34 000 ans. Sa base fendue s'enfonce dans la fente d'un manche en bois dur ; on la ligature, puis un petit coin enfoncé dans la fente la bloque pour de bon. On la lance ou on frappe avec."),
     "source": "Pôle d'interprétation de la Préhistoire, Les Eyzies, « Sagaie à base fendue »"},
    {"id": "perles-panier", "theme": "empathie", "citation": fr("Les perles étaient probablement cousues sur les vêtements avec du crin ou une autre fibre."), "de": "perliere", "nom": fr("Trois perles en panier"),
     "notice": fr("Des perles d'ivoire en forme de petit panier, à peine plus grandes qu'un grain de café. À l'abri Castanet, en Dordogne, on en a fabriqué par centaines il y a près de 40 000 ans, sans doute pour les coudre sur les vêtements. La Perlière vous en donne trois. Elle en a gardé beaucoup plus."),
     "source": "Archaeology, 2013 (abri Castanet)"},
]
PIXELS = json.loads((RACINE / "outils" / "sprites" / "cadeaux_survivants.json").read_text(encoding="utf-8"))
OBJETS = RACINE / "packs" / "ile" / "objets.json"


def main():
    d = json.loads(ILE.read_text(encoding="utf-8"))
    d["survivants"] = SURVIVANTS
    d["presentation_survivants"] = PRESENTATION
    ILE.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    o = json.loads(OBJETS.read_text(encoding="utf-8"))
    ids = {c["id"] for c in CADEAUX}
    o = [x for x in o if x["id"] not in ids] + [
        {"id": c["id"], "nom": c["nom"], "annee": None, "notice": c["notice"], "source": c["source"],
         "condition": {"type": "survivant", "id": c["de"]}, "pixels": PIXELS[c["id"]],
         "citation": {"verbatim": False, "texte": c["citation"], "source": c["source"]}, "bonus": {"type": "faveur", "n": 5}, "theme": c["theme"]} for c in CADEAUX]
    OBJETS.write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(SURVIVANTS), "survivants écrits dans", ILE.relative_to(RACINE))


if __name__ == "__main__":
    main()
