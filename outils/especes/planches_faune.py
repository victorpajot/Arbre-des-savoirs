# Les planches naturalistes des animaux de l'île (Victor, 2026-12-16), d'après les photos, squelettes montés et
# reconstitutions des pages Wikipédia de chaque espèce. Tête à droite, comme sur les planches de Buffon.
import math
from bete import Bete, planche_bete
from planche import sombre, clair

NOIR = (28, 22, 20)


def mammouth():   # Mammuthus primigenius : crâne en dôme, bosse au garrot, dos qui descend vers la croupe,
    # longues défenses recourbées, petites oreilles, toison longue qui pend sous le ventre
    b = Bete(104, 92, dict(poil=(118, 74, 44), poil2=(86, 54, 34), long=(100, 62, 38), ivoire=(236, 224, 192), pied=(70, 52, 42), oreille=(96, 60, 38)))
    b.poil = {'poil': (3, 1.4), 'poil2': (3, 1.5), 'long': (5, 1.57)}; b.mat |= {'ivoire'}
    b.patte('poil2', (24, 52), (22, 70), (23, 86), 7, 5.5, 5, 'pied'); b.patte('poil2', (62, 52), (63, 70), (62, 86), 7, 5.5, 5, 'pied')
    b.ell('poil', 10, 22, 76, 64)                                   # le corps
    b.ell('poil', 50, 12, 84, 48)                                   # le garrot, plus haut
    b.ell('poil', 66, 4, 96, 38)                                    # le crâne en dôme
    b.poly('long', (14, 52), (72, 52), (70, 70), (60, 64), (50, 72), (40, 64), (30, 72), (20, 62))   # la toison du ventre
    b.patte('poil', (34, 54), (32, 72), (33, 86), 8, 6, 5.5, 'pied'); b.patte('poil', (72, 50), (73, 70), (73, 86), 8, 6, 5.5, 'pied')
    b.courbe('poil', (90, 30), (102, 52), (96, 78), 6, 2.5)         # la trompe
    b.courbe('ivoire', (88, 36), (108, 60), (86, 68), 3.5, 1.5)       # la défense recourbée vers l'avant puis vers l'intérieur
    b.ell('oreille', 72, 18, 80, 28)
    b.courbe('poil2', (12, 30), (6, 40), (8, 48), 1.5, 1)           # la petite queue
    b.oeil(85, 22)
    def crane(p):      # le crâne vu de profil, haut et bombé, avec l'alvéole de la défense (d'après les squelettes montés)
        p.d.polygon([(78, 150), (80, 130), (88, 122), (98, 124), (102, 134), (100, 150), (92, 154)], fill=(226, 214, 186), outline=(140, 120, 92))
        p.rond(88, 136, 2.5, (120, 100, 76)); p.trait([(82, 146), (96, 148)], (176, 160, 130))
        p.trait(p.courbe((98, 146), (114, 152), (106, 140), 10), (236, 224, 192), 3)
    return planche_bete(b, (150, 150, 110), crane, dy=-6)


def cerf():       # Cervus elaphus : grand, haut sur pattes, robe brun roux, cou épais à crinière (mâle), bois ramifiés,
    # tache claire aux fesses
    b = Bete(96, 104, dict(robe=(156, 92, 52), robe2=(126, 74, 44), crin=(116, 78, 54), fesse=(232, 214, 176), bois=(190, 164, 122), sabot=NOIR, nez=(54, 40, 34)))
    b.poil = {'robe': (2, 0.15), 'robe2': (2, 0.15), 'crin': (3, 1.4)}; b.mat |= {'bois', 'sabot', 'nez', 'fesse'}
    b.patte('robe2', (22, 64), (18, 82), (22, 100), 4, 2.2, 1.6, 'sabot'); b.patte('robe2', (60, 66), (62, 84), (61, 100), 3.5, 2.2, 1.6, 'sabot')
    b.ell('robe', 12, 48, 70, 72)
    b.ell('fesse', 11, 52, 19, 62)
    b.poly('crin', (56, 52), (66, 34), (72, 26), (80, 30), (74, 48), (66, 66))        # le cou à crinière
    b.poly('robe', (72, 26), (80, 20), (88, 26), (93, 32), (90, 35), (80, 34))         # la tête allongée
    b.ell('nez', 89, 30, 94, 35)
    b.poly('robe2', (74, 22), (68, 16), (76, 20))                                     # l'oreille
    b.patte('robe', (28, 66), (26, 84), (28, 100), 4.5, 2.4, 1.6, 'sabot'); b.patte('robe', (66, 66), (68, 84), (68, 100), 4, 2.4, 1.6, 'sabot')
    for sg, base in ((1, (80, 22)), (-1, (77, 22))):                                   # les bois : merrain et andouillers
        b.trait('bois', [base, (base[0] + sg * 8, 10), (base[0] + sg * 12, 0)], 2)
        for t in ((base[0] + sg * 5, 15, base[0] + sg * 13, 14), (base[0] + sg * 8, 8, base[0] + sg * 5, 1), (base[0] + sg * 2, 19, base[0] + sg * 9, 21), (base[0] + sg * 11, 3, base[0] + sg * 16, 2)):
            b.trait('bois', [(t[0], t[1]), (t[2], t[3])], 1)
    b.oeil(85, 27)
    def bois(p):       # un bois de mue, à part
        p.trait([(84, 154), (94, 136), (92, 118)], (190, 164, 122), 2)
        for a, c in (((94, 138), (106, 134)), ((93, 128), (102, 122)), ((86, 150), (98, 150)), ((92, 118), (88, 110)), ((92, 118), (98, 110))): p.trait([a, c], (190, 164, 122))
    return planche_bete(b, (140, 150, 90), bois, dy=-8)


