# Les planches botaniques des plantes de l'île (Victor, 2026-12-16), d'après les planches de Thomé, Lindman et de la
# Flora Batava reproduites sur les pages Wikipédia de chaque espèce.
import math
from planche import Planche

VERT = (84, 132, 70)


def fougere():   # Pteridium aquilinum (Lindman) : un long pétiole brun clair, une fronde triangulaire deux fois pennée
    p = Planche()
    p.trait([(66, 154), (72, 156), (58, 157)], (120, 88, 60), 2)                          # le rhizome
    tige = p.tige((66, 154), (64, 120), (60, 92), (186, 160, 96), 2)
    rachis = p.courbe((60, 92), (52, 50), (70, 10), 40)
    p.trait(rachis, (160, 170, 84), 1)
    for k in range(2, 13):                                                                # pennes, décroissantes vers la pointe
        t = k / 13; i = round(t * 40); x, y = rachis[i]; x2, y2 = rachis[min(40, i + 1)]
        ang = math.atan2(y2 - y, x2 - x); L = 40 * (1 - t) ** 1.1 + 3
        for sg in (1, -1):
            a = ang + sg * 1.35
            p.feuille((x, y), a, L, max(2, L * 0.16), (112, 160, 66) if sg > 0 else (98, 146, 58), 'lanceolee', lobes=max(2, int(L / 3)), nervures=0)
    p.trait(rachis, (160, 170, 84), 1)
    return p.image()


def ronce():     # Rubus fruticosus (Flora Batava) : tige épineuse, feuilles à 3-5 folioles dentées, fleurs, mûres
    p = Planche()
    tige = p.tige((50, 156), (52, 100), (60, 30), (122, 150, 92), 2, epines=(150, 60, 70))
    p.tige((51, 112), (44, 114), (38, 117), (122, 150, 92), 1)
    p.foliole_composee((38, 117), 2.9, 24, 7, (60, 112, 62), n=5)
    p.tige((53, 84), (64, 84), (72, 90), (122, 150, 92), 1)
    p.foliole_composee((72, 90), 0.35, 28, 7, (50, 100, 56), n=3)
    p.foliole_composee((57, 58), 3.4, 24, 6, (66, 118, 66), n=3)
    p.tige((60, 40), (68, 32), (76, 24), (122, 150, 92), 1)
    for x, y, r in ((60, 22, 7), (76, 20, 6), (70, 32, 6)): p.fleur(x, y, r, 5, (250, 246, 242), (150, 170, 80), etamines=(200, 80, 110))
    p.tige((92, 152), (94, 136), (96, 122), (110, 140, 80), 1)                         # le détail des fruits
    for x, y, r, c in ((96, 120, 5, (60, 30, 58)), (88, 128, 4.5, (70, 32, 64)), (104, 128, 4.5, (176, 44, 60)), (97, 136, 4, (60, 30, 58))):
        p.mure(x, y, r, c)
    p.fleur(100, 60, 9, 5, (250, 246, 242), (150, 170, 80), etamines=(200, 80, 110), angle=0)  # une fleur ouverte, à part
    return p.image()


def chene():     # Quercus robur (Thomé) : rameau, feuilles lobées à oreillettes presque sans pétiole, glands sur long pédoncule
    p = Planche()
    p.tige((40, 152), (50, 100), (70, 40), (120, 96, 70), 2)
    for (x, y), a, L in (((46, 122), 3.5, 36), ((49, 104), 0.05, 38), ((54, 86), 3.25, 34), ((58, 72), 0.25, 34), ((63, 58), 3.8, 30), ((68, 46), 5.7, 28), ((70, 42), 4.6, 24)):
        p.feuille((x, y), a, L, 10, (78, 120, 54), 'obovale', lobes=4, nervures=4, petiole=1)
    p.tige((52, 96), (70, 108), (84, 120), (110, 120, 70), 1)                            # le long pédoncule des glands
    for x, y in ((84, 121), (92, 124)):
        p.rond(x, y + 9, 3.6, (182, 140, 70), (120, 90, 50))                              # le gland
        p.d.point((x - 1, y + 7), fill=(214, 182, 120)); p.d.point((x, y + 13), fill=(110, 80, 44))
        p.d.chord((x - 5, y + 1, x + 5, y + 10), 180, 360, fill=(132, 120, 82), outline=(92, 82, 56))   # la cupule écailleuse
        for dx in (-3, -1, 1, 3): p.d.point((x + dx, y + 4), fill=(100, 90, 62))
    return p.image()



