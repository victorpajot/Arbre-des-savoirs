#!/usr/bin/env python3
"""Les nouveaux habitants de l'île, présentés par Alyca comme les survivants (Victor, 2026-12-19).

Victor : « à chaque fois qu'on a de nouveaux habitants, peux-tu les présenter de la même façon, avec le groupe et
Alyca ? En adaptant leur look à la période. » Même principe que outils/survivants_ile.py : chaque arrivant est
inventé (surnom, rôle), mais calqué sur un vrai fossile ou une vraie sépulture de l'âge où il arrive, et sa fiche ne dit
que ce que les pages citées disent. Chacun offre un objet qui le définit la première fois qu'on ouvre sa fiche.

Lot 1 : le campement (Paléolithique supérieur, jusqu'à -9000) et le village (Mésolithique et Néolithique, jusqu'à
-3300, qui finit avec Ötzi, promis par Alyca dans la présentation des survivants). Lot 2 : la cité des scribes
(âge du bronze : Ur, Égypte, Amesbury, Egtved) et la cité des philosophes (Hallstatt, Altaï, Tollund, Herculanum).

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