def loup():       # Canis lupus : pelage gris fauve, ventre, gorge et pattes crème, oreilles droites, queue touffue tombante
    b = Bete(100, 66, dict(gris=(150, 136, 118), dos=(112, 102, 92), creme=(226, 214, 188), queue=(128, 114, 98), nez=NOIR))
    b.poil = {'gris': (3, 0.1), 'dos': (3, 0.1), 'creme': (2, 1.57), 'queue': (4, 1.9)}; b.mat |= {'nez'}
    b.patte('gris', (26, 40), (23, 52), (26, 63), 4, 2.4, 1.8); b.patte('gris', (66, 40), (68, 52), (66, 63), 3.5, 2.4, 1.8)
    b.courbe('queue', (16, 30), (6, 40), (10, 56), 4.5, 3)
    b.ell('gris', 16, 24, 72, 46)
    b.ell('dos', 22, 23, 62, 29)
    b.ell('creme', 30, 40, 64, 47)
    b.poly('gris', (62, 28), (72, 18), (80, 18), (84, 34), (72, 42))                 # le cou
    b.ell('gris', 74, 12, 88, 26)                                                    # le crâne
    b.poly('gris', (84, 16), (98, 20), (98, 24), (84, 26))                           # le long museau
    b.poly('creme', (82, 23), (97, 24), (94, 27), (80, 30))
    b.poly('dos', (76, 15), (77, 4), (82, 13)); b.poly('dos', (80, 14), (83, 5), (86, 14))   # les oreilles droites
    b.ell('nez', 96, 19, 99, 22)
    b.patte('creme', (34, 42), (31, 53), (33, 63), 4, 2.4, 2); b.patte('creme', (72, 40), (74, 52), (74, 63), 3.5, 2.4, 2)
    b.oeil(87, 17, (70, 56, 20))
    def empreinte(p):  # l'empreinte d'une patte : quatre doigts et une pelote
        for x, y in ((92, 134), (100, 132), (87, 141), (105, 139)): p.rond(x, y, 2.6, (120, 104, 80))
        p.d.polygon([(90, 146), (102, 146), (100, 154), (92, 154)], fill=(120, 104, 80))
    return planche_bete(b, (190, 180, 150), empreinte, dy=4)



def quadrupede(b, m, m2, corps, cou, tete, pattes_ar, pattes_av, sabot=None):
    """Les quatre membres d'un quadrupède vu de profil : pattes du fond (m2) d'abord, puis corps, cou, tête et
    pattes de devant (m). pattes_ar/pattes_av : ((x hanche, y), (x genou, y), (x pied, y), r0, r1, r2)."""
    for (h, g, pd, r0, r1, r2) in (pattes_ar, pattes_av):
        b.patte(m2, (h[0] - 6, h[1]), (g[0] - 6, g[1]), (pd[0] - 6, pd[1]), r0 * 0.9, r1 * 0.9, r2, sabot)
    b.ell(m, *corps)
    if cou: b.poly(m, *cou)
    if tete: b.poly(m, *tete)


def rhinoceros():   # Coelodonta antiquitatis : massif, tête basse, deux cornes dont une très longue en avant, toison brune
    b = Bete(104, 70, dict(poil=(138, 104, 70), poil2=(108, 80, 54), corne=(206, 190, 160), pied=(70, 56, 44)))
    b.poil = {'poil': (4, 1.4), 'poil2': (4, 1.4)}; b.mat |= {'corne'}
    quadrupede(b, 'poil', 'poil2', (10, 16, 78, 54), None, None, ((26, 44), (24, 56), (25, 66), 7, 5, 4.5), ((66, 44), (67, 56), (66, 66), 7, 5, 4.5), 'pied')
    b.ell('poil2', 44, 10, 68, 30)                                                     # la bosse des épaules
    b.poly('poil', (70, 26), (88, 32), (96, 44), (90, 50), (74, 46))                   # la tête portée bas
    b.poly('corne', (90, 38), (104, 14), (95, 41)); b.poly('corne', (84, 32), (88, 22), (88, 34))
    b.patte('poil', (30, 46), (28, 58), (29, 66), 8, 5.5, 5, 'pied'); b.patte('poil', (70, 44), (71, 58), (70, 66), 7.5, 5.5, 5, 'pied')
    b.poly('poil2', (78, 28), (80, 20), (83, 28)); b.oeil(84, 36)
    b.courbe('poil2', (12, 26), (6, 34), (8, 40), 1.5, 1)
    return planche_bete(b, (160, 154, 110))


def renne():     # Rangifer tarandus : robe gris brun, cou et fesses clairs, crinière blanche, grands bois en arc, sabots larges
    b = Bete(92, 100, dict(robe=(136, 120, 100), robe2=(108, 94, 80), cou=(226, 220, 204), bois=(190, 160, 118), sabot=NOIR, nez=(70, 60, 54)))
    b.poil = {'robe': (2, 0.2), 'robe2': (2, 0.2), 'cou': (3, 1.57)}; b.mat |= {'bois', 'sabot', 'nez'}
    b.patte('robe2', (22, 66), (18, 82), (21, 97), 4, 2.4, 2.4, 'sabot'); b.patte('robe2', (56, 66), (58, 82), (57, 97), 3.5, 2.4, 2.4, 'sabot')
    b.ell('robe', 12, 50, 66, 74); b.ell('cou', 11, 54, 18, 64)
    b.poly('cou', (52, 54), (62, 38), (70, 36), (74, 44), (68, 62), (60, 70))
    b.poly('robe', (66, 36), (76, 32), (86, 40), (84, 46), (74, 44))
    b.ell('nez', 82, 40, 87, 45)
    b.patte('robe', (28, 68), (26, 84), (27, 97), 4.5, 2.5, 2.5, 'sabot'); b.patte('robe', (62, 68), (64, 84), (63, 97), 4, 2.5, 2.5, 'sabot')
    for sg in (1, -1):                                                                  # les bois en grand arc vers l'avant
        b.trait('bois', [(72, 34), (66 + sg * 4, 20), (70 + sg * 2, 6), (82, 2)], 2)
        b.trait('bois', [(68 + sg * 3, 22), (60 + sg * 2, 14)], 1); b.trait('bois', [(70 + sg * 2, 10), (64, 4)], 1)
    b.trait('bois', [(73, 34), (80, 30), (84, 26)], 1)                                  # l'andouiller du front
    b.oeil(77, 38)
    return planche_bete(b, (200, 196, 176), dy=-6)


