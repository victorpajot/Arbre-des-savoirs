# Planches botaniques en pixel art haute résolution (Victor, 2026-12-16 : « augmente la résolution, il faut que ça
# ressemble à une jolie planche botanique »). Une feuille de papier crème de 120 × 160 pixels ; la plante y est posée
# comme sur les planches de Thomé ou de la Flora Batava : un rameau, ses feuilles nervurées, ses fleurs et ses fruits,
# et parfois un détail à part. Tout est tracé sans lissage pour garder des pixels nets.
import math
from PIL import Image, ImageDraw

PAPIER = (243, 235, 214)
BORD = (214, 200, 168)


def melange(a, b, t): return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))
def sombre(c, k=0.62): return tuple(round(v * k) for v in c)
def clair(c, k=0.35): return melange(c, (255, 250, 232), k)


class Planche:
    def __init__(s, w=120, h=160, papier=True):
        s.W, s.H = w, h
        s.im = Image.new('RGBA', (w, h), PAPIER + (255,) if papier else (0, 0, 0, 0)); s.d = ImageDraw.Draw(s.im)
        if papier:
            s.d.rectangle((0, 0, w - 1, h - 1), outline=BORD); s.d.rectangle((3, 3, w - 4, h - 4), outline=melange(BORD, PAPIER, 0.5))

    # --- formes de base -------------------------------------------------------------------------------------------
    def poly(s, pts, c, contour=None):
        p = [(round(x), round(y)) for x, y in pts]
        s.d.polygon(p, fill=c, outline=contour)

    def trait(s, pts, c, w=1):
        p = [(round(x), round(y)) for x, y in pts]
        s.d.line(p, fill=c, width=w)

    def rond(s, x, y, r, c, contour=None):
        s.d.ellipse((round(x - r), round(y - r), round(x + r), round(y + r)), fill=c, outline=contour)

    def courbe(s, p0, p1, p2, n=24):
        return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in (k / n for k in range(n + 1))]

    def tige(s, p0, p1, p2, c, w=2, epines=None):
        pts = s.courbe(p0, p1, p2); s.trait(pts, sombre(c, 0.75), w + 1); s.trait(pts, c, w)
        if epines:
            for k in range(3, len(pts) - 2, 4):
                x, y = pts[k]; s.d.point((round(x + w), round(y)), fill=epines); s.d.point((round(x + w + 1), round(y - 1)), fill=epines)
        return pts

    # --- la feuille -----------------------------------------------------------------------------------------------
    def feuille(s, base, angle, L, W, c, forme='ovale', dents=0, lobes=0, nervures=5, petiole=0, recto=True):
        """Une feuille posée par sa base, orientée selon `angle` (radians, 0 = vers la droite). Demi-limbe clair d'un
        côté de la nervure, sombre de l'autre, contour plus foncé, nervures claires."""
        ux, uy = math.cos(angle), math.sin(angle); vx, vy = -uy, ux
        bx, by = base
        if petiole:
            s.trait([(bx, by), (bx + ux * petiole, by + uy * petiole)], sombre(c, 0.8), 1); bx += ux * petiole; by += uy * petiole

        def demi(t):
            if forme == 'cordee': w = math.sin(math.pi * min(1, t * 1.15)) ** 0.7 * (1 + 0.35 * max(0, 0.25 - t) * 4)
            elif forme == 'lanceolee': w = math.sin(math.pi * t) ** 1.2
            elif forme == 'obovale': w = math.sin(math.pi * t ** 0.7) ** 0.8
            else: w = math.sin(math.pi * t) ** 0.85
            if lobes: w *= 0.62 + 0.38 * abs(math.sin(lobes * math.pi * t + 0.3))
            if forme == 'auricule' or (lobes and t < 0.1): w = max(w, 0.35 * (1 - t * 8)) if t < 0.12 else w
            return W * w
        n = 40
        bords = {}
        for sg in (1, -1):
            pts = []
            for k in range(n + 1):
                t = k / n; w = demi(t)
                if dents and 0.08 < t < 0.95 and k % 2: w += sg * 0 + 1.2 * (1 if (k // 2) % 2 else 0.2)
                pts.append((bx + ux * L * t + vx * w * sg, by + uy * L * t + vy * w * sg))
            bords[sg] = pts
        axe = [(bx + ux * L * k / n, by + uy * L * k / n) for k in range(n + 1)]
        lumiere = c if recto else melange(c, (200, 210, 170), 0.4)
        s.poly(bords[1] + axe[::-1], clair(lumiere, 0.18))
        s.poly(bords[-1] + axe[::-1], sombre(lumiere, 0.86))
        cont = sombre(c, 0.55)
        s.trait(bords[1], cont); s.trait(bords[-1], cont)
        nerv = clair(c, 0.45)
        s.trait(axe[:-2], nerv)
        for k in range(1, nervures + 1):          # nervures secondaires, couchées vers la pointe
            t = k / (nervures + 1); i = round(t * n); x, y = axe[i]
            for sg in (1, -1):
                w = demi(t) * 0.8; tt = min(1, t + 0.12)
                s.trait([(x, y), (bx + ux * L * tt + vx * w * sg, by + uy * L * tt + vy * w * sg)], nerv if sg > 0 else melange(nerv, sombre(lumiere, 0.86), 0.5))
        return axe

    def foliole_composee(s, base, angle, L, W, c, n=3, dents=True):
        """Feuille composée palmée (ronce) : une foliole centrale et des latérales écartées."""
        ang = [0, -0.95, 0.95, -1.75, 1.75][:n]
        for k, a in sorted(enumerate(ang), key=lambda e: -abs(e[1])):
            s.feuille(base, angle + a, L * (1 if k == 0 else 0.82), W * (1 if k == 0 else 0.9), c, 'lanceolee', dents=dents, nervures=6, petiole=4 if k == 0 else 2)

    def fleur(s, x, y, r, n, c, coeur, etamines=None, angle=0.3):
        for k in range(n):
            a = angle + 2 * math.pi * k / n; px, py = x + math.cos(a) * r * 0.62, y + math.sin(a) * r * 0.62
            s.rond(px, py, r * 0.52, c, sombre(c, 0.8))
        s.rond(x, y, max(1, r * 0.3), coeur)
        if etamines:
            for k in range(8):
                a = 2 * math.pi * k / 8; s.d.point((round(x + math.cos(a) * r * 0.45), round(y + math.sin(a) * r * 0.45)), fill=etamines)

    def mure(s, x, y, r, c):
        """Une mûre ou un fruit en grappe de drupéoles."""
        for k in range(7):
            a = 2 * math.pi * k / 7; s.rond(x + math.cos(a) * r * 0.55, y + math.sin(a) * r * 0.55, r * 0.5, c, sombre(c, 0.6))
        s.rond(x, y, r * 0.5, c, sombre(c, 0.6)); s.d.point((round(x - r * 0.3), round(y - r * 0.4)), fill=clair(c, 0.7))

    def image(s): return s.im


def _ajouts():
    """Détails récurrents des planches : aiguilles, cônes, épis, chatons, clochettes, fleurs de pois, akènes."""
    def aiguilles(s, x, y, angle, L, c, n=2):
        for k in range(n):
            a = angle + (k - (n - 1) / 2) * 0.25
            s.trait([(x, y), (x + math.cos(a) * L, y + math.sin(a) * L)], c)

    def cone(s, x, y, w, h, c, angle=0):
        """Un cône de pin : écailles en losanges serrés."""
        s.d.ellipse((round(x - w), round(y - h), round(x + w), round(y + h)), fill=c, outline=sombre(c, 0.55))
        for j in range(-int(h) + 2, int(h) - 1, 3):
            for i in range(-int(w) + 2, int(w) - 1, 3):
                if (i / w) ** 2 + (j / h) ** 2 < 0.8:
                    s.d.point((round(x + i + (j // 3) % 2), round(y + j)), fill=sombre(c, 0.6)); s.d.point((round(x + i + 1 + (j // 3) % 2), round(y + j - 1)), fill=clair(c, 0.3))

    def epi(s, x, y, angle, L, c, barbes=0, larg=2):
        """Un épi de graminée : épillets en chevrons le long de l'axe, barbes éventuelles."""
        ux, uy = math.cos(angle), math.sin(angle); vx, vy = -uy, ux
        for k in range(int(L / 2)):
            t = k * 2; cx, cy = x + ux * t, y + uy * t
            for sg in (1, -1):
                s.poly([(cx, cy), (cx + vx * larg * sg + ux * 2, cy + vy * larg * sg + uy * 2), (cx + ux * 3, cy + uy * 3)], c, sombre(c, 0.7))
                if barbes: s.trait([(cx + vx * larg * sg + ux * 2, cy + vy * larg * sg + uy * 2), (cx + vx * larg * sg * 1.3 + ux * (2 + barbes), cy + vy * larg * sg * 1.3 + uy * (2 + barbes))], clair(c, 0.3))

    def chaton(s, x, y, angle, L, c):
        ux, uy = math.cos(angle), math.sin(angle)
        for k in range(int(L)):
            s.rond(x + ux * k, y + uy * k, 1.4 if k % 2 else 1.1, c if k % 2 else sombre(c, 0.8))

    def clochette(s, x, y, r, c):
        s.d.chord((round(x - r), round(y - r), round(x + r), round(y + r * 1.6)), 200, 340, fill=c, outline=sombre(c, 0.7))
        s.d.ellipse((round(x - r), round(y - r * 0.6), round(x + r), round(y + r * 1.4)), fill=c, outline=sombre(c, 0.7))
        s.d.point((round(x), round(y + r * 1.3)), fill=sombre(c, 0.6))

    def pois(s, x, y, r, c):
        """Une fleur papilionacée (ajonc) : étendard dressé, ailes, carène."""
        s.rond(x, y - r * 0.5, r * 0.8, c, sombre(c, 0.75)); s.poly([(x - r, y), (x + r, y), (x, y + r * 1.1)], sombre(c, 0.9), sombre(c, 0.7))

    for f in (aiguilles, cone, epi, chaton, clochette, pois): setattr(Planche, f.__name__, f)


_ajouts()