BOIS = (120, 96, 70)


def rameau_feuilles(p, tige, places, L, W, c, forme='ovale', **kw):
    """Des feuilles alternes le long d'une tige (liste de points), une à gauche, une à droite."""
    for k, (i, sg) in enumerate(places):
        x, y = tige[i]; x2, y2 = tige[min(len(tige) - 1, i + 1)]; a = math.atan2(y2 - y, x2 - x) + sg * 1.05
        p.feuille((x, y), a, L * (0.85 + 0.15 * ((k * 7) % 3) / 2), W, c, forme, **kw)


def orme():      # Ulmus minor (Thomé) : feuilles ovales doublement dentées, base inégale ; samares rondes ailées
    p = Planche()
    t = p.tige((30, 150), (50, 90), (84, 30), BOIS, 2)
    rameau_feuilles(p, t, [(4, 1), (8, -1), (12, 1), (16, -1), (19, 1), (22, -1)], 30, 9, (72, 122, 58), 'ovale', dents=1, nervures=8, petiole=2)
    for x, y in ((92, 110), (100, 120), (88, 124), (98, 106)):                         # samares : graine au centre d'une aile
        p.rond(x, y, 5, (206, 204, 150), (150, 146, 100)); p.rond(x, y, 1.5, (150, 120, 80)); p.d.point((x, y - 5), fill=(120, 110, 80))
    return p.image()


def tilleul():   # Tilia cordata (Köhler) : feuilles en cœur à pointe, bractée en languette portant des fleurs jaunâtres
    p = Planche()
    t = p.tige((34, 150), (46, 96), (80, 34), BOIS, 2)
    rameau_feuilles(p, t, [(6, 1), (11, -1), (16, 1), (21, -1)], 34, 14, (82, 138, 60), 'cordee', dents=1, nervures=6, petiole=6)
    p.feuille((76, 84), -1.2, 30, 4, (206, 210, 150), 'lanceolee', nervures=0)        # la bractée
    p.trait([(80, 70), (88, 56), (92, 50)], (150, 150, 90))
    for x, y in ((92, 48), (88, 52), (96, 52), (92, 56), (86, 58)): p.fleur(x, y, 3, 5, (236, 224, 150), (200, 170, 70))
    for x, y in ((100, 120), (106, 126), (96, 128)): p.rond(x, y, 3, (170, 150, 100), (120, 100, 70))   # les petits fruits ronds
    p.trait([(103, 110), (100, 117)], (150, 150, 90)); p.trait([(103, 110), (106, 123)], (150, 150, 90)); p.trait([(103, 110), (96, 125)], (150, 150, 90))
    p.feuille((104, 108), -1.7, 22, 3, (206, 210, 150), 'lanceolee', nervures=0)
    return p.image()


def aulne():     # Alnus glutinosa (Lindman) : feuilles rondes à sommet échancré, chatons mâles pendants, petits cônes ligneux
    p = Planche()
    t = p.tige((28, 150), (48, 90), (80, 36), BOIS, 2)
    rameau_feuilles(p, t, [(5, 1), (10, -1), (15, 1), (20, -1)], 26, 13, (64, 114, 58), 'obovale', dents=1, nervures=6, petiole=5)
    for k in range(3): p.chaton(80 + k * 6, 34, 1.4 - k * 0.1, 20, (176, 120, 70))
    for x, y in ((96, 108), (104, 112), (100, 122)): p.cone(x, y, 3, 4.5, (96, 66, 48))
    p.trait([(100, 98), (96, 104)], BOIS); p.trait([(100, 98), (104, 108)], BOIS); p.trait([(100, 98), (100, 118)], BOIS)
    return p.image()


