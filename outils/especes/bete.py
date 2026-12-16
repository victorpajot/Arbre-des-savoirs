# Planches naturalistes des animaux (Victor, 2026-12-16 : « Oui, et les animaux aussi »). La bête est d'abord
# posée en masses (corps, tête, pattes...) sur un calque de matières ; le rendu y met la lumière comme sur une gravure
# coloriée : bord éclairé en haut à gauche, ombre propre en bas à droite, hachures de pelage, contour brun foncé.
# Puis elle est collée sur une planche (planche.py) avec un peu de sol et, à part, un détail (crâne, bois, empreinte).
import math, random
import numpy as np
from PIL import Image, ImageDraw
from planche import Planche, sombre, clair, melange


class Bete:
    def __init__(s, w, h, pal, graine=1):
        s.W, s.H, s.pal, s.noms = w, h, pal, list(pal)
        s.m = Image.new('L', (w, h), 0); s.d = ImageDraw.Draw(s.m); s.r = random.Random(graine)
        s.poil = {}          # matière -> (longueur des hachures, angle)
        s.mat = set()        # matières sans hachures ni reflets (yeux, sabots, cornes lisses)
        s.details = []       # traits posés après le rendu : (fonction)

    def i(s, m): return s.noms.index(m) + 1
    def ell(s, m, x0, y0, x1, y1): s.d.ellipse((round(x0), round(y0), round(x1), round(y1)), fill=s.i(m))
    def poly(s, m, *p): s.d.polygon([(round(x), round(y)) for x, y in p], fill=s.i(m))
    def trait(s, m, pts, w=1): s.d.line([(round(x), round(y)) for x, y in pts], fill=s.i(m), width=w)

    def courbe(s, m, p0, p1, p2, r0, r1, n=30):
        for k in range(n + 1):
            t = k / n; u = 1 - t
            x = u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0]; y = u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1]; r = r0 + (r1 - r0) * t
            s.d.ellipse((round(x - r), round(y - r), round(x + r), round(y + r)), fill=s.i(m))

    def patte(s, m, haut, genou, bas, r0, r1, r2, sabot=None):
        """Une patte en deux segments (cuisse puis canon), arrondie aux articulations."""
        for (a, b, ra, rb) in ((haut, genou, r0, r1), (genou, bas, r1, r2)):
            n = 16
            for k in range(n + 1):
                t = k / n; x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t; r = ra + (rb - ra) * t
                s.d.ellipse((round(x - r), round(y - r), round(x + r), round(y + r)), fill=s.i(m))
        if sabot: s.d.rectangle((round(bas[0] - r2 - 0.5), round(bas[1] - 1), round(bas[0] + r2 + 0.5), round(bas[1] + 1)), fill=s.i(sabot))

    def oeil(s, x, y, c=(24, 18, 16)):
        s.details.append(lambda im, ox, oy: (im.putpixel((ox + x, oy + y), c + (255,)), im.putpixel((ox + x + 1, oy + y), c + (255,)), im.putpixel((ox + x, oy + y - 1), (240, 236, 220, 255))))

    def rendu(s):
        a = np.array(s.m); H, W = a.shape; out = np.zeros((H, W, 4), np.uint8)
        dedans = a > 0
        def vide(dx, dy):
            b = np.zeros_like(dedans)
            ys = slice(max(0, -dy), H - max(0, dy)); yd = slice(max(0, dy), H - max(0, -dy))
            xs = slice(max(0, -dx), W - max(0, dx)); xd = slice(max(0, dx), W - max(0, -dx))
            b[yd, xd] = a[ys, xs]; return b
        for k, nom in enumerate(s.noms):
            idx = k + 1; zone = a == idx
            if not zone.any(): continue
            c = np.array(s.pal[nom], float); col = np.zeros((H, W, 3)); col[:] = c
            if nom not in s.mat:
                # lumière : ce qui a du vide (ou une autre matière) en haut à gauche est éclairé, en bas à droite ombré
                hl = zone & ((vide(2, 2) != idx) | (vide(1, 3) != idx)); sh = zone & ((vide(-2, -2) != idx) | (vide(-1, -3) != idx))
                sh2 = zone & (vide(-4, -4) != idx) & ~sh
                ys = np.arange(H)[:, None] * np.ones((1, W)); rows = np.where(zone.any(1))[0]; t = (ys - rows.min()) / max(1, rows.max() - rows.min())
                fond = c * (1.08 - 0.22 * t)[..., None]
                col = fond
                col[sh2] = c * 0.8; col[sh] = c * 0.66; col[hl & ~sh] = np.minimum(255, c + (np.array([255, 246, 222]) - c) * 0.32)
            out[zone, :3] = np.clip(col[zone], 0, 255); out[zone, 3] = 255
        im = Image.fromarray(out, 'RGBA'); d = ImageDraw.Draw(im)
        # hachures de pelage : de petits traits sombres couchés dans le sens du poil
        for nom, (L, ang) in s.poil.items():
            idx = s.i(nom); ys, xs = np.where(a == idx); c = sombre(s.pal[nom], 0.7)
            for _ in range(len(xs) // 14):
                j = s.r.randrange(len(xs)); x, y = xs[j], ys[j]; aa = ang + s.r.uniform(-0.3, 0.3)
                x2, y2 = round(x + math.cos(aa) * L), round(y + math.sin(aa) * L)
                if 0 <= x2 < W and 0 <= y2 < H and a[y2, x2] == idx: d.line((x, y, x2, y2), fill=c + (255,))
        # contour brun foncé, teinté de la matière voisine
        res = np.array(im)
        for y in range(H):
            for x in range(W):
                if a[y, x]: continue
                v = [a[yy, xx] for yy, xx in ((y, x - 1), (y, x + 1), (y - 1, x), (y + 1, x)) if 0 <= yy < H and 0 <= xx < W and a[yy, xx]]
                if v: c = np.array(s.pal[s.noms[v[0] - 1]], float); res[y, x, :3] = np.clip(c * 0.32 + np.array([20, 12, 8]), 0, 255); res[y, x, 3] = 255
        im = Image.fromarray(res, 'RGBA')
        for f in s.details: f(im, 0, 0)
        return im


def planche_bete(bete, sol=(176, 160, 112), detail=None, mer=False, dy=0):
    """Pose la bête au milieu d'une planche, sur un peu de sol (ou dans l'eau), avec un détail en bas à droite."""
    p = Planche(); im = bete.rendu()
    x = (p.W - im.width) // 2; y = 70 - im.height // 2 + dy
    if mer:
        for k in range(5): p.trait([(14 + k * 3, y + im.height - 4 + k * 4), (106 - k * 3, y + im.height - 4 + k * 4)], melange((110, 160, 180), (243, 235, 214), 0.3 + k * 0.12))
    else:
        bas = y + im.height
        p.d.ellipse((x - 4, bas - 5, x + im.width + 4, bas + 5), fill=melange(sol, (243, 235, 214), 0.45))
        for k in range(14): xx = x + (k * 37) % (im.width + 4); p.trait([(xx, bas - 1), (xx + 1, bas - 4)], sombre(melange(sol, (120, 150, 80), 0.5), 0.8))
    p.im.alpha_composite(im, (x, y))
    if detail: detail(p)
    return p.image()
