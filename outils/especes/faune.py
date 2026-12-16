# Les 34 animaux de l'île, dessinés de profil (tête à droite) d'après les photos et reconstitutions des pages
# Wikipédia de chaque espèce (Victor, 2026-12-16 : pixel art, références sous les yeux).
from moteur import Toile

N = (40, 30, 28)            # noir des yeux et des sabots
B = (246, 242, 232)         # blanc


def mammouth():
    s = Toile(48, 42, dict(poil=(112, 70, 44), poil2=(84, 50, 32), ivoire=(236, 222, 186), oeil=N, pied=(70, 48, 36)))
    s.plat |= {'oeil'}
    s.ell('poil2', 4, 10, 34, 34)                                   # croupe basse
    s.jambe('poil2', 8, 26, 39, 5); s.jambe('poil', 24, 28, 39, 5)
    s.ell('poil', 12, 4, 40, 32)                                    # dos en pente, bosse de la tête
    s.ell('poil', 28, 2, 42, 18)                                    # dôme du crâne
    s.jambe('poil', 14, 26, 39, 5, 'pied'); s.jambe('poil2', 30, 26, 39, 5, 'pied')
    s.courbe('poil', (40, 14), (46, 26), (43, 37), 3, 1.5)          # trompe
    s.courbe('ivoire', (38, 22), (47, 30), (40, 34), 1.4, 1)        # défense recourbée
    s.px('oeil', (37, 11))
    s.poly('poil2', (6, 30), (12, 33), (18, 31), (12, 35))          # longs poils du ventre
    s.courbe('poil2', (5, 14), (2, 18), (3, 24), 1, 0.6)            # queue
    return s


def rhinoceros():
    s = Toile(46, 30, dict(poil=(150, 116, 80), poil2=(120, 88, 58), corne=(206, 190, 160), oeil=N, pied=(80, 60, 44)))
    s.plat |= {'oeil'}
    s.jambe('poil2', 9, 18, 27, 4); s.jambe('poil2', 28, 18, 27, 4)
    s.ell('poil', 4, 5, 36, 23)
    s.ell('poil2', 20, 3, 30, 12)                                   # bosse des épaules
    s.poly('poil', (30, 9), (42, 14), (44, 20), (34, 22), (28, 18))  # tête basse
    s.poly('corne', (40, 13), (46, 4), (44, 14))                    # grande corne avant
    s.poly('corne', (37, 11), (39, 7), (39, 12))
    s.jambe('poil', 12, 18, 27, 4, 'pied'); s.jambe('poil', 25, 18, 27, 4, 'pied')
    s.px('oeil', (36, 14))
    s.poly('poil2', (8, 20), (20, 23), (14, 25))
    return s


def renne():
    s = Toile(36, 36, dict(robe=(132, 116, 96), robe2=(96, 84, 70), cou=(226, 220, 204), bois=(176, 148, 110), oeil=N, sabot=(60, 48, 40)))
    s.plat |= {'oeil', 'bois'}
    s.jambe('robe2', 8, 22, 33, 2); s.jambe('robe2', 22, 22, 33, 2)
    s.ell('robe', 4, 14, 28, 25)
    s.poly('cou', (22, 16), (27, 8), (31, 10), (28, 20))
    s.poly('robe', (27, 6), (34, 9), (33, 12), (28, 11))            # tête
    for p in (((28, 6), (24, 1), (21, 3)), ((29, 6), (31, 0), (34, 2))):
        s.line('bois', p[0][0], p[0][1], p[1][0], p[1][1]); s.line('bois', p[1][0], p[1][1], p[2][0], p[2][1])
    s.px('bois', (26, 3), (25, 4), (31, 3), (33, 4), (27, 7))
    s.jambe('robe', 10, 22, 33, 2, 'sabot'); s.jambe('robe', 24, 22, 33, 2, 'sabot')
    s.px('oeil', (30, 8)); s.px('cou', (4, 17), (5, 18))
    return s