def noisetier():  # Corylus avellana (Thomé) : feuilles rondes doublement dentées en cœur, chatons jaunes, noisettes dans leur involucre
    p = Planche()
    t = p.tige((30, 152), (40, 100), (76, 40), BOIS, 2)
    rameau_feuilles(p, t, [(6, 1), (11, -1), (16, 1), (21, -1)], 32, 14, (86, 140, 62), 'cordee', dents=1, nervures=6, petiole=4)
    for k in range(3): p.chaton(76 + k * 5, 40, 1.5 + k * 0.1, 24, (224, 196, 92))
    for x, y in ((96, 124), (104, 128)):
        p.rond(x, y, 4.5, (176, 120, 66), (110, 72, 40)); p.d.point((x - 2, y - 2), fill=(214, 170, 110))
        p.poly([(x - 6, y - 2), (x - 2, y - 9), (x + 2, y - 8), (x + 6, y - 2), (x, y - 4)], (132, 168, 80), (84, 112, 50))   # l'involucre frangé
    return p.image()


def pin_sylvestre():  # Pinus sylvestris (Lindman) : aiguilles courtes par deux, bleutées, cône brun gris pointu, écorce orangée en haut
    p = Planche()
    t = p.tige((40, 152), (50, 100), (70, 30), (190, 120, 74), 3)
    for i in range(2, 30, 1):
        x, y = t[min(24, i % 25)]; 
    for k, (x, y) in enumerate(t[4:24]):
        for sg in (1, -1): p.aiguilles(x, y, -1.57 + sg * (0.7 + 0.2 * (k % 3)), 12, (78, 116, 96) if sg > 0 else (62, 98, 84))
    for x, y in ((92, 112), (100, 124)): p.cone(x, y, 4, 7, (128, 104, 84))
    p.trait([(84, 100), (92, 106)], BOIS)
    return p.image()


def pin_maritime():   # Pinus pinaster : longues aiguilles raides par deux, gros cône luisant brun rouge
    p = Planche()
    t = p.tige((36, 152), (48, 100), (64, 34), (120, 72, 54), 3)
    for k, (x, y) in enumerate(t[3:24]):
        for sg in (1, -1): p.aiguilles(x, y, -1.57 + sg * (0.55 + 0.25 * (k % 3)), 22, (66, 106, 70) if sg > 0 else (52, 88, 60))
    p.cone(96, 118, 8, 15, (150, 92, 58))
    return p.image()


def ajonc():     # Ulex europaeus (Thomé) : rameaux couverts d'épines vertes, fleurs jaunes en forme de pois
    p = Planche()
    t = p.tige((50, 154), (52, 100), (60, 24), (70, 110, 60), 2)
    br = [p.tige(t[i], (t[i][0] + sg * 14, t[i][1] - 10), (t[i][0] + sg * 24, t[i][1] - 30), (70, 110, 60), 1) for i, sg in ((6, 1), (11, -1), (16, 1), (20, -1))]
    for tt in [t] + br:
        for k, (x, y) in enumerate(tt[1::2]):
            for sg in (1, -1): p.trait([(x, y), (x + sg * 5, y - 3 - (k % 2) * 2)], (58, 96, 50))
    for tt in br + [t[14:]]:
        for x, y in tt[4::5]: p.pois(x + 3, y - 1, 3.2, (246, 204, 40))
    return p.image()


