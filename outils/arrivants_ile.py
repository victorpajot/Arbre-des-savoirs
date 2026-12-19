#!/usr/bin/env python3
"""Les nouveaux habitants de l'île, présentés par Alyca comme les survivants (Victor, 2026-12-19).

Victor : « à chaque fois qu'on a de nouveaux habitants, peux-tu les présenter de la même façon, avec le groupe et
Alyca ? En adaptant leur look à la période. » Même principe que outils/survivants_ile.py : chaque arrivant est
inventé (surnom, rôle), mais calqué sur un vrai fossile ou une vraie sépulture de l'âge où il arrive, et sa fiche ne dit
que ce que les pages citées disent. Chacun offre un objet qui le définit la première fois qu'on ouvre sa fiche.

Lot 1 : le campement (Paléolithique supérieur, jusqu'à -9000) et le village (Mésolithique et Néolithique, jusqu'à
-3300, qui finit avec Ötzi, promis par Alyca dans la présentation des survivants). Lot 2 : la cité des scribes
(âge du bronze : Ur, Égypte, Amesbury, Egtved) et la cité des philosophes (Hallstatt, Altaï, Tollund, Herculanum). Lot 3 : le royaume et le temps des découvertes.

Chaque arrivant porte sa `source` ; sa fiche est vérifiée sur les pages citées
(outils/verifier_sources.py --inscrire "ile:<id>" URL "contrôle"). Dessins : outils/sprites/survivants.py (même id).

    python3 outils/arrivants_ile.py      # réécrit ile.json › arrivants et presentation_arrivants
"""
import json
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
ILE = RACINE / "packs" / "ile" / "donnees" / "ile.json"
OBJETS = RACINE / "packs" / "ile" / "objets.json"


def fr(t):
    return {"fr": t}


def ligne(titre, texte):
    return {"titre": fr(titre), "texte": fr(texte)}