def bison_steppes():
    s = Toile(46, 34, dict(robe=(140, 98, 62), crin=(86, 56, 36), tete=(70, 46, 32), corne=(214, 200, 170), oeil=(240, 230, 200), sabot=(46, 36, 30)))
    s.plat |= {'oeil'}
    s.jambe('robe', 10, 22, 31, 4); s.jambe('robe', 28, 22, 31, 4)
    s.ell('robe', 4, 10, 34, 27)
    s.ell('crin', 20, 3, 38, 26)                                    # bosse et toison de l'avant
    s.poly('tete', (34, 11), (44, 15), (43, 24), (36, 26), (33, 20))  # tête basse et barbe
    s.courbe('corne', (39, 12), (44, 9), (45, 4), 1.2, 0.6)         # longues cornes en croissant
    s.courbe('corne', (37, 12), (34, 8), (35, 4), 1, 0.5)
    s.jambe('crin', 13, 22, 31, 4, 'sabot'); s.jambe('crin', 30, 22, 31, 4, 'sabot')
    s.px('oeil', (40, 15))
    s.courbe('crin', (5, 14), (2, 18), (3, 22), 0.8, 0.6)
    return s


def lion_cavernes():
    s = Toile(42, 26, dict(robe=(196, 160, 112), robe2=(170, 132, 88), ventre=(226, 204, 166), oeil=N, nez=(110, 70, 56)))
    s.plat |= {'oeil', 'nez'}
    s.jambe('robe2', 9, 14, 23, 3); s.jambe('robe2', 27, 14, 23, 3)
    s.ell('robe', 5, 6, 34, 18)
    s.ell('robe', 28, 2, 40, 13)                                    # tête sans crinière
    s.poly('ventre', (36, 8), (41, 9), (40, 12), (35, 12))
    s.jambe('robe', 12, 14, 23, 3); s.jambe('robe', 30, 13, 23, 3)
    s.courbe('robe2', (6, 9), (0, 12), (2, 20), 1, 0.8); s.ell('robe2', 0, 18, 3, 21)
    s.px('oeil', (35, 6)); s.px('nez', (40, 8)); s.px('robe2', (31, 2), (32, 1))
    return s


def hyene_cavernes():
    s = Toile(38, 28, dict(robe=(172, 146, 104), tache=(96, 76, 54), crin=(84, 66, 48), oeil=N, nez=(40, 32, 30)))
    s.plat |= {'oeil', 'nez', 'tache'}
    s.jambe('robe', 9, 15, 25, 3); s.jambe('robe', 25, 12, 25, 3)
    s.poly('robe', (6, 13), (24, 5), (30, 7), (30, 17), (8, 19))     # dos qui descend vers l'arrière
    s.poly('crin', (16, 7), (24, 4), (28, 5), (20, 9))
    s.ell('robe', 27, 3, 37, 12)
    s.ell('crin', 28, 1, 31, 5)                                     # oreille ronde
    s.jambe('robe', 12, 15, 25, 3); s.jambe('robe', 28, 12, 25, 3)
    s.px('tache', (10, 14), (14, 12), (18, 15), (21, 10), (24, 14), (12, 17), (17, 11), (26, 10))
    s.px('oeil', (32, 6)); s.px('nez', (37, 8))
    s.courbe('crin', (7, 14), (4, 16), (4, 20), 0.8, 0.6)
    return s


def renard_polaire():
    s = Toile(30, 20, dict(poil=(236, 236, 232), poil2=(206, 206, 204), oeil=N, nez=N))
    s.plat |= {'oeil', 'nez'}
    s.jambe('poil2', 9, 11, 17, 2); s.jambe('poil2', 18, 11, 17, 2)
    s.ell('poil', 6, 5, 23, 14)
    s.courbe('poil', (7, 9), (1, 8), (2, 15), 3, 2)                 # queue touffue
    s.ell('poil', 19, 2, 28, 10); s.poly('poil', (20, 3), (21, 0), (23, 3)); s.poly('poil', (24, 3), (26, 0), (27, 4))
    s.jambe('poil', 11, 11, 17, 2); s.jambe('poil', 20, 11, 17, 2)
    s.px('oeil', (24, 5)); s.px('nez', (28, 7))
    return s