def bison_steppes():  # Bison priscus : bosse haute, toison épaisse à l'avant, cornes longues en croissant, arrière plus clair
    b = Bete(104, 76, dict(robe=(150, 108, 68), crin=(88, 58, 38), tete=(70, 46, 32), corne=(220, 206, 176), sabot=NOIR))
    b.poil = {'robe': (3, 0.2), 'crin': (4, 1.57), 'tete': (3, 1.57)}; b.mat |= {'corne', 'sabot'}
    quadrupede(b, 'robe', 'robe', (10, 26, 70, 58), None, None, ((24, 50), (22, 62), (24, 72), 6, 3.5, 3), ((64, 52), (66, 62), (65, 72), 6, 3.5, 3), 'sabot')
    b.ell('crin', 42, 8, 84, 58)                                                       # la grande bosse et la toison
    b.poly('tete', (76, 28), (94, 30), (98, 46), (92, 54), (80, 50))
    b.poly('crin', (80, 48), (94, 52), (88, 64), (80, 60))                             # la barbe
    b.courbe('corne', (84, 28), (96, 20), (98, 8), 2, 1); b.courbe('corne', (80, 28), (72, 18), (76, 8), 1.6, 0.8)
    b.patte('robe', (30, 52), (28, 64), (30, 72), 6.5, 3.8, 3, 'sabot'); b.patte('crin', (70, 52), (72, 64), (71, 72), 6.5, 3.8, 3, 'sabot')
    b.oeil(90, 36, (220, 210, 190))
    b.courbe('crin', (12, 34), (6, 44), (8, 54), 1.5, 2)
    return planche_bete(b, (170, 160, 110))


def lion_cavernes():  # Panthera spelaea : grand félin fauve clair, sans crinière marquée (d'après l'art des grottes), queue à touffe
    b = Bete(104, 66, dict(robe=(206, 172, 120), robe2=(176, 140, 96), ventre=(232, 214, 176), touffe=(90, 66, 44), nez=(120, 80, 70)))
    b.poil = {'robe': (2, 0.1), 'robe2': (2, 0.1)}; b.mat |= {'touffe', 'nez'}
    b.patte('robe2', (24, 40), (20, 52), (24, 63), 5, 3, 3); b.patte('robe2', (66, 40), (68, 52), (66, 63), 4.5, 3, 3)
    b.courbe('robe', (16, 28), (2, 40), (8, 58), 2, 1.5); b.ell('touffe', 5, 54, 11, 61)
    b.ell('robe', 14, 22, 76, 46); b.ell('ventre', 28, 38, 66, 48)
    b.poly('robe', (64, 24), (76, 16), (86, 18), (88, 34), (74, 42))
    b.ell('robe', 76, 12, 96, 30); b.poly('ventre', (88, 22), (98, 24), (96, 30), (86, 30))
    b.ell('robe2', 78, 10, 84, 16)
    b.ell('nez', 95, 21, 98, 24)
    b.patte('robe', (32, 42), (28, 54), (31, 63), 5.5, 3.2, 3.2); b.patte('robe', (72, 40), (74, 52), (74, 63), 5, 3.2, 3.2)
    b.oeil(88, 18, (120, 100, 40))
    return planche_bete(b, (190, 176, 140), dy=4)


def hyene_cavernes():  # Crocuta crocuta spelaea : avant haut, dos qui descend vers l'arrière, pelage taché, grosse tête, oreilles rondes
    b = Bete(96, 70, dict(robe=(196, 168, 120), robe2=(168, 140, 98), tache=(96, 74, 50), crin=(110, 84, 56), nez=NOIR))
    b.poil = {'robe': (2, 0.5), 'robe2': (2, 0.5), 'crin': (3, 1.57)}; b.mat |= {'tache', 'nez'}
    b.patte('robe2', (22, 46), (18, 56), (21, 67), 4, 2.6, 2.4); b.patte('robe2', (62, 40), (64, 54), (62, 67), 4, 2.6, 2.4)
    b.courbe('crin', (14, 38), (8, 46), (10, 54), 2, 2)
    b.poly('robe', (14, 36), (30, 30), (60, 18), (72, 22), (70, 46), (20, 52))
    b.poly('crin', (30, 30), (60, 16), (66, 18), (34, 32))                             # la crinière courte du dos
    b.poly('robe', (64, 20), (78, 14), (90, 20), (94, 30), (80, 34), (70, 34))
    b.ell('robe2', 70, 8, 78, 16)
    b.ell('nez', 91, 25, 95, 29)
    b.patte('robe', (28, 46), (26, 56), (28, 67), 4.5, 2.8, 2.6); b.patte('robe', (68, 40), (70, 54), (69, 67), 4.5, 2.8, 2.6)
    r = __import__('random').Random(5)
    for _ in range(26):
        x, y = r.randint(18, 70), r.randint(26, 50)
        if b.m.getpixel((x, y)) == b.i('robe'): b.ell('tache', x - 1, y - 1, x + 1, y + 1)
    b.oeil(82, 20)
    return planche_bete(b, (190, 176, 140), dy=2)


def renard_polaire():  # Vulpes lagopus (pelage d'hiver) : tout blanc, oreilles courtes et rondes, museau court, queue très fournie
    b = Bete(92, 56, dict(blanc=(244, 242, 236), blanc2=(222, 220, 214), nez=NOIR))
    b.poil = {'blanc': (2, 0.2), 'blanc2': (3, 1.9)}; b.mat |= {'nez'}
    b.patte('blanc2', (24, 34), (21, 44), (23, 53), 3.5, 2.2, 2.2); b.patte('blanc2', (58, 34), (60, 44), (59, 53), 3, 2.2, 2.2)
    b.courbe('blanc2', (14, 26), (2, 32), (6, 46), 6, 4)
    b.ell('blanc', 14, 18, 66, 40)
    b.poly('blanc', (58, 22), (68, 14), (78, 18), (78, 30), (66, 36))
    b.ell('blanc', 68, 10, 84, 26); b.poly('blanc', (80, 16), (90, 20), (88, 24), (80, 24))
    b.ell('blanc2', 70, 6, 76, 13)
    b.ell('nez', 87, 18, 90, 21)
    b.patte('blanc', (30, 36), (27, 46), (29, 53), 4, 2.4, 2.4); b.patte('blanc', (64, 34), (66, 44), (65, 53), 3.5, 2.4, 2.4)
    b.oeil(80, 15)
    return planche_bete(b, (220, 222, 226), dy=6)


def lemming():   # Dicrostonyx torquatus : petit rongeur trapu, pelage gris brun avec collier plus clair, oreilles cachées
    b = Bete(56, 34, dict(robe=(138, 120, 104), robe2=(112, 96, 84), collier=(202, 186, 164), raie=(70, 56, 48), patte=(206, 184, 160), nez=NOIR))
    b.poil = {'robe': (2, 0.3), 'robe2': (2, 0.3)}; b.mat |= {'nez', 'raie'}
    b.ell('robe', 4, 6, 44, 30)
    b.ell('robe', 34, 6, 54, 24)
    b.poly('collier', (34, 18), (44, 14), (46, 26), (36, 28))
    b.trait('raie', [(10, 8), (30, 4), (46, 8)], 1)                                    # la raie sombre du dos
    b.ell('patte', 14, 27, 20, 32); b.ell('patte', 36, 27, 42, 32)
    b.ell('nez', 52, 14, 55, 17)
    b.oeil(46, 12)
    return planche_bete(b, (190, 180, 150), dy=20)