ARRIVANTS = [
    # ── Le campement : le feu se voit de loin ──
    {
        "id": "vieillard", "age": "campement", "cadeau": "littorine-percee", "espece": "sapiens",
        "nom": fr("Le Vieillard"), "qui": fr("Homo sapiens, homme plutôt âgé"),
        "alyca": fr("Le doyen des nouveaux. Son âge exact ? Personne ne le sait : on n'a jamais retrouvé ses dents. Et ce qu'il a sur le front, les savants se disputent encore pour le nommer."),
        "fiche": [
            ligne("Corps", "Une lésion sur l'os du front, due à une maladie dont on débat encore ; ce n'est probablement pas elle qui l'a tué."),
            ligne("Parure", "Des littorines, de petits coquillages de bord de mer, percées : environ 300 accompagnaient les morts de son abri, avec de l'ocre rouge et des pendentifs d'ivoire."),
        ],
        "modele": fr("Le « vieillard » de l'abri de Cro-Magnon (Les Eyzies, Dordogne), découvert fin mars 1868 lors de travaux de chemin de fer et fouillé par Louis Lartet. Les coquillages de la sépulture datent du Gravettien ancien."),
        "source": "Ministère de la Culture, « L'abri de Cro-Magnon »",
    },
    {
        "id": "prince", "age": "campement", "cadeau": "lame-silex", "espece": "sapiens",
        "nom": fr("Le Prince"), "qui": fr("Homo sapiens, adolescent"),
        "alyca": fr("Les archéologues l'ont surnommé le Prince. Vu la coiffe, je comprends. Moi, je lui conseillerais surtout d'éviter les ours."),
        "fiche": [
            ligne("Âge", "Entre 14 et 17 ans."),
            ligne("Parure", "Une coiffe de centaines de coquillages percés et de dents de cerf, des pendentifs d'ivoire."),
            ligne("Son modèle", "Mort il y a environ 28 000 ans, sans doute attaqué par un ours : épaule, cou et mâchoire broyés, peut-être un coup de griffe au crâne. Il a survécu jusqu'à trois jours. On l'a couché sur un lit d'ocre rouge."),
        ],
        "modele": fr("« Il Principe », de la grotte des Arene Candide (Ligurie, Italie), fouillé en 1942, mort il y a 28 000 à 27 400 ans (Sparacello et al., 2025)."),
        "source": "Live Science, 2025 (Sparacello et al., Il Principe et l'ours)",
    },
    {
        "id": "dame-canines", "age": "campement", "cadeau": "canine-cerf", "espece": "sapiens",
        "nom": fr("La Dame aux canines"), "qui": fr("Homo sapiens, femme"),
        "alyca": fr("Soixante et onze dents de cerf sur elle. Les cerfs les plus proches vivaient à plus de 300 kilomètres. Elle ne dit pas comment elle les a eues, et je n'insiste pas."),
        "fiche": [
            ligne("Parure", "71 canines de cerf, gravées de traits et percées au silex, portées en collier ou cousues sur ses habits, avec des perles. Le corps est couvert d'ocre."),
            ligne("Richesse", "Les cerfs les plus proches vivaient au Pays basque espagnol ou au pied du Languedoc, à plus de 300 km : des dents chassées au loin ou échangées. Peut-être l'un des premiers signes de prestige, ou une réserve de valeur à échanger plus tard contre de la nourriture."),
        ],
        "modele": fr("La Dame de Saint-Germain-la-Rivière (Gironde), au bord de la Dordogne, morte il y a environ 15 570 ans (étude de Marian Vanhaeren)."),
        "source": "Stone Pages, 2005 (Vanhaeren et al., Saint-Germain-la-Rivière) ; Ministère de la Culture, « Sépultures magdaléniennes »",
    },
    {
        "id": "maitre-chien", "age": "campement", "cadeau": "tete-elan", "espece": "sapiens",
        "nom": fr("Le Maître du chien"), "qui": fr("Homo sapiens, homme de 40 à 50 ans"),
        "alyca": fr("Lui est venu avec un chien. Un chiot malade, qu'on a soigné pendant des semaines. Ce chien a un meilleur dossier médical que vous."),
        "fiche": [
            ligne("Corps", "Robuste, environ 1,67 m. Il a perdu la plupart de ses dents ; les molaires qui restent sont très usées. L'avant-bras droit s'est cassé autrefois, et il porte une blessure au crâne."),
            ligne("Le chien", "Un chiot de 27 ou 28 semaines, atteint de la maladie de Carré vers 3 ou 4 mois : sans soins, il n'aurait pas survécu. L'ADN confirme un vrai chien domestique, pas un loup."),
            ligne("Avec lui", "Une femme d'environ 25 ans, qui a déjà eu au moins un enfant."),
        ],
        "modele": fr("La double sépulture de Bonn-Oberkassel (Allemagne), trouvée par des carriers en 1914, vieille d'environ 14 000 ans : un homme, une femme et leur chien."),
        "source": "Wikipédia (en), « Oberkassel (Bonn) » ; UCL, 2018 (Janssens et al., le chien de Bonn-Oberkassel)",
    },
    {
        "id": "enfant-ocre", "age": "campement", "cadeau": "ocre-rouge", "espece": "sapiens",
        "nom": fr("L'Enfant à l'ocre"), "qui": fr("Enfant d'environ 4 ans"),
        "alyca": fr("Quatre ans. Depuis 1998, des savants se disputent pour savoir s'il a aussi des ancêtres néandertaliens. Lui se dispute surtout l'ocre avec les autres."),
        "fiche": [
            ligne("Corps", "Un mélange de traits d'Homo sapiens et de Néandertaliens, selon ses découvreurs ; d'autres n'y voient rien de néandertalien. Depuis qu'on sait que les deux se sont croisés, l'idée revient."),
            ligne("Parure", "Un coquillage percé ; on l'a enterré dans l'ocre rouge."),
        ],
        "modele": fr("L'enfant de Lagar Velho (Portugal), mis au jour en 1998 par l'équipe de João Zilhão, vieux d'environ 24 500 ans."),
        "source": "Wikipédia (en), « Lagar Velho 1 »",
    },
    # ── Le village : le sanctuaire rassemble, on reste ──
    {
        "id": "chasseur", "age": "village", "cadeau": "couteau-silex", "espece": "sapiens",
        "nom": fr("Le Chasseur aux yeux bleus"), "qui": fr("Homo sapiens, homme d'une vingtaine d'années"),
        "alyca": fr("Peau foncée, yeux bleus : c'est son ADN qui l'a dit aux savants. Lui le savait déjà."),
        "fiche": [
            ligne("Corps", "Peau foncée, yeux bleus, environ 1,66 m. Il ne digère pas le lait."),
            ligne("Repas", "Du cerf, de l'aurochs, un peu de poisson d'eau douce, des graines et des noix."),
        ],
        "modele": fr("L'homme de Cheddar, trouvé en 1903 dans la grotte de Gough (Somerset, Angleterre), mort dans sa vingtaine il y a environ 10 000 ans."),
        "source": "Natural History Museum de Londres, « Cheddar Man »",
    },
    {
        "id": "enfant-perles", "age": "village", "cadeau": "coquillage-deux-mers", "espece": "sapiens",
        "nom": fr("L'Enfant aux mille parures"), "qui": fr("Enfant d'environ 4 ans"),
        "alyca": fr("Mille cent cinquante-six parures, surtout des coquillages, venus de la Méditerranée comme de l'Atlantique. À quatre ans. À quatre ans, moi, j'étais un tableur."),
        "fiche": [
            ligne("Parure", "1 156 éléments, surtout des coquillages, venus aussi bien de la Méditerranée que de l'Atlantique. Des traces d'ocre."),
        ],
        "modele": fr("L'enfant de l'abri de la Madeleine (Dordogne), mis au jour en 1926 par Denis Peyrony, mort vers 4 ans il y a environ 10 190 ans (Azilien)."),
        "source": "Hominidés.com, « Abri de la Madeleine »",
    },
    {
        "id": "dame-teviec", "age": "village", "cadeau": "epingle-os", "espece": "sapiens",
        "nom": fr("La Dame de l'îlot"), "qui": fr("Homo sapiens, femme"),
        "alyca": fr("Elle vient d'une île, comme vous. Un îlot près de Quiberon, où cinq générations ont vécu une centaine d'années. Elle porte plus de coquillages qu'un étal de poissonnier."),
        "fiche": [
            ligne("Parure", "Des milliers de coquillages de toutes les couleurs (porcelaines « grains de café », littorines), enfilés sur un filet de fibres : des bonnets multicolores, sept millénaires avant les coiffes bretonnes. Des incisives de cerf percées en pendentifs."),
            ligne("Épingles", "De longues épingles d'os d'environ 15 cm, gravées de lignes régulières, usées de leur vivant."),
            ligne("Chez elle", "On saupoudre les morts d'ocre ; sur deux tombes, on a posé des bois de cerf."),
        ],
        "modele": fr("La nécropole mésolithique de l'îlot de Téviec (Morbihan), fouillée de 1928 à 1930 par Marthe et Saint-Just Péquart : 21 morts dans dix tombes, il y a 7 400 ans."),
        "source": "Espace des sciences, Sciences Ouest n° 319, « Téviec, l'île aux squelettes » et « Des bijoux à la mode de Téviec »",
    },
    {
        "id": "trepane", "age": "village", "cadeau": "herminette", "espece": "sapiens",
        "nom": fr("Le Trépané"), "qui": fr("Homo sapiens, homme d'une cinquantaine d'années"),
        "alyca": fr("On lui a ouvert le crâne. Deux fois. Les deux trous ont cicatrisé : il a survécu à ses chirurgiens. Ça en dit long sur eux. Ou sur lui."),
        "fiche": [
            ligne("Crâne", "Deux trous découpés de son vivant : un à l'avant, d'environ 6,6 × 6,1 cm, entièrement refermé ; un plus grand, d'environ 9,4 × 9,1 cm, refermé en partie, sans doute fait d'incisions qui se croisent."),
        ],
        "modele": fr("Le trépané d'Ensisheim (Alsace), mort vers 50 ans, entre 5100 et 4900 av. J.-C."),
        "source": "Archaeology, 1997 (le trépané d'Ensisheim)",
    },
    {
        "id": "otzi", "age": "village", "cadeau": "amadou", "espece": "sapiens",
        "nom": fr("Ötzi"), "qui": fr("Homo sapiens, homme d'environ 45 ans"),
        "alyca": fr("Je vous l'avais promis. Ne vous attachez pas trop : il finira dans un glacier, une pointe de flèche dans l'épaule gauche."),
        "fiche": [
            ligne("Habit", "Manteau, jambières et pagne en peaux de chèvre et de mouton, bonnet en peau d'ours, chaussures en cuir de cerf garnies de fibres végétales, et une natte d'herbe tressée, peut-être une cape."),
            ligne("Corps", "61 tatouages sur les jambes, les poignets et le dos. Une peau plus foncée que la plupart des Européens d'aujourd'hui, et un début de calvitie."),
            ligne("Équipement", "Une hache à lame de cuivre, un couteau de silex dans son fourreau, un arc et un carquois de 14 flèches."),
            ligne("Dernier repas", "Du cerf et du bouquetin, du blé engrain, et un peu de fougère aigle, une plante toxique."),
        ],
        "modele": fr("Ötzi, l'homme des glaces, retrouvé en 1991 dans les Alpes de l'Ötztal ; il a vécu vers 3350-3120 av. J.-C. et a été tué d'une flèche dans l'épaule gauche."),
        "source": "PBS Nova, « Who was Ötzi the Iceman? » ; Wikipédia (en), « Ötzi »",
    },
    # ── La cité des scribes : métal, comptes, écriture (-3300 à -800) ──
    {
        "id": "puabi", "age": "cite", "cadeau": "feuille-or", "espece": "sapiens",
        "nom": fr("La Reine au sceau"), "qui": fr("Femme, reine d'Ur"),
        "alyca": fr("Son nom est gravé sur son sceau : Puabi, reine. Aucun mari mentionné. Elle n'en avait peut-être pas besoin pour régner."),
        "fiche": [
            ligne("Coiffe", "Vingt feuilles d'or, deux rangs de lapis-lazuli et de cornaline, un grand peigne d'or."),
            ligne("Sceaux", "Trois sceaux-cylindres sur elle ; l'un porte son nom et son titre de reine (eresh)."),
            ligne("Escorte", "Deux serviteurs reposaient dans sa chambre funéraire, l'un près de sa tête, l'autre à ses pieds."),
        ],
        "modele": fr("Puabi, enterrée dans le cimetière royal d'Ur (Irak) vers 2600-2500 av. J.-C. ; Leonard Woolley annonça la découverte au musée de Pennsylvanie par un télégramme en latin, reçu le 4 janvier 1928."),
        "source": "Penn Museum, « Queen Puabi »",
    },
    {
        "id": "archer", "age": "cite", "cadeau": "pierre-enclume", "espece": "sapiens",
        "nom": fr("L'Archer des Alpes"), "qui": fr("Homme de 35 à 45 ans"),
        "alyca": fr("Il a traversé la moitié de l'Europe avec une rotule en moins, et il est arrivé avec plus de bagages que vous n'en aurez jamais."),
        "fiche": [
            ligne("Origine", "Ses dents disent qu'il a grandi en Europe centrale, sans doute dans les Alpes de l'Ouest."),
            ligne("Corps", "Il lui manque la rotule gauche, perdue après une blessure suivie d'une longue infection de l'os ; un abcès lui a creusé la mâchoire."),
            ligne("Bagages", "Trois petits couteaux de cuivre, seize pointes de flèche en silex, des brassards d'archer, deux ornements de cheveux en or, les plus vieux objets d'or connus en Angleterre, et des pierres pour marteler le métal : sans doute un métallurgiste."),
        ],
        "modele": fr("L'archer d'Amesbury, près de Stonehenge, mort vers 2300 av. J.-C. ; sa tombe, mise au jour en mai 2002, est la plus riche du début de l'âge du bronze en Grande-Bretagne."),
        "source": "Wikipédia (en), « Amesbury Archer »",
    },
    {
        "id": "kha", "age": "cite", "cadeau": "coudee", "espece": "sapiens",
        "nom": fr("Le Contremaître"), "qui": fr("Homme, scribe royal"),
        "alyca": fr("Il dirigeait les ouvriers qui creusaient les tombes des pharaons. Je lui ai demandé où serait la sienne. Il a souri : on ne l'a trouvée qu'en 1906, intacte."),
        "fiche": [
            ligne("Métier", "Il dirige les ouvriers qui taillent et décorent les tombes royales de la Vallée des Rois, sous trois pharaons : Amenhotep II, Thoutmosis IV et Amenhotep III. Titres : « chef des travaux de la Grande Place », « scribe royal »."),
            ligne("Garde-robe", "Environ 59 pagnes et 19 tuniques dans sa tombe."),
            ligne("Outils", "Ses outils de travail, et une coudée recouverte d'or, cadeau d'Amenhotep II."),
        ],
        "modele": fr("Kha, enterré avec sa femme Merit dans la tombe TT8 de Deir el-Medina (Égypte), sous la XVIIIe dynastie ; découverte intacte le 15 février 1906 par la mission d'Ernesto Schiaparelli. Plus de 460 objets, presque tous au Musée égyptien de Turin."),
        "source": "Wikipédia (en), « Tomb of Kha and Merit » (TT8)",
    },
    {
        "id": "merit", "age": "cite", "cadeau": "miche-pain", "espece": "sapiens",
        "nom": fr("La Dame à la perruque"), "qui": fr("Femme, épouse de Kha"),
        "alyca": fr("Sa perruque est l'une des plus belles qui nous soient parvenues d'Égypte. Ne lui demandez pas si ce sont ses cheveux."),
        "fiche": [
            ligne("Perruque", "L'une des mieux conservées d'Égypte."),
            ligne("Provisions", "Dans la tombe du couple : du pain, du vin, de la viande et des fruits."),
        ],
        "modele": fr("Merit, épouse de Kha (tombe TT8, Deir el-Medina) ; son Livre des morts est conservé à la Bibliothèque nationale de France."),
        "source": "Wikipédia (en), « Tomb of Kha and Merit » (TT8)",
    },
    {
        "id": "egtved", "age": "cite", "cadeau": "achillee", "espece": "sapiens",
        "nom": fr("La Fille à la jupe de cordes"), "qui": fr("Jeune fille de 16 à 18 ans"),
        "alyca": fr("D'où vient-elle ? Les savants ne sont pas d'accord entre eux. Elle non plus ne le dit pas. Elle a une fleur d'achillée à la main, c'est l'été."),
        "fiche": [
            ligne("Habit", "Un court chemisier de laine aux manches au coude, une jupe de cordes de laine d'environ 38 cm enroulée deux fois autour de la taille, une ceinture tissée, des chaussures de cuir. Environ 1,60 m."),
            ligne("Ceinture", "Un grand disque de bronze décoré de spirales, avec une pointe au centre."),
            ligne("Origine", "La Forêt-Noire, selon une étude de 2015 ; d'autres pensent qu'elle a vécu toute sa vie sur place, ou qu'elle venait de Suède ou de Norvège."),
            ligne("Son modèle", "Enterrée en été dans un cercueil de chêne, avec les os brûlés d'un enfant de 5 ou 6 ans."),
        ],
        "modele": fr("La jeune fille d'Egtved (Jutland, Danemark), enterrée à l'été 1370 av. J.-C., découverte le 24 février 1921 dans le tertre de Storehøj."),
        "source": "Wikipédia (en), « Egtved Girl »",
    },
    # ── La cité des philosophes : monnaie, débats, et des princes tout autour (-800 à 500) ──
    {
        "id": "hochdorf", "age": "polis", "cadeau": "hamecon", "espece": "sapiens",
        "nom": fr("Le Prince aux chaussures d'or"), "qui": fr("Homme d'une cinquantaine d'années"),
        "alyca": fr("Un mètre quatre-vingts, des chaussures garnies d'or, un chapeau d'écorce de bouleau. Il cherche un lit à roulettes. Il en avait un."),
        "fiche": [
            ligne("Corps", "Environ 50 ans, environ 1,80 m."),
            ligne("Habit", "Des chaussures ornées de fines plaques d'or, un chapeau d'écorce de bouleau, un torque plaqué or au cou."),
            ligne("Sa tombe", "Une banquette de bronze de 2,75 m sur huit roues, un chaudron venu de Grande-Grèce, à trois lions, qui contenait environ 400 litres d'hydromel, des cornes à boire pour neuf personnes, et des hameçons."),
        ],
        "modele": fr("Le prince de Hochdorf (Bade-Wurtemberg, Allemagne), enterré vers 530 av. J.-C. (culture de Hallstatt) ; tombe repérée en 1968, fouillée en 1978-1979."),
        "source": "Wikipédia (en), « Hochdorf Chieftain's Grave »",
    },
    {
        "id": "vix", "age": "polis", "cadeau": "perle-ambre", "espece": "sapiens",
        "nom": fr("La Dame au torque"), "qui": fr("Femme celte de haut rang"),
        "alyca": fr("Elle s'est fait livrer de Grande-Grèce un vase de 1,64 mètre qui contient 1 100 litres. Je ne ferai aucun commentaire."),
        "fiche": [
            ligne("Parure", "Un torque d'or creux d'une seule pièce, de 26,8 cm de diamètre ; à chaque poignet, deux bracelets d'ambre, sans doute de la Baltique, et six de lignite."),
            ligne("Sa tombe", "Couchée sur un char à quatre roues (roues de hêtre, moyeux de frêne), avec un cratère de bronze fait vers 530 av. J.-C. à Sybaris, en Grande-Grèce : 1,64 m, 208,6 kg, environ 1 100 litres."),
        ],
        "modele": fr("La Dame de Vix, au pied du mont Lassois (Côte-d'Or), découverte en janvier 1953 par René Joffroy et Maurice Moisson ; son trésor est au musée du Pays châtillonnais."),
        "source": "Musée du Pays châtillonnais, « La Dame de Vix »",
    },
    {
        "id": "ukok", "age": "polis", "cadeau": "soie-sauvage", "espece": "sapiens",
        "nom": fr("La Dame des glaces"), "qui": fr("Femme de 20 à 30 ans"),
        "alyca": fr("Une coiffe de près d'un mètre : il a fallu un cercueil de 2,40 mètres. Elle se baisse pour passer les portes, et ne s'en excuse pas."),
        "fiche": [
            ligne("Tatouages", "Des cerfs dessinés à la manière des peuples des steppes, sur l'épaule, le poignet et le pouce."),
            ligne("Habit", "Un chemisier jaune de soie sauvage (tussah), une jupe de laine rayée rouge et blanc à ceinture à glands, de hautes jambières de feutre blanc."),
            ligne("Coiffe", "Près de 90 cm : un cadre de bois couvert de feutre, avec huit félins sculptés et dorés."),
            ligne("Santé", "Des recherches de 2014 suggèrent un cancer du sein, et des blessures dues à une chute."),
        ],
        "modele": fr("La « princesse d'Ukok », plateau de l'Altaï (Russie), enterrée au printemps, au Ve siècle av. J.-C., avec des chevaux sacrifiés ; découverte à l'été 1993 par l'équipe de Natalia Polosmak."),
        "source": "Wikipédia (en), « Siberian Ice Maiden »",
    },
    {
        "id": "tollund", "age": "polis", "cadeau": "orge", "espece": "sapiens",
        "nom": fr("L'Homme au bonnet"), "qui": fr("Homme de 30 à 40 ans"),
        "alyca": fr("Il s'est rasé il y a peu. Son dernier repas sera une bouillie d'orge, de lin et de poisson. Je ne le lui ai pas dit."),
        "fiche": [
            ligne("Corps", "Environ 1,60 m, de 30 à 40 ans, une barbe de quelques jours."),
            ligne("Habit", "Un bonnet et une ceinture : c'est tout ce qu'il portait dans la tourbière."),
            ligne("Dernier repas", "Une bouillie d'orge, de graines sauvages et de lin, avec du poisson."),
            ligne("Son modèle", "Pendu, puis déposé dans une tourbière. Sacrifice, vengeance, châtiment, suicide ? On ne sait pas."),
        ],
        "modele": fr("L'homme de Tollund (Jutland, Danemark), trouvé en 1950 par une famille qui coupait la tourbe ; mort entre 405 et 380 av. J.-C."),
        "source": "National Geographic, « Who was Tollund Man? »",
    },
    {
        "id": "bagues", "age": "polis", "cadeau": "piece-romaine", "espece": "sapiens",
        "nom": fr("La Dame aux bagues"), "qui": fr("Romaine d'environ 45 ans"),
        "alyca": fr("Des bagues d'or plein la main gauche et une petite bourse de pièces. Elle attend un bateau. Je lui ai déconseillé Herculanum."),
        "fiche": [
            ligne("Parure", "Plusieurs bagues d'or à la main gauche, dont une à l'effigie de Vénus ; deux bracelets d'or, des boucles d'oreilles d'or."),
            ligne("Santé", "Des articulations enflées et des os amincis depuis longtemps ; beaucoup de plomb, sans doute l'eau et la vaisselle vernissée au plomb."),
        ],
        "modele": fr("La « dame aux bagues » d'Herculanum, trouvée en 1982 dans les hangars à bateaux du rivage, où l'on attendait les secours pendant l'éruption du Vésuve, en 79 apr. J.-C."),
        "source": "History Skills, « The Ringed Lady of Herculaneum »",
    },
    # ── Le royaume : routes, écoles, savoirs qui voyagent (500 à 1500) ──
    {
        "id": "aregonde", "age": "royaume", "cadeau": "fibule-grenats", "espece": "sapiens",
        "nom": fr("La Reine à la bague"), "qui": fr("Femme âgée, reine franque"),
        "alyca": fr("Son nom est gravé sur la bague qu'elle porte au pouce. Pratique : on ne peut pas la confondre avec une autre reine. Il y en avait beaucoup."),
        "fiche": [
            ligne("Bague", "Au pouce, une bague gravée ARNEGUNDIS, avec un monogramme qu'on lit REGINE : reine."),
            ligne("Habit", "Une jupe de soie violette tenue par une large ceinture de cuir à plaque décorée, une tunique de soie brun-rouge à galons d'or fermée par des fibules rondes à grenats, un voile de soie, des jarretières, des chaussures de cuir à petites boucles."),
            ligne("Bijoux", "Deux boucles d'oreilles en boule, à la mode byzantine."),
        ],
        "modele": fr("Arégonde, épouse du roi Clotaire Ier et mère de Chilpéric Ier, enterrée sous la basilique de Saint-Denis entre 580 et 590, vers 70 à 80 ans ; tombe découverte en 1959 par Michel Fleury."),
        "source": "Ministère de la Culture, « La reine Arégonde » (Saint-Denis)",
    },
    {
        "id": "birka", "age": "royaume", "cadeau": "pion-jeu", "espece": "sapiens",
        "nom": fr("La Guerrière de Birka"), "qui": fr("Femme de plus de 30 ans"),
        "alyca": fr("Une épée, une hache, une lance, des flèches, deux chevaux et un jeu de stratégie. On l'a prise pour un homme pendant plus d'un siècle. Elle n'a pas trouvé ça drôle."),
        "fiche": [
            ligne("Armes", "Une épée dans son fourreau, une hache, un scramasaxe, deux fers de lance, 25 pointes de flèche, deux boucliers."),
            ligne("Jeu", "Un jeu de 28 pions et trois dés."),
            ligne("Chevaux", "Une jument et un étalon, harnachés."),
            ligne("Débat", "En 2017, l'ADN a confirmé une femme. Certains doutent que les armes aient été les siennes ; les auteurs maintiennent leur conclusion."),
        ],
        "modele": fr("La tombe Bj 581 de Birka (Suède), fouillée par Hjalmar Stolpe dans les années 1870, datée du milieu du Xe siècle (vers 940-950) grâce à une pièce de monnaie."),
        "source": "Wikipédia (en), « Birka grave Bj 581 »",
    },
    {
        "id": "enlumineuse", "age": "royaume", "cadeau": "lapis", "espece": "sapiens",
        "nom": fr("L'Enlumineuse aux dents bleues"), "qui": fr("Femme de 45 à 60 ans"),
        "alyca": fr("Elle a du bleu sur les dents. Pas du vin : du lapis-lazuli, une pierre venue de loin, sans doute d'Afghanistan. Elle lèche son pinceau en peignant les manuscrits. Les moines n'étaient pas les seuls à enluminer."),
        "fiche": [
            ligne("Dents", "Des grains de pigment bleu pris dans son tartre, identifiés comme du lapis-lazuli."),
            ligne("Métier", "Le plus probable : elle peignait avec ce pigment et léchait le bout de son pinceau. Une artiste de manuscrits, dans un petit monastère de femmes."),
        ],
        "modele": fr("Une femme enterrée près d'un monastère de femmes à Dalheim (Allemagne), morte vers 1000-1200 ; étude publiée dans Science Advances en 2019 (Radini, Tromp, Warinner et al.)."),
        "source": "Max-Planck-Gesellschaft, 2019 (lapis-lazuli dans le tartre d'une femme de Dalheim)",
    },
    {
        "id": "richard", "age": "royaume", "cadeau": "clou-romain", "espece": "sapiens",
        "nom": fr("Le Roi du parking"), "qui": fr("Homme de 32 ans, roi d'Angleterre"),
        "alyca": fr("Un roi, retrouvé en 2012 sous un parking de Leicester. Il ne parle pas de sa dernière bataille. Il ne parle pas non plus du parking."),
        "fiche": [
            ligne("Dos", "Une scoliose apparue après l'âge de dix ans : la colonne en point d'interrogation, une épaule plus haute que l'autre. Dos droit, il aurait mesuré environ 1,74 m."),
            ligne("Repas", "Beaucoup de viande et de produits de la mer."),
            ligne("Son modèle", "Dix blessures ; deux ont pu être mortelles, une lame à la base du crâne et une entaille de hallebarde. Tué à la bataille de Bosworth, le 22 août 1485."),
        ],
        "modele": fr("Richard III, roi d'Angleterre, retrouvé en 2012 sous le parking d'un bâtiment municipal de Leicester, à l'emplacement de l'église des Greyfriars."),
        "source": "Science News, « A king's final hours, told by his mortal remains » ; Université de Leicester, « What the bones don't tell us »",
    },
    # ── Le temps des découvertes : navires, colonies, imprimerie (1500 à 1750) ──
    {
        "id": "archer-royal", "age": "decouvertes", "cadeau": "brassard-cuir", "espece": "sapiens",
        "nom": fr("L'Archer royal"), "qui": fr("Homme d'une vingtaine d'années"),
        "alyca": fr("Un mètre soixante-dix-neuf, des jambes de lutteur, la colonne tordue à force de tirer à l'arc. Il porte au poignet les emblèmes du roi et de la reine. Il dit qu'il sait nager. Je n'ai rien dit."),
        "fiche": [
            ligne("Corps", "Environ 1,79 m, bien bâti, les jambes très fortes. La colonne vrillée, fréquente chez les archers ; des sillons sur les phalanges de la main droite, à force de bander l'arc long."),
            ligne("Origine", "Ses dents disent qu'il a grandi sous un climat chaud, loin de la mer : peut-être en Afrique du Nord."),
            ligne("Équipement", "Un brassard de cuir aux emblèmes d'Henri VIII et de Catherine d'Aragon, un arc long, une épée au fourreau décoré, des galons de soie, peut-être un uniforme."),
        ],
        "modele": fr("L'« archer royal » du Mary Rose, navire d'Henri VIII coulé en 1545 devant Portsmouth."),
        "source": "Mary Rose Trust, « The Archer Royal »",
    },
    {
        "id": "gertrud", "age": "decouvertes", "cadeau": "laine-rouge", "espece": "sapiens",
        "nom": fr("La Passagère au bonnet rouge"), "qui": fr("Femme"),
        "alyca": fr("On l'a appelée Gustav pendant soixante ans : on croyait ses os ceux d'un homme. L'ADN a dit le contraire. Elle s'appelle Gertrud, maintenant. Elle a gardé le bonnet."),
        "fiche": [
            ligne("Corps", "Selon son ADN, des cheveux sans doute clairs, des yeux sans doute bleus, une peau claire. Des cheveux blonds sont restés pris dans le tissu de son bonnet."),
            ligne("Habit", "Un bonnet de laine, rouge selon sa reconstitution."),
        ],
        "modele": fr("Le squelette G du Vasa, navire de guerre suédois qui a coulé dans le port de Stockholm le 10 août 1628, à son premier voyage, et qu'on a renfloué dans les années 1960."),
        "source": "Vasa Museet, 2023 (l'ADN des passagers du Vasa) ; Live Science, 2023 (Gertrud, squelette G)",
    },
    {
        "id": "capitaine", "age": "decouvertes", "cadeau": "baton-capitaine", "espece": "sapiens",
        "nom": fr("Le Capitaine au bâton"), "qui": fr("Homme d'environ 36 ans"),
        "alyca": fr("Un capitaine, avec le bâton qui le prouve. Il a traversé l'Atlantique pour fonder une colonie. Il dit qu'il y restera. Je crains qu'il ait raison."),
        "fiche": [
            ligne("Corps", "Un Européen d'environ 1,65 m, de 35 à 40 ans d'après le bassin."),
            ligne("Bâton", "Sur le couvercle de son cercueil, un bâton de commandement de capitaine : le bois a disparu, sa trace mesure environ 1,70 m ; il reste une pointe de fer en croix et une lame en forme de pique."),
        ],
        "modele": fr("La tombe qui « pourrait être » celle du capitaine Bartholomew Gosnold, mort le 22 août 1607 à 36 ans, à Jamestown (Virginie), dans le fort anglais."),
        "source": "Historic Jamestowne, « Leading Staff »",
    },
    # ── L'âge des machines : vapeur, chemins de fer, usines (1750 à 1900) ──
    {
        "id": "torrington", "age": "machines", "cadeau": "boite-conserve", "espece": "sapiens",
        "nom": fr("Le Chauffeur des glaces"), "qui": fr("Homme d'une vingtaine d'années"),
        "alyca": fr("Il alimentait la chaudière d'un navire à vapeur parti chercher un passage par le pôle Nord. Il pèse trente-huit kilos. Donnez-lui à manger. Pas de conserves."),
        "fiche": [
            ligne("Corps", "Environ 1,63 m pour 38,5 kg : les côtes saillantes. Rasé de près, de longs cheveux bruns. Enterré en chemise et en pantalon, un tissu de laine sur le visage."),
            ligne("Santé", "Des cicatrices d'une ancienne tuberculose, une pneumonie récente, et beaucoup de plomb dans les cheveux et les ongles."),
            ligne("Métier", "Chauffeur en chef du HMS Terror : il entretenait le feu de la machine à vapeur."),
        ],
        "modele": fr("John Torrington, né en 1825 à Manchester, premier mort de l'expédition Franklin (1845), le 1er janvier 1846 ; enterré dans le pergélisol de l'île Beechey (Arctique canadien) et exhumé en 1984 par l'équipe de l'anthropologue Owen Beattie."),
        "source": "Wikipédia (en), « John Torrington » ; R. Potter, rapport d'autopsie de Torrington (Rhode Island College)",
    },
    {
        "id": "conscrit", "age": "machines", "cadeau": "bouton-53", "espece": "sapiens",
        "nom": fr("Le Conscrit de la retraite"), "qui": fr("Jeune homme de 15 à 20 ans"),
        "alyca": fr("Il est allé jusqu'à Moscou à pied avec l'armée de Napoléon, et il en revient à pied, en plein hiver. Il tremble de fièvre. Il ne sait pas laquelle. Nous, si : depuis 2025."),
        "fiche": [
            ligne("Uniforme", "Des boutons de veste identiques à ceux du 53e régiment d'infanterie, et des lambeaux de tissu d'uniforme."),
            ligne("Âge", "La plupart des soldats de la fosse avaient de 15 à 20 ans ; peu de vétérans. Il y avait aussi des femmes."),
            ligne("Fièvre", "L'ADN tiré de 13 dents (étude de l'Institut Pasteur, 2025) : la fièvre récurrente et la fièvre paratyphoïde. Pas de trace de typhus dans ces dents. Le froid et la faim ont fait le reste."),
        ],
        "modele": fr("Les soldats de la Grande Armée morts à Vilnius (Lituanie) pendant la retraite de Russie, en 1812 ; leur fosse commune, avec des milliers de corps, a été découverte sur un chantier en 2001."),
        "source": "Archaeology, 2002 (la fosse de Vilnius) ; National Geographic, 2025 (l'ADN des soldats de Napoléon, Rascovan et al., Current Biology)",
    },
    {
        "id": "peterson", "age": "machines", "cadeau": "bonnet-tricote", "espece": "sapiens",
        "nom": fr("La Dame au cercueil de fer"), "qui": fr("Femme d'environ 26 ans"),
        "alyca": fr("On l'a enterrée dans un cercueil de fer, une invention toute neuve, si bien fermé qu'on l'a retrouvée intacte plus de cent cinquante ans après. Elle avait la variole. Ici, elle est guérie. Je vérifie quand même."),
        "fiche": [
            ligne("Corps", "Environ 1,60 m. Afro-Américaine, de 25 à 30 ans selon les scanners ; 26 ans selon le recensement."),
            ligne("Habit", "Une chemise de nuit, un bonnet tricoté et de grosses chaussettes montant aux genoux."),
            ligne("Variole", "Sa peau porte les marques de la variole : elle était contagieuse quand on l'a préparée pour l'enterrement."),
            ligne("Cercueil", "En fer, d'un modèle breveté en 1848 par Almond Dunbar Fisk."),
        ],
        "modele": fr("Probablement Martha Peterson, fille de John et Jane Peterson, New-Yorkaise recensée en 1850 ; retrouvée en 2011 dans le Queens, sur un chantier à l'emplacement d'une ancienne église et d'un cimetière afro-américains."),
        "source": "Live Science, 2018 (« Airtight Iron Coffin Found in Queens Held a Mysterious 19th-Century Mummy »)",
    },
    {
        "id": "edith", "age": "machines", "cadeau": "fleur-sechee", "espece": "sapiens",
        "nom": fr("La Petite Miranda"), "qui": fr("Fillette de presque 3 ans"),
        "alyca": fr("Avant de savoir son nom, on l'appelait Miranda Eve. Elle s'appelle Edith. Elle a été longtemps malade, de ces maladies qui font maigrir. Ici, elle mange à sa faim. J'y veille."),
        "fiche": [
            ligne("Allure", "De longs cheveux blonds, une longue robe de dentelle blanche, une croix de fleurs sur la poitrine."),
            ligne("Santé", "Ses cheveux racontent des mois de malnutrition ; le registre des pompes funèbres parle de marasme, un amaigrissement extrême."),
            ligne("Son nom", "Retrouvée en 2016 sous le jardin d'une maison de San Francisco, dans un cercueil de métal à deux fenêtres. L'ADN d'un descendant de son frère a confirmé qui elle était."),
        ],
        "modele": fr("Edith Howard Cook (28 novembre 1873 - octobre 1876), fille aînée d'Horatio Nelson Cook et d'Edith Scooffy Cook, enterrée dans l'ancien cimetière des Odd Fellows de San Francisco ; son tombeau avait été oublié au déménagement du cimetière."),
        "source": "Wikipédia (en), « Edith Howard Cook » ; UC Davis, « Mystery Solved »",
    },
    {
        "id": "dixon", "age": "machines", "cadeau": "piece-tordue", "espece": "sapiens",
        "nom": fr("Le Lieutenant à la pièce d'or"), "qui": fr("Homme d'une vingtaine d'années"),
        "alyca": fr("Il commandait un sous-marin. Un des premiers, mû à la main : huit hommes tournaient la manivelle de l'hélice. Une nuit de 1864, il a coulé un navire. Le sien n'est jamais rentré. Il dit qu'il porte chance. Je n'ai pas relevé."),
        "fiche": [
            ligne("Blessure", "Gravement blessé à la jambe gauche à la bataille de Shiloh, le 6 avril 1862 : une pièce d'or de 20 dollars dans sa poche a arrêté la balle."),
            ligne("Poches", "Une montre en or dont la breloque porte ses initiales, des bijoux d'or et de diamant, des attaches de bretelles en argent, des restes de coton et de laine."),
            ligne("Sous-marin", "Le H.L. Hunley, sous-marin confédéré, coula l'USS Housatonic le 17 février 1864, puis disparut. On l'a retrouvé et sorti de l'eau en 2000."),
        ],
        "modele": fr("George E. Dixon, lieutenant de l'armée confédérée pendant la guerre de Sécession, commandant du H.L. Hunley ; enterré à Charleston (Caroline du Sud) en 2004."),
        "source": "Friends of the Hunley, « Hunley Captain George Dixon » ; Wikipédia (en), « George E. Dixon » ; US Navy, « H. L. Hunley »",
    },
    # ── L'âge de l'atome : radioactivité, guerres mondiales, sommets (1900 à 1970) ──
    {
        "id": "fryer", "age": "atome", "cadeau": "pinceau-radium", "espece": "sapiens",
        "nom": fr("La Peintre aux chiffres qui brillent"), "qui": fr("Femme de 18 ans"),
        "alyca": fr("Elle peint les chiffres des cadrans de montre avec une peinture au radium, qui brille dans le noir. On lui a appris à affiner son pinceau entre ses lèvres. Ici, on lui a appris autre chose."),
        "fiche": [
            ligne("Métier", "Peintre de cadrans à l'U.S. Radium Corporation d'Orange (New Jersey) à partir de 1917, à 18 ans. La peinture s'appelait « Undark »."),
            ligne("Pinceau", "« Lèvres, trempe, peins » : on affinait la pointe du pinceau avec la bouche. Pour s'amuser, des ouvrières se peignaient les ongles, les dents, le visage."),
            ligne("Procès", "Des années après, ses dents tombent, sa mâchoire se décompose. En 1927, elle porte plainte avec quatre autres peintres de cadrans ; accord en 1928. Leur combat a aidé à faire reconnaître les maladies professionnelles."),
        ],
        "modele": fr("Grace Fryer (1899-1933), une des « Radium Girls », morte à 34 ans d'un sarcome à l'épaule dû au radium."),
        "source": "Wikipédia (en), « Grace Fryer » ; Wikipédia (en), « Radium Girls »",
    },
    {
        "id": "clingan", "age": "atome", "cadeau": "carte-soie", "espece": "sapiens",
        "nom": fr("Le Soldat de Pheasant Wood"), "qui": fr("Homme de 22 ans"),
        "alyca": fr("Il est arrivé en France trois semaines avant sa première bataille. Il a passé plus de quatre-vingt-dix ans dans une fosse, sans nom. L'ADN d'un cousin le lui a rendu. Appelez-le Alex."),
        "fiche": [
            ligne("Origine", "De Newtown, à Sydney (Australie) ; aide d'un ouvrier du fer."),
            ligne("Bataille", "Soldat du 53e bataillon australien, à l'assaut à Fromelles (Nord de la France) la nuit du 19 au 20 juillet 1916. Porté disparu pendant neuf mois."),
            ligne("Son nom", "La fosse de Pheasant Wood a rendu 250 soldats australiens et britanniques ; on a retrouvé les morceaux de sa plaque d'identité, et l'ADN d'un parent, donné en 2009, l'a identifié."),
        ],
        "modele": fr("Alexander Stanley Clingan, matricule 3168, mort à Fromelles en 1916, à 22 ans."),
        "source": "Australian War Memorial, « Private Alexander Clingan's return from Fromelles » ; « Fromelles: identifying the fallen »",
    },
    {
        "id": "goodwin", "age": "atome", "cadeau": "caractere-plomb", "espece": "sapiens",
        "nom": fr("Le Petit Inconnu"), "qui": fr("Garçon de 19 mois"),
        "alyca": fr("Pendant près d'un siècle, on l'a appelé « l'enfant inconnu ». Sa famille partait vivre près des chutes du Niagara, où on avait trouvé un travail à son père, à la centrale électrique. Il ne parle pas encore. Il sourit très bien."),
        "fiche": [
            ligne("Habit", "Un manteau gris au col et aux poignets de fourrure, une petite robe de serge brune, un maillot de laine rose, des chaussures et des bas bruns. Des cheveux blonds."),
            ligne("Chaussures", "Un sergent de police d'Halifax, Clarence Northover, n'a pas eu le cœur de les brûler : il les a gardées dans un tiroir. Elles ont aidé à l'identifier, par l'ADN, en 2007-2011."),
            ligne("Famille", "En troisième classe, avec ses parents et ses cinq frères et sœurs. Une grève du charbon les avait fait passer sur ce navire-là. Son père était imprimeur."),
        ],
        "modele": fr("Sidney Leslie Goodwin, né en 1910 à Melksham (Angleterre), mort dans le naufrage du Titanic en avril 1912 ; corps n° 4 repêché par le Mackay-Bennett, enterré à Halifax (Canada) sous le nom d'« enfant inconnu »."),
        "source": "Encyclopedia Titanica, « Sidney Leslie Goodwin » ; Nova Scotia Museum, « Titanic Shoes - Unknown Child »",
    },
    {
        "id": "mallory", "age": "atome", "cadeau": "altimetre", "espece": "sapiens",
        "nom": fr("Le Grimpeur du toit du monde"), "qui": fr("Homme de 37 ans"),
        "alyca": fr("Il a voulu monter sur l'Everest en 1924. On ne sait toujours pas s'il est arrivé en haut. Lui le sait. Il ne dit rien. C'est très agaçant."),
        "fiche": [
            ligne("Habit", "Huit couches de vêtements, l'équivalent de deux polaires, et des chaussures à clous. Une étiquette « G.L. Mallory » cousue au col."),
            ligne("Chute", "Une corde nouée autour de la taille : il était encordé à son compagnon, Andrew Irvine, quand ils sont tombés."),
            ligne("Poches", "Une lettre écrite à la main, un altimètre brisé, de petits ciseaux."),
        ],
        "modele": fr("George Mallory, né en 1886, professeur et alpiniste anglais, disparu sur la face nord de l'Everest le 8 ou le 9 juin 1924 ; son corps a été retrouvé le 1er mai 1999."),
        "source": "PBS Nova, « Lost on Everest », dépêche du 5 mai 1999 ; Wikipédia (en), « George Mallory »",
    },
]

