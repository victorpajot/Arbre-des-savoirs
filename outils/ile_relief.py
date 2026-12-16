#!/usr/bin/env python3
"""Le relief réel de l'île d'Yeu pour la carte de l'île (Victor, 2026-12-16 : « régénérer le relief de l'île par rapport
à des relevés réels », carte « L'île d'Yeu réelle »).

Données : tuiles d'altitude « Terrarium » des Terrain Tiles d'AWS (registry.opendata.aws/terrain-tiles), qui assemblent
SRTM, GMTED, ETOPO1 et d'autres relevés publics ; zoom 13 (environ 13 m par pixel) pour les terres, zoom 10 (environ
100 m) pour les fonds marins, plus fins à ce zoom ne sont pas fournis. Les tuiles sont gardées en cache hors du dépôt.

L'île est tournée pour que sa pointe nord-ouest soit en haut : la côte sauvage (sud-ouest) regarde alors la gauche de la
carte, Port-Joinville (nord-est) la droite, comme sur la carte d'avant. Une seule échelle (pas de déformation).

Écrit data/ile_relief.json :
  cote      : 720 rayons du rivage actuel (un par demi-degré, autour du centre de la carte), rapportés à l'ellipse
              ILE_RX × ILE_RY de web/index.html (coteIle les interpole) ;
  rivages   : { niveau en m : chemin SVG des terres émergées } pour les âges où la mer était plus basse ;
  terre     : chemin SVG du trait de côte réel (0 m) ; plage : des terres au-dessus de 2 m (entre les deux, le sable) ;
  fonds     : { profondeur : chemin des fonds moins profonds } (-2, -5, -10) pour peindre les hauts-fonds ;
  falaises  : polylignes du rivage là où la terre monte vite, avec la hauteur (m) à chaque point ;
  sdf       : distance signée au rivage (unités de carte, + à terre, - en mer, bornée à ±127) sur une grille de
              PAS_SDF, en base64 d'octets signés : surTerre et pointIle la lisent ;
  echelle   : mètres par unité de carte.

    python3 outils/ile_relief.py
"""
import base64, io, json, math, os, sys, urllib.request
from pathlib import Path
import numpy as np
from PIL import Image

RACINE = Path(__file__).resolve().parent.parent
CACHE = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "arbre-relief"
URL = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"
# La carte (web/index.html) : ILE_W, ILE_H, ILE_CX, ILE_CY, ILE_RX, ILE_RY.
W, H, CX, CY, RX, RY = 720, 1220, 360, 624, 270, 536
LONGUEUR = 1010  # longueur de l'île sur la carte, en unités
PAS = 5           # maille de l'échantillonnage, en unités de carte
PAS_COTE = 2      # maille plus fine pour le trait de côte et la plage
PAS_SDF = 4       # maille de la distance au rivage
RIVAGES = [-5, -10, -20, -30, -60]
BORNES = (46.60, 46.80, -2.52, -2.16)


def tuile_xy(lat, lon, z):
    n = 2 ** z
    return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n


def mosaique(z):
    lat0, lat1, lon0, lon1 = BORNES
    xa, ya = tuile_xy(lat1, lon0, z); xb, yb = tuile_xy(lat0, lon1, z)
    X = range(int(xa), int(xb) + 1); Y = range(int(ya), int(yb) + 1)
    CACHE.mkdir(parents=True, exist_ok=True)
    lignes = []
    for ty in Y:
        ligne = []
        for tx in X:
            f = CACHE / f"{z}_{tx}_{ty}.png"
            if not f.exists():
                urllib.request.urlretrieve(URL.format(z=z, x=tx, y=ty), f)
            a = np.asarray(Image.open(f).convert("RGB")).astype(np.float64)
            ligne.append(a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768)
        lignes.append(np.hstack(ligne))
    return np.vstack(lignes), X[0], Y[0]