def aubepine():  # Crataegus monogyna (Thomé) : feuilles profondément lobées, bouquets de fleurs blanches, cenelles rouges
    p = Planche()
    t = p.tige((34, 152), (50, 100), (70, 34), BOIS, 2)
    rameau_feuilles(p, t, [(6, 1), (11, -1), (16, 1), (21, -1)], 22, 11, (74, 124, 58), 'obovale', lobes=2, nervures=3, petiole=4)
    for x, y in ((66, 30), (72, 24), (78, 30), (70, 36), (62, 24), (76, 18)): p.fleur(x, y, 4, 5, (250, 246, 240), (210, 180, 110), etamines=(170, 60, 90))
    for x, y in ((96, 118), (102, 124), (92, 126), (100, 132)): p.rond(x, y, 3, (196, 40, 44), (130, 24, 30)); p.d.point((x - 1, y - 1), fill=(240, 120, 110))
    p.trait([(98, 106), (96, 115)], BOIS); p.trait([(98, 106), (102, 121)], BOIS); p.trait([(98, 106), (92, 123)], BOIS)
    return p.image()


def prunellier():  # Prunus spinosa (Thomé) : rameau noir épineux, petites feuilles ovales dentées, fleurs blanches, prunelles bleu noir pruinées
    p = Planche()
    t = p.tige((40, 152), (44, 100), (64, 28), (60, 48, 46), 2)
    for i in (5, 10, 15, 20): x, y = t[i]; p.trait([(x, y), (x + (6 if i % 10 else -6), y - 6)], (60, 48, 46))
    rameau_feuilles(p, t, [(7, 1), (12, -1), (17, 1)], 18, 6, (82, 120, 62), 'obovale', dents=1, nervures=4, petiole=2)
    for x, y in ((62, 26), (68, 32), (56, 34), (64, 40)): p.fleur(x, y, 4, 5, (250, 248, 244), (220, 200, 120), etamines=(200, 170, 80))
    for x, y in ((96, 118), (104, 122), (98, 128)): p.rond(x, y, 4, (70, 80, 130), (40, 44, 80)); p.d.point((x - 1, y - 2), fill=(150, 160, 200))
    return p.image()


def bruyere():   # Erica cinerea (Thomé) : tiges fines aux petites feuilles en aiguilles, grappes de clochettes rose pourpre
    p = Planche()
    for x0, x1, top in ((44, 40, 30), (56, 60, 22), (70, 78, 36)):
        t = p.tige((56, 154), (x0, 100), (x1, top), (110, 80, 60), 1)
        for x, y in t[8::2]: p.trait([(x, y), (x - 3, y - 2)], (70, 100, 60)); p.trait([(x, y), (x + 3, y - 2)], (70, 100, 60))
        for k, (x, y) in enumerate(t[-8:]): p.clochette(x + (3 if k % 2 else -3), y, 2.2, (200, 92, 150))
    return p.image()


def callune():   # Calluna vulgaris (Thomé) : rameaux dressés couverts de minuscules feuilles en écailles, longs épis de
    # petites fleurs mauves à quatre pétales
    p = Planche()
    for x0, x1, top in ((40, 26, 40), (48, 40, 24), (56, 58, 16), (64, 74, 26), (72, 92, 42)):
        t = p.tige((56, 154), (x0, 106), (x1, top), (112, 78, 60), 2)
        for x, y in t[4:-10]:
            for d in (-3, 3): p.trait([(x, y), (x + d, y - 2)], (60, 96, 54), 2)
        for k, (x, y) in enumerate(t[-10:]): p.rond(x + (3 if k % 2 else -3), y, 2.2, (186, 132, 204), (140, 90, 160))
    return p.image()


def armoise():   # Artemisia vulgaris (Thomé) : tige dressée rougeâtre, feuilles profondément découpées vert sombre dessus
    # et blanches dessous, longue panicule de petits capitules jaunâtres
    p = Planche()
    t = p.tige((58, 154), (56, 100), (60, 16), (130, 80, 76), 2)
    for k, i in enumerate((5, 9, 13, 17)):
        x, y = t[i]; sg = 1 if k % 2 else -1
        p.feuille((x, y), -1.57 + sg * 1.2, 30 - k * 4, 8 - k, (84, 124, 72), 'ovale', lobes=5, nervures=4, petiole=3, recto=k % 2 == 0)
    for i in range(18, 25):
        x, y = t[i]
        for sg in (1, -1):
            b = [(x, y), (x + sg * 10, y - 6)]; p.trait(b, (130, 80, 76))
            for j in range(1, 4): p.rond(x + sg * (j * 3 + 1), y - j * 2 + 1, 1.3, (200, 178, 112), (150, 120, 80))
    return p.image()


