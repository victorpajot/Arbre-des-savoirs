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


def armoise():      # touffe dressée de tiges raides, feuillage très découpé vert grisé, longues grappes de
    # minuscules capitules jaunâtres au sommet
    s = Toile(22, 26, dict(t=(112, 120, 92), f=(132, 160, 108), f2=(98, 126, 86), fl=(206, 186, 108)))
    s.contour = False
    s.plat |= {'t', 'f', 'f2', 'fl'}
    s.ell('f2', 4, 18, 18, 25)                     # la base feuillue de la touffe
    for i, (x, top) in enumerate(((4, 7), (8, 2), (11, 0), (15, 3), (18, 8))):
        s.line('t', 11, 24, x, top + 3)
        for y in range(top + 5, 20, 3):            # feuilles en plumes, une de chaque côté, en quinconce
            xx = round(11 + (x - 11) * (24 - y) / (21 - top)); s.px('f', (xx - 1, y), (xx - 2, y - 1)); s.px('f', (xx + 1, y + 1), (xx + 2, y))
        s.px('fl', (x, top), (x, top + 1), (x - 1, top + 2), (x + 1, top + 3), (x, top + 3))
    for x, y in ((6, 20), (10, 19), (14, 20), (16, 22), (8, 22)): s.px('f', (x, y), (x + 1, y - 1))
    return s

def dryade():       # tapis ras à feuilles dentées, grande fleur blanche à 8 pétales et cœur jaune
    s = Toile(24, 16, dict(f=(70, 104, 58), f2=(48, 78, 44), p=(246, 244, 236), c=(232, 190, 50))); s.plat |= {'c'}
    touffes(s, 'f', [(0, 9, 10, 15), (7, 8, 17, 15), (14, 9, 23, 15)]); semis(s, 'f2', 1, 10, 22, 14, 14, 5)
    s.line('f2', 12, 12, 12, 7)
    for dx, dy in ((0, -3), (3, -2), (3, 1), (0, 2), (-3, 1), (-3, -2)): s.ell('p', 12 + dx - 2, 4 + dy - 1, 12 + dx + 1, 4 + dy + 2)
    s.ell('c', 11, 3, 13, 5)
    s.ell('p', 3, 5, 6, 8); s.px('c', (4, 6))
    return s


def bouleau_nain():  # arbrisseau rampant : tapis de tiges brun rouge et de petites feuilles rondes vert vif
    s = Toile(28, 14, dict(t=(120, 62, 44), f=(124, 176, 76), f2=(70, 118, 50)))
    s.plat |= {'t', 'f'}
    for b in ((0, 6, 12, 13), (7, 3, 20, 13), (16, 5, 27, 13)): s.ell('f2', *b)
    for x, y in ((3, 8), (6, 6), (9, 9), (11, 5), (14, 7), (17, 4), (19, 8), (22, 6), (24, 9), (5, 11), (13, 10), (20, 11), (16, 9)):
        s.px('f', (x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1))   # une feuille ronde
    s.px('t', (8, 4), (9, 3), (18, 2), (19, 3), (26, 5))
    return s

def pin_sylvestre():  # très haut fût droit, orangé dans sa partie haute, nu sur les deux tiers ; petite cime
    # sombre en plateaux tout en haut
    s = Toile(30, 50, dict(t=(196, 116, 66), t2=(120, 84, 66), f=(52, 84, 58), f2=(38, 64, 46)))
    s.rect('t2', 13, 30, 16, 47); s.rect('t', 13, 8, 16, 30); s.rect('t', 22, 16, 23, 47)
    s.line('t', 15, 14, 7, 9); s.line('t', 15, 12, 24, 7)
    for b in ((2, 4, 13, 11), (15, 1, 28, 9), (6, 0, 20, 7), (0, 8, 9, 13), (17, 12, 29, 18), (21, 8, 29, 13)): s.ell('f', *b)
    semis(s, 'f2', 1, 1, 28, 17, 30, 7)
    return s

