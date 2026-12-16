#!/usr/bin/env python3
"""Faune et flore de l'île, par époques (Victor, 2026-12-15/16).

Victor a choisi « la vraie histoire du lieu » : à l'âge des survivants et du campement (dernière glaciation), la mer est
basse et l'île n'est qu'une butte de la steppe froide, avec sa faune glaciaire ; la mer monte, l'île s'isole, la forêt
tempérée arrive ; puis viennent les espèces que les humains apportent. Chaque espèce est dans la chaîne alimentaire
(« Toutes dans la chaîne alimentaire ») et se découvre en deux temps : vue dans Explorer (silhouette), puis question
réussie dans sa fiche (en couleur).

Écrit `especes` dans packs/ile/donnees/ile.json. Rangs d'âge : 0 survivants, 1 campement, 2 village, 3 cité,
4 polis, 5 royaume, 6 découvertes, 7 machines, 8 atome, 9 réseaux, 10 demain.
- `de` : premier âge où l'espèce vit sur l'île ; `a` : âge où le climat la chasse (absent = elle reste, sauf si on
  l'épuise : disparue pour toujours) ; `introduit` : apportée par les humains.
- `mange` : ses proies ou ses plantes ; `mer` : nourrie par la mer elle-même (filtreurs, brouteurs d'algues).
- `max`, `debut`, `croit` : effectif plafond, de départ, croissance par jour (chiffres de jeu, de Claude).
- `viande` : se chasse dans Explorer ; `danger` : attaque l'explorateur.
- Chaque fiche porte sa `source` (la page lue) : texte, histoire et question sont vérifiés sur elle
  (outils/verifier_sources.py --inscrire "ile:<id>" URL "contrôle").

    python3 outils/especes_ile.py      # réécrit ile.json › especes
"""
import json
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
ILE = RACINE / "packs" / "ile" / "donnees" / "ile.json"
W = "https://fr.wikipedia.org/wiki/"


def q(texte, bonne, *leurres):
    return {"texte": {"fr": texte}, "bonne": {"fr": bonne}, "leurres": [{"fr": l} for l in leurres]}


def E(id, nom, latin, auteur, groupe, milieu, de, texte, histoire, question, source, a=None, mange=(), max=40, debut=None,
      croit=0.05, **plus):
    e = {"id": id, "nom": {"fr": nom}, "latin": latin, "auteur": auteur, "groupe": groupe, "milieu": milieu, "de": de}
    if a is not None:
        e["a"] = a
    e.update({"mange": list(mange), "max": max, "debut": max if debut is None else debut, "croit": croit})
    e.update(plus)
    hs = e.pop("histoire_source", None)
    e.update({"texte": {"fr": texte}, "histoire": {"fr": histoire, "source": W + hs} if hs else {"fr": histoire}, "question": question, "source": W + source})
    return e