def lemming():
    s = Toile(16, 11, dict(poil=(150, 128, 104), ventre=(214, 200, 180), oeil=N, patte=(120, 96, 80)))
    s.plat |= {'oeil'}
    s.ell('poil', 1, 2, 13, 9)
    s.chord('ventre', (2, 4, 13, 10), 0, 180)
    s.ell('poil', 9, 2, 15, 7)
    s.px('oeil', (12, 4)); s.px('patte', (4, 9), (11, 9)); s.px('poil', (10, 1))
    return s


def aurochs():
    s = Toile(46, 34, dict(robe=(54, 38, 32), raie=(196, 170, 120), corne=(232, 220, 196), pointe=(50, 44, 40), museau=(210, 196, 170), oeil=(20, 14, 12), sabot=(30, 24, 22)))
    s.plat |= {'oeil', 'raie'}
    s.jambe('robe', 9, 20, 31, 4); s.jambe('robe', 27, 20, 31, 4)
    s.ell('robe', 3, 8, 34, 25)
    s.ell('robe', 22, 5, 38, 23)
    s.poly('robe', (33, 9), (43, 13), (43, 20), (36, 21))            # tête
    s.poly('museau', (40, 15), (44, 15), (44, 19), (40, 20))
    s.courbe('corne', (36, 9), (40, 1), (45, 2), 1.3, 0.7); s.px('pointe', (45, 2), (44, 2))
    s.line('raie', 8, 9, 30, 6)                                     # raie claire du dos
    s.jambe('robe', 12, 20, 31, 4, 'sabot'); s.jambe('robe', 30, 20, 31, 4, 'sabot')
    s.px('oeil', (38, 12))
    s.courbe('robe', (4, 11), (1, 17), (2, 24), 0.8, 0.6)
    return s


def cerf():
    s = Toile(36, 38, dict(robe=(150, 96, 60), robe2=(120, 74, 46), crin=(96, 66, 48), bois=(190, 164, 120), oeil=N, sabot=(50, 38, 32), fesse=(214, 186, 140)))
    s.plat |= {'oeil', 'bois'}
    s.jambe('robe2', 8, 24, 35, 2); s.jambe('robe2', 22, 24, 35, 2)
    s.ell('robe', 4, 16, 28, 27); s.ell('fesse', 3, 18, 7, 23)
    s.poly('crin', (21, 18), (26, 9), (31, 11), (28, 22))
    s.poly('robe', (27, 8), (34, 11), (33, 14), (28, 13))
    s.line('bois', 28, 8, 22, 1); s.line('bois', 22, 1, 19, 2); s.line('bois', 30, 8, 30, 0); s.px('bois', (24, 5), (23, 6), (26, 4), (25, 3), (31, 1), (32, 2), (29, 3))
    s.jambe('robe', 10, 24, 35, 2, 'sabot'); s.jambe('robe', 24, 24, 35, 2, 'sabot')
    s.px('oeil', (30, 10))
    return s


def chevreuil():
    s = Toile(28, 28, dict(robe=(168, 96, 52), robe2=(140, 78, 42), museau=(54, 40, 34), bois=(170, 150, 120), oeil=N, sabot=(50, 38, 32), fesse=(236, 228, 214)))
    s.plat |= {'oeil', 'bois', 'museau'}
    s.jambe('robe2', 6, 16, 25, 2); s.jambe('robe2', 17, 16, 25, 2)
    s.ell('robe', 3, 10, 21, 19); s.ell('fesse', 2, 11, 5, 15)
    s.poly('robe', (16, 11), (20, 4), (23, 6), (21, 14))
    s.poly('robe', (20, 3), (27, 6), (26, 8), (21, 7)); s.px('museau', (26, 6), (26, 7))
    s.line('bois', 21, 3, 20, 0); s.line('bois', 22, 3, 23, 0)
    s.jambe('robe', 8, 16, 25, 2, 'sabot'); s.jambe('robe', 19, 16, 25, 2, 'sabot')
    s.px('oeil', (23, 4))
    return s