def echantillon(E, px, py):
    """Interpolation bilinéaire de E aux pixels (px, py), bornée aux bords."""
    h, w = E.shape
    px = np.clip(px, 0, w - 1.001); py = np.clip(py, 0, h - 1.001)
    x0 = px.astype(int); y0 = py.astype(int); fx = px - x0; fy = py - y0
    return (E[y0, x0] * (1 - fx) * (1 - fy) + E[y0, x0 + 1] * fx * (1 - fy) +
            E[y0 + 1, x0] * (1 - fx) * fy + E[y0 + 1, x0 + 1] * fx * fy)


def contours(G, niveau):
    """Marching squares : polylignes fermées (en indices de grille) des zones G > niveau. G est bordée d'une valeur basse."""
    h, w = G.shape
    seg = {}
    def pt(i, j, k, l):
        a, b = G[i, j], G[k, l]; t = (niveau - a) / (b - a)
        return (round(j + (l - j) * t, 3), round(i + (k - i) * t, 3))
    for i in range(h - 1):
        for j in range(w - 1):
            c = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
            m = [G[p] > niveau for p in c]
            if all(m) or not any(m):
                continue
            aretes = []
            for e in range(4):
                p, q = c[e], c[(e + 1) % 4]
                if m[e] != m[(e + 1) % 4]:
                    aretes.append(pt(*p, *q))
            # Une case à deux coins opposés : on relie selon la moyenne (pas d'ambiguïté visible à cette échelle).
            if len(aretes) == 2:
                paires = [(aretes[0], aretes[1])]
            else:
                paires = [(aretes[0], aretes[1]), (aretes[2], aretes[3])]
            for a, b in paires:
                seg.setdefault(a, []).append(b); seg.setdefault(b, []).append(a)
    libres = {frozenset((a, b)) for a in seg for b in seg[a]}
    lignes = []
    for depart in list(seg):
        for b0 in seg[depart]:
            if frozenset((depart, b0)) not in libres:
                continue
            ligne = [depart, b0]; libres.discard(frozenset((depart, b0)))
            while True:
                suite = [c for c in seg[ligne[-1]] if frozenset((ligne[-1], c)) in libres]
                if not suite:
                    break
                libres.discard(frozenset((ligne[-1], suite[0])))
                if suite[0] == depart:
                    break
                ligne.append(suite[0])
            if len(ligne) > 3:
                lignes.append(ligne)
    return lignes


def chemin(lignes, x0, y0, pas, mini=6):
    d = []
    for l in lignes:
        if len(l) < mini:
            continue
        pts = [(x0 + p[0] * pas, y0 + p[1] * pas) for p in (l[::2] if len(l) > 40 else l)]
        # Une courbe souple : chaque point sert de point de contrôle, on passe par les milieux.
        mil = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(pts, pts[1:] + pts[:1])]
        d.append(f"M{mil[-1][0]:.1f} {mil[-1][1]:.1f}" + "".join(f"Q{p[0]:.1f} {p[1]:.1f} {m[0]:.1f} {m[1]:.1f}" for p, m in zip(pts, mil)) + "Z")
    return "".join(d)