def dryade():    # Dryas octopetala : feuilles oblongues crénelées blanches dessous, grande fleur blanche à 8 pétales, fruit plumeux
    p = Planche()
    for a, L in ((3.4, 26), (3.9, 24), (5.6, 24), (6.0, 26), (4.6, 18)):
        p.feuille((60, 140), a, L, 5, (60, 104, 58), 'lanceolee', lobes=6, nervures=5, petiole=6, recto=a < 5)
    p.tige((60, 140), (58, 90), (56, 46), (110, 90, 70), 1)
    p.fleur(56, 40, 13, 8, (250, 250, 244), (232, 196, 56), angle=0.2)
    p.tige((60, 140), (86, 110), (96, 80), (110, 90, 70), 1)
    for k in range(9):                                                                   # le fruit : des aigrettes plumeuses torsadées
        a = -1.57 + (k - 4) * 0.22; p.trait(p.courbe((96, 80), (96 + math.cos(a) * 8 + 3, 80 + math.sin(a) * 8), (96 + math.cos(a) * 16, 80 + math.sin(a) * 16), 8), (226, 220, 210))
    return p.image()


def bouleau_nain():  # Betula nana (Lindman) : tiges brunes, petites feuilles rondes crénelées, chatons dressés
    p = Planche()
    t = p.tige((30, 150), (40, 90), (84, 40), (110, 60, 50), 2)
    b = p.tige(t[10], (74, 96), (96, 90), (110, 60, 50), 1)
    for tt in (t, b):
        for k, (x, y) in enumerate(tt[2::3]):
            sg = 1 if k % 2 else -1; p.feuille((x, y), -1.57 + sg * 1.1, 10, 5, (96, 150, 66), 'obovale', lobes=3, nervures=3, petiole=2)
    for x, y in ((84, 38), (96, 88)): p.chaton(x, y, -1.1, 10, (150, 110, 80))
    return p.image()


def baccharis():  # Baccharis halimifolia : feuilles obovales à grosses dents vert grisé, capitules femelles en houppes blanches
    p = Planche()
    t = p.tige((40, 152), (48, 100), (64, 30), (130, 116, 90), 2)
    rameau_feuilles(p, t, [(6, 1), (10, -1), (14, 1), (18, -1)], 24, 9, (112, 140, 96), 'obovale', lobes=2, nervures=3, petiole=2)
    for x, y in ((58, 26), (70, 20), (76, 34), (64, 38), (50, 36)):
        for k in range(14): a = 2 * math.pi * k / 14; p.trait([(x, y), (x + math.cos(a) * 6, y + math.sin(a) * 6 - 2)], (246, 244, 236) if k % 2 else (226, 222, 214))
        p.rond(x, y, 1.5, (200, 196, 180))
    return p.image()



def herbe(p, x0, y0, tiges, c=(96, 140, 70)):
    """Une touffe de feuilles de graminée en rubans arqués."""
    for dx, h, cb in tiges: p.trait(p.courbe((x0, y0), (x0 + dx * 0.3, y0 - h * 0.7), (x0 + dx, y0 - h + cb), 14), c)


def fetuque():   # Festuca rubra : touffe de feuilles fines enroulées, panicule lâche d'épillets rougeâtres
    p = Planche()
    herbe(p, 60, 152, [(-26, 50, 14), (-16, 60, 8), (-6, 56, 4), (8, 58, 6), (18, 54, 10), (28, 44, 14)], (92, 130, 70))
    t = p.tige((60, 152), (58, 90), (62, 24), (150, 140, 90), 1)
    for k, i in enumerate((18, 20, 22, 24)):
        x, y = t[i]
        for sg in (1, -1):
            b = p.courbe((x, y), (x + sg * 6, y - 2), (x + sg * (12 - k * 2), y + 4), 6); p.trait(b, (150, 140, 90))
            p.epi(b[-1][0], b[-1][1], 1.57 + sg * 0.3, 6, (168, 100, 100), larg=1)
    return p.image()


