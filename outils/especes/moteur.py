# Moteur de dessin des espèces de l'île (pixel art, Victor 2026-12-16) : même rendu que les personnages
# (outils/sprites/sprite.py) — bandes de lumière à gauche et d'ombre à droite, ombre de contact, contour extérieur
# teinté, ombre au sol — mais sur une toile à la taille de chaque espèce. Les bêtes regardent vers la droite.
import numpy as np
from PIL import Image, ImageDraw


class Toile:
    def __init__(s, w, h, pal, sol=True):
        s.W, s.H, s.pal, s.noms, s.sol = w, h, pal, list(pal), sol
        s.im = Image.new('L', (w, h), 0); s.d = ImageDraw.Draw(s.im); s.prof = np.zeros((h, w), int); s.n = 0; s.plat = set(); s.contour = True

    def _f(s, fn, m):
        avant = np.array(s.im); fn(s.noms.index(m) + 1); s.n += 1; a = np.array(s.im); s.prof[a != avant] = s.n

    def ell(s, m, x0, y0, x1, y1): s._f(lambda i: s.d.ellipse((x0, y0, x1, y1), fill=i), m)
    def rect(s, m, x0, y0, x1, y1): s._f(lambda i: s.d.rectangle((x0, y0, x1, y1), fill=i), m)
    def poly(s, m, *p): s._f(lambda i: s.d.polygon(p, fill=i), m)
    def line(s, m, x0, y0, x1, y1, w=1): s._f(lambda i: s.d.line((x0, y0, x1, y1), fill=i, width=w), m)
    def chord(s, m, box, a0, a1): s._f(lambda i: s.d.chord(box, a0, a1, fill=i), m)
    def arc(s, m, box, a0, a1, w=1): s._f(lambda i: s.d.arc(box, a0, a1, fill=i, width=w), m)

    def px(s, m, *p):
        def fn(i):
            for x, y in p:
                if 0 <= x < s.W and 0 <= y < s.H: s.im.putpixel((x, y), i)
        s._f(fn, m)

    def jambe(s, m, x, y0, y1, w=2, sabot=None):
        s.rect(m, x, y0, x + w - 1, y1)
        if sabot: s.rect(sabot, x, y1, x + w - 1, y1)

    def courbe(s, m, p0, p1, p2, r0, r1):
        """Un trait épais en courbe de Bézier (queue, cou, trompe, tige), rayon r0 → r1."""
        def fn(i):
            for k in range(31):
                t = k / 30; u = 1 - t
                x = u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0]; y = u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1]; r = r0 + (r1 - r0) * t
                s.d.ellipse((round(x - r), round(y - r), round(x + r), round(y + r)), fill=i)
        s._f(fn, m)

    def rendu(s):
        W, H = s.W, s.H
        a = np.array(s.im); out = np.zeros((H, W, 4), np.uint8)

        def ton(c, k):
            c = np.array(c, float)
            if k == 'o': return c * (np.array([0.74, 0.74, 0.80]) if c.mean() > 60 else 0.7)
            if k == 'l': return c + (np.array([255, 246, 226]) - c) * 0.30
            if k == 'c': return c * np.array([0.38, 0.33, 0.42]) if c.mean() > 70 else c * 0.4 + np.array([14, 8, 20])
            return c
        col = {i + 1: np.array(s.pal[n], float) for i, n in enumerate(s.noms)}
        t = np.full((H, W), 'b', object)
        for y in range(H):
            x = 0
            while x < W:
                if a[y, x] == 0: x += 1; continue
                x1 = x
                while x1 + 1 < W and a[y, x1 + 1] == a[y, x]: x1 += 1
                L = x1 - x + 1
                if s.noms[a[y, x] - 1] not in s.plat:
                    so = 1 if L >= 4 else 0; so = 2 if L >= 10 else so; so = 3 if L >= 20 else so; sl = 1 if L >= 7 else 0; sl = 2 if L >= 18 else sl
                    for k in range(so): t[y, x1 - k] = 'o'
                    for k in range(sl): t[y, x + k] = 'l'
                x = x1 + 1
        for y in range(1, H):
            for x in range(1, W):
                if a[y, x] and ((a[y, x - 1] and a[y, x - 1] != a[y, x] and s.prof[y, x - 1] > s.prof[y, x]) or (a[y - 1, x] and a[y - 1, x] != a[y, x] and s.prof[y - 1, x] > s.prof[y, x])) and s.noms[a[y, x] - 1] not in s.plat:
                    t[y, x] = 'o'
        for y in range(H):
            for x in range(W):
                if a[y, x]: out[y, x, :3] = np.clip(ton(col[a[y, x]], t[y, x]), 0, 255); out[y, x, 3] = 255
        res = out.copy()
        # Les herbes et les tiges fines n'ont pas de contour : il doublerait leur épaisseur (Victor, 2026-12-16).
        for y in (range(H) if s.contour else ()):
            for x in range(W):
                if a[y, x]: continue
                v = [(yy, xx) for yy, xx in ((y, x - 1), (y, x + 1), (y - 1, x), (y + 1, x)) if 0 <= yy < H and 0 <= xx < W and a[yy, xx]]
                if v: yy, xx = v[0]; res[y, x, :3] = np.clip(ton(col[a[yy, xx]], 'c'), 0, 255); res[y, x, 3] = 255
        if s.sol and a.any():
            bas = np.where(a.any(1))[0].max(); xs = np.where(a[max(0, bas - 2):bas + 1].any(0))[0]
            for y, r in ((bas + 1, 2), (bas + 2, 1)):
                if y < H:
                    for x in range(max(0, xs.min() - r), min(W, xs.max() + r + 1)):
                        if not res[y, x, 3]: res[y, x] = (96, 92, 84, 150)
        return Image.fromarray(res, 'RGBA')