def main():
    T14, tx14, ty14 = mosaique(14)
    T, tx13, ty13 = mosaique(13)
    B, tx10, ty10 = mosaique(10)
    terre = T > 0.3
    # La plus grande terre d'un seul tenant : l'île (les rochers isolés ne comptent pas pour l'axe).
    ys, xs = np.nonzero(terre)
    lat_c = 46.71; m_px = 156543.03 / 2 ** 13 * math.cos(math.radians(lat_c))
    cx, cy = xs.mean(), ys.mean()
    d2 = (xs - cx) ** 2 + (ys - cy) ** 2
    garde = d2 < (6000 / m_px) ** 2
    xs, ys = xs[garde], ys[garde]; cx, cy = xs.mean(), ys.mean()
    cov = np.cov(np.vstack([xs - cx, ys - cy]))
    val, vec = np.linalg.eigh(cov); ax = vec[:, np.argmax(val)]
    if ax[1] < 0:  # l'axe va du nord-ouest (haut) vers le sud-est (bas)
        ax = -ax
    ux, uy = ax  # direction « bas » de la carte, en pixels de tuile
    vx, vy = -uy, ux  # direction « droite » de la carte
    if vx < 0:
        vx, vy = -vx, -vy
    proj = (xs - cx) * ux + (ys - cy) * uy
    long_px = np.percentile(proj, 99.8) - np.percentile(proj, 0.2)
    k = long_px / LONGUEUR  # pixels de tuile par unité de carte
    milieu = (np.percentile(proj, 99.8) + np.percentile(proj, 0.2)) / 2
    cx, cy = cx + ux * milieu, cy + uy * milieu

    def vers_carte(px, py):
        a, b = px - cx, py - cy
        return CX + (a * vx + b * vy) / k, CY + (a * ux + b * uy) / k

    def projeter(lon, lat):
        x, y = tuile_xy(lat, lon, 13)
        mx, my = vers_carte((x - tx13) * 256, (y - ty13) * 256)
        return float(mx), float(my)

    def vers_tuile(mx, my):
        a, b = (mx - CX) * k, (my - CY) * k
        return cx + vx * a + ux * b, cy + vy * a + uy * b

    # Grille de la carte, avec une marge hors cadre.
    marge = 40
    gx = np.arange(-marge, W + marge + 1, PAS); gy = np.arange(-marge, H + marge + 1, PAS)
    MX, MY = np.meshgrid(gx, gy)
    PX, PY = vers_tuile(MX, MY)
    alt_t = echantillon(T, PX, PY)
    f = 8  # zoom 13 → zoom 10
    QX = (PX + (tx13 - tx10 * f) * 256) / f; QY = (PY + (ty13 - ty10 * f) * 256) / f
    alt_b = echantillon(B, QX, QY)
    G = np.where(alt_t > 0.3, alt_t, np.minimum(alt_b, -0.5))
    Gb = np.pad(G, 1, constant_values=-500.0)
    x0, y0 = -marge - PAS, -marge - PAS

    def altitude(MX, MY):
        """Altitude (m) aux points de carte : terres au zoom 14, fonds au zoom 10."""
        PX, PY = vers_tuile(MX, MY)
        a14 = echantillon(T14, PX * 2 + (tx13 * 2 - tx14) * 256, PY * 2 + (ty13 * 2 - ty14) * 256)
        ab = echantillon(B, (PX + (tx13 - tx10 * f) * 256) / f, (PY + (ty13 - ty10 * f) * 256) / f)
        return np.where(a14 > 0.3, a14, np.minimum(ab, -0.5))

    fx_ = np.arange(-marge, W + marge + 1, PAS_COTE); fy_ = np.arange(-marge, H + marge + 1, PAS_COTE)
    FX, FY = np.meshgrid(fx_, fy_)
    F = altitude(FX, FY)
    Fb = np.pad(F, 1, constant_values=-500.0)
    xf0, yf0 = -marge - PAS_COTE, -marge - PAS_COTE
    terre = chemin(contours(Fb, 0.0), xf0, yf0, PAS_COTE, mini=8)
    # L'occupation du sol et le trait de côte d'OpenStreetMap (outils/ile_osm.py), plus précis que les altitudes.
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from ile_osm import occupation
    # Les quartiers (positions de packs/ile/donnees/ile.json, en fractions de la carte) pour tracer leurs liaisons
    # par les vraies routes.
    ILE = json.loads((Path(__file__).resolve().parent.parent / "packs/ile/donnees/ile.json").read_text())
    quartiers = {q["id"]: (q["position"][0] * W, q["position"][1] * H) for q in ILE["quartiers"] if q.get("position")}
    osm, masque_ile = occupation(CACHE, projeter, W, H, PAS_SDF, quartiers)
    if osm["terre"]:
        terre = osm.pop("terre")
    # Le vent : en moyenne de l'ouest-nord-ouest (285°, windfinder.com, relevés 2010-2026). Sa direction sous le vent
    # (vers 105°), en vecteur unité de la carte, pour coucher les arbres de la côte.
    lo0, la0 = -2.35, 46.71; az = math.radians(105)
    pa, pb = projeter(lo0, la0), projeter(lo0 + 0.01 * math.sin(az) / math.cos(math.radians(la0)), la0 + 0.01 * math.cos(az))
    nv = math.hypot(pb[0] - pa[0], pb[1] - pa[1]); osm["vent"] = [round((pb[0] - pa[0]) / nv, 3), round((pb[1] - pa[1]) / nv, 3)]
    plage = chemin(contours(Fb, 2.0), xf0, yf0, PAS_COTE, mini=8)
    # Victor (2026-12-16) : « le port me paraît étrange dès le début ». Le trait de côte d'OpenStreetMap porte les
    # jetées, quais et bassins d'aujourd'hui. « Jusqu'au XVIIe siècle, seul un petit port naturel existait »
    # (fr.wikipedia.org/wiki/Port-Joinville) ; le bassin, le port de pêche et la marina datent du XXe siècle. Pour les
    # âges d'avant, un trait de côte « ancien » : autour du port, la terre est ouverte (érodée puis dilatée de 3 unités,
    # 28 m), ce qui efface jetées et quais et garde l'anse naturelle.
    terre_ancien = None
    if osm.get("milieux"):
        from PIL import ImageFilter
        Ma = masque_ile(0.5, sur=2).astype(np.uint8) * 255
        im = Image.fromarray(Ma)
        ouv = im.filter(ImageFilter.MinFilter(13)).filter(ImageFilter.MaxFilter(13))
        port = osm.get("lieux", {}).get("port")
        if port:
            A = np.asarray(im).copy(); O = np.asarray(ouv)
            x0p, x1p, y0p, y1p = [int(v / 0.5) for v in (port[0] - 90, port[0] + 90, port[1] - 80, port[1] + 90)]
            A[y0p:y1p, x0p:x1p] = O[y0p:y1p, x0p:x1p]
            Ga = np.asarray(Image.fromarray(A).resize((W + 1, H + 1), Image.BOX), np.float32) / 255
            Ga = np.pad(Ga, 1, constant_values=0.0)
            terre_ancien = chemin(contours(Ga, 0.5), -1, -1, 1, mini=8)
    fonds = {str(n): chemin(contours(Gb, n), x0, y0, PAS, mini=4) for n in (-2, -5, -10)}

    # Victor (2026-12-16) : les vrais bâtiments à partir de l'âge des machines. Les emprises d'OpenStreetMap (thème
    # buildings d'Overture), à part dans data/ile_bati.json, chargé seulement quand la carte en a besoin : pour chaque
    # bâtiment, le nombre de sommets puis les sommets en dixièmes d'unité (entiers 16 bits, base64).
    import base64 as b64
    from ile_osm import batiments
    if True:
        vals = []
        for r in batiments(CACHE):
            g = r["geo"]; polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"] if g["type"] == "MultiPolygon" else []
            for poly in polys:
                pts = [projeter(c[0], c[1]) for c in poly[0][:-1]]
                if len(pts) < 3 or not all(0 <= x < W and 0 <= y < H for x, y in pts):
                    continue
                vals.append(len(pts)); [vals.extend((int(round(x * 10)), int(round(y * 10)))) for x, y in pts]
        (RACINE / "data" / "ile_bati.json").write_text(json.dumps({"source": "© les contributeurs d'OpenStreetMap (ODbL), via Overture Maps 2026-11-18.0, thème buildings", "pas": 0.1, "b": b64.b64encode(np.array(vals, "<i2").tobytes()).decode()}))

    # Distance signée au rivage (chanfrein 3-4), en unités de carte.
    sx_ = np.arange(0, W + 1, PAS_SDF); sy_ = np.arange(0, H + 1, PAS_SDF)
    SX, SY = np.meshgrid(sx_, sy_)
    M = masque_ile(PAS_SDF) if osm.get("milieux") else altitude(SX, SY) > 0
    M = M[:len(sy_), :len(sx_)]
    def chanfrein(m):
        h, w = m.shape; d = np.where(m, 0.0, 1e9)
        for i in range(h):
            for j in range(w):
                v = d[i, j]
                if i: v = min(v, d[i - 1, j] + 3, d[i - 1, j - 1] + 4 if j else 1e9, d[i - 1, j + 1] + 4 if j < w - 1 else 1e9)
                if j: v = min(v, d[i, j - 1] + 3)
                d[i, j] = v
        for i in range(h - 1, -1, -1):
            for j in range(w - 1, -1, -1):
                v = d[i, j]
                if i < h - 1: v = min(v, d[i + 1, j] + 3, d[i + 1, j + 1] + 4 if j < w - 1 else 1e9, d[i + 1, j - 1] + 4 if j else 1e9)
                if j < w - 1: v = min(v, d[i, j + 1] + 3)
                d[i, j] = v
        return d / 3 * PAS_SDF
    sdf = np.where(M, chanfrein(~M), -chanfrein(M))
    sdf8 = np.clip(np.round(sdf), -127, 127).astype(np.int8)

    # Les falaises : le long du rivage, la hauteur atteinte 6 unités (environ 55 m) à l'intérieur des terres.
    falaises = []
    for l in contours(Fb, 0.0):
        if len(l) < 30:
            continue
        pts = [(xf0 + p[0] * PAS_COTE, yf0 + p[1] * PAS_COTE) for p in l[::2]]
        hs = []
        for i, (x, y) in enumerate(pts):
            a, b = pts[i - 1], pts[(i + 1) % len(pts)]
            tx, ty = b[0] - a[0], b[1] - a[1]; n = math.hypot(tx, ty) or 1
            nx, ny = -ty / n, tx / n
            h1 = altitude(np.array([x + nx * 6]), np.array([y + ny * 6]))[0]; h2 = altitude(np.array([x - nx * 6]), np.array([y - ny * 6]))[0]
            hs.append(max(h1, h2, 0))
        cour = []
        for (x, y), hh in zip(pts + pts[:1], hs + hs[:1]):
            if hh >= 9:
                cour.append([round(x, 1), round(y, 1), round(float(hh), 1)])
            else:
                if len(cour) >= 4:
                    falaises.append(cour)
                cour = []
        if len(cour) >= 4:
            falaises.append(cour)

    # Les rayons du rivage actuel, depuis le centre, rapportés à l'ellipse de la carte.
    cote = []
    for i in range(720):
        a = i / 720 * 2 * math.pi; r = 0.02; dernier = 0.02
        while r < 1.6:
            mx, my = CX + RX * r * math.cos(a), CY + RY * r * math.sin(a)
            px, py = vers_tuile(np.array([mx]), np.array([my]))
            if echantillon(T, px, py)[0] > 0.3:
                dernier = r
            elif r - dernier > 0.06:
                break
            r += 0.004
        cote.append(round(dernier, 4))

    rivages = {str(n): chemin(contours(Gb, n), x0, y0, PAS, mini=4) for n in RIVAGES}
    sortie = {
        "source": "Terrain Tiles (Terrarium), registry.opendata.aws/terrain-tiles : SRTM, GMTED, ETOPO1… ; occupation du sol : © les contributeurs d'OpenStreetMap (ODbL), via Overture Maps " + __import__("ile_osm").VERSION,
        "echelle": round(float(k * m_px), 2),
        "cote": cote, "rivages": rivages, "terre": terre, "terre_ancien": terre_ancien, "plage": plage, "fonds": fonds,
        "falaises": falaises, "osm": osm, "sdf": {"pas": PAS_SDF, "l": int(len(sx_)), "h": int(len(sy_)),
                                      "d": base64.b64encode(sdf8.tobytes()).decode()},
        "max": round(float(G.max()), 1), "min": round(float(G.min()), 1),
    }
    (RACINE / "data" / "ile_relief.json").write_text(json.dumps(sortie, ensure_ascii=False, separators=(",", ":")))
    print("échelle", sortie["echelle"], "m/unité ; alt", sortie["min"], "à", sortie["max"],
          "; taille", len(json.dumps(sortie)) // 1024, "Ko")


if __name__ == "__main__":
    main()