def sanglier():
    s = Toile(34, 24, dict(soie=(74, 62, 54), soie2=(56, 46, 40), groin=(120, 96, 86), defense=(232, 224, 204), oeil=N, sabot=(36, 30, 28)))
    s.plat |= {'oeil'}
    s.jambe('soie2', 8, 14, 21, 3); s.jambe('soie2', 21, 14, 21, 3)
    s.ell('soie', 3, 4, 26, 18)
    s.poly('soie2', (10, 4), (22, 2), (24, 5), (12, 6))              # crinière dressée
    s.poly('soie', (22, 5), (32, 11), (32, 14), (24, 16))            # hure en coin
    s.rect('groin', 31, 11, 33, 14)
    s.px('defense', (30, 13), (30, 12), (31, 11))
    s.jambe('soie', 11, 14, 21, 3, 'sabot'); s.jambe('soie', 23, 14, 21, 3, 'sabot')
    s.px('oeil', (26, 8)); s.px('soie2', (24, 4), (25, 3))
    s.px('soie2', (3, 9), (2, 10), (2, 11))
    return s


def loup():
    s = Toile(36, 26, dict(poil=(148, 136, 120), dos=(92, 86, 80), ventre=(214, 204, 186), oeil=(196, 150, 60), nez=N))
    s.plat |= {'oeil', 'nez'}
    s.jambe('poil', 9, 13, 23, 2); s.jambe('poil', 23, 13, 23, 2)
    s.ell('poil', 6, 6, 28, 16)
    s.poly('dos', (8, 6), (26, 5), (28, 8), (10, 9))
    s.courbe('dos', (7, 9), (2, 14), (3, 19), 1.6, 1.2)
    s.ell('poil', 24, 2, 33, 11); s.poly('poil', (30, 6), (35, 8), (34, 10), (30, 10)); s.poly('dos', (25, 3), (26, 0), (28, 3))
    s.poly('ventre', (28, 8), (34, 9), (33, 11), (28, 11))
    s.jambe('poil', 12, 13, 23, 2); s.jambe('poil', 26, 13, 23, 2)
    s.px('oeil', (29, 5)); s.px('nez', (35, 8))
    return s


def ours():
    s = Toile(42, 30, dict(poil=(104, 70, 46), poil2=(80, 52, 34), museau=(150, 116, 84), oeil=N, nez=N))
    s.plat |= {'oeil', 'nez'}
    s.jambe('poil2', 8, 17, 27, 5); s.jambe('poil2', 26, 17, 27, 5)
    s.ell('poil', 3, 5, 33, 23)
    s.ell('poil2', 16, 3, 30, 14)                                   # bosse des épaules
    s.ell('poil', 28, 7, 39, 17); s.ell('poil2', 29, 5, 33, 9)
    s.poly('museau', (36, 11), (41, 12), (41, 15), (36, 16)); s.px('nez', (41, 12))
    s.jambe('poil', 11, 17, 27, 5); s.jambe('poil', 29, 17, 27, 5)
    s.px('oeil', (35, 10))
    return s