def bovin(b, m, m2, sabot, cx=0):
    b.patte(m2, (22, 46), (20, 58), (22, 70), 5.5, 3.2, 2.8, sabot); b.patte(m2, (62, 46), (64, 58), (63, 70), 5, 3.2, 2.8, sabot)
    b.ell(m, 10, 22, 74, 54); b.ell(m, 52, 18, 76, 46)
    b.poly(m, (70, 26), (86, 26), (94, 40), (90, 48), (76, 44))
    b.patte(m, (28, 48), (26, 60), (28, 70), 6, 3.4, 2.8, sabot); b.patte(m, (68, 46), (69, 60), (68, 70), 5.5, 3.4, 2.8, sabot)
    b.courbe(m2, (12, 28), (6, 44), (9, 58), 1.4, 1.2)


def aurochs():   # Bos primigenius : très grand, taureau noir à raie claire sur le dos, longues cornes en lyre vers l'avant
    b = Bete(100, 74, dict(robe=(48, 36, 32), robe2=(36, 28, 26), raie=(196, 176, 140), corne=(232, 222, 196), museau=(206, 196, 176), sabot=NOIR))
    b.poil = {'robe': (2, 0.2), 'robe2': (2, 0.2)}; b.mat |= {'corne', 'raie', 'museau', 'sabot'}
    bovin(b, 'robe', 'robe2', 'sabot')
    b.trait('raie', [(16, 24), (40, 21), (64, 19)], 1)
    b.ell('museau', 88, 38, 95, 47)
    b.courbe('corne', (80, 26), (96, 18), (94, 4), 2, 1); b.courbe('corne', (78, 26), (70, 14), (80, 6), 1.6, 0.8)
    b.oeil(84, 31, (210, 200, 180))
    return planche_bete(b, (150, 150, 100))


def boeuf():     # Bos taurus : vache rustique fauve, cornes courtes en croissant, mufle clair
    b = Bete(100, 74, dict(robe=(176, 120, 72), robe2=(146, 96, 58), corne=(232, 222, 196), museau=(226, 200, 176), sabot=NOIR))
    b.poil = {'robe': (2, 0.2), 'robe2': (2, 0.2)}; b.mat |= {'corne', 'museau', 'sabot'}
    bovin(b, 'robe', 'robe2', 'sabot')
    b.ell('museau', 88, 38, 95, 47)
    b.courbe('corne', (82, 26), (90, 20), (90, 14), 1.6, 1)
    b.poly('robe2', (76, 28), (70, 24), (76, 32))
    b.oeil(84, 31)
    return planche_bete(b, (150, 160, 100))


def mouton():    # Ovis aries (race rustique) : toison épaisse crème, tête et pattes brun sombre sans laine
    b = Bete(80, 60, dict(laine=(232, 224, 200), laine2=(206, 196, 170), tete=(70, 56, 48), sabot=NOIR))
    b.poil = {'laine': (2, 0.8), 'laine2': (2, 0.8)}; b.mat |= {'sabot'}
    b.patte('tete', (22, 40), (20, 50), (22, 57), 2.6, 2, 1.8, 'sabot'); b.patte('tete', (50, 40), (52, 50), (51, 57), 2.6, 2, 1.8, 'sabot')
    for bx in ((8, 14, 30, 34), (20, 8, 44, 32), (36, 10, 60, 36), (10, 24, 58, 44)): b.ell('laine', *bx)
    b.ell('laine2', 10, 32, 56, 44)
    b.poly('tete', (56, 16), (68, 14), (76, 26), (72, 30), (60, 28))
    b.ell('tete', 56, 12, 62, 18)
    b.patte('tete', (28, 42), (26, 52), (28, 57), 2.8, 2, 1.8, 'sabot'); b.patte('tete', (54, 40), (56, 50), (55, 57), 2.8, 2, 1.8, 'sabot')
    r = __import__('random').Random(3)
    for _ in range(40):
        x, y = r.randint(10, 58), r.randint(10, 42)
        if b.m.getpixel((x, y)) == b.i('laine'): b.ell('laine2', x, y, x + 2, y + 1)
    b.oeil(66, 18, (200, 170, 90))
    return planche_bete(b, (150, 160, 100), dy=6)


def chevreuil():   # Capreolus capreolus : petit et gracile, robe rousse, miroir blanc aux fesses, museau noir, petits bois
    b = Bete(76, 84, dict(robe=(174, 100, 56), robe2=(144, 82, 46), miroir=(244, 238, 226), bois=(160, 130, 96), nez=NOIR, sabot=NOIR))
    b.poil = {'robe': (2, 0.2), 'robe2': (2, 0.2)}; b.mat |= {'miroir', 'bois', 'nez', 'sabot'}
    b.patte('robe2', (18, 52), (14, 66), (18, 81), 3, 1.8, 1.3, 'sabot'); b.patte('robe2', (46, 52), (48, 66), (47, 81), 2.8, 1.8, 1.3, 'sabot')
    b.ell('robe', 10, 38, 56, 58); b.ell('miroir', 9, 42, 17, 52)
    b.poly('robe', (44, 42), (54, 26), (60, 24), (62, 30), (54, 46))
    b.poly('robe', (56, 22), (64, 18), (72, 24), (70, 28), (60, 28))
    b.ell('nez', 69, 23, 73, 27); b.poly('robe2', (58, 20), (54, 12), (60, 18)); b.poly('robe2', (60, 20), (60, 12), (63, 19))
    b.trait('bois', [(62, 18), (63, 8)]); b.trait('bois', [(63, 12), (66, 10)]); b.trait('bois', [(63, 8), (61, 5)])
    b.patte('robe', (24, 54), (22, 68), (24, 81), 3.4, 2, 1.4, 'sabot'); b.patte('robe', (50, 52), (52, 66), (51, 81), 3, 2, 1.4, 'sabot')
    b.oeil(65, 21)
    return planche_bete(b, (140, 150, 90), dy=-2)