ESPECES = [
    # ── La steppe froide : la dernière glaciation (survivants, campement). Le réchauffement les chasse au village.
    E("mammouth", "Mammouth laineux", "Mammuthus primigenius", "Blumenbach, 1799", "mammifere", "steppe", 0,
      "Il vivait dans les steppes d'Eurasie et d'Amérique du Nord. Il mangeait surtout de l'herbe et des carex, et un adulte de six tonnes devait avaler 180 kg de plantes par jour. Il a disparu du continent il y a 10 000 ans, sans doute à cause du réchauffement du climat qui a réduit son habitat, voire de la chasse.",
      "C'est Georges Cuvier qui l'a reconnu, en 1796, comme une espèce éteinte d'éléphant. Des populations isolées ont survécu sur l'île Wrangel jusqu'à il y a 4 000 ans, au temps de l'Égypte antique.",
      q("Qui a montré, en 1796, que le mammouth était une espèce éteinte d'éléphant ?", "Georges Cuvier", "Charles Darwin", "Carl von Linné", "Buffon"),
      "Mammouth_laineux", a=2, mange=["armoise", "dryade", "bouleau-nain", "fetuque"], max=12, croit=0.01, viande=60),
    E("rhinoceros", "Rhinocéros laineux", "Coelodonta antiquitatis", "Blumenbach, 1799", "mammifere", "steppe", 0,
      "Un grand rhinocéros à deux cornes, couvert d'une épaisse toison contre le froid. Herbivore, il tondait les herbes et les rameaux de saule et d'aulne ; sa corne lui servait aussi à écarter la neige. Il s'éteint il y a 10 000 ans.",
      "Ses fossiles, fréquents dans les carrières, ont impressionné leurs découvreurs et ont pu nourrir le mythe de la licorne : selon le baron d'Holbach dans l'Encyclopédie, un squelette trouvé au XVIIe siècle convainquit Leibniz que les licornes existaient.",
      q("Quel savant un squelette de rhinocéros laineux a-t-il convaincu de l'existence des licornes ?", "Leibniz", "Newton", "Descartes", "Galilée"),
      "Rhinocéros_laineux", a=2, mange=["fetuque", "armoise", "aulne"], max=10, croit=0.01, viande=50, danger=True),
    E("renne", "Renne", "Rangifer tarandus", "Linné, 1758", "mammifere", "steppe", 0,
      "Un cervidé des régions arctiques. Il se nourrit d'herbe, de buissons, d'écorces et de lichen, qu'il doit parfois chercher sous la neige. Il a disparu de nos régions lors du réchauffement de la fin du Paléolithique supérieur.",
      "Les chasseurs du Paléolithique supérieur en dépendaient tant que l'abbé Breuil, entre autres, a appelé cette période « l'âge du renne ».",
      q("Comment l'abbé Breuil a-t-il surnommé le Paléolithique supérieur ?", "L'âge du renne", "L'âge du mammouth", "L'âge de pierre polie", "L'âge du feu"),
      "Rangifer_tarandus", a=2, mange=["armoise", "bouleau-nain", "dryade", "fetuque"], max=30, croit=0.04, viande=25),
    E("bison-steppes", "Bison des steppes", "Bison priscus", "Bojanus, 1827", "mammifere", "steppe", 0,
      "Un grand bison à longues cornes, qui a vécu en Eurasie au Pléistocène. Il était une ressource importante pour les humains préhistoriques : il servait à se nourrir, à s'habiller et parfois à s'abriter. Une de ses sous-espèces était originaire de France et d'Europe.",
      "On le connaît par plusieurs « momies » naturelles et par les bisons peints dans les grottes, comme le bison polychrome d'Altamira. Son fossile le plus récent, trouvé près de Saint-Pétersbourg, date de -1100.",
      q("Le bison des steppes servait aux humains préhistoriques à se nourrir, à s'habiller et… ?", "Parfois à s'abriter", "À labourer", "À porter des fardeaux", "À tirer des traîneaux"),
      "Bison_des_steppes", a=2, mange=["fetuque", "armoise", "dryade"], max=24, croit=0.03, viande=40),
    E("lion-cavernes", "Lion des cavernes", "Panthera spelaea", "Goldfuss, 1810", "mammifere", "steppe", 0,
      "Un grand félin qui peuplait l'Eurasie durant la seconde moitié du Pléistocène. Carnivore comme le lion actuel, il mangeait aussi des charognes. Il a disparu il y a environ 11 000 ans, en même temps que ses proies de la steppe froide.",
      "Il a été décrit par Georg August Goldfuss en 1810.",
      q("Quand le lion des cavernes a-t-il disparu ?", "Il y a environ 11 000 ans", "Il y a environ 1 000 ans", "Il y a environ 100 000 ans", "Au Moyen Âge"),
      "Lion_des_cavernes_eurasiatique", a=2, mange=["renne", "bison-steppes", "cheval"], max=4, croit=0.01, danger=True),
    E("hyene-cavernes", "Hyène des cavernes", "Crocuta crocuta spelaea", "Goldfuss, 1823", "mammifere", "steppe", 0,
      "Une sous-espèce de la hyène tachetée, qui vivait en Eurasie. Elle rapportait dans ses tanières les os des herbivores. Ses populations déclinent il y a 20 000 ans, et elle disparaît il y a environ 11 000 ans.",
      "Elle a d'abord été décrite comme une espèce à part, à cause de ses pattes ; l'analyse génétique ne montre pourtant pas de différence notable avec la hyène tachetée.",
      q("Qu'a montré l'analyse génétique de la hyène des cavernes ?", "Pas de différence notable avec la hyène tachetée", "C'était un loup géant", "C'était un félin", "Elle descendait de l'ours"),
      "Hyène_des_cavernes", a=2, mange=["renne", "bison-steppes", "rhinoceros"], max=6, croit=0.02, danger=True),
    E("renard-polaire", "Renard polaire", "Vulpes lagopus", "Linné, 1758", "mammifere", "steppe", 0,
      "Un petit renard du cercle arctique, qui mange toutes sortes de petits animaux : lemmings, campagnols, lièvres, oiseaux, œufs, poissons et charognes.",
      "Le lemming est sa proie principale dans la toundra, au point qu'on le surnomme parfois « renard des lemmings ». Il entend un lemming creuser sous 10 à 13 cm de neige.",
      q("Quelle est la proie principale du renard polaire dans la toundra ?", "Le lemming", "Le renne", "Le saumon", "Le phoque"),
      "Renard_polaire", a=2, mange=["lemming", "lievre"], max=10, croit=0.04),
    E("lemming", "Lemming à collier", "Dicrostonyx", "Gloger, 1841", "mammifere", "steppe", 0,
      "Un petit rongeur des régions arctiques. Il vivait autrefois en France, au moins lors des périodes froides du Quaternaire : on a retrouvé ses ossements à Cambrai et dans une brèche calcaire à Maubeuge.",
      "Le genre Dicrostonyx a été nommé par Constantin Gloger en 1841. On appelle ces lemmings « à collier » pour les distinguer des lemmings à bande, du genre Lemmus.",
      q("Où a-t-on trouvé en France des ossements de lemming à collier ?", "À Cambrai et à Maubeuge", "À Marseille et à Nice", "En Corse", "Sur le mont Blanc"),
      "Dicrostonyx", a=2, mange=["dryade", "armoise", "bouleau-nain"], max=60, croit=0.12),

    # ── La forêt tempérée : la mer monte et isole l'île (dès le village).
    E("aurochs", "Aurochs", "Bos primigenius", "Bojanus, 1827", "mammifere", "prairie", 2,
      "L'ancêtre des bovins domestiques. Herbivore, il mangeait surtout des herbes et des graminées. Menacé par la chasse et les croisements avec le bétail, il ne vivait plus qu'en Europe de l'Est à partir du XIIIe siècle, avant de s'éteindre dans la première moitié du XVIIe siècle.",
      "Buffon, dans son Histoire naturelle (1763), l'appelle aurochs et le distingue du bison d'Europe, qu'il nomme « zoubre ». On le voit très souvent dans l'art des grottes du Paléolithique supérieur, notamment à Lascaux.",
      q("Quand l'aurochs sauvage s'est-il éteint ?", "Dans la première moitié du XVIIe siècle", "À la fin de la dernière glaciation", "Sous l'Empire romain", "Au XXe siècle"),
      "Aurochs", mange=["fetuque"], max=14, croit=0.02, viande=40),
    E("cerf", "Cerf élaphe", "Cervus elaphus", "Linné, 1758", "mammifere", "foret", 2,
      "Un grand cervidé des milieux tempérés. Herbivore, il broute surtout des plantes de lumière, et en forêt les bourgeons et jeunes pousses des arbres. En France, un mâle pèse en moyenne 150 kg.",
      "Son nom est un pléonasme : « élaphe » signifie déjà « cerf » en grec. Il a été décrit par Linné en 1758.",
      q("Que veut dire « élaphe » en grec ?", "Cerf", "Grand", "Forêt", "Cornu"),
      "Cerf_élaphe", mange=["fetuque", "chene", "ronce", "noisetier", "bruyere"], max=20, croit=0.03, viande=25),
    E("chevreuil", "Chevreuil", "Capreolus capreolus", "Linné, 1758", "mammifere", "foret", 2,
      "Un petit cervidé des forêts et des lisières. Il broute les feuilles des arbres (chêne, charme, érable…), des graminées, et en hiver les ronces, la callune et le lierre ; il mange aussi des glands et parfois des céréales.",
      "Avant l'accouplement, le mâle suit souvent la femelle sur un itinéraire circulaire qu'on appelle « rond de sorcière ».",
      q("Comment appelle-t-on le chemin circulaire que suit le chevreuil mâle avant l'accouplement ?", "Un rond de sorcière", "Une ronde de nuit", "Un cercle de fée", "Une valse"),
      "Chevreuil_d'Europe", mange=["chene", "ronce", "bruyere", "fetuque", "amidonnier"], max=30, croit=0.05, viande=10),
    E("sanglier", "Sanglier", "Sus scrofa", "Linné, 1758", "mammifere", "foret", 2,
      "Un omnivore des forêts. Ses principaux prédateurs sont le loup et l'homme. Il cause des dégâts dans les champs et les prairies, qu'il retourne profondément en fouillant le sol.",
      "Sa chasse était très valorisée dans l'Antiquité romaine et gauloise : on a retrouvé à Soulac-sur-Mer un sanglier-enseigne gaulois. On nomme sa tête « hure », son nez « boutoir » et sa couche « bauge ».",
      q("Comment s'appelle le nez du sanglier ?", "Le boutoir", "La hure", "La bauge", "Le groin de fer"),
      "Sanglier", mange=["chene", "noisetier", "amidonnier", "orge", "pomme-de-terre"], max=30, croit=0.06, viande=10,
      ravage="ferme"),
    E("loup", "Loup gris", "Canis lupus", "Linné, 1758", "mammifere", "foret", 0,
      "Un carnivore social et territorial, spécialisé dans la chasse en meute des grands ongulés. Une meute parcourt en moyenne 25 km par jour à la recherche de proies.",
      "Les travaux de l'historien Jean-Marc Moriceau recensent environ douze mille attaques de loups contre des humains en France ; les deux dernières victimes de loups enragés meurent en Dordogne en 1883.",
      q("Combien de kilomètres une meute de loups parcourt-elle en moyenne par jour ?", "25 km", "2 km", "100 km", "500 m"),
      "Canis_lupus", mange=["renne", "bison-steppes", "cerf", "chevreuil", "sanglier", "aurochs", "mouton", "lievre", "lapin"],
      max=8, croit=0.03, danger=True),
    E("ours", "Ours brun", "Ursus arctos", "Linné, 1758", "mammifere", "foret", 0,
      "Un grand omnivore opportuniste : il mange des plantes, des invertébrés, de petits rongeurs, du poisson, et peut chasser de plus grosses proies. Dans les forêts d'Europe, son régime est surtout végétal.",
      "Il apparaît dans la taxonomie moderne dès la dixième édition du Systema Naturae de Linné. Sa souche pyrénéenne indigène s'est éteinte au début du XXIe siècle.",
      q("Dans les forêts d'Europe, que mange surtout l'ours brun ?", "Des végétaux", "Du poisson", "Des cerfs", "Des insectes seulement"),
      "Ours_brun", mange=["ronce", "noisetier", "chene", "abeille", "cerf", "renne"], max=4, croit=0.01, danger=True),
    E("renard", "Renard roux", "Vulpes vulpes", "Linné, 1758", "mammifere", "buissons", 2,
      "Un carnivore au régime en fait omnivore : il se nourrit surtout de rongeurs et de lapins, mais aussi d'insectes, de poissons ou de fruits.",
      "Linné l'a décrit en 1758 sous le nom de Canis vulpes. Au Moyen Âge, on l'appelait goupil, du latin vulpes, qui est resté son nom scientifique.",
      q("Comment appelait-on le renard au Moyen Âge ?", "Goupil", "Ysengrin", "Matou", "Brocard"),
      "Renard_roux", mange=["lapin", "lievre", "ronce", "pingouin"], max=12, croit=0.04),
    E("lievre", "Lièvre d'Europe", "Lepus europaeus", "Pallas, 1778", "mammifere", "prairie", 2,
      "Un herbivore des prairies, qui mange surtout les parties vertes des plantes herbacées, des graminées en particulier, et l'hiver des brindilles, des bourgeons, de l'écorce et des céréales. Ses prédateurs sont les grands rapaces, les canidés et les félins.",
      "Il a été décrit pour la première fois en 1778 par le naturaliste Peter Simon Pallas.",
      q("Qui a décrit le lièvre d'Europe en 1778 ?", "Peter Simon Pallas", "Carl von Linné", "Georges Cuvier", "Jean-Baptiste de Lamarck"),
      "Lièvre_d'Europe", mange=["fetuque", "amidonnier", "orge"], max=40, croit=0.08, viande=3),
    E("castor", "Castor d'Europe", "Castor fiber", "Linné, 1758", "mammifere", "marais", 2,
      "Un grand rongeur. Il mange l'écorce, même sur une simple branchette, plus qu'aucun autre mammifère.",
      "On retrouve son nom dans des lieux d'Angleterre : Beverley, dans le Yorkshire, est « l'habitation des castors » (Beferlicc en 1025).",
      q("Que mange le castor sur une branche ?", "L'écorce", "Le bois du cœur", "Les feuilles seulement", "Les insectes"),
      "Castor_fiber", mange=["aulne", "noisetier"], max=10, croit=0.03),
    E("loutre", "Loutre d'Europe", "Lutra lutra", "Linné, 1758", "mammifere", "marais", 2,
      "Un carnivore aquatique de la famille des mustélidés. Ses crottes contiennent les restes de ses proies, souvent des écailles et des arêtes de poissons. Chassée pour sa fourrure, elle a fortement décliné jusqu'au XXe siècle, puis regagne du terrain.",
      "Elle marque son territoire de ses crottes, les épreintes (du vieux français « épreindre »), qui permettent d'étudier son régime et sa répartition.",
      q("Comment s'appellent les crottes de la loutre ?", "Les épreintes", "Les fientes", "Les laissées", "Les moquettes"),
      "Lutra_lutra", mange=["vieille", "daurade", "crabe"], max=8, croit=0.02),

    # ── La côte et la mer.
    E("pingouin", "Grand Pingouin", "Pinguinus impennis", "Linné, 1758", "oiseau", "estran", 2,
      "Un grand oiseau marin incapable de voler, mais très bon nageur, qui mangeait surtout des poissons et des crustacés. À partir du XVIe siècle, les Européens le capturent en masse pour la pêche et pour ses plumes.",
      "Le dernier Grand Pingouin connu a été tué à Eldey, en Islande, en 1844. La revue de la Société américaine d'ornithologie s'est longtemps appelée The Auk en son honneur.",
      q("Où et quand a été tué le dernier Grand Pingouin connu ?", "À Eldey, en Islande, en 1844", "Sur l'île de Sein, en 1910", "En Écosse, en 1700", "Au Groenland, en 1950"),
      "Grand_Pingouin", mange=["vieille"], max=40, croit=0.02, viande=5),
    E("phoque", "Phoque gris", "Halichoerus grypus", "Fabricius, 1791", "mammifere", "mer", 2,
      "Un mammifère marin généraliste, qui mange surtout des poissons osseux. Longtemps chassé pour sa fourrure et sa graisse, il a disparu de nombreuses régions ; en France, il en reste de petites colonies sur les côtes bretonnes, à Molène et aux Sept-Îles.",
      "Le genre Halichoerus a été nommé par le naturaliste suédois Sven Nilsson en 1820.",
      q("Où vivent les petites colonies de phoques gris en France ?", "À Molène et aux Sept-Îles", "En Camargue", "Dans le lac Léman", "En Corse"),
      "Phoque_gris", mange=["vieille", "daurade"], max=10, croit=0.02),
    E("dauphin", "Grand dauphin", "Tursiops truncatus", "Montagu, 1821", "mammifere", "mer", 2,
      "Il se nourrit surtout de poissons, qu'il saisit grâce à une centaine de petites dents pointues. Sur son front, une masse graisseuse, le melon, envoie des ultrasons qui lui permettent de repérer sa proie : c'est l'écholocalisation.",
      "Décrit par George Montagu en 1821, c'est le dauphin que le grand public connaît le mieux, surtout grâce à la série télévisée Flipper le dauphin.",
      q("Comment le grand dauphin repère-t-il ses proies ?", "Par écholocalisation", "À l'odorat", "Par le champ magnétique", "À la chaleur"),
      "Tursiops_truncatus", mange=["daurade", "vieille"], max=8, croit=0.01),
    E("daurade", "Daurade royale", "Sparus aurata", "Linné, 1758", "poisson", "mer", 2,
      "Un poisson surtout carnivore, qui mange des crustacés et des mollusques dont il broie les coquilles avec ses puissantes molaires. Il peut atteindre 70 cm pour 6 kg.",
      "En France, « daurade » écrit avec « au » désigne précisément Sparus aurata, la dorade royale. Linné l'a décrite en 1758.",
      q("Comment la daurade mange-t-elle les coquillages ?", "Elle broie les coquilles avec ses molaires", "Elle les avale entiers", "Elle les ouvre avec ses nageoires", "Elle ne mange que des algues"),
      "Sparus_aurata", mange=["crabe", "moule", "patelle", "huitre"], max=60, croit=0.06),
    E("vieille", "Vieille commune", "Labrus bergylta", "Ascanius, 1767", "poisson", "mer", 2,
      "Un poisson des fonds rocheux, plus actif à marée montante, qui chasse au ras du fond des oursins, des vers et des poissons. Elle est elle-même une proie des congres.",
      "Elle naît femelle et change de sexe entre 4 et 14 ans, comme beaucoup de labres. Elle a été décrite par Peder Ascanius en 1767.",
      q("Quelle est la particularité de la vieille commune ?", "Elle naît femelle et devient mâle", "Elle vit cent ans", "Elle respire l'air", "Elle brille dans le noir"),
      "Vieille_commune", mange=["crabe", "moule"], max=80, croit=0.07),
    E("requin-ha", "Requin-hâ", "Galeorhinus galeus", "Linné, 1758", "poisson", "mer", 2,
      "Un requin piscivore, qui mange aussi des calmars et choisit peu ses proies. Il se déplace de la surface jusqu'à 800 m de fond, voire 1 100 m.",
      "Il est pêché pour sa chair, ses ailerons et surtout son foie, riche en vitamine A.",
      q("Pourquoi pêche-t-on surtout le requin-hâ ?", "Pour son foie, riche en vitamine A", "Pour ses dents", "Pour sa peau", "Pour ses œufs"),
      "Galeorhinus_galeus", mange=["vieille", "daurade"], max=10, croit=0.02),
    E("moule", "Moule commune", "Mytilus edulis", "Linné, 1758", "coquillage", "estran", 2,
      "Un coquillage filtreur : il filtre l'eau de mer pour se nourrir, et peut accumuler les métaux lourds d'une eau polluée. C'est la principale moule vendue et mangée en Europe.",
      "Elle a été décrite par Linné en 1758.",
      q("Comment se nourrit la moule ?", "Elle filtre l'eau de mer", "Elle broute les algues", "Elle chasse des crevettes", "Elle se nourrit de sable"),
      "Moule_commune", mer=True, max=200, croit=0.08),
    E("patelle", "Patelle", "Patella vulgata", "Linné, 1758", "coquillage", "estran", 2,
      "Un coquillage des rochers de l'estran. Avec sa langue râpeuse, la radula, elle gratte la pellicule d'algues microscopiques qui couvre la roche.",
      "En Bretagne on l'appelle birinic, bernic ou brennig, d'où le français « bernique ».",
      q("D'où vient le mot « bernique » ?", "Du breton bernic ou brennig", "Du latin bernicula", "D'un savant nommé Bernic", "Du grec"),
      "Patella_vulgata", mer=True, max=200, croit=0.06),
    E("crabe", "Crabe vert", "Carcinus maenas", "Linné, 1758", "crustace", "estran", 2,
      "Un crabe de l'estran, vorace et batailleur, qu'on appelle aussi crabe enragé : il lâche difficilement sa proie, même hors de l'eau. Introduit en de nombreux points du globe, il y est devenu l'une des espèces invasives les plus redoutables.",
      "Son nom de « crabe enragé » vient du mâle, qui lève ses pinces ouvertes vers le haut pour se battre.",
      q("Pourquoi appelle-t-on aussi le crabe vert « crabe enragé » ?", "Il est batailleur et vorace", "Il transmet la rage", "Il est rouge de colère une fois cuit", "Il crie"),
      "Carcinus_maenas", mange=["moule", "patelle"], max=120, croit=0.08),
    E("huitre", "Huître plate", "Ostrea edulis", "Linné, 1758", "coquillage", "estran", 2,
      "Une huître plate. Comme la plupart des coquillages, elle passe d'abord par une vie de larve dans le plancton, puis se fixe pour sa vie d'adulte.",
      "Un parasite introduit, Marteilia refringens, a fait chuter de 75 % la production d'huîtres entre 1970 et 1977 : c'est la « maladie des abers ».",
      q("Quelle maladie a fait chuter la production d'huîtres plates dans les années 1970 ?", "La maladie des abers", "La maladie de la vache folle", "Le mildiou", "La graphiose"),
      "Ostrea_edulis", mer=True, max=150, croit=0.05),

    # ── Ce que les humains apportent.
    E("mouton", "Mouton", "Ovis aries", "Linné, 1758", "mammifere", "lande", 2,
      "Un herbivore ruminant, l'un des premiers animaux domestiqués, à partir de moutons sauvages du Moyen-Orient. On l'élève pour son lait, sa viande, sa peau et sa laine, la fibre animale la plus utilisée.",
      "Ses ancêtres sauvages venaient sans doute du sud-est de l'Anatolie ou du Zagros.",
      q("De quelle région viennent les moutons sauvages dont descend le mouton ?", "Du Moyen-Orient", "D'Écosse", "D'Australie", "Des Alpes"),
      "Mouton", introduit=True, mange=["fetuque", "bruyere", "ajonc"], max=40, croit=0.04, viande=8),
    E("boeuf", "Bœuf domestique", "Bos taurus", "Linné, 1758", "mammifere", "prairie", 2,
      "Le bovin domestique, descendant de l'aurochs. Il pèse en moyenne 750 kg.",
      "Il a été domestiqué il y a 10 000 ans au Moyen-Orient, puis son élevage s'est répandu sur toute la planète.",
      q("Où le bœuf a-t-il été domestiqué ?", "Au Moyen-Orient", "En Bretagne", "En Inde seulement", "En Égypte"),
      "Bos_taurus", introduit=True, mange=["fetuque", "ajonc"], max=20, croit=0.03, viande=30),
    E("lapin", "Lapin de garenne", "Oryctolagus cuniculus", "Linné, 1758", "mammifere", "dune", 5,
      "Un herbivore qui attaque volontiers les champs et les potagers. Il mange aussi ses propres crottes molles : il est cæcotrophe.",
      "Jusqu'au Moyen Âge, il était souvent élevé en semi-liberté dans de grands espaces clos, les garennes, d'où son nom. Introduit en Australie en 1859, il y est devenu envahissant.",
      q("D'où vient le nom du lapin « de garenne » ?", "Des enclos où on l'élevait au Moyen Âge", "D'un savant nommé Garenne", "D'une ville bretonne", "De son terrier en spirale"),
      "Oryctolagus_cuniculus", introduit=True, mange=["fetuque", "amidonnier", "orge", "pomme-de-terre"], max=80, croit=0.12,
      viande=2, ravage="ferme"),
    E("ragondin", "Ragondin", "Myocastor coypus", "Molina, 1782", "mammifere", "marais", 7,
      "Un gros rongeur semi-aquatique d'Amérique du Sud. Herbivore, il mange céréales, racines, herbes et glands, notamment du maïs et du blé.",
      "Il a été acclimaté en Europe au XIXe siècle pour sa fourrure bon marché ; échappé des élevages, il colonise fossés, canaux et marais.",
      q("Pourquoi le ragondin a-t-il été amené en Europe ?", "Pour sa fourrure", "Pour sa viande", "Pour nettoyer les canaux", "Comme animal de compagnie"),
      "Ragondin", introduit=True, mange=["roseau", "orge", "fetuque"], max=40, croit=0.08),
    E("abeille", "Abeille noire", "Apis mellifera mellifera", "Linné, 1758", "insecte", "lande", 2,
      "Une abeille couramment élevée en Europe pour son miel.",
      "Elle a une forte volonté de récolter le pollen et entoure bien son couvain de provisions pour l'hiver, mais produit parfois peu de miel. Une de ses races s'appelle l'abeille des landes.",
      q("Comment s'appelle une des races de l'abeille noire ?", "L'abeille des landes", "L'abeille des dunes", "L'abeille royale", "L'abeille bretonne"),
      "Apis_mellifera_mellifera", max=200, croit=0.06, pollinise=True),
    E("frelon", "Frelon asiatique", "Vespa velutina", "Lepeletier, 1836", "insecte", "foret", 9,
      "Un frelon d'Asie, introduit en France vers 2004 et désormais envahissant en Europe. Pour nourrir ses larves il capture des insectes, à 40 % des abeilles : un frelon peut en prendre 25 à 50 par jour.",
      "Il a été décrit par Amédée Lepeletier en 1836. Les adultes, eux, se nourrissent de fruits mûrs et de nectar.",
      q("Quelle part de ses proies le frelon asiatique prend-il chez les abeilles ?", "Environ 40 %", "Moins de 1 %", "100 %", "La moitié des oiseaux"),
      "Vespa_velutina", introduit=True, mange=["abeille"], max=30, croit=0.1),

    # ── Plantes de la steppe froide.
    E("armoise", "Armoise commune", "Artemisia vulgaris", "Linné, 1753", "herbe", "steppe", 0,
      "Une plante herbacée qu'on appelle aussi armoise vulgaire ou armoise citronnelle.",
      "Son genre doit son nom à Artémis, déesse de la chasse et des naissances ; les Gaulois, eux, la nommaient ponema.",
      q("De quelle déesse l'armoise tient-elle son nom ?", "Artémis", "Athéna", "Déméter", "Héra"),
      "Artemisia_vulgaris", max=400, croit=0.1),
    E("dryade", "Dryade à huit pétales", "Dryas octopetala", "Linné, 1753", "herbe", "steppe", 0,
      "Un sous-arbrisseau nain et rampant. Aujourd'hui, on la trouve dans les montagnes (Pyrénées, Alpes, Jura) et la toundra du Svalbard. Ses feuilles rappellent celles du chêne, « drus » en grec, d'où son nom.",
      "Le Dryas récent, dernier coup de froid de la glaciation (de 10 900 à 9 700 av. J.-C.), porte son nom : son pollen abonde dans les tourbières de cette époque.",
      q("D'où vient le nom de la dryade ?", "Ses feuilles rappellent celles du chêne, « drus » en grec", "D'une nymphe des rivières", "D'un savant nommé Dryas", "De sa fleur à huit pétales"),
      "Dryade_à_huit_pétales", a=2, max=300, histoire_source="Dryas_récent", croit=0.08),
    E("bouleau-nain", "Bouleau nain", "Betula nana", "Linné, 1753", "arbuste", "steppe", 0,
      "Un arbrisseau des régions arctiques : Scandinavie, Groenland, nord du Canada, Alaska, Sibérie.",
      "Il a été décrit par Linné en 1753.",
      q("Où pousse le bouleau nain aujourd'hui ?", "Dans les régions arctiques", "Dans les déserts", "Sous les tropiques", "En Méditerranée"),
      "Bouleau_nain", a=2, max=200, croit=0.04),

    # ── La forêt tempérée et la lande.
    E("pin-sylvestre", "Pin sylvestre", "Pinus sylvestris", "Linné, 1753", "arbre", "foret", 1,
      "Un pin d'Europe moyenne et septentrionale, d'Asie du Nord jusqu'en Sibérie.",
      "Son bois venu d'Europe du Nord ou de Russie se vend souvent sous le nom de « pin du Nord ».",
      q("Sous quel nom vend-on souvent le bois du pin sylvestre d'Europe du Nord ?", "Pin du Nord", "Pin d'Alep", "Pin des Landes", "Bois de rose"),
      "Pin_sylvestre", max=150, croit=0.02),
    E("noisetier", "Noisetier", "Corylus avellana", "Linné, 1753", "arbuste", "foret", 2,
      "Un arbuste spontané dans toute l'Europe jusqu'à l'Oural, des bois et des haies, qui donne la noisette. Ses étamines libèrent un pollen emporté par le vent.",
      "La Turquie est depuis longtemps le premier producteur de noisettes : 67 % de la production mondiale en 2017.",
      q("Quel pays produit le plus de noisettes au monde ?", "La Turquie", "La France", "La Chine", "Le Canada"),
      "Corylus_avellana", max=200, croit=0.04),
    E("chene", "Chêne pédonculé", "Quercus robur", "Linné, 1753", "arbre", "foret", 2,
      "Un arbre à feuilles caduques des régions tempérées d'Europe. Son fruit, le gland, est porté par un long pédoncule, d'où son nom.",
      "Il a été décrit par Linné en 1753.",
      q("D'où vient le nom du chêne pédonculé ?", "Son gland pend au bout d'un long pédoncule", "Ses feuilles n'ont pas de queue", "Il pousse les pieds dans l'eau", "D'un village nommé Pédoncule"),
      "Chêne_pédonculé", max=300, croit=0.015),
    E("orme", "Orme champêtre", "Ulmus minor", "Miller, 1768", "arbre", "foret", 2,
      "Un arbre qu'on appelle aussi ormeau ou petit orme. Les plus vieux ont été décimés par la graphiose, la maladie hollandaise de l'orme.",
      "Il a été décrit par Philip Miller en 1768.",
      q("Quelle maladie a décimé les vieux ormes ?", "La graphiose", "Le mildiou", "La rage", "La maladie des abers"),
      "Orme_champêtre", max=120, croit=0.02),
    E("tilleul", "Tilleul à petites feuilles", "Tilia cordata", "Miller, 1768", "arbre", "foret", 2,
      "Un arbre dont les fleurs s'ouvrent en juillet et sont pollinisées par les insectes. Ce sont surtout ses feuilles qu'on mange, en salade par exemple.",
      "Son nom vient du latin tilia, lui-même tiré du grec « tilos », la fibre : le liber du tilleul.",
      q("D'où vient le nom du tilleul ?", "Du grec « tilos », la fibre", "Du mot « tisane »", "D'un roi nommé Tillius", "Du celte « til », l'abeille"),
      "Tilleul_à_petites_feuilles", max=120, croit=0.02),
    E("aulne", "Aulne glutineux", "Alnus glutinosa", "Gaertner, 1790", "arbre", "marais", 1,
      "Un arbre qui pousse les racines dans l'eau. Pour trouver l'azote qui lui manque, il s'aide d'une bactérie installée sur ses racines, Frankia.",
      "Décrit d'abord par Linné, il a été placé dans le genre Alnus par Joseph Gärtner en 1790.",
      q("Qui aide l'aulne glutineux à capter l'azote ?", "Une bactérie, Frankia", "Les abeilles", "Le castor", "Un champignon des chênes"),
      "Alnus_glutinosa", max=120, croit=0.03),
    E("ajonc", "Ajonc d'Europe", "Ulex europaeus", "Linné, 1753", "arbuste", "lande", 2,
      "Un arbuste épineux à feuillage persistant, originaire d'Europe occidentale, qui forme des fourrés impénétrables. Introduit dans toutes les régions tempérées du monde pour les haies, il s'y est naturalisé.",
      "On lui connaît une foule de noms : grand ajonc, landier, genêt épineux, jonc marin, lande…",
      q("Comment pousse l'ajonc d'Europe ?", "En fourrés épineux impénétrables", "En grands arbres isolés", "Sous l'eau", "En tapis de mousse"),
      "Ulex_europaeus", max=250, croit=0.05),
    E("bruyere", "Bruyère cendrée", "Erica cinerea", "Linné, 1753", "arbuste", "lande", 2,
      "Une petite bruyère aux fleurs roses, de juillet à novembre, commune dans les landes avec la callune. Ses fleurs sont pollinisées par les insectes.",
      "Elle a été décrite par Linné en 1753.",
      q("Avec quelle plante la bruyère cendrée pousse-t-elle dans les landes ?", "La callune", "Le roseau", "La salicorne", "Le blé"),
      "Bruyère_cendrée", max=250, croit=0.05),
    E("ronce", "Ronce", "Rubus fruticosus", "Linné, 1753", "arbuste", "buissons", 1,
      "Un arbuste qui donne un fruit comestible, le mûron ou mûre.",
      "Son nom latin Rubus vient peut-être de « ruber », rouge, pour la couleur des fruits ou des feuilles à l'automne.",
      q("Quel fruit donne la ronce ?", "La mûre", "La prunelle", "La noisette", "La myrtille"),
      "Ronce_commune", max=300, croit=0.07),
    E("prunellier", "Prunellier", "Prunus spinosa", "Linné, 1753", "arbuste", "buissons", 2,
      "Un arbuste épineux qui drageonne beaucoup, idéal pour des haies infranchissables au bétail. Ses fleurs blanches apparaissent avant les feuilles ; ses fruits sont les prunelles.",
      "On l'appelle aussi épine noire, buisson noir ou épinette.",
      q("Qu'est-ce qui apparaît en premier sur le prunellier au printemps ?", "Les fleurs, avant les feuilles", "Les prunelles", "Les feuilles, avant les fleurs", "Les épines"),
      "Prunellier", max=200, croit=0.05),
    E("aubepine", "Aubépine monogyne", "Crataegus monogyna", "Jacquin, 1775", "arbuste", "buissons", 2,
      "Un arbuste des haies, des lisières et des forêts, qui fleurit d'avril à juin. Il sert d'abri et de garde-manger à la faune sauvage.",
      "Elle a été décrite par le botaniste Nikolaus Joseph von Jacquin en 1775.",
      q("Quand fleurit l'aubépine monogyne ?", "D'avril à juin", "En plein hiver", "En septembre", "Toute l'année"),
      "Crataegus_monogyna", max=200, croit=0.04),
    E("fougere", "Fougère aigle", "Pteridium aquilinum", "Kuhn, 1879", "herbe", "lande", 1,
      "Une grande fougère très commune, voire envahissante, présente partout dans le monde. Son rhizome profond lui permet de conquérir les terrains dégagés. Toxique, elle a pourtant longtemps servi d'aliment et de remède.",
      "Décrite d'abord par Linné, elle a été placée dans le genre Pteridium par Maximilian Kuhn en 1879.",
      q("Comment la fougère aigle envahit-elle les terrains dégagés ?", "Par son rhizome profond", "Par ses graines volantes", "Grâce aux oiseaux", "Grâce au feu"),
      "Pteridium_aquilinum", max=300, croit=0.06),
    E("fetuque", "Fétuque rouge", "Festuca rubra", "Linné, 1753", "herbe", "prairie", 0,
      "Une graminée qui occupe une grande variété de milieux, des bords de mer (dunes, prés salés, falaises) jusqu'aux pelouses de montagne.",
      "Elle a été décrite par Linné en 1753.",
      q("Dans quels milieux pousse la fétuque rouge ?", "Des dunes aux pelouses de montagne", "Seulement en forêt", "Seulement dans l'eau douce", "Seulement dans les champs"),
      "Festuca_rubra", max=500, croit=0.12),

    # ── Marais, dunes, estran.
    E("roseau", "Roseau commun", "Phragmites australis", "Trinius, 1841", "herbe", "marais", 1,
      "Une graminée de 3 à 5 m de haut, qui prospère dans les sols gorgés d'eau : bords des cours d'eau, marais, fossés.",
      "On s'en sert toujours pour les murs et les toits des maisons, comme les mudhifs des Arabes des marais en Mésopotamie, et comme litière pour le bétail.",
      q("Quelle hauteur peut atteindre le roseau commun ?", "3 à 5 m", "30 cm", "10 à 15 m", "1 m au plus"),
      "Roseau_commun", max=300, croit=0.06),
    E("salicorne", "Salicorne d'Europe", "Salicornia europaea", "Linné, 1753", "herbe", "marais", 2,
      "Une plante herbacée annuelle et comestible.",
      "On en tirait autrefois une potasse caustique très alcaline : le mot vient de l'arabe al-qalyah, « cendre de salicorne ».",
      q("Que signifie le mot arabe al-qalyah, qui a donné son nom à la potasse tirée de la salicorne ?", "Cendre de salicorne", "Eau de mer", "Sel brûlé", "Pierre blanche"),
      "Salicorne_d'Europe", max=200, croit=0.08),
    E("oyat", "Oyat", "Ammophila arenaria", "Link, 1827", "herbe", "dune", 2,
      "Une graminée des sables aux racines très profondes, pionnière des dunes instables des côtes atlantiques : elle joue un grand rôle dans la formation et la fixation des dunes.",
      "On l'appelle aussi gourbet. Décrite d'abord par Linné, elle a été placée dans le genre Ammophila par Heinrich Link en 1827.",
      q("Quel rôle joue l'oyat sur la côte ?", "Il fixe les dunes", "Il nourrit les huîtres", "Il filtre la mer", "Il fait reculer la mer"),
      "Oyat", max=200, croit=0.05),
    E("zostere", "Zostère marine", "Zostera marina", "Linné, 1753", "herbe", "mer", 2,
      "Une plante qui vit sous la mer et forme des herbiers. Elle a failli disparaître de l'Atlantique dans les années 1930.",
      "Dans les années 1920-1930, ses herbiers ont été dévastés par une maladie (« wasting disease » en anglais).",
      q("Quand la zostère marine a-t-elle failli disparaître de l'Atlantique ?", "Dans les années 1930", "Au Moyen Âge", "Pendant la glaciation", "En 2010"),
      "Zostère_marine", max=300, croit=0.05),
    E("laminaire", "Laminaire digitée", "Laminaria digitata", "Lamouroux, 1813", "algue", "mer", 2,
      "Une grande algue brune, qu'on appelle aussi goémon de coupe ou, en Bretagne, tali.",
      "Comme d'autres algues brunes, on la récolte pour en extraire des alginates, de l'iode, de la soude ou de la potasse.",
      q("Que tire-t-on, entre autres, de la laminaire digitée ?", "De l'iode", "Du sucre", "Du charbon", "Du fer"),
      "Laminaria_digitata", max=400, croit=0.08),
    E("fucus", "Fucus vésiculeux", "Fucus vesiculosus", "Linné, 1753", "algue", "estran", 2,
      "Une algue brune de l'estran, qu'on appelle aussi varech vésiculeux. Elle porte de petites vésicules remplies de gaz.",
      "Linné l'a décrite en 1753.",
      q("Que contiennent les vésicules du fucus vésiculeux ?", "Du gaz", "Des graines", "Du venin", "De l'eau douce"),
      "Fucus_vésiculeux", max=400, croit=0.08),

    # ── Champs.
    E("amidonnier", "Blé amidonnier", "Triticum turgidum subsp. dicoccum", "Schrank", "culture", "champs", 2,
      "Avec l'engrain, c'est la plus ancienne céréale domestiquée par l'homme, vers -7500, au Proche-Orient.",
      "Les ressemblances génétiques montrent qu'il descend de l'amidonnier sauvage.",
      q("Où et quand l'amidonnier a-t-il été domestiqué ?", "Au Proche-Orient, vers -7500", "En Gaule, vers 500", "En Chine, vers 1000", "En Amérique, vers 1500"),
      "Amidonnier", introduit=True, max=200, croit=0.1),
    E("orge", "Orge", "Hordeum vulgare", "Linné, 1753", "culture", "champs", 2,
      "Une céréale qui fut la principale de l'agriculture mésopotamienne puis grecque, mangée en bière, en galette ou en bouillie.",
      "Une tablette cunéiforme de Girsu, vers 2350 av. J.-C., compte les rations mensuelles d'orge distribuées aux gens.",
      q("Sous quelle forme mangeait-on l'orge en Mésopotamie et en Grèce ?", "En bière, galette ou bouillie", "En pain blanc seulement", "En pâtes", "Crue"),
      "Orge_commune", introduit=True, max=200, croit=0.1),
    E("sarrasin", "Sarrasin", "Fagopyrum esculentum", "Moench, 1794", "culture", "champs", 5,
      "Appelé blé noir, ce n'est pas un blé, ni même une graminée. Il était très cultivé sur les sols pauvres et acides, en France notamment en Auvergne, en Bretagne et dans le Limousin.",
      "Au Moyen Âge, tout ce qui vient d'Orient est dit « sarrasin » : le nom vient de là, et peut-être aussi de sa couleur brune.",
      q("Le sarrasin, ou blé noir, est-il un blé ?", "Non, ce n'est même pas une graminée", "Oui, une sorte d'orge", "Oui, du blé brûlé", "Oui, un blé d'Orient"),
      "Sarrasin_commun", introduit=True, max=200, croit=0.1),
    E("pomme-de-terre", "Pomme de terre", "Solanum tuberosum", "Linné, 1753", "culture", "champs", 7,
      "Son histoire commence chez les Amérindiens de l'actuel Pérou. Il y a 8 000 ans, sur l'Altiplano andin, autour du lac Titicaca, sa domestication aboutit à une vraie culture.",
      "En 1757, en pleine disette, Louis-René Caradeuc de La Chalotais la cultive en Bretagne, dans la région de Rennes.",
      q("Qui cultive la pomme de terre près de Rennes en 1757 ?", "Louis-René Caradeuc de La Chalotais", "Antoine Parmentier", "Louis XVI", "Jacques Cartier"),
      "Histoire_de_la_pomme_de_terre", introduit=True, max=200, croit=0.1),

    # ── Plantes venues d'ailleurs.
    E("baccharis", "Baccharis", "Baccharis halimifolia", "Linné, 1753", "arbuste", "marais", 6,
      "Un arbuste de la côte est de l'Amérique du Nord, introduit en Europe comme plante d'ornement.",
      "En France, il est introduit exprès vers 1683 pour ses qualités ornementales : vigueur, croissance rapide, résistance.",
      q("Vers quelle année le baccharis a-t-il été introduit en France ?", "Vers 1683", "Vers 1950", "Au temps des Gaulois", "En 2004"),
      "Baccharis_halimifolia", introduit=True, max=150, croit=0.06),
    E("pin-maritime", "Pin maritime", "Pinus pinaster", "Aiton, 1789", "arbre", "dune", 7,
      "Un pin qu'on appelle aussi pin des Landes. Dans les landes de Gascogne, on l'a planté pour assainir les sols marécageux, retenir les dunes et donner un revenu aux habitants.",
      "Le poète Ausone, au IVe siècle, parle déjà de la récolte de sa résine, le gemmage, en Aquitaine.",
      q("Pourquoi a-t-on planté le pin maritime dans les Landes ?", "Pour assainir les sols et retenir les dunes", "Pour faire de l'ombre aux vaches", "Pour les pommes de pin", "Pour attirer la pluie"),
      "Pinus_pinaster", introduit=True, max=200, croit=0.03),
    E("chene-vert", "Chêne vert", "Quercus ilex", "Linné, 1753", "arbre", "dune", 7,
      "On l'appelle aussi yeuse. Son feuillage est persistant : il reste vert en hiver. Ses feuilles, entières, dentées ou épineuses, ressemblent parfois à celles du houx, d'où son autre nom de faux houx. Sur les dunes de Vendée, de Charente-Maritime et des îles de Noirmoutier, d'Yeu, de Ré et d'Oléron, il pousse sous les pins maritimes avec l'arbousier.",
      "Décrit par Linné en 1753. On l'a utilisé pour stabiliser les dunes du littoral du golfe de Gascogne. Le mot yeuse vient de l'occitan euse, lui-même tiré du latin ilex.",
      q("Pourquoi l'appelle-t-on chêne vert ?", "Son feuillage reste vert en hiver", "Ses glands sont verts", "Son bois est vert", "Il pousse dans les prés"),
      "Chêne_vert", max=200, croit=0.015),
]


def main():
    d = json.loads(ILE.read_text(encoding="utf-8"))
    ids = {e["id"] for e in ESPECES}
    assert len(ids) == len(ESPECES), "id en double"
    for e in ESPECES:
        for m in e["mange"]:
            assert m in ids or m == "cheval", (e["id"], m)
        e["mange"] = [m for m in e["mange"] if m in ids]
    d["especes"] = ESPECES
    ILE.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(ESPECES), "espèces :", sum(1 for e in ESPECES if e["groupe"] not in ("herbe", "arbre", "arbuste", "algue", "culture")), "animaux")


if __name__ == "__main__":
    main()