def renard():
    s = Toile(32, 20, dict(poil=(208, 104, 40), poil2=(176, 84, 32), blanc=B, patte=(54, 40, 34), oeil=N, nez=N))
    s.plat |= {'oeil', 'nez'}
    s.jambe('patte', 9, 11, 17, 2); s.jambe('patte', 19, 11, 17, 2)
    s.ell('poil', 6, 5, 24, 13)
    s.courbe('poil2', (7, 8), (1, 9), (1, 15), 2.8, 2); s.ell('blanc', 0, 15, 3, 17)
    s.ell('poil', 20, 2, 29, 10); s.poly('poil', (21, 3), (22, 0), (24, 3)); s.poly('poil', (25, 3), (27, 0), (27, 4))
    s.poly('blanc', (24, 7), (31, 7), (29, 10), (24, 10)); s.px('nez', (31, 7))
    s.jambe('patte', 11, 11, 17, 2); s.jambe('patte', 21, 11, 17, 2)
    s.px('oeil', (26, 5))
    return s


def lievre():
    s = Toile(24, 20, dict(poil=(168, 134, 96), poil2=(130, 100, 70), blanc=B, oeil=(196, 120, 40), noir=N))
    s.plat |= {'oeil', 'noir'}
    s.ell('poil2', 1, 10, 10, 17)                                   # grande cuisse
    s.ell('poil', 3, 8, 17, 16)
    s.rect('poil2', 2, 16, 8, 17)                                   # long pied arrière
    s.ell('poil', 13, 6, 21, 13)
    s.poly('poil', (14, 7), (9, 0), (11, 0), (16, 7)); s.poly('poil2', (16, 7), (13, 0), (15, 0), (18, 7))   # longues oreilles
    s.px('noir', (9, 0), (10, 0), (13, 0), (14, 0))
    s.rect('poil', 16, 14, 17, 17); s.px('blanc', (2, 10))
    s.px('oeil', (18, 8)); s.px('noir', (21, 10))
    return s


def castor():
    s = Toile(30, 16, dict(poil=(110, 72, 44), poil2=(84, 54, 34), queue=(60, 52, 50), dent=(230, 140, 50), oeil=N, nez=N))
    s.plat |= {'oeil', 'nez', 'dent'}
    s.ell('queue', 0, 9, 10, 13)                                    # queue plate
    s.ell('poil', 5, 3, 24, 14)
    s.ell('poil', 19, 4, 28, 12); s.px('nez', (28, 7)); s.px('dent', (27, 10), (27, 11))
    s.rect('poil2', 10, 12, 12, 14); s.rect('poil2', 20, 11, 22, 14)
    s.px('oeil', (24, 6)); s.px('poil2', (22, 4))
    return s


def loutre():
    s = Toile(34, 16, dict(poil=(110, 80, 58), poil2=(84, 60, 44), gorge=(200, 180, 150), oeil=N, nez=N))
    s.plat |= {'oeil', 'nez'}
    s.courbe('poil2', (8, 9), (3, 11), (0, 13), 2.4, 1)            # queue épaisse et effilée
    s.ell('poil', 6, 4, 28, 13)
    s.ell('poil', 24, 3, 33, 10); s.poly('gorge', (26, 8), (32, 8), (30, 11), (26, 11)); s.px('nez', (33, 6))
    s.rect('poil2', 10, 12, 12, 14); s.rect('poil2', 22, 11, 24, 14)
    s.px('oeil', (29, 5)); s.px('poil2', (26, 3))
    return s


def pingouin():
    s = Toile(20, 30, dict(noir=(36, 34, 40), blanc=B, tache=B, bec=(30, 28, 32), raie=(210, 206, 200), oeil=(60, 40, 30), pied=(40, 36, 36)))
    s.plat |= {'oeil', 'tache', 'raie'}
    s.ell('noir', 3, 6, 15, 27)
    s.ell('blanc', 6, 12, 15, 27)                                   # ventre blanc
    s.ell('noir', 7, 1, 16, 10)
    s.poly('bec', (15, 2), (20, 4), (20, 8), (15, 9)); s.line('raie', 17, 5, 17, 7)
    s.ell('tache', 10, 3, 13, 6)                                    # tache blanche devant l'œil
    s.px('oeil', (14, 4))
    s.poly('noir', (4, 12), (2, 20), (5, 22))                       # aileron
    s.rect('pied', 6, 27, 8, 28); s.rect('pied', 11, 27, 13, 28)
    return s