def roseau():    # Phragmites australis : haute tige, feuilles longues et larges en ruban, grande panicule plumeuse violacée
    p = Planche()
    t = p.tige((56, 156), (56, 100), (58, 30), (170, 164, 110), 2)
    for k, i in enumerate((6, 10, 14, 18)):
        x, y = t[i]; sg = 1 if k % 2 else -1
        p.feuille((x, y), -1.57 + sg * 0.9, 44 - k * 4, 3.2, (100, 140, 74), 'lanceolee', nervures=0)
    axe = p.courbe((58, 30), (70, 22), (84, 64), 24)                                       # la panicule plumeuse qui penche
    for k, (x, y) in enumerate(axe[1:]):
        L = 10 * math.sin(math.pi * (k + 1) / 25) + 3
        for sg in (1, -1): p.trait(p.courbe((x, y), (x + sg * L * 0.6, y + 1), (x + sg * L * 0.7, y + L), 6), (150, 108, 124) if (k + sg) % 2 else (192, 162, 168))
    p.trait(axe, (130, 100, 90))
    return p.image()


def salicorne():  # Salicornia europaea (Thomé) : tiges charnues articulées sans feuilles, ramifiées, vertes puis rouges
    p = Planche()
    def branche(x, y, a, L, n, prof):
        for k in range(n):
            a2 = a + (-1.57 - a) * 0.25                                                  # les rameaux se redressent
            x2, y2 = x + math.cos(a2) * L, y + math.sin(a2) * L
            c = (118, 160, 74) if k < n - 1 else (178, 84, 70)
            p.trait([(x, y), (x2, y2)], c, 4); p.rond(x2, y2, 1, (78, 108, 52))           # article charnu et son nœud
            if k in (2, 4) and prof < 2:
                for sg in (1, -1): branche(x2, y2, -1.57 + sg * 0.9, L * 0.8, max(2, n - k - 1), prof + 1)
            x, y, a = x2, y2, a2
    branche(60, 152, -1.57, 9, 12, 0)
    return p.image()


def oyat():      # Ammophila arenaria : touffe raide de feuilles enroulées vert bleuté sur le sable, épi dense et pâle
    p = Planche()
    p.d.ellipse((20, 140, 100, 156), fill=(232, 214, 168), outline=(200, 180, 130))
    herbe(p, 60, 148, [(-30, 70, 10), (-20, 80, 6), (-8, 86, 2), (6, 84, 4), (16, 80, 8), (28, 66, 12), (-36, 50, 16), (36, 48, 16)], (112, 150, 130))
    for x in (52, 66):
        t = p.tige((60, 148), (x, 100), (x, 30), (180, 176, 130), 1)
        p.epi(x, 26, 1.57, 26, (222, 206, 156), larg=1)
    return p.image()


def zostere():   # Zostera marina (Lindman) : rhizome rampant, longues feuilles en ruban d'un vert vif
    p = Planche()
    p.trait([(20, 150), (100, 148)], (210, 200, 170), 2)
    for k, x in enumerate((26, 44, 62, 80)):
        for j in range(3):
            dx = (j - 1) * 10 + (k % 2) * 6
            b = p.courbe((x, 148), (x + dx, 90), (min(108, x + dx * 1.6 + 6), 20 + j * 10), 30)
            p.trait(b, (84, 132, 60) if j % 2 else (64, 108, 52), 3)
    return p.image()