def noisetier():    # cépée : de nombreuses tiges grises qui partent du pied, feuilles rondes en touffes,
    # chatons jaunes pendants à la fin de l'hiver
    s = Toile(32, 34, dict(t=(140, 128, 110), f=(96, 148, 62), f2=(70, 116, 48), ch=(222, 196, 90)))
    s.contour = False
    s.plat |= {'ch', 't'}
    for x0, x, y in ((12, 4, 14), (14, 9, 8), (16, 15, 6), (18, 21, 8), (20, 27, 14)): s.line('t', x0, 33, x, y)
    for b in ((0, 6, 9, 16), (5, 1, 14, 11), (11, 0, 21, 9), (18, 1, 27, 11), (23, 6, 31, 16), (2, 13, 10, 20), (22, 13, 30, 20)): s.ell('f', *b)
    semis(s, 'f2', 1, 1, 30, 19, 40, 8)
    for x, y in ((4, 15), (10, 10), (17, 8), (24, 11), (28, 15), (13, 20)): s.line('ch', x, y, x, y + 3)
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


def aulne():        # au bord de l'eau : plusieurs troncs gris, couronne ovale irrégulière vert sombre,
    # petits cônes noirs qui restent l'hiver
    s = Toile(32, 44, dict(t=(110, 104, 96), f=(56, 98, 58), f2=(40, 76, 46), c=(46, 34, 30), eau=(96, 150, 176)))
    s.plat |= {'c', 'eau', 't'}
    s.line('t', 15, 41, 13, 22); s.line('t', 17, 41, 19, 20); s.line('t', 14, 30, 9, 20)
    for b in ((4, 6, 18, 24), (12, 1, 27, 20), (2, 15, 14, 30), (16, 12, 30, 30), (8, 10, 24, 32)): s.ell('f', *b)
    semis(s, 'f2', 3, 3, 29, 31, 60, 13); semis(s, 'c', 4, 6, 28, 28, 10, 14); s.rect('eau', 3, 41, 29, 42)
    return s

def ajonc():        # buisson épineux vert sombre couvert de fleurs jaune vif
    s = Toile(28, 22, dict(f=(62, 92, 52), f2=(44, 70, 40), j=(246, 204, 40), j2=(222, 160, 30))); s.plat |= {'j', 'j2'}
    touffes(s, 'f', [(0, 8, 11, 21), (6, 2, 20, 21), (15, 6, 27, 21)]); semis(s, 'f2', 1, 4, 26, 20, 40, 15)
    semis(s, 'j', 1, 3, 26, 19, 46, 16); semis(s, 'j2', 2, 5, 25, 19, 14, 17)
    return s


def bruyere():      # sous-arbrisseau bas aux rameaux dressés, chacun terminé par un épi de clochettes roses
    s = Toile(26, 18, dict(t=(92, 74, 60), f=(78, 100, 64), f2=(60, 80, 52), r=(220, 124, 176), r2=(174, 78, 138)))
    s.contour = False
    s.plat |= {'t', 'r', 'r2', 'f'}
    for i, x in enumerate(range(2, 25, 2)):
        top = 2 + (i * 7) % 5
        s.line('t', x, 16, x, top + 4)
        for y in range(top, top + 5, 2): s.px('r', (x, y)); s.px('r2', (x, y + 1))
    s.ell('f2', 0, 11, 25, 17)
    for x in range(2, 24, 3): s.px('f', (x, 12), (x + 1, 13))
    return s

def callune():      # sous-arbrisseau bas et touffu, vert sombre, aux longs épis de petites fleurs mauves
    s = Toile(26, 18, dict(t=(96, 70, 56), f=(70, 94, 58), f2=(52, 74, 46), r=(190, 140, 206), r2=(150, 96, 170)))
    s.contour = False
    s.plat |= {'t', 'r', 'r2', 'f'}
    for i, x in enumerate(range(1, 26, 2)):
        top = 3 + (i * 5) % 4
        s.line('t', x, 16, x, top + 2)
        for y in range(top, top + 7): s.px('r' if (x + y) % 2 else 'r2', (x, y))
    s.ell('f2', 0, 10, 25, 17)
    for x in range(1, 25, 2): s.px('f', (x, 11), (x + 1, 12))
    return s

