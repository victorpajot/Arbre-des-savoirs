# Les 28 plantes et algues de l'île, d'après les photos et planches botaniques (Thomé, Lindman) des pages Wikipédia
# et Wikimedia Commons de chaque espèce (Victor, 2026-12-16 : pixel art, références sous les yeux).
# Arbres en 40 × 48, arbustes vers 30 × 26, herbes vers 22 × 22 : la taille dit déjà ce qu'est la plante.
import random
from moteur import Toile

TR = (104, 76, 54)          # écorce brune
TR2 = (78, 58, 44)


def touffes(s, m, boites, r=random.Random(1)):
    """Un feuillage fait de plusieurs masses rondes (le contour reste bosselé, pas une boule lisse)."""
    for b in boites: s.ell(m, *b)


def semis(s, m, x0, y0, x1, y1, n, graine):
    """Des points (fleurs, baies, reflets) semés seulement sur ce qui est déjà peint : rien ne dépasse du feuillage."""
    r = random.Random(graine); p = [(r.randint(x0, x1), r.randint(y0, y1)) for _ in range(n)]
    s.px(m, *[(x, y) for x, y in p if 0 <= x < s.W and 0 <= y < s.H and s.im.getpixel((x, y))])


def armoise():      # touffe gris argenté, feuilles très découpées, petits capitules jaunâtres
    s = Toile(22, 20, dict(f=(150, 166, 140), f2=(118, 136, 112), fl=(196, 178, 104))); s.plat |= {'fl'}
    for x, h in ((3, 6), (7, 2), (11, 0), (15, 3), (18, 7)): s.line('f2', 11, 18, x, h + 4)
    touffes(s, 'f', [(1, 8, 9, 17), (6, 3, 15, 15), (12, 6, 21, 17)])
    semis(s, 'f2', 2, 5, 19, 16, 22, 3); semis(s, 'fl', 4, 2, 18, 8, 7, 4)
    return s


def dryade():       # tapis ras à feuilles dentées, grande fleur blanche à 8 pétales et cœur jaune
    s = Toile(24, 16, dict(f=(70, 104, 58), f2=(48, 78, 44), p=(246, 244, 236), c=(232, 190, 50))); s.plat |= {'c'}
    touffes(s, 'f', [(0, 9, 10, 15), (7, 8, 17, 15), (14, 9, 23, 15)]); semis(s, 'f2', 1, 10, 22, 14, 14, 5)
    s.line('f2', 12, 12, 12, 7)
    for dx, dy in ((0, -3), (3, -2), (3, 1), (0, 2), (-3, 1), (-3, -2)): s.ell('p', 12 + dx - 2, 4 + dy - 1, 12 + dx + 1, 4 + dy + 2)
    s.ell('c', 11, 3, 13, 5)
    s.ell('p', 3, 5, 6, 8); s.px('c', (4, 6))
    return s


def bouleau_nain():  # buisson bas, petites feuilles rondes vert vif, tiges brun rouge
    s = Toile(26, 16, dict(f=(98, 150, 64), f2=(70, 118, 50), t=(120, 62, 44))); s.plat |= {'t'}
    touffes(s, 'f', [(0, 6, 9, 15), (5, 2, 15, 15), (12, 4, 21, 15), (17, 7, 25, 15)])
    semis(s, 'f2', 1, 4, 24, 14, 30, 6); s.line('t', 4, 15, 9, 9); s.line('t', 20, 15, 16, 8)
    return s


def pin_sylvestre():  # haut fût orangé, cime haute en plateaux sombres
    s = Toile(32, 48, dict(t=(186, 110, 64), t2=(140, 80, 50), f=(54, 86, 58), f2=(40, 66, 48)))
    s.rect('t', 14, 14, 17, 45); s.line('t2', 15, 30, 7, 22); s.line('t2', 17, 26, 25, 19)
    for b in ((1, 12, 15, 24), (16, 9, 31, 21), (5, 1, 25, 15), (0, 19, 11, 27), (20, 16, 31, 23)): s.ell('f', *b)
    semis(s, 'f2', 1, 2, 29, 23, 40, 7)
    return s