def phoque():
    s = Toile(38, 16, dict(robe=(150, 146, 138), tache=(84, 80, 78), ventre=(212, 206, 194), oeil=N))
    s.plat |= {'oeil', 'tache'}
    s.poly('robe', (0, 10), (6, 6), (4, 14))                        # nageoires arrière
    s.ell('robe', 3, 5, 30, 14)
    s.chord('ventre', (5, 8, 30, 15), 0, 180)
    s.ell('robe', 25, 2, 36, 11)                                    # tête au long museau
    s.px('tache', (9, 7), (13, 9), (17, 6), (20, 9), (11, 11), (23, 7))
    s.px('oeil', (31, 5)); s.px('tache', (36, 7))
    s.poly('robe', (20, 12), (24, 15), (18, 15))
    return s


def dauphin():
    s = Toile(42, 18, dict(robe=(110, 122, 134), ventre=(214, 218, 222), oeil=N), sol=False)
    s.plat |= {'oeil'}
    s.poly('robe', (0, 3), (6, 8), (0, 12))                         # caudale
    s.ell('robe', 4, 5, 36, 14)
    s.poly('ventre', (14, 11), (34, 10), (28, 14), (14, 14))
    s.ell('robe', 30, 5, 38, 12)                                    # melon
    s.poly('robe', (36, 9), (41, 10), (41, 11), (36, 12))            # rostre court
    s.poly('robe', (18, 6), (22, 0), (24, 6))                       # dorsale
    s.poly('robe', (24, 12), (27, 17), (29, 12))
    s.px('oeil', (32, 8))
    return s


def daurade():
    s = Toile(28, 16, dict(ecaille=(176, 184, 192), dos=(110, 120, 134), or_=(226, 190, 70), oeil=N), sol=False)
    s.plat |= {'oeil', 'or_'}
    s.poly('dos', (0, 3), (5, 8), (0, 13))
    s.ell('ecaille', 3, 2, 26, 14)
    s.chord('dos', (3, 2, 26, 14), 180, 360)
    s.line('or_', 20, 5, 23, 5)                                     # sourcil doré
    s.poly('dos', (8, 3), (14, 0), (18, 3))
    s.px('oeil', (21, 6)); s.px('dos', (25, 8))
    return s


def vieille():
    s = Toile(28, 16, dict(robe=(150, 90, 56), tache=(234, 214, 170), nageoire=(120, 70, 46), oeil=N), sol=False)
    s.plat |= {'oeil', 'tache'}
    s.poly('nageoire', (0, 4), (5, 8), (0, 12))
    s.ell('robe', 3, 3, 26, 13)
    s.poly('nageoire', (6, 3), (20, 2), (20, 4), (6, 5))
    s.px('tache', (8, 7), (11, 9), (14, 6), (16, 9), (19, 7), (10, 11), (13, 11), (17, 11), (22, 10))
    s.px('oeil', (22, 6))
    return s


def requin_ha():
    s = Toile(46, 16, dict(robe=(126, 132, 138), ventre=(222, 224, 226), oeil=N), sol=False)
    s.plat |= {'oeil'}
    s.poly('robe', (0, 2), (8, 8), (2, 12), (5, 8))                 # caudale
    s.poly('robe', (6, 7), (40, 5), (45, 8), (40, 11), (6, 9))
    s.poly('ventre', (14, 9), (40, 9), (36, 11), (14, 10))
    s.poly('robe', (22, 6), (26, 1), (28, 6)); s.poly('robe', (12, 7), (14, 4), (15, 7))
    s.poly('robe', (28, 10), (32, 15), (33, 10))
    s.px('oeil', (40, 7))
    return s