PRESENTATION = {
    "campement": {
        "id": "arrivee-campement",
        "intro": [
            fr("Un feu, ça se voit de loin, la nuit. Il a attiré du monde. Je vous présente les nouveaux venus."),
            fr("Même règle que pour les survivants : les surnoms sont de moi, les os sont vrais. Touchez-les, ils ont apporté de quoi se faire bien voir."),
        ],
        "fin": [fr("Ils resteront tant qu'il y aura du feu et de quoi manger. C'est-à-dire tant que vous apprendrez.")],
        "source": "Ministère de la Culture, « L'abri de Cro-Magnon » (les fossiles de l'âge du campement : voir chaque fiche)",
    },
    "village": {
        "id": "arrivee-village",
        "intro": [
            fr("Le sanctuaire rassemble les bandes, et certaines ne repartent plus. Voici les nouveaux villageois."),
            fr("Ils viennent de loin dans le temps : le premier a vécu il y a plus de dix mille ans, le dernier vers 3300 av. J.-C."),
        ],
        "fin": [fr("Ötzi, comme promis. Pour le reste, ne m'en demandez pas plus que ce que disent leurs os.")],
        "source": "Natural History Museum de Londres, « Cheddar Man » ; PBS Nova, « Who was Ötzi the Iceman? »",
    },
    "cite": {
        "id": "arrivee-cite",
        "intro": [
            fr("Une cité attire des gens qui savent faire autre chose que chasser : fondre le métal, compter, écrire, commander."),
            fr("Ceux-là viennent d'Ur, d'Égypte, d'Angleterre et du Danemark. Je ne leur ai pas demandé leur visa."),
        ],
        "fin": [fr("Vous remarquerez qu'on les connaît par leurs tombes. Ici, ils sont vivants : profitez-en pour leur poser des questions.")],
        "source": "Penn Museum, « Queen Puabi » ; Wikipédia (en), « Egtved Girl »",
    },
    "polis": {
        "id": "arrivee-polis",
        "intro": [
            fr("La cité frappe monnaie et débat sur la place. Autour d'elle, des princes celtes, des cavaliers des steppes, et Rome qui grandit."),
            fr("Voici ceux qui viennent s'installer. Certains ont l'habitude d'être servis : ne vous laissez pas faire."),
        ],
        "fin": [fr("Plusieurs ont fini dans des tombes de princes, d'autres dans une tourbière ou sous les cendres. Ici, je vous les prête vivants.")],
        "source": "Wikipédia (en), « Hochdorf Chieftain's Grave » ; History Skills, « The Ringed Lady of Herculaneum »",
    },
    "royaume": {
        "id": "arrivee-royaume",
        "intro": [
            fr("Des routes, des écoles, des hôpitaux : le savoir voyage, et les gens avec lui. Une reine franque, une guerrière viking, une artiste et un roi."),
            fr("Ils ne viennent pas des mêmes royaumes et ne prient pas les mêmes dieux. Tâchez qu'ils s'entendent."),
        ],
        "fin": [fr("Vous noterez que deux d'entre eux ont été pris pour d'autres pendant des siècles. Les os finissent toujours par parler.")],
        "source": "Wikipédia (en), « Birka grave Bj 581 » ; Max-Planck-Gesellschaft, 2019 (Dalheim)",
    },
    "decouvertes": {
        "id": "arrivee-decouvertes",
        "intro": [
            fr("On imprime, on regarde le ciel à la lunette, et on traverse les océans. Ces trois-là arrivent par la mer."),
            fr("Deux ont fait naufrage, le troisième est mort dans sa colonie. Je ne dis pas ça pour vous décourager de construire un port."),
        ],
        "fin": [fr("Ils savent naviguer, tirer, commander. Pour lire et écrire, voyez avec vos savants.")],
        "source": "Mary Rose Trust, « The Archer Royal » ; Vasa Museet, 2023",
    },
    "machines": {
        "id": "arrivee-machines",
        "intro": [
            fr("La vapeur fait tourner les usines et traverse les mers. Elle amène du monde, et pas toujours en bon état."),
            fr("Un chauffeur des glaces, un soldat de Napoléon, une New-Yorkaise, une petite fille de San Francisco et un capitaine de sous-marin. Tous retrouvés, un siècle et plus après, par des gens qui creusaient pour autre chose."),
        ],
        "fin": [fr("Leurs machines étaient neuves et dangereuses. Les vôtres le seront aussi. Je dis ça, je ne dis rien.")],
        "source": "Wikipédia (en), « John Torrington » ; Live Science, 2018 (Martha Peterson)",
    },
    "atome": {
        "id": "arrivee-atome",
        "intro": [
            fr("On a découvert ce qu'il y a dans l'atome, et des guerres plus grandes que toutes les autres. Voici ceux qui arrivent."),
            fr("Une ouvrière du radium, un soldat australien, un bébé du Titanic et un alpiniste. Ils n'ont rien de commun, sauf qu'on a mis longtemps à leur rendre leur nom, ou leur histoire."),
        ],
        "fin": [fr("Ce sont les derniers que je vous présente un par un. Après eux, ils seront trop nombreux : je ne retiendrai plus que les noms qui m'amusent.")],
        "source": "Wikipédia (en), « Radium Girls » ; Australian War Memorial, « Fromelles: identifying the fallen »",
    },
}