def ronce():        # roncier : un fourré sombre d'où sortent de longues tiges arquées rouge violacé qui retombent au
    # sol, feuilles à folioles dentées, grappes de mûres (vertes, rouges puis noires) et fleurs blanc rosé à 5 pétales
    s = Toile(36, 24, dict(f2=(42, 78, 40), f=(70, 116, 54), t=(140, 52, 70), m=(34, 20, 40), mr=(190, 40, 54), mv=(160, 180, 86), b=(248, 232, 238), c=(232, 200, 90)))
    s.contour = False
    s.plat |= {'t', 'm', 'mr', 'mv', 'b', 'c', 'f'}
    for b in ((5, 8, 18, 23), (12, 4, 26, 23), (20, 8, 31, 23)): s.ell('f2', *b)
    for x, y in ((8, 11), (11, 15), (15, 8), (19, 12), (22, 7), (24, 16), (27, 12), (14, 19), (20, 19), (9, 19), (17, 15), (26, 19)):
        s.px('f', (x, y), (x + 1, y), (x - 1, y + 1))        # des reflets en folioles dentées
    # Les tiges : elles dépassent du fourré et replongent jusqu'au sol.
    s.arc('t', (0, 4, 18, 42), 190, 290, 1); s.arc('t', (18, 2, 36, 42), 250, 350, 1); s.arc('t', (8, 0, 28, 30), 200, 340, 1)
    for x, y in ((3, 13), (33, 13), (17, 2)): s.px('f', (x, y), (x + 1, y - 1), (x - 1, y - 1))
    for x, y in ((1, 15), (33, 15), (11, 3), (25, 2), (15, 14), (23, 18)):   # grappes de mûres au bout des tiges
        s.px('m', (x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1), (x, y + 2)); s.px('mr', (x + 1, y + 2), (x + 2, y + 1)); s.px('mv', (x + 2, y + 2))
    for x, y in ((20, 4), (5, 9), (26, 14)): s.px('b', (x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1)); s.px('c', (x, y))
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