def moule():
    s = Toile(14, 20, dict(coq=(40, 44, 70), coq2=(70, 80, 112), nacre=(140, 150, 190)))
    s.plat |= {'nacre'}
    s.poly('coq', (6, 1), (12, 8), (11, 17), (6, 19), (2, 14), (3, 4))
    s.poly('coq2', (6, 2), (10, 8), (9, 15), (6, 17), (4, 12))
    s.px('nacre', (6, 4), (7, 7), (8, 11))
    return s


def patelle():
    s = Toile(16, 11, dict(coq=(176, 168, 150), raie=(120, 112, 100)))
    s.plat |= {'raie'}
    s.poly('coq', (0, 9), (7, 1), (9, 1), (15, 9))
    s.line('raie', 7, 2, 4, 8); s.line('raie', 9, 2, 12, 8); s.line('raie', 8, 2, 8, 8)
    return s


def crabe():
    s = Toile(22, 14, dict(carapace=(98, 112, 60), carapace2=(74, 86, 46), patte=(120, 116, 64), pince=(150, 120, 60), oeil=N))
    s.plat |= {'oeil'}
    for x0, x1 in ((3, 0), (6, 2), (15, 19), (18, 21)):
        s.line('patte', x0, 8, x1, 12)
    s.chord('carapace', (2, 1, 19, 13), 180, 360); s.rect('carapace', 2, 6, 19, 8)
    s.line('carapace2', 4, 8, 17, 8)
    s.ell('pince', 0, 2, 4, 6); s.ell('pince', 17, 2, 21, 6)
    s.px('oeil', (8, 2), (13, 2))
    return s


def huitre():
    s = Toile(18, 15, dict(coq=(150, 140, 120), coq2=(118, 108, 92), bord=(196, 186, 166)))
    s.plat |= {'bord'}
    s.ell('coq', 1, 2, 16, 13)
    s.arc('coq2', (3, 4, 14, 11), 200, 340); s.arc('coq2', (4, 6, 13, 12), 200, 340)
    s.arc('bord', (1, 2, 16, 13), 20, 160)
    return s


def mouton():
    s = Toile(30, 24, dict(laine=(232, 226, 210), laine2=(204, 196, 178), tete=(60, 52, 48), oeil=(200, 180, 120), patte=(60, 52, 48)))
    s.plat |= {'oeil'}
    s.jambe('patte', 7, 14, 21, 2); s.jambe('patte', 18, 14, 21, 2)
    s.ell('laine', 3, 4, 25, 17)
    for x, y in ((5, 5), (11, 3), (17, 4), (8, 12), (15, 13)): s.ell('laine2', x, y, x + 4, y + 3)
    s.poly('tete', (22, 6), (29, 9), (28, 13), (22, 12)); s.poly('tete', (22, 7), (20, 6), (22, 9))
    s.jambe('patte', 9, 14, 21, 2); s.jambe('patte', 20, 14, 21, 2)
    s.px('oeil', (25, 8))
    return s


def boeuf():
    s = Toile(42, 32, dict(robe=(184, 140, 96), robe2=(152, 110, 72), blanc=(236, 228, 214), corne=(220, 210, 190), museau=(80, 60, 54), oeil=N, sabot=(50, 40, 34)))
    s.plat |= {'oeil'}
    s.jambe('robe2', 8, 19, 29, 3); s.jambe('robe2', 25, 19, 29, 3)
    s.ell('robe', 3, 7, 33, 23)
    s.poly('robe', (29, 8), (39, 12), (39, 19), (32, 20))
    s.poly('museau', (37, 15), (41, 15), (41, 19), (37, 19))
    s.courbe('corne', (34, 10), (35, 6), (38, 6), 0.9, 0.5)
    s.poly('blanc', (10, 20), (24, 21), (18, 23))
    s.jambe('robe', 11, 19, 29, 3, 'sabot'); s.jambe('robe', 28, 19, 29, 3, 'sabot')
    s.courbe('robe2', (4, 10), (1, 16), (2, 24), 0.7, 0.6)
    s.px('oeil', (34, 12))
    return s