def sanglier():   # Sus scrofa : corps massif en coin, hure longue, soies sombres, crinière sur le dos, défenses
    b = Bete(96, 60, dict(soie=(78, 64, 54), soie2=(58, 48, 42), groin=(110, 90, 80), defense=(240, 232, 214), sabot=NOIR))
    b.poil = {'soie': (3, 1.2), 'soie2': (3, 1.2)}; b.mat |= {'defense', 'sabot', 'groin'}
    b.patte('soie2', (24, 40), (22, 50), (24, 58), 4, 2.4, 2, 'sabot'); b.patte('soie2', (60, 40), (62, 50), (61, 58), 4, 2.4, 2, 'sabot')
    b.poly('soie', (10, 30), (20, 16), (56, 8), (72, 14), (78, 30), (70, 46), (18, 46))
    b.poly('soie2', (24, 15), (56, 6), (62, 10), (30, 18))                             # la crinière
    b.poly('soie', (70, 16), (92, 30), (94, 36), (76, 40))
    b.ell('groin', 90, 29, 96, 38)
    b.poly('defense', (86, 36), (90, 30), (88, 37))
    b.poly('soie2', (72, 18), (70, 10), (76, 16))
    b.patte('soie', (30, 42), (28, 52), (30, 58), 4.5, 2.6, 2, 'sabot'); b.patte('soie', (66, 40), (68, 52), (67, 58), 4.5, 2.6, 2, 'sabot')
    b.courbe('soie2', (12, 28), (6, 32), (8, 38), 1, 1)
    b.oeil(80, 24)
    return planche_bete(b, (140, 130, 100), dy=6)


def ours():      # Ursus arctos : massif, bosse au garrot, tête large aux petites oreilles rondes, griffes
    b = Bete(100, 70, dict(robe=(116, 80, 52), robe2=(88, 60, 40), museau=(150, 116, 84), griffe=(220, 210, 190), nez=NOIR))
    b.poil = {'robe': (3, 1.3), 'robe2': (3, 1.3)}; b.mat |= {'griffe', 'nez'}
    b.patte('robe2', (24, 44), (22, 56), (24, 66), 7, 5, 4.5); b.patte('robe2', (64, 44), (66, 56), (65, 66), 6.5, 5, 4.5)
    b.ell('robe', 8, 18, 74, 54); b.ell('robe', 48, 10, 76, 42)
    b.ell('robe', 70, 20, 90, 42); b.poly('museau', (84, 30), (98, 34), (96, 40), (84, 42))
    b.ell('robe2', 72, 16, 79, 23); b.ell('nez', 95, 32, 99, 36)
    b.patte('robe', (30, 46), (28, 58), (30, 66), 7.5, 5, 4.5); b.patte('robe', (70, 44), (71, 58), (70, 66), 7, 5, 4.5)
    for x in (27, 29, 31, 33, 67, 69, 71, 73): b.trait('griffe', [(x, 67), (x + 1, 68)])
    b.oeil(84, 28)
    return planche_bete(b, (150, 140, 100))


def renard():    # Vulpes vulpes : roux, gorge et bout de queue blancs, pattes noires, museau fin, grandes oreilles
    b = Bete(96, 56, dict(roux=(204, 96, 40), roux2=(170, 76, 32), blanc=(244, 238, 226), noir=(44, 32, 28)))
    b.poil = {'roux': (2, 0.2), 'roux2': (3, 2.0)}; b.mat |= {'noir', 'blanc'}
    b.patte('noir', (26, 34), (23, 44), (25, 53), 3, 2, 1.8); b.patte('noir', (58, 34), (60, 44), (59, 53), 2.8, 2, 1.8)
    b.courbe('roux2', (16, 26), (2, 32), (4, 46), 5, 4); b.ell('blanc', 1, 42, 8, 50)
    b.ell('roux', 16, 18, 66, 38)
    b.poly('roux', (58, 22), (68, 14), (76, 16), (78, 28), (66, 34))
    b.ell('roux', 68, 10, 82, 24); b.poly('roux', (78, 15), (94, 19), (92, 22), (78, 24))
    b.poly('blanc', (72, 20), (92, 21), (88, 24), (70, 30), (64, 34))
    b.poly('noir', (70, 12), (71, 2), (76, 10)); b.poly('noir', (74, 11), (77, 3), (80, 11))
    b.ell('noir', 91, 18, 94, 21)
    b.patte('noir', (32, 36), (29, 46), (31, 53), 3.2, 2, 1.8); b.patte('noir', (64, 34), (66, 44), (65, 53), 3, 2, 1.8)
    b.oeil(80, 15, (140, 100, 20))
    return planche_bete(b, (150, 150, 100), dy=6)


def lievre():    # Lepus europaeus : longues oreilles à pointe noire, grandes pattes arrière, pelage fauve tiqueté
    b = Bete(72, 64, dict(robe=(170, 136, 96), robe2=(140, 108, 76), ventre=(232, 220, 196), noir=(40, 30, 28)))
    b.poil = {'robe': (2, 0.4), 'robe2': (2, 0.4)}; b.mat |= {'noir', 'ventre'}
    b.ell('robe2', 8, 36, 30, 58)                                                      # la cuisse
    b.ell('robe', 12, 26, 52, 52)
    b.ell('robe', 44, 18, 62, 36); b.ell('ventre', 54, 26, 62, 34)
    b.courbe('robe', (48, 20), (42, 8), (36, 2), 2.5, 2); b.courbe('robe2', (50, 20), (48, 8), (46, 0), 2.5, 2)
    b.px_ = None; b.ell('noir', 34, 0, 38, 4)
    b.poly('robe2', (8, 54), (30, 54), (30, 60), (6, 60))                              # le grand pied arrière
    b.patte('robe', (46, 44), (48, 52), (48, 60), 2.5, 2, 2)
    b.ell('ventre', 8, 34, 14, 42)
    b.oeil(54, 24, (160, 110, 40))
    return planche_bete(b, (150, 150, 100), dy=6)