def fougere():      # fougère aigle : chaque fronde monte sur un long pétiole droit puis étale presque à
    # l'horizontale un grand limbe triangulaire découpé en pennes ; les frondes se superposent en étages
    s = Toile(34, 26, dict(t=(168, 140, 76), f=(132, 176, 70), f2=(98, 142, 54), f3=(74, 112, 44)))
    s.contour = False
    s.plat |= {'t', 'f', 'f2', 'f3'}
    def fronde(xs, base, yb, xt, yt, m, lmax):
        s.line('t', xs, base, xs, yb)
        n = abs(xt - xs); sens = 1 if xt > xs else -1
        s.line(m, xs, yb, xt, yt)
        for k in range(0, n - 1, 2):           # une paire de pennes tous les deux pixels, de plus en plus courtes
            x = xs + sens * k; y = round(yb + (yt - yb) * k / n); l = max(1, round(lmax * (1 - k / n)))
            s.line(m, x, y, x + sens * (l // 2), y - l); s.line(m, x, y, x + sens * (l // 2), y + l)
    fronde(21, 25, 13, 3, 10, 'f3', 5)
    fronde(11, 25, 10, 31, 6, 'f2', 5)
    fronde(15, 25, 18, 32, 16, 'f', 4)
    return s


def fetuque():      # touffe d'herbe fine, épillets rougeâtres
    s = Toile(20, 22, dict(f=(102, 140, 72), f2=(80, 114, 58), e=(150, 100, 96))); s.plat |= {'e'}
    s.contour = False
    for x, y in ((1, 10), (4, 6), (7, 9), (10, 7), (13, 8), (16, 6), (19, 11)): s.line('f', 10, 21, x, y + 4)
    for x, y in ((4, 1), (10, 0), (15, 2)): s.line('f2', 10, 20, x, y + 3); s.px('e', (x, y), (x + 1, y + 1), (x, y + 2))
    return s


def roseau():       # hautes tiges droites garnies de longues feuilles, panicules plumeuses violacées qui penchent
    s = Toile(24, 42, dict(t=(158, 156, 100), f=(100, 136, 72), pl=(140, 104, 116), pl2=(178, 148, 150), eau=(96, 150, 176)))
    s.contour = False; s.plat |= {'eau'}
    for i, (x, h) in enumerate(((4, 9), (9, 3), (14, 6), (19, 11))):
        s.line('t', x, 40, x, h + 3)
        for y in range(h + 10, 38, 6): s.line('f', x, y, x + (4 if (y // 6 + i) % 2 else -4), y - 3)   # feuilles en ruban
        for k in range(6):                         # la panicule : des brins qui retombent d'un côté
            s.line('pl' if k % 2 else 'pl2', x, h + k, x + 2 + k // 2, h + 2 + k)
    s.rect('eau', 0, 40, 23, 41)
    return s

def salicorne():    # plante sans feuilles : tiges charnues articulées qui se ramifient en touffe, vertes puis rouges
    s = Toile(22, 18, dict(f=(112, 156, 72), f2=(86, 128, 58), r=(178, 70, 64), n=(66, 96, 48)))
    s.contour = False
    branches = [((11, 17), (10, 9), 'f2'), ((10, 9), (7, 3), 'f'), ((10, 9), (12, 2), 'r'), ((11, 14), (5, 10), 'f'), ((5, 10), (3, 5), 'f'),
                ((5, 10), (6, 6), 'r'), ((11, 14), (16, 9), 'f2'), ((16, 9), (15, 4), 'f'), ((16, 9), (19, 5), 'r'), ((11, 16), (18, 13), 'f'),
                ((18, 13), (20, 9), 'f'), ((11, 16), (3, 14), 'f2'), ((3, 14), (1, 11), 'r')]
    for (x0, y0), (x1, y1), m in branches:
        s.line(m, x0, y0, x1, y1)
        n = max(abs(x1 - x0), abs(y1 - y0))
        for k in range(2, n, 2): s.px('n', (round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n)))   # les articles
    return s


def oyat():         # touffe raide sur la dune, feuilles enroulées vert bleuté, épis pâles
    s = Toile(24, 24, dict(f=(128, 156, 120), f2=(104, 130, 102), e=(222, 206, 150), sab=(228, 208, 160))); s.plat |= {'sab'}
    s.contour = False
    s.ell('sab', 0, 18, 23, 23)
    for x, y in ((2, 6), (5, 2), (8, 5), (11, 0), (14, 4), (17, 1), (21, 7)): s.line('f', 12, 20, x, y + 2)
    for x in (6, 12, 17): s.line('e', x, 1, x, 5)
    s.line('f2', 12, 20, 9, 9); s.line('f2', 12, 20, 16, 8)
    return s


def zostere():      # herbier sous l'eau : longs rubans verts ondulants
    s = Toile(22, 26, dict(f=(76, 124, 64), f2=(56, 98, 52), eau=(70, 130, 150))); s.plat |= {'eau'}
    s.contour = False
    for x0, p, x2 in ((3, 0, 2), (7, 11, 9), (11, 6, 12), (15, 20, 14), (18, 13, 20)): s.courbe('f' if x0 % 2 else 'f2', (x0, 24), (p, 12), (x2, 1), 0.5, 0.3)
    s.rect('eau', 0, 24, 21, 25)
    return s


def laminaire():    # grande algue brune : crampon, stipe, lame découpée en lanières
    s = Toile(22, 30, dict(f=(118, 92, 44), f2=(92, 70, 34), roc=(110, 106, 100))); s.plat |= {'roc'}
    s.contour = False
    s.ell('roc', 4, 25, 17, 29); s.line('f2', 10, 26, 11, 14, 2)
    for x in (3, 8, 14, 19): s.courbe('f', (11, 15), ((11 + x) // 2, 8), (x, 1), 1, 0.5)
    return s


def fucus():        # algue olive des rochers, rameaux fourchus, flotteurs par paires
    s = Toile(22, 22, dict(f=(118, 110, 48), f2=(92, 86, 38), v=(150, 140, 70), roc=(110, 106, 100))); s.plat |= {'roc'}
    s.contour = False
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


def amidonnier():   # blé vêtu : épis plats et serrés, épillets sur deux rangs, longues barbes dressées
    s = Toile(24, 32, dict(t=(196, 170, 92), e=(214, 172, 92), e2=(180, 136, 70), b=(226, 206, 150), fe=(150, 160, 80)))
    s.contour = False
    for i, x in enumerate(range(4, 22, 5)):
        h = 6 + (i * 3) % 4
        s.line('t', x, 31, x, h + 8)
        for k in range(4):                         # épillets alternés sur deux rangs
            y = h + 1 + k * 2; s.px('e', (x - 1, y), (x, y)); s.px('e2', (x, y + 1), (x + 1, y + 1))
            s.line('b', x - 1, y, x - 2, y - 5); s.line('b', x + 1, y + 1, x + 2, y - 4)
    s.line('fe', 6, 24, 1, 19); s.line('fe', 16, 23, 22, 18)
    return s

def orge():         # épis à très longues barbes
    s = Toile(24, 30, dict(t=(200, 180, 100), e=(222, 196, 112), b=(236, 222, 160), fe=(140, 160, 80))); s.plat |= {'b'}
    s.contour = False
    for i, x in enumerate(range(3, 23, 4)):
        h = 5 + (i * 5) % 4
        s.line('t', x, 29, x, h + 6); s.ell('e', x - 1, h, x + 1, h + 6)
        for k in range(3): s.line('b', x - 1 + k, h + 1, x - 2 + 2 * k, h - 4)
    s.line('fe', 7, 22, 1, 15); s.line('fe', 15, 21, 21, 14)
    return s


def sarrasin():     # tiges rouges, feuilles en cœur, grappes de fleurs blanc rosé
    s = Toile(22, 24, dict(t=(170, 70, 64), f=(86, 134, 60), fl=(244, 222, 226), fl2=(226, 160, 172))); s.plat |= {'fl', 'fl2', 't'}
    s.contour = False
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


def chene_vert():   # yeuse : tronc court tordu, couronne dense et ronde vert sombre presque noir, toujours verte
    s = Toile(40, 42, dict(t=(104, 92, 80), t2=(80, 70, 62), f=(52, 82, 50), f2=(38, 64, 40)))
    s.poly('t', (16, 41), (23, 41), (21, 26), (18, 26)); s.line('t2', 20, 30, 11, 21, 2); s.line('t2', 20, 28, 30, 19, 2)
    touffes(s, 'f', [(1, 11, 17, 29), (7, 2, 25, 21), (16, 1, 34, 19), (24, 9, 39, 28), (9, 13, 31, 31)])
    semis(s, 'f2', 2, 3, 37, 29, 80, 12)
    return s


FLORE = {k: f for k, f in [('armoise', armoise), ('dryade', dryade), ('bouleau-nain', bouleau_nain), ('pin-sylvestre', pin_sylvestre),
                          ('noisetier', noisetier), ('chene', chene), ('orme', orme), ('tilleul', tilleul), ('aulne', aulne),
                          ('ajonc', ajonc), ('bruyere', bruyere), ('callune', callune), ('ronce', ronce), ('prunellier', prunellier), ('aubepine', aubepine),
                          ('fougere', fougere), ('fetuque', fetuque), ('roseau', roseau), ('salicorne', salicorne), ('oyat', oyat),
                          ('zostere', zostere), ('laminaire', laminaire), ('fucus', fucus), ('amidonnier', amidonnier), ('orge', orge),
                          ('sarrasin', sarrasin), ('pomme-de-terre', pomme_de_terre), ('baccharis', baccharis), ('pin-maritime', pin_maritime), ('chene-vert', chene_vert)]}