def laminaire():  # Laminaria digitata : crampon ramifié, stipe lisse, grande lame brune découpée en lanières
    p = Planche()
    for a in (-2.6, -2.2, -1.6, -1.0, -0.6): p.trait([(60, 148), (60 + math.cos(-a) * 10, 148 + math.sin(-a) * 6)], (110, 80, 40), 2)
    p.trait([(60, 148), (60, 100)], (130, 96, 46), 3)
    for k in range(7):
        a = -1.57 + (k - 3) * 0.2
        b = p.courbe((60, 100), (60 + math.cos(a) * 30, 100 + math.sin(a) * 40), (60 + math.cos(a) * 46 + (k - 3) * 4, 100 + math.sin(a) * 80), 30)
        p.trait(b, (146, 110, 52) if k % 2 else (124, 92, 42), 5)
    return p.image()


def fucus():     # Fucus vesiculosus : fronde brun olive aplatie à nervure, divisée en fourches, flotteurs par paires
    p = Planche()
    def fourche(x, y, a, L, prof):
        x2, y2 = x + math.cos(a) * L, y + math.sin(a) * L
        p.trait([(x, y), (x2, y2)], (128, 116, 52), 5); p.trait([(x, y), (x2, y2)], (150, 138, 70), 1)
        mx, my = (x + x2) / 2, (y + y2) / 2
        if prof < 3:
            for sg in (1, -1): p.rond(mx + math.cos(a + sg * 1.57) * 4, my + math.sin(a + sg * 1.57) * 4, 2.5, (168, 156, 84), (110, 100, 44))
            for sg in (1, -1): fourche(x2, y2, a + sg * 0.42, L * 0.75, prof + 1)
        else: p.rond(x2, y2, 2.5, (176, 150, 70), (120, 100, 40))
    p.rond(60, 152, 4, (100, 90, 50)); fourche(60, 150, -1.57, 34, 0)
    return p.image()


def amidonnier():  # Triticum dicoccum : épis plats et serrés aux longues barbes, grains vêtus
    p = Planche()
    for x, top, a in ((44, 30, -1.62), (60, 22, -1.57), (76, 34, -1.5)):
        t = p.tige((60, 154), (x, 100), (x, top + 34), (200, 176, 100), 2)
        p.epi(x, top + 34, a, 32, (212, 170, 92), barbes=18, larg=3)
    p.feuille((58, 130), -2.6, 34, 3, (140, 160, 80), 'lanceolee', nervures=0); p.feuille((62, 120), -0.5, 30, 3, (150, 166, 84), 'lanceolee', nervures=0)
    for x, y in ((96, 136), (102, 140), (98, 146)): p.d.ellipse((x - 2, y - 3, x + 2, y + 3), fill=(206, 160, 90), outline=(150, 110, 60))
    return p.image()


def orge():      # Hordeum vulgare (Thomé) : épis à barbes très longues, raides et dressées
    p = Planche()
    for x, top, a in ((46, 40, -1.62), (62, 30, -1.55), (78, 42, -1.48)):
        t = p.tige((60, 154), (x, 100), (x, top + 30), (206, 190, 110), 2)
        p.epi(x, top + 30, a, 26, (226, 204, 120), barbes=28, larg=2)
    p.feuille((58, 134), -2.5, 36, 3, (130, 160, 84), 'lanceolee', nervures=0); p.feuille((62, 124), -0.6, 30, 3, (140, 166, 88), 'lanceolee', nervures=0)
    return p.image()