def noisetier():    # cépée de tiges grises, feuilles rondes, chatons jaunes pendants
    s = Toile(32, 32, dict(t=(130, 118, 100), f=(88, 140, 60), f2=(64, 110, 48), ch=(214, 190, 92))); s.plat |= {'ch'}
    for x in (10, 14, 18, 22): s.line('t', 16, 31, x, 14)
    touffes(s, 'f', [(1, 8, 13, 24), (8, 2, 22, 20), (18, 6, 31, 24)]); semis(s, 'f2', 2, 4, 29, 22, 34, 8)
    for x, y in ((6, 20), (14, 18), (24, 21), (19, 13)): s.line('ch', x, y, x, y + 3)
    return s


def chene():        # tronc court et large, grande couronne ronde et bosselée
    s = Toile(42, 44, dict(t=TR, t2=TR2, f=(78, 112, 52), f2=(58, 88, 42)))
    s.poly('t', (17, 42), (25, 42), (23, 26), (19, 26)); s.line('t2', 21, 30, 12, 22, 2); s.line('t2', 22, 28, 31, 20, 2)
    touffes(s, 'f', [(0, 12, 16, 30), (6, 2, 24, 22), (17, 1, 35, 20), (26, 10, 41, 29), (10, 14, 32, 32)])
    semis(s, 'f2', 2, 4, 39, 30, 70, 9)
    return s


def orme():         # fût droit, couronne en éventail, plus haute que large
    s = Toile(36, 46, dict(t=TR, t2=TR2, f=(84, 124, 56), f2=(62, 98, 44)))
    s.rect('t', 16, 24, 19, 44); s.line('t2', 17, 28, 8, 12, 2); s.line('t2', 18, 28, 28, 12, 2); s.line('t2', 18, 26, 18, 8)
    touffes(s, 'f', [(1, 6, 15, 24), (9, 0, 27, 18), (21, 5, 35, 24), (8, 10, 28, 28)]); semis(s, 'f2', 2, 2, 33, 26, 50, 10)
    return s


def tilleul():      # couronne dense en ogive, fleurs jaune pâle
    s = Toile(36, 46, dict(t=TR, f=(92, 138, 58), f2=(70, 110, 46), fl=(226, 216, 128))); s.plat |= {'fl'}
    s.rect('t', 16, 30, 19, 44)
    s.poly('f', (18, 0), (30, 10), (35, 24), (30, 33), (6, 33), (1, 24), (6, 10))
    touffes(s, 'f', [(1, 14, 13, 33), (23, 14, 35, 33), (8, 2, 28, 22)]); semis(s, 'f2', 2, 3, 33, 31, 55, 11); semis(s, 'fl', 4, 6, 31, 29, 18, 12)
    return s


def aulne():        # au bord de l'eau : couronne conique vert sombre, petits cônes noirs
    s = Toile(30, 44, dict(t=(96, 90, 82), f=(50, 92, 56), f2=(36, 70, 44), c=(54, 40, 34), eau=(96, 150, 176)))
    s.plat |= {'c', 'eau'}
    s.rect('t', 14, 28, 16, 41)
    s.poly('f', (15, 0), (24, 12), (29, 28), (22, 33), (8, 33), (1, 28), (6, 12)); semis(s, 'f2', 2, 2, 27, 31, 45, 13)
    semis(s, 'c', 5, 10, 25, 28, 9, 14); s.rect('eau', 4, 42, 26, 43)
    return s


def ajonc():        # buisson épineux vert sombre couvert de fleurs jaune vif
    s = Toile(28, 22, dict(f=(62, 92, 52), f2=(44, 70, 40), j=(246, 204, 40), j2=(222, 160, 30))); s.plat |= {'j', 'j2'}
    touffes(s, 'f', [(0, 8, 11, 21), (6, 2, 20, 21), (15, 6, 27, 21)]); semis(s, 'f2', 1, 4, 26, 20, 40, 15)
    semis(s, 'j', 1, 3, 26, 19, 46, 16); semis(s, 'j2', 2, 5, 25, 19, 14, 17)
    return s


def bruyere():      # touffe basse de rameaux fins, clochettes roses
    s = Toile(24, 18, dict(f=(84, 104, 66), f2=(62, 80, 52), r=(214, 120, 170), r2=(176, 84, 140))); s.plat |= {'r', 'r2'}
    for x in range(2, 23, 3): s.line('f2', 12, 17, x, 4 + (x * 7) % 5)
    touffes(s, 'f', [(1, 8, 12, 17), (8, 6, 22, 17)]); semis(s, 'r', 1, 2, 22, 12, 34, 18); semis(s, 'r2', 2, 4, 21, 13, 12, 19)
    return s