def lapin():
    s = Toile(18, 16, dict(poil=(150, 126, 100), poil2=(120, 98, 76), blanc=B, oeil=N))
    s.plat |= {'oeil'}
    s.ell('poil', 1, 6, 13, 14)
    s.ell('poil2', 1, 9, 7, 14)
    s.ell('poil', 9, 4, 17, 11)
    s.poly('poil', (10, 5), (9, 0), (11, 0), (12, 5)); s.poly('poil2', (12, 5), (12, 0), (14, 1), (14, 5))
    s.px('blanc', (0, 9), (1, 8)); s.px('oeil', (14, 6))
    return s


def ragondin():
    s = Toile(30, 16, dict(poil=(104, 86, 64), poil2=(80, 66, 50), queue=(70, 62, 56), dent=(232, 140, 40), moust=(226, 222, 210), oeil=N))
    s.plat |= {'oeil', 'dent', 'moust'}
    s.courbe('queue', (6, 11), (2, 12), (0, 14), 1.2, 0.6)          # queue ronde
    s.ell('poil', 4, 3, 22, 14)
    s.ell('poil', 17, 4, 27, 12); s.px('dent', (26, 10), (26, 11))
    s.line('moust', 25, 9, 29, 8); s.line('moust', 25, 10, 29, 11)
    s.rect('poil2', 8, 12, 10, 14); s.rect('poil2', 18, 11, 20, 14)
    s.px('oeil', (22, 6)); s.px('poil2', (19, 4))
    return s


def abeille():
    s = Toile(16, 12, dict(corps=(70, 52, 36), raie=(150, 118, 70), aile=(214, 226, 236), oeil=N), sol=False)
    s.plat |= {'oeil', 'raie'}
    s.ell('aile', 5, 0, 11, 4)
    s.ell('corps', 1, 4, 9, 10); s.line('raie', 3, 5, 3, 9); s.line('raie', 6, 4, 6, 10)
    s.ell('corps', 8, 4, 12, 9); s.ell('corps', 11, 4, 15, 8)
    s.px('oeil', (13, 5))
    return s


def frelon():
    s = Toile(18, 12, dict(corps=(40, 34, 32), orange=(226, 150, 40), aile=(184, 160, 120), patte=(236, 200, 70), oeil=(140, 60, 40)), sol=False)
    s.plat |= {'oeil'}
    s.ell('aile', 5, 0, 12, 4)
    s.ell('corps', 0, 4, 9, 10); s.ell('orange', 0, 5, 3, 9)        # bout de l'abdomen orangé
    s.ell('corps', 8, 4, 13, 9); s.ell('corps', 12, 3, 17, 8)
    s.px('patte', (10, 10), (11, 11), (7, 10)); s.px('oeil', (15, 5))
    return s


FAUNE = {"mammouth": mammouth, "rhinoceros": rhinoceros, "renne": renne, "bison-steppes": bison_steppes,
         "lion-cavernes": lion_cavernes, "hyene-cavernes": hyene_cavernes, "renard-polaire": renard_polaire,
         "lemming": lemming, "aurochs": aurochs, "cerf": cerf, "chevreuil": chevreuil, "sanglier": sanglier, "loup": loup,
         "ours": ours, "renard": renard, "lievre": lievre, "castor": castor, "loutre": loutre, "pingouin": pingouin,
         "phoque": phoque, "dauphin": dauphin, "daurade": daurade, "vieille": vieille, "requin-ha": requin_ha,
         "moule": moule, "patelle": patelle, "crabe": crabe, "huitre": huitre, "mouton": mouton, "boeuf": boeuf,
         "lapin": lapin, "ragondin": ragondin, "abeille": abeille, "frelon": frelon}