def sarrasin():  # Fagopyrum esculentum (Thomé) : tige rouge, feuilles en cœur sagitté, grappes de fleurs blanc rosé, akènes triangulaires
    p = Planche()
    t = p.tige((56, 154), (52, 100), (60, 30), (176, 72, 64), 2)
    rameau_feuilles(p, t, [(6, 1), (11, -1), (16, 1)], 26, 12, (82, 132, 62), 'cordee', nervures=4, petiole=6)
    for cx, cy in ((60, 28), (72, 44), (48, 40)):
        for k in range(8): p.fleur(cx + (k % 3) * 4 - 4, cy + (k // 3) * 4 - 4, 2.4, 5, (248, 228, 232), (230, 170, 180))
    for x, y in ((98, 132), (104, 138), (96, 142)): p.poly([(x, y - 4), (x + 3, y + 3), (x - 3, y + 3)], (90, 66, 50), (60, 44, 34))
    return p.image()


def pomme_de_terre():  # Solanum tuberosum : feuilles composées de folioles, fleurs blanches à cœur jaune, tubercules sous terre
    p = Planche()
    p.d.rectangle((6, 116, 113, 156), fill=(196, 170, 130)); p.trait([(6, 116), (113, 116)], (150, 120, 84))
    t = p.tige((60, 116), (58, 80), (62, 34), (100, 130, 70), 2)
    for i, sg in ((6, 1), (11, -1), (16, 1)):
        x, y = t[i]; a = -1.57 + sg * 1.0
        rach = [(x + math.cos(a) * k, y + math.sin(a) * k) for k in range(0, 30, 2)]; p.trait(rach, (100, 130, 70))
        for j in (4, 8, 12):
            for s2 in (1, -1): p.feuille(rach[j], a + s2 * 1.1, 9, 4, (74, 120, 56), 'ovale', nervures=2)
        p.feuille(rach[-1], a, 11, 5, (74, 120, 56), 'ovale', nervures=3)
    for x, y in ((56, 30), (64, 26), (68, 34)): p.fleur(x, y, 5, 5, (248, 244, 240), (236, 200, 60))
    p.trait([(60, 116), (50, 132), (34, 140)], (230, 220, 190)); p.trait([(60, 116), (74, 134), (86, 140)], (230, 220, 190))
    for x, y in ((34, 142), (86, 142), (62, 146)): p.d.ellipse((x - 7, y - 5, x + 7, y + 5), fill=(214, 176, 112), outline=(150, 116, 70)); p.d.point((x - 2, y - 1), fill=(150, 116, 70))
    return p.image()


def chene_vert():  # Quercus ilex : feuilles persistantes coriaces, vert sombre luisant, entières ou dentées-épineuses ; glands
    p = Planche()
    t = p.tige((38, 152), (48, 100), (68, 34), (110, 96, 80), 2)
    rameau_feuilles(p, t, [(5, 1), (9, -1), (13, 1), (17, -1), (21, 1), (24, -1)], 28, 7, (52, 86, 54), 'ovale', nervures=3, petiole=3)
    rameau_feuilles(p, t, [(7, -1), (15, -1)], 24, 6.5, (70, 104, 62), 'ovale', dents=1, nervures=2, petiole=3)
    p.tige((50, 92), (66, 104), (80, 116), BOIS, 1)
    for x, y in ((80, 117), (89, 121)):
        p.rond(x, y + 9, 3.2, (150, 112, 60), (100, 76, 44))                              # le gland, plus effilé
        p.d.point((x - 1, y + 7), fill=(196, 160, 104))
        p.d.chord((x - 4, y + 2, x + 4, y + 10), 180, 360, fill=(150, 138, 106), outline=(104, 94, 70))   # cupule grisâtre
    return p.image()


PLANCHES = {'fougere': fougere, 'ronce': ronce, 'chene': chene, 'orme': orme, 'tilleul': tilleul, 'aulne': aulne, 'noisetier': noisetier, 'pin-sylvestre': pin_sylvestre, 'pin-maritime': pin_maritime, 'chene-vert': chene_vert, 'ajonc': ajonc, 'aubepine': aubepine, 'prunellier': prunellier, 'bruyere': bruyere, 'callune': callune, 'armoise': armoise, 'dryade': dryade, 'bouleau-nain': bouleau_nain, 'baccharis': baccharis, 'fetuque': fetuque, 'roseau': roseau, 'salicorne': salicorne, 'oyat': oyat, 'zostere': zostere, 'laminaire': laminaire, 'fucus': fucus, 'amidonnier': amidonnier, 'orge': orge, 'sarrasin': sarrasin, 'pomme-de-terre': pomme_de_terre}