def ronce():        # arceaux de tiges, feuilles, mûres noires et rouges, quelques fleurs blanches
    s = Toile(28, 20, dict(t=(116, 64, 62), f=(70, 112, 52), f2=(52, 88, 42), m=(44, 30, 48), mr=(180, 50, 56), b=(242, 232, 236)))
    s.plat |= {'m', 'mr', 'b'}
    s.arc('t', (1, 3, 18, 30), 190, 330, 1); s.arc('t', (10, 4, 27, 30), 210, 350, 1)
    touffes(s, 'f', [(0, 9, 10, 19), (6, 5, 18, 19), (15, 8, 27, 19)]); semis(s, 'f2', 1, 7, 26, 18, 30, 20)
    s.px('m', (5, 11), (6, 11), (19, 10), (20, 10), (13, 7), (13, 8)); s.px('mr', (9, 13), (23, 12)); s.px('b', (16, 6), (3, 9), (24, 9))
    return s


def prunellier():   # buisson noir et épineux, fleurs blanches avant les feuilles, prunelles bleues
    s = Toile(28, 24, dict(t=(56, 46, 46), f=(76, 100, 60), b=(248, 246, 240), p=(70, 84, 140))); s.plat |= {'b', 'p', 't'}
    for x, y in ((4, 6), (10, 2), (16, 3), (23, 6), (26, 12)): s.line('t', 13, 23, x, y)
    touffes(s, 'f', [(1, 9, 13, 22), (9, 4, 21, 22), (16, 8, 27, 22)]); semis(s, 'b', 1, 3, 26, 18, 40, 21); semis(s, 'p', 3, 10, 25, 20, 8, 22)
    return s


def aubepine():     # petit arbre en boule, fleurs blanches en bouquets, cenelles rouges
    s = Toile(32, 32, dict(t=TR, f=(78, 120, 56), f2=(58, 96, 44), b=(248, 244, 236), r=(196, 44, 44))); s.plat |= {'b', 'r'}
    s.rect('t', 14, 20, 16, 30)
    touffes(s, 'f', [(1, 6, 14, 22), (8, 0, 24, 18), (18, 5, 31, 22), (7, 9, 25, 24)]); semis(s, 'f2', 2, 2, 29, 22, 30, 23)
    semis(s, 'b', 2, 2, 29, 20, 44, 24); semis(s, 'r', 4, 8, 27, 22, 6, 25)
    return s


def fougere():      # frondes arquées, folioles en peigne
    s = Toile(26, 20, dict(f=(96, 140, 58), f2=(70, 112, 46)))
    for (x0, y0, x1, y1) in ((13, 19, 2, 8), (13, 19, 6, 3), (13, 19, 13, 0), (13, 19, 20, 3), (13, 19, 24, 8)):
        s.line('f2', x0, y0, x1, y1)
        for k in range(1, 6):
            t = k / 6; x = round(x0 + (x1 - x0) * t); y = round(y0 + (y1 - y0) * t); s.line('f', x - 2, y - 1, x + 2, y + 1)
    return s


def fetuque():      # touffe d'herbe fine, épillets rougeâtres
    s = Toile(20, 22, dict(f=(102, 140, 72), f2=(80, 114, 58), e=(150, 100, 96))); s.plat |= {'e'}
    for x, y in ((1, 10), (4, 6), (7, 9), (10, 7), (13, 8), (16, 6), (19, 11)): s.line('f', 10, 21, x, y + 4)
    for x, y in ((4, 1), (10, 0), (15, 2)): s.line('f2', 10, 20, x, y + 3); s.px('e', (x, y), (x + 1, y + 1), (x, y + 2))
    return s