def lapin():     # Oryctolagus cuniculus : plus petit que le lièvre, oreilles plus courtes sans pointe noire, gris brun
    b = Bete(60, 50, dict(robe=(140, 124, 104), robe2=(112, 98, 84), ventre=(236, 230, 216)))
    b.poil = {'robe': (2, 0.4), 'robe2': (2, 0.4)}; b.mat |= {'ventre'}
    b.ell('robe2', 6, 26, 24, 44); b.ell('robe', 10, 18, 42, 42)
    b.ell('robe', 34, 12, 50, 28); b.ell('ventre', 44, 18, 50, 26)
    b.courbe('robe', (40, 14), (36, 6), (32, 1), 2.2, 1.8); b.courbe('robe2', (42, 14), (41, 6), (40, 1), 2.2, 1.8)
    b.poly('robe2', (6, 42), (24, 42), (24, 47), (4, 47)); b.patte('robe', (38, 34), (40, 42), (40, 47), 2, 1.8, 1.8)
    b.ell('ventre', 4, 26, 10, 32)
    b.oeil(45, 17)
    return planche_bete(b, (190, 180, 140), dy=12)


def castor():    # Castor fiber : gros rongeur brun, queue plate écailleuse, pattes arrière palmées, incisives orange
    b = Bete(96, 46, dict(robe=(110, 74, 46), robe2=(88, 58, 38), queue=(64, 58, 56), dent=(226, 120, 40), nez=NOIR))
    b.poil = {'robe': (3, 0.3), 'robe2': (3, 0.3)}; b.mat |= {'queue', 'dent', 'nez'}
    b.poly('queue', (2, 34), (12, 28), (30, 30), (30, 38), (12, 40))
    for x in range(6, 28, 3): b.trait('robe2', [(x, 31), (x, 38)])
    b.ell('robe', 22, 12, 76, 44)
    b.ell('robe', 64, 14, 88, 36); b.ell('robe2', 68, 12, 73, 17)
    b.ell('nez', 85, 22, 88, 25); b.poly('dent', (82, 30), (85, 30), (84, 35))
    b.ell('robe2', 30, 36, 44, 45); b.ell('robe2', 62, 36, 70, 44)
    b.oeil(79, 20)
    return planche_bete(b, (110, 150, 170), mer=True, dy=10)


def loutre():    # Lutra lutra : corps long et souple, pattes courtes, queue épaisse effilée, gorge claire
    b = Bete(100, 36, dict(robe=(104, 76, 54), robe2=(80, 58, 42), gorge=(200, 180, 150), nez=NOIR))
    b.poil = {'robe': (2, 0.1), 'robe2': (2, 0.1)}; b.mat |= {'gorge', 'nez'}
    b.courbe('robe2', (24, 18), (8, 24), (0, 30), 5, 1)
    b.ell('robe', 18, 8, 80, 30)
    b.ell('robe', 72, 8, 94, 24); b.ell('gorge', 76, 16, 92, 26)
    b.ell('nez', 92, 13, 96, 17); b.ell('robe2', 76, 6, 81, 11)
    b.patte('robe2', (28, 26), (26, 31), (28, 34), 4, 3, 3); b.patte('robe', (70, 26), (72, 31), (71, 34), 4, 3, 3)
    b.oeil(86, 12)
    return planche_bete(b, (120, 150, 170), mer=True, dy=14)


def ragondin():  # Myocastor coypus : gros rongeur brun, queue ronde et nue, moustaches blanches, incisives orange
    b = Bete(92, 44, dict(robe=(120, 96, 66), robe2=(96, 76, 52), queue=(90, 78, 70), dent=(230, 120, 40), mou=(236, 230, 220), nez=NOIR))
    b.poil = {'robe': (3, 0.3), 'robe2': (3, 0.3)}; b.mat |= {'queue', 'dent', 'nez', 'mou'}
    b.courbe('queue', (24, 30), (10, 36), (0, 34), 2.2, 1)
    b.ell('robe', 18, 10, 72, 42)
    b.ell('robe', 60, 12, 84, 34); b.ell('robe2', 64, 10, 69, 15)
    b.ell('mou', 80, 22, 86, 28); b.ell('nez', 82, 19, 85, 22); b.poly('dent', (78, 28), (81, 28), (80, 33))
    for k in range(3): b.trait('mou', [(84, 24 + k), (91, 22 + k * 2)])
    b.ell('robe2', 26, 34, 38, 43); b.ell('robe2', 58, 34, 66, 42)
    b.oeil(74, 18)
    return planche_bete(b, (120, 150, 170), mer=True, dy=10)


def phoque():    # Halichoerus grypus : corps fuselé gris tacheté, tête au long museau droit (« tête de cheval »), nageoires
    b = Bete(100, 40, dict(robe=(140, 140, 136), robe2=(108, 108, 106), tache=(70, 70, 72), nez=NOIR))
    b.poil = {'robe': (2, 0.1)}; b.mat |= {'tache', 'nez'}
    b.poly('robe2', (2, 28), (10, 20), (16, 30), (10, 36))
    b.ell('robe', 8, 10, 84, 38)
    b.poly('robe', (74, 14), (96, 18), (98, 26), (80, 32))
    b.ell('nez', 95, 19, 99, 23)
    b.poly('robe2', (54, 32), (66, 32), (60, 40))
    r = __import__('random').Random(7)
    for _ in range(22):
        x, y = r.randint(14, 80), r.randint(14, 32)
        if b.m.getpixel((x, y)) == b.i('robe'): b.ell('tache', x, y, x + 1 + r.randint(0, 1), y + 1)
    b.oeil(86, 18)
    return planche_bete(b, (120, 150, 170), mer=True, dy=12)



def pingouin():  # Pinguinus impennis (grand pingouin, éteint en 1844) : dressé, dos noir, ventre blanc, gros bec sillonné, tache blanche devant l'œil
    b = Bete(50, 96, dict(noir=(30, 30, 36), noir2=(46, 46, 54), blanc=(244, 242, 236), bec=(36, 34, 38), sillon=(220, 216, 206), pied=(40, 36, 36)))
    b.poil = {'noir': (2, 1.6)}; b.mat |= {'blanc', 'bec', 'sillon', 'pied'}
    b.ell('noir', 8, 20, 40, 88)
    b.ell('blanc', 18, 34, 40, 86)
    b.ell('noir', 16, 4, 38, 28)
    b.poly('bec', (34, 12), (48, 18), (46, 24), (34, 22)); b.trait('sillon', [(38, 15), (40, 22)]); b.trait('sillon', [(42, 16), (43, 22)])
    b.ell('blanc', 26, 10, 32, 15)
    b.poly('noir2', (10, 40), (4, 70), (12, 62))                                       # la petite aile
    b.poly('pied', (16, 88), (30, 88), (34, 93), (14, 93))
    b.oeil(31, 14)
    return planche_bete(b, (190, 196, 200), dy=0)