# Cadeaux (packs/ile/objets.json, condition « survivant » : même mécanique que pour les survivants).
CADEAUX = [
    {"id": "littorine-percee", "theme": "empathie", "de": "vieillard", "nom": fr("Une littorine percée"),
     "citation": fr("Environ 300 littorines percées accompagnaient les morts de l'abri de Cro-Magnon."),
     "notice": fr("Un petit coquillage de bord de mer (Littorina littorea), percé pour être enfilé ou cousu. Environ 300 accompagnaient les morts de l'abri de Cro-Magnon, avec de l'ocre rouge et des pendentifs d'ivoire. Le Vieillard vous en donne une. Il compte les autres."),
     "source": "Ministère de la Culture, « L'abri de Cro-Magnon »"},
    {"id": "lame-silex", "theme": "mecanique", "de": "prince", "nom": fr("Une lame de silex"),
     "citation": fr("Le Prince tenait dans la main droite une lame de silex venue du sud de la France."),
     "notice": fr("Une longue lame de silex. Le Prince en tenait une dans la main droite, dans sa tombe des Arene Candide ; le silex venait du sud de la France, loin de la Ligurie."),
     "source": "Live Science, 2025 (Sparacello et al., Il Principe et l'ours)"},
    {"id": "canine-cerf", "theme": "empathie", "de": "dame-canines", "nom": fr("Une canine de cerf gravée"),
     "citation": fr("Soixante et onze canines de cerf, gravées et percées au silex, venues de plus de 300 km."),
     "notice": fr("Une dent de cerf gravée de traits et percée au silex. La Dame de Saint-Germain-la-Rivière en portait 71, alors que les cerfs les plus proches vivaient à plus de 300 km. Elle vous en donne une : c'est peut-être une fortune."),
     "source": "Stone Pages, 2005 (Vanhaeren et al., Saint-Germain-la-Rivière)"},
    {"id": "tete-elan", "theme": "savoir", "de": "maitre-chien", "nom": fr("Une tête d'élan sculptée"),
     "citation": fr("Une plaquette de bois de cervidé sculptée en tête d'animal, sans doute un élan."),
     "notice": fr("Une plaquette de bois de cervidé sculptée en tête d'animal, sans doute un élan. On l'a d'abord prise pour une épingle à cheveux. Elle reposait dans la tombe de Bonn-Oberkassel, avec l'homme, la femme et le chien."),
     "source": "Wikipédia (en), « Oberkassel (Bonn) »"},
    {"id": "ocre-rouge", "theme": "alchimie", "de": "enfant-ocre", "nom": fr("Un bloc d'ocre rouge"),
     "citation": fr("L'enfant de Lagar Velho a été enterré dans l'ocre rouge."),
     "notice": fr("De la terre rouge. L'enfant de Lagar Velho a été enterré dedans ; le Prince reposait sur un lit d'ocre rouge. L'Enfant à l'ocre vous en donne un bloc, à contrecœur."),
     "source": "Wikipédia (en), « Lagar Velho 1 » ; Live Science, 2025 (Il Principe)"},
    {"id": "couteau-silex", "theme": "mecanique", "de": "chasseur", "nom": fr("Un couteau de silex"),
     "citation": fr("Couteaux de silex et outils en os ont été emportés à la brouette et jetés."),
     "notice": fr("Un couteau de silex. Dans la grotte de l'homme de Cheddar, à l'époque victorienne, des couteaux de silex et des outils en os ont été emportés à la brouette et jetés. Celui-ci a échappé à la brouette."),
     "source": "Natural History Museum de Londres, « Cheddar Man »"},
    {"id": "coquillage-deux-mers", "theme": "empathie", "de": "enfant-perles", "nom": fr("Un coquillage de deux mers"),
     "citation": fr("Les coquillages sont aussi bien issus de la Méditerranée que de l'Atlantique."),
     "notice": fr("Un des 1 156 ornements de l'enfant de la Madeleine, étudiés par Yvette Taborin : ses coquillages venaient aussi bien de la Méditerranée que de l'Atlantique. Il vous en donne un. Il lui en reste 1 155."),
     "source": "Hominidés.com, « Abri de la Madeleine »"},
    {"id": "epingle-os", "theme": "empathie", "de": "dame-teviec", "nom": fr("Une épingle d'os gravée"),
     "citation": fr("De longues épingles d'os, gravées de lignes régulières, usées du vivant de leur propriétaire."),
     "notice": fr("Une longue épingle d'environ 15 cm, taillée dans un os de sanglier, de chien ou de cerf et gravée de lignes régulières. À Téviec, l'usure montre qu'on les portait de son vivant."),
     "source": "Espace des sciences, Sciences Ouest n° 319, « Des bijoux à la mode de Téviec »"},
    {"id": "herminette", "theme": "mecanique", "de": "trepane", "nom": fr("Une herminette"),
     "citation": fr("Une herminette et une pointe de flèche ont permis de dater la tombe du trépané d'Ensisheim."),
     "notice": fr("Une lame de pierre emmanchée en travers, pour tailler le bois. Une herminette et une pointe de flèche reposaient avec le trépané d'Ensisheim : c'est grâce à leur forme qu'on a daté sa tombe, et une datation au carbone 14 l'a confirmé."),
     "source": "Archaeology, 1997 (le trépané d'Ensisheim)"},
    {"id": "amadou", "theme": "alchimie", "de": "otzi", "nom": fr("Un champignon amadou"),
     "citation": fr("Dans la bourse d'Ötzi : deux champignons, pour allumer le feu et peut-être se soigner."),
     "notice": fr("Ötzi portait dans la bourse de sa ceinture de petits outils de pierre et d'os, et deux champignons : de quoi allumer le feu, et peut-être se soigner. Il vous en donne un. Le feu, c'est vous qui l'avez apporté à l'île ; lui sait le transporter."),
     "source": "PBS Nova, « Who was Ötzi the Iceman? »"},
    {"id": "feuille-or", "theme": "alchimie", "de": "puabi", "nom": fr("Une feuille d'or"),
     "citation": fr("La coiffe de Puabi compte vingt feuilles d'or, du lapis-lazuli, de la cornaline et un grand peigne d'or."),
     "notice": fr("Une des vingt feuilles d'or de la coiffe de Puabi, reine d'Ur, avec deux rangs de lapis-lazuli et de cornaline. Elle vous la donne. Elle en a dix-neuf autres, et un peigne."),
     "source": "Penn Museum, « Queen Puabi »"},
    {"id": "pierre-enclume", "theme": "mecanique", "de": "archer", "nom": fr("Une enclume de poche"),
     "citation": fr("Des pierres servant d'enclumes portatives : l'archer d'Amesbury travaillait sans doute le cuivre."),
     "notice": fr("Une pierre lourde et lisse, sur laquelle on martèle le métal : une enclume qu'on emporte avec soi. On en a trouvé dans la tombe de l'archer d'Amesbury, avec des outils pour tailler le silex. De quoi forger, enfin."),
     "source": "Wikipédia (en), « Amesbury Archer »"},
    {"id": "coudee", "theme": "logique", "de": "kha", "nom": fr("Une coudée"),
     "citation": fr("Dans la tombe de Kha, une coudée recouverte de feuille d'or, cadeau d'Amenhotep II."),
     "notice": fr("Une règle d'une coudée, l'unité de longueur des Égyptiens. Celle de Kha était recouverte de feuille d'or, cadeau du pharaon Amenhotep II. Celle-ci est en bois : on ne mesure pas mieux avec de l'or."),
     "source": "Wikipédia (en), « Tomb of Kha and Merit » (TT8)"},
    {"id": "miche-pain", "theme": "savoir", "de": "merit", "nom": fr("Une miche de pain"),
     "citation": fr("Dans la tombe de Kha et Merit, des provisions : pain, vin, viande et fruits."),
     "notice": fr("Les provisions de la tombe de Kha et Merit sont arrivées jusqu'à nous : du pain, du vin, de la viande, des fruits. Merit vous donne une miche. Mangez-la avant qu'elle ait 3 000 ans."),
     "source": "Wikipédia (en), « Tomb of Kha and Merit » (TT8)"},
    {"id": "achillee", "theme": "sagesse", "de": "egtved", "nom": fr("Une fleur d'achillée"),
     "citation": fr("Une fleur d'achillée posée au bord du cercueil dit que la jeune fille d'Egtved fut enterrée en été."),
     "notice": fr("Une fleur d'achillée était posée au bord du cercueil de la jeune fille d'Egtved : c'est l'un des indices qui disent qu'on l'a enterrée en été, avec la date de l'abattage du chêne du cercueil."),
     "source": "Wikipédia (en), « Egtved Girl »"},
    {"id": "hamecon", "theme": "savoir", "de": "hochdorf", "nom": fr("Un hameçon"),
     "citation": fr("Parmi les trésors du prince de Hochdorf : des hameçons."),
     "notice": fr("Parmi l'or, le bronze et l'hydromel, le prince de Hochdorf avait emporté des hameçons dans sa tombe. Même un prince a besoin de pêcher."),
     "source": "Wikipédia (en), « Hochdorf Chieftain's Grave »"},
    {"id": "perle-ambre", "theme": "empathie", "de": "vix", "nom": fr("Une perle d'ambre"),
     "citation": fr("La Dame de Vix portait des bracelets d'ambre, sans doute venu de la Baltique."),
     "notice": fr("De l'ambre, une résine fossile, sans doute venu de la Baltique : la Dame de Vix en portait deux bracelets à chaque poignet. Elle vous en donne une perle."),
     "source": "Musée du Pays châtillonnais, « La Dame de Vix »"},
    {"id": "soie-sauvage", "theme": "empathie", "de": "ukok", "nom": fr("Un coupon de soie sauvage"),
     "citation": fr("La Dame des glaces de l'Altaï portait un chemisier jaune de soie sauvage (tussah)."),
     "notice": fr("De la soie sauvage (tussah), jaune, comme le chemisier de la Dame des glaces de l'Altaï, enterrée au Ve siècle av. J.-C."),
     "source": "Wikipédia (en), « Siberian Ice Maiden »"},
    {"id": "orge", "theme": "savoir", "de": "tollund", "nom": fr("Une poignée d'orge"),
     "citation": fr("Le dernier repas de l'homme de Tollund : une bouillie d'orge, de lin et de graines sauvages, avec du poisson."),
     "notice": fr("De l'orge, la base du dernier repas de l'homme de Tollund : une bouillie d'orge, de lin et de graines sauvages, avec du poisson. Il vous en donne une poignée. Lui n'a plus faim."),
     "source": "National Geographic, « Who was Tollund Man? »"},
    {"id": "piece-romaine", "theme": "logique", "de": "bagues", "nom": fr("Une pièce de monnaie"),
     "citation": fr("À côté de la dame aux bagues d'Herculanum, une petite bourse de pièces."),
     "notice": fr("Une des pièces de la petite bourse trouvée à côté de la dame aux bagues d'Herculanum. La cité frappe monnaie : en voici une, pour commencer."),
     "source": "History Skills, « The Ringed Lady of Herculaneum »"},
    {"id": "fibule-grenats", "theme": "empathie", "de": "aregonde", "nom": fr("Une fibule à grenats"),
     "citation": fr("La tunique d'Arégonde se fermait par des fibules rondes cloisonnées de grenats."),
     "notice": fr("Une broche ronde, cloisonnée de grenats, comme celles qui fermaient la tunique de soie de la reine Arégonde, enterrée à Saint-Denis vers 580-590."),
     "source": "Ministère de la Culture, « La reine Arégonde » (Saint-Denis)"},
    {"id": "pion-jeu", "theme": "logique", "de": "birka", "nom": fr("Un pion de jeu"),
     "citation": fr("Dans la tombe Bj 581 de Birka : un jeu de 28 pions et trois dés."),
     "notice": fr("Un pion d'un jeu de stratégie. La guerrière de Birka en avait 28, avec trois dés, dans sa tombe du Xe siècle. Elle vous en prête un. Elle veut le récupérer."),
     "source": "Wikipédia (en), « Birka grave Bj 581 »"},
    {"id": "lapis", "theme": "alchimie", "de": "enlumineuse", "nom": fr("Un éclat de lapis-lazuli"),
     "citation": fr("Le pigment bleu du tartre de la femme de Dalheim est du lapis-lazuli, venu de loin."),
     "notice": fr("Une pierre bleue, qu'on broie en poudre pour peindre en bleu les manuscrits. On en a trouvé dans le tartre d'une femme enterrée à Dalheim vers 1000-1200 ; il venait sans doute des mines d'Afghanistan."),
     "source": "Max-Planck-Gesellschaft, 2019 (lapis-lazuli dans le tartre d'une femme de Dalheim)"},
    {"id": "clou-romain", "theme": "lucidite", "de": "richard", "nom": fr("Un clou romain"),
     "citation": fr("La « pointe de flèche » trouvée dans la colonne de Richard III était un clou, sans doute romain."),
     "notice": fr("Dans la colonne de Richard III, on a d'abord cru voir une pointe de flèche. C'était un clou, sans doute laissé par les Romains, sans rapport avec sa mort. Il vous le donne. Méfiez-vous des premières impressions."),
     "source": "Université de Leicester, « What the bones don't tell us »"},
    {"id": "brassard-cuir", "theme": "mecanique", "de": "archer-royal", "nom": fr("Un brassard d'archer"),
     "citation": fr("L'archer royal du Mary Rose portait un brassard de cuir aux emblèmes d'Henri VIII et de Catherine d'Aragon."),
     "notice": fr("Un brassard de cuir, qui protège l'avant-bras de la corde de l'arc. Celui de l'archer royal du Mary Rose portait les emblèmes d'Henri VIII et de Catherine d'Aragon."),
     "source": "Mary Rose Trust, « The Archer Royal »"},
    {"id": "laine-rouge", "theme": "empathie", "de": "gertrud", "nom": fr("Une pelote de laine rouge"),
     "citation": fr("Près du squelette G du Vasa, des restes d'un bonnet de laine, rouge selon sa reconstitution."),
     "notice": fr("De la laine rouge, comme le bonnet retrouvé près du squelette G du Vasa : des cheveux blonds étaient restés pris dans le tissu."),
     "source": "Vasa Museet, 2023 (l'ADN des passagers du Vasa)"},
    {"id": "baton-capitaine", "theme": "sagesse", "de": "capitaine", "nom": fr("Une pointe de bâton de capitaine"),
     "citation": fr("Un bâton de commandement posé sur le cercueil, signe de haut rang."),
     "notice": fr("La pointe de fer en croix d'un bâton de commandement, comme celui posé sur le cercueil qui pourrait être celui du capitaine Gosnold, à Jamestown, en 1607. Le bois, lui, a disparu."),
     "source": "Historic Jamestowne, « Leading Staff »"},
    {"id": "boite-conserve", "theme": "lucidite", "de": "torrington", "nom": fr("Une boîte de conserve"),
     "citation": fr("Owen Beattie pensait que le plomb trouvé dans les cheveux de Torrington venait des conserves de l'expédition."),
     "notice": fr("Une boîte de conserve, comme celles qu'emportait l'expédition Franklin. Owen Beattie pensait que le plomb de Torrington venait de là ; d'autres historiens jugent la question ouverte. Ne la mangez pas : gardez-la."),
     "source": "Wikipédia (en), « John Torrington »"},
    {"id": "bouton-53", "theme": "savoir", "de": "conscrit", "nom": fr("Un bouton du 53e"),
     "citation": fr("Dans la fosse de Vilnius, des boutons identiques à ceux du 53e régiment d'infanterie."),
     "notice": fr("Un bouton de veste du 53e régiment d'infanterie de la Grande Armée, comme ceux retrouvés dans la fosse des soldats morts à Vilnius en 1812. C'est grâce à ces boutons qu'on a su qui ils étaient."),
     "source": "Archaeology, 2002 (la fosse de Vilnius)"},
    {"id": "bonnet-tricote", "theme": "empathie", "de": "peterson", "nom": fr("Un bonnet tricoté"),
     "citation": fr("La femme du cercueil de fer du Queens portait une chemise de nuit, un bonnet tricoté et de grosses chaussettes."),
     "notice": fr("Un bonnet de laine tricoté, comme celui de la femme retrouvée en 2011 dans un cercueil de fer du Queens, à New York. Elle vous en a tricoté un. Elle a gardé le sien."),
     "source": "Live Science, 2018 (« Airtight Iron Coffin Found in Queens Held a Mysterious 19th-Century Mummy »)"},
    {"id": "fleur-sechee", "theme": "empathie", "de": "edith", "nom": fr("Une fleur séchée"),
     "citation": fr("Edith Howard Cook avait une croix de fleurs sur la poitrine."),
     "notice": fr("Une fleur séchée, prise à la croix de fleurs qu'on avait posée sur Edith Howard Cook en 1876. Elle vous la donne. Elle ne sait pas encore pourquoi on donne des fleurs. Elle a vu qu'on le faisait."),
     "source": "Fox 2 Detroit, 2017 (« Preserved child found in glass coffin under San Francisco home ID'd »)"},
    {"id": "piece-tordue", "theme": "mecanique", "de": "dixon", "nom": fr("Une pièce d'or tordue"),
     "citation": fr("Gravé au dos : « Shiloh, April 6th 1862, My life Preserver, G. E. D. »"),
     "notice": fr("Une pièce d'or de 20 dollars de 1860, tordue par la balle qu'elle a arrêtée à Shiloh. Le lieutenant Dixon l'a fait graver : « Shiloh, 6 avril 1862, ma bouée de sauvetage ». Il vous la prête. Il veut la récupérer avant de plonger."),
     "source": "Friends of the Hunley, « Hunley Captain George Dixon » ; Wikipédia (en), « George E. Dixon »"},
    {"id": "pinceau-radium", "theme": "lucidite", "de": "fryer", "nom": fr("Un pinceau de peintre de cadrans"),
     "citation": fr("« Lèvres, trempe, peins » : la consigne des peintres de cadrans de l'U.S. Radium Corporation."),
     "notice": fr("Un pinceau fin, comme ceux des peintres de cadrans au radium. On leur apprenait à en affiner la pointe avec les lèvres. Grace Fryer vous le donne, propre, avec une consigne : jamais à la bouche."),
     "source": "Wikipédia (en), « Radium Girls »"},
    {"id": "carte-soie", "theme": "empathie", "de": "clingan", "nom": fr("Une carte postale brodée de soie"),
     "citation": fr("Avant la bataille, Alex Clingan envoya à sa mère une carte postale de soie."),
     "notice": fr("Une carte postale brodée de soie, comme celle qu'Alex Clingan a envoyée à sa mère avant la bataille de Fromelles, en 1916. Elle est aujourd'hui au mémorial australien de la guerre. Celle-ci, il vous l'écrit à vous."),
     "source": "Australian War Memorial, « Private Alexander Clingan's return from Fromelles »"},
    {"id": "caractere-plomb", "theme": "savoir", "de": "goodwin", "nom": fr("Un caractère d'imprimerie"),
     "citation": fr("Frederick Goodwin, le père de Sidney, était imprimeur et compositeur."),
     "notice": fr("Une lettre en métal, de celles qu'on aligne à la main pour composer une page à imprimer. Le père de Sidney faisait ce métier. Sidney vous la tend. Il ne sait pas lire ; vous si, normalement."),
     "source": "Encyclopedia Titanica, « Sidney Leslie Goodwin »"},
    {"id": "altimetre", "theme": "mecanique", "de": "mallory", "nom": fr("Un altimètre brisé"),
     "citation": fr("Sur le corps de Mallory, un altimètre brisé : aucune aiguille pour dire s'il avait atteint le sommet."),
     "notice": fr("Un altimètre, l'instrument qui donne l'altitude d'après la pression de l'air. Celui de George Mallory a été retrouvé brisé en 1999. Il ne dit pas s'il est allé en haut de l'Everest. Mallory non plus."),
     "source": "PBS Nova, « Lost on Everest », dépêche du 5 mai 1999"},
]
PIXELS_F = RACINE / "outils" / "sprites" / "cadeaux_arrivants.json"


def main():
    pixels = json.loads(PIXELS_F.read_text(encoding="utf-8"))
    d = json.loads(ILE.read_text(encoding="utf-8"))
    d["arrivants"] = ARRIVANTS
    d["presentation_arrivants"] = PRESENTATION
    ILE.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    o = json.loads(OBJETS.read_text(encoding="utf-8"))
    ids = {c["id"] for c in CADEAUX}
    o = [x for x in o if x["id"] not in ids] + [
        {"id": c["id"], "nom": c["nom"], "annee": None, "notice": c["notice"], "source": c["source"],
         "condition": {"type": "survivant", "id": c["de"]}, "pixels": pixels[c["id"]],
         "citation": {"verbatim": False, "texte": c["citation"], "source": c["source"]}, "bonus": {"type": "faveur", "n": 5}, "theme": c["theme"]} for c in CADEAUX]
    OBJETS.write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(ARRIVANTS), "arrivants écrits dans", ILE.relative_to(RACINE))


if __name__ == "__main__":
    main()