def roseau():       # hautes tiges droites, longues feuilles, plumeaux violacés au sommet
    s = Toile(22, 40, dict(t=(150, 150, 96), f=(96, 132, 70), pl=(138, 104, 110), eau=(96, 150, 176))); s.plat |= {'eau'}
    for x, h in ((4, 8), (9, 2), (14, 5), (18, 10)):
        s.line('t', x, 38, x, h + 6); s.ell('pl', x - 2, h, x + 2, h + 8)
        s.line('f', x, 30 - h // 2, x + 4, 24 - h // 2); s.line('f', x, 24, x - 3, 18)
    s.rect('eau', 0, 38, 21, 39)
    return s


def salicorne():    # tiges charnues articulées, vert virant au rouge à l'automne
    s = Toile(20, 18, dict(f=(108, 150, 70), r=(170, 72, 64), v=(80, 116, 60)))
    for x, y, m in ((3, 4, 'f'), (7, 1, 'f'), (11, 3, 'r'), (15, 2, 'f'), (18, 6, 'r')):
        s.line('v', 10, 17, x, y + 5); s.line(m, x, y, x, y + 6, 2); s.px('v', (x, y + 2), (x, y + 4))
    return s


def oyat():         # touffe raide sur la dune, feuilles enroulées vert bleuté, épis pâles
    s = Toile(24, 24, dict(f=(128, 156, 120), f2=(104, 130, 102), e=(222, 206, 150), sab=(228, 208, 160))); s.plat |= {'sab'}
    s.ell('sab', 0, 18, 23, 23)
    for x, y in ((2, 6), (5, 2), (8, 5), (11, 0), (14, 4), (17, 1), (21, 7)): s.line('f', 12, 20, x, y + 2)
    for x in (6, 12, 17): s.line('e', x, 1, x, 5)
    s.line('f2', 12, 20, 9, 9); s.line('f2', 12, 20, 16, 8)
    return s


def zostere():      # herbier sous l'eau : longs rubans verts ondulants
    s = Toile(22, 26, dict(f=(76, 124, 64), f2=(56, 98, 52), eau=(70, 130, 150))); s.plat |= {'eau'}
    for x0, p, x2 in ((3, 0, 2), (7, 11, 9), (11, 6, 12), (15, 20, 14), (18, 13, 20)): s.courbe('f' if x0 % 2 else 'f2', (x0, 24), (p, 12), (x2, 1), 0.5, 0.3)
    s.rect('eau', 0, 24, 21, 25)
    return s


def laminaire():    # grande algue brune : crampon, stipe, lame découpée en lanières
    s = Toile(22, 30, dict(f=(118, 92, 44), f2=(92, 70, 34), roc=(110, 106, 100))); s.plat |= {'roc'}
    s.ell('roc', 4, 25, 17, 29); s.line('f2', 10, 26, 11, 14, 2)
    for x in (3, 8, 14, 19): s.courbe('f', (11, 15), ((11 + x) // 2, 8), (x, 1), 1, 0.5)
    return s


def fucus():        # algue olive des rochers, rameaux fourchus, flotteurs par paires
    s = Toile(22, 22, dict(f=(118, 110, 48), f2=(92, 86, 38), v=(150, 140, 70), roc=(110, 106, 100))); s.plat |= {'roc'}
    s.ell('roc', 3, 17, 18, 21)
    for (a, b), (c, d) in (((11, 18), (5, 9)), ((11, 18), (16, 8)), ((5, 9), (2, 2)), ((5, 9), (8, 1)), ((16, 8), (13, 1)), ((16, 8), (20, 3))):
        s.line('f', a, b, c, d, 2)
    for x, y in ((6, 11), (14, 11), (4, 5), (17, 5)): s.ell('v', x - 1, y - 1, x + 1, y + 1)
    return s


def epis(s, couleur, barbe, n=5):
    for i, x in enumerate(range(3, 3 + 4 * n, 4)):
        h = 2 + (i * 5) % 4
        s.line('t', x, 27, x + (1 if i % 2 else -1), h + 7); s.ell('e', x - 1, h, x + 1, h + 7)
        if barbe: s.line('b', x, h, x + (2 if i % 2 else -2), h - 3)
    s.line('fe', 6, 22, 1, 16); s.line('fe', 15, 21, 20, 15)


def amidonnier():   # blé vêtu : épis aplatis, barbus, sur tiges dorées
    s = Toile(24, 30, dict(t=(196, 170, 92), e=(206, 160, 82), b=(216, 196, 140), fe=(150, 160, 80))); s.plat |= {'b'}
    epis(s, 'e', True); return s


def orge():         # épis à très longues barbes
    s = Toile(24, 30, dict(t=(200, 180, 100), e=(222, 196, 112), b=(236, 222, 160), fe=(140, 160, 80))); s.plat |= {'b'}
    for i, x in enumerate(range(3, 23, 4)):
        h = 5 + (i * 5) % 4
        s.line('t', x, 29, x, h + 6); s.ell('e', x - 1, h, x + 1, h + 6)
        for k in range(3): s.line('b', x - 1 + k, h + 1, x - 2 + 2 * k, h - 4)
    s.line('fe', 7, 22, 1, 15); s.line('fe', 15, 21, 21, 14)
    return s


def sarrasin():     # tiges rouges, feuilles en cœur, grappes de fleurs blanc rosé
    s = Toile(22, 24, dict(t=(170, 70, 64), f=(86, 134, 60), fl=(244, 222, 226), fl2=(226, 160, 172))); s.plat |= {'fl', 'fl2', 't'}
    for x in (5, 11, 17): s.line('t', x, 23, x + 1, 5)
    for x, y in ((2, 12), (12, 14), (14, 8), (4, 17), (17, 15)): s.poly('f', (x, y), (x + 5, y - 2), (x + 3, y + 3))
    for x, y in ((6, 2), (12, 1), (18, 3)): s.ell('fl', x - 2, y, x + 2, y + 4); s.px('fl2', (x, y + 1), (x - 1, y + 3))
    return s


def pomme_de_terre():  # touffe de feuilles composées, fleurs blanches à cœur jaune, tubercules dans la terre
    s = Toile(26, 28, dict(f=(76, 120, 56), f2=(56, 96, 44), fl=(246, 240, 236), c=(230, 196, 50), terre=(120, 92, 64), tub=(206, 170, 112)))
    s.plat |= {'fl', 'c', 'terre'}
    s.rect('terre', 0, 20, 25, 27)
    touffes(s, 'f', [(0, 7, 12, 20), (7, 2, 19, 20), (14, 6, 25, 20)]); semis(s, 'f2', 1, 4, 24, 19, 34, 26)
    for x, y in ((6, 4), (17, 3), (12, 1)): s.ell('fl', x - 1, y - 1, x + 1, y + 1); s.px('c', (x, y))
    for b in ((3, 22, 8, 25), (11, 23, 15, 26), (18, 21, 23, 25)): s.ell('tub', *b)
    return s


def baccharis():    # arbuste d'Amérique, feuilles vert gris, en automne couvert de pappus blancs cotonneux
    s = Toile(30, 28, dict(t=(120, 104, 84), f=(112, 140, 96), f2=(90, 116, 80), bl=(244, 242, 236), bl2=(222, 220, 214))); s.plat |= {'bl', 'bl2'}
    for x in (8, 15, 22): s.line('t', 15, 27, x, 14)
    touffes(s, 'f', [(0, 6, 12, 22), (7, 1, 23, 20), (17, 5, 29, 22)]); semis(s, 'f2', 1, 3, 28, 21, 26, 27)
    semis(s, 'bl', 1, 1, 28, 18, 60, 28); semis(s, 'bl2', 2, 3, 27, 18, 20, 29)
    return s


def pin_maritime():  # fût incliné à l'écorce rouge sombre crevassée, cime en parasol irrégulier
    s = Toile(38, 46, dict(t=(130, 72, 50), t2=(96, 52, 40), f=(64, 98, 56), f2=(46, 76, 44)))
    s.line('t', 15, 45, 20, 14, 3); s.line('t2', 16, 40, 18, 30); s.line('t2', 20, 16, 12, 8, 2); s.line('t2', 20, 16, 30, 9, 2)
    touffes(s, 'f', [(0, 5, 16, 15), (10, 0, 28, 12), (22, 3, 37, 14)]); semis(s, 'f2', 1, 1, 36, 14, 40, 30)
    return s


FLORE = {k: f for k, f in [('armoise', armoise), ('dryade', dryade), ('bouleau-nain', bouleau_nain), ('pin-sylvestre', pin_sylvestre),
                          ('noisetier', noisetier), ('chene', chene), ('orme', orme), ('tilleul', tilleul), ('aulne', aulne),
                          ('ajonc', ajonc), ('bruyere', bruyere), ('ronce', ronce), ('prunellier', prunellier), ('aubepine', aubepine),
                          ('fougere', fougere), ('fetuque', fetuque), ('roseau', roseau), ('salicorne', salicorne), ('oyat', oyat),
                          ('zostere', zostere), ('laminaire', laminaire), ('fucus', fucus), ('amidonnier', amidonnier), ('orge', orge),
                          ('sarrasin', sarrasin), ('pomme-de-terre', pomme_de_terre), ('baccharis', baccharis), ('pin-maritime', pin_maritime)]}