def poisson(b, corps, queue, dos, couleur_nageoire, ventre=None, oeil=None):
    b.poly(couleur_nageoire, *queue); b.poly(couleur_nageoire, *dos)
    b.ell('corps', *corps)
    if ventre: b.ell('ventre', *ventre)
    if oeil: b.oeil(*oeil)


def daurade():   # Sparus aurata : corps ovale haut argenté, bande dorée entre les yeux, tache sombre à l'opercule
    b = Bete(96, 50, dict(corps=(176, 184, 192), ventre=(226, 230, 232), nag=(140, 140, 150), or_=(226, 182, 60), op=(70, 70, 90)))
    b.poil = {}; b.mat |= {'or_', 'op'}
    poisson(b, (14, 4, 84, 46), [(2, 10), (18, 25), (2, 40), (8, 25)], [(30, 6), (66, 2), (70, 10), (30, 12)], 'nag', (20, 26, 80, 44))
    b.poly('corps', (76, 16), (94, 24), (92, 30), (78, 34))
    b.trait('or_', [(80, 14), (84, 22)], 2); b.ell('op', 70, 16, 75, 24)
    b.oeil(84, 21)
    return planche_bete(b, mer=True, dy=-4)


def vieille():   # Labrus bergylta : corps épais aux grosses lèvres, robe brun vert semée de points clairs
    b = Bete(92, 48, dict(corps=(132, 96, 60), ventre=(186, 150, 100), nag=(110, 76, 48), point=(232, 214, 170), levre=(170, 120, 90)))
    b.poil = {}; b.mat |= {'point', 'levre'}
    poisson(b, (14, 6, 84, 42), [(2, 10), (18, 24), (2, 38), (6, 24)], [(24, 6), (72, 4), (74, 10), (24, 12)], 'nag', (24, 24, 80, 40))
    b.ell('levre', 82, 20, 90, 28)
    r = __import__('random').Random(9)
    for _ in range(46):
        x, y = r.randint(18, 80), r.randint(10, 38)
        if b.m.getpixel((x, y)) in (b.i('corps'), b.i('ventre')): b.d.point((x, y), fill=b.i('point'))
    b.oeil(78, 18)
    return planche_bete(b, mer=True, dy=-4)


def requin_ha():  # Galeorhinus galeus : petit requin élancé gris, long museau, deux dorsales, queue à grand lobe supérieur
    b = Bete(108, 40, dict(corps=(132, 140, 150), ventre=(226, 228, 230), nag=(110, 118, 128), fente=(70, 76, 86)))
    b.mat |= {'fente'}
    b.poly('nag', (0, 2), (18, 19), (14, 22), (6, 30), (16, 21)); b.poly('nag', (46, 14), (56, 2), (60, 14)); b.poly('nag', (24, 16), (28, 10), (32, 16))
    b.poly('corps', (14, 20), (40, 12), (80, 12), (106, 20), (80, 28), (40, 28))
    b.poly('ventre', (30, 24), (80, 24), (100, 22), (80, 28), (40, 28))
    b.poly('nag', (66, 26), (74, 36), (60, 28))
    for x in (78, 81, 84): b.trait('fente', [(x, 16), (x - 1, 22)])
    b.oeil(94, 18)
    return planche_bete(b, mer=True, dy=-2)


def dauphin():   # Tursiops truncatus : dos gris, flancs plus clairs, ventre blanc, rostre court, aileron dorsal en faux
    b = Bete(110, 50, dict(corps=(120, 128, 140), flanc=(170, 176, 186), ventre=(232, 234, 236), nag=(100, 108, 120)))
    b.poly('nag', (2, 14), (14, 26), (2, 38), (10, 26)); b.poly('nag', (48, 14), (52, 0), (64, 12))
    b.poly('corps', (10, 26), (30, 14), (70, 10), (92, 18), (108, 26), (92, 32), (60, 38), (30, 34))
    b.poly('flanc', (24, 28), (70, 24), (96, 28), (70, 36), (30, 34)); b.poly('ventre', (40, 34), (88, 30), (100, 28), (80, 36), (50, 38))
    b.poly('nag', (68, 34), (78, 44), (62, 36))
    b.oeil(92, 24)
    return planche_bete(b, mer=True, dy=-4)


def coquille(p, x, y, w, h, c, stries=0, c2=None):
    p.d.ellipse((x - w, y - h, x + w, y + h), fill=c, outline=sombre(c, 0.5))
    for k in range(1, stries): p.d.arc((x - w * k / stries, y - h * k / stries, x + w * k / stries, y + h * k / stries), 200, 340, fill=c2 or sombre(c, 0.75))


def moule():     # Mytilus edulis : coquille allongée bleu noir à lignes de croissance, nacre bleutée dedans
    from planche import Planche
    p = Planche()
    pts = [(40, 40), (52, 30), (70, 36), (84, 60), (88, 96), (80, 116), (66, 118), (50, 90), (40, 60)]
    p.poly(pts, (44, 54, 84), (20, 24, 40))
    for k in range(1, 6):
        t = k / 6; p.trait([(40 + (p2[0] - 40) * t, 40 + (p2[1] - 40) * t) for p2 in pts], (70, 84, 120))
    p.d.point((54, 36), fill=(150, 170, 210)); p.d.point((60, 40), fill=(150, 170, 210))
    p.poly([(88, 130), (96, 124), (104, 132), (106, 148), (98, 152), (90, 144)], (176, 196, 220), (90, 110, 140))   # l'intérieur nacré
    return p.image()


def patelle():   # Patella vulgata : coquille conique striée en rayons, posée sur la roche
    from planche import Planche
    p = Planche()
    p.d.ellipse((20, 94, 100, 112), fill=(150, 146, 140), outline=(110, 106, 100))
    p.poly([(28, 100), (60, 52), (92, 100)], (196, 182, 156), (120, 108, 90))
    for k in range(-5, 6): p.trait([(60, 54), (60 + k * 6, 100)], (150, 134, 110))
    for y in (70, 82, 94): p.trait([(60 - (y - 52) * 0.66, y), (60 + (y - 52) * 0.66, y)], (176, 160, 134))
    return p.image()


def huitre():    # Ostrea edulis : coquille ronde et plate, rugueuse, lamelles concentriques ; nacre blanche dedans
    from planche import Planche
    p = Planche()
    coquille(p, 58, 62, 36, 32, (170, 158, 136), 7)
    for k in range(18):
        a = 2 * math.pi * k / 18; p.trait([(58 + math.cos(a) * 26, 62 + math.sin(a) * 23), (58 + math.cos(a) * 36, 62 + math.sin(a) * 32)], (140, 128, 108))
    p.d.ellipse((76, 112, 106, 140), fill=(236, 232, 224), outline=(160, 150, 130)); p.d.ellipse((88, 120, 96, 128), fill=(200, 196, 210))
    return p.image()


def crabe():     # Carcinus maenas : carapace vert sombre trapézoïdale dentée, deux pinces, huit pattes
    from planche import Planche
    p = Planche(); c = (82, 104, 56)
    for sg in (1, -1):
        for k in range(4):
            x0 = 60 + sg * 18; y0 = 66 + k * 5
            p.trait([(x0, y0), (x0 + sg * 16, y0 + 6 + k * 2), (x0 + sg * 22, y0 + 18 + k * 3)], sombre(c, 0.8), 2)
        p.trait([(60 + sg * 16, 58), (60 + sg * 28, 46)], c, 3)
        p.d.ellipse((60 + sg * 30 - 7, 34, 60 + sg * 30 + 7, 48), fill=c, outline=sombre(c, 0.5))
        p.poly([(60 + sg * 30, 34), (60 + sg * 34, 26), (60 + sg * 26, 34)], sombre(c, 0.9))
    p.poly([(36, 54), (84, 54), (90, 62), (80, 82), (40, 82), (30, 62)], c, sombre(c, 0.5))
    for x in range(36, 86, 6): p.d.point((x, 54), fill=sombre(c, 0.5))
    p.d.ellipse((50, 58, 70, 74), fill=clair(c, 0.15)); p.rond(54, 54, 1.5, NOIR); p.rond(66, 54, 1.5, NOIR)
    return p.image()


def abeille():   # Apis mellifera (dessinée grande, comme sur les planches d'insectes) : thorax velu brun, abdomen rayé, ailes
    from planche import Planche
    p = Planche()
    for a, L in ((-2.85, 40), (-2.45, 32)): p.feuille((56, 60), a, L, 9, (220, 228, 236), 'obovale', nervures=3)
    for a, L in ((-0.3, 40), (-0.7, 32)): p.feuille((68, 60), a, L, 9, (214, 222, 232), 'obovale', nervures=3)
    p.d.ellipse((44, 66, 80, 112), fill=(176, 120, 40), outline=(80, 50, 20))
    for y in (76, 86, 96, 104): p.d.chord((45, y - 6, 79, y + 4), 0, 180, fill=(52, 36, 24))
    p.d.ellipse((48, 52, 76, 72), fill=(120, 86, 50), outline=(60, 40, 20))
    for k in range(20): p.d.point((50 + (k * 7) % 24, 54 + (k * 5) % 16), fill=(180, 150, 100))
    p.d.ellipse((52, 38, 72, 54), fill=(52, 40, 30), outline=(30, 20, 16)); p.rond(55, 45, 3, (30, 26, 24)); p.rond(69, 45, 3, (30, 26, 24))
    p.trait([(58, 38), (52, 26), (48, 24)], (40, 30, 24)); p.trait([(66, 38), (72, 26), (76, 24)], (40, 30, 24))
    for sg in (1, -1):
        for k in range(3): p.trait([(62 + sg * 12, 60 + k * 5), (62 + sg * 24, 64 + k * 8), (62 + sg * 26, 74 + k * 8)], (50, 36, 26))
    p.trait([(80, 130), (100, 130)], (150, 140, 120)); p.trait([(80, 128), (80, 132)], (150, 140, 120)); p.trait([(100, 128), (100, 132)], (150, 140, 120))
    return p.image()


def frelon():    # Vespa velutina (frelon asiatique) : thorax noir, abdomen sombre à large bande orange, pattes jaunes au bout
    from planche import Planche
    p = Planche()
    for a, L in ((-2.85, 44), (-2.5, 36)): p.feuille((56, 58), a, L, 7, (200, 190, 170), 'lanceolee', nervures=3)
    for a, L in ((-0.3, 44), (-0.65, 36)): p.feuille((68, 58), a, L, 7, (196, 186, 168), 'lanceolee', nervures=3)
    p.d.ellipse((46, 64, 78, 116), fill=(36, 30, 30), outline=(16, 12, 12))
    p.d.chord((47, 92, 77, 110), 0, 180, fill=(220, 130, 40)); p.d.chord((47, 74, 77, 84), 0, 180, fill=(140, 90, 40))
    p.d.ellipse((48, 48, 76, 70), fill=(30, 26, 26), outline=(10, 8, 8))
    p.d.ellipse((50, 32, 74, 50), fill=(220, 150, 40), outline=(120, 70, 20)); p.rond(54, 39, 3.5, (40, 30, 26)); p.rond(70, 39, 3.5, (40, 30, 26))
    p.trait([(58, 32), (52, 20), (48, 18)], (30, 24, 22)); p.trait([(66, 32), (72, 20), (76, 18)], (30, 24, 22))
    for sg in (1, -1):
        for k in range(3):
            p.trait([(62 + sg * 12, 58 + k * 5), (62 + sg * 24, 62 + k * 9)], (30, 26, 26), 2); p.trait([(62 + sg * 24, 62 + k * 9), (62 + sg * 27, 72 + k * 9)], (230, 200, 60), 2)
    return p.image()


PLANCHES = {'mammouth': mammouth, 'rhinoceros': rhinoceros, 'renne': renne, 'bison-steppes': bison_steppes, 'lion-cavernes': lion_cavernes, 'hyene-cavernes': hyene_cavernes, 'renard-polaire': renard_polaire, 'lemming': lemming, 'cerf': cerf, 'loup': loup, 'aurochs': aurochs, 'boeuf': boeuf, 'mouton': mouton, 'chevreuil': chevreuil, 'sanglier': sanglier, 'ours': ours, 'renard': renard, 'lievre': lievre, 'lapin': lapin, 'castor': castor, 'loutre': loutre, 'ragondin': ragondin, 'phoque': phoque, 'pingouin': pingouin, 'daurade': daurade, 'vieille': vieille, 'requin-ha': requin_ha, 'dauphin': dauphin, 'moule': moule, 'patelle': patelle, 'huitre': huitre, 'crabe': crabe, 'abeille': abeille, 'frelon': frelon}
