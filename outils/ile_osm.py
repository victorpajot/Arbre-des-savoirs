"""L'occupation du sol réelle de l'île d'Yeu, d'après OpenStreetMap (© les contributeurs d'OpenStreetMap, ODbL), lue
dans la redistribution d'Overture Maps (fichiers GeoParquet publics sur S3, thèmes base, divisions, transportation).

Appelé par outils/ile_relief.py ; demande pyarrow et shapely (pip install pyarrow shapely). Les extraits sont gardés en
cache hors du dépôt (voir CACHE dans ile_relief.py). `projeter(lon, lat)` doit rendre des coordonnées de carte.
"""
import base64, io, json, math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

VERSION = "2026-11-18.0"
BBOX = (-2.42, 46.66, -2.27, 46.75)
TYPES = ["base/land", "base/land_use", "base/land_cover", "base/water", "base/infrastructure", "divisions/division", "transportation/segment"]


def extraire(cache: Path):
    f = cache / f"overture_{VERSION}.json"
    if f.exists():
        return json.loads(f.read_text())
    import pyarrow.dataset as ds, pyarrow.compute as pc, pyarrow.fs as pfs
    from shapely import wkb
    s3 = pfs.S3FileSystem(anonymous=True, region="us-west-2")
    B = BBOX; out = {}
    for t in TYPES:
        theme, typ = t.split("/")
        d = ds.dataset(f"overturemaps-us-west-2/release/{VERSION}/theme={theme}/type={typ}/", filesystem=s3, format="parquet")
        filtre = (pc.field("bbox", "xmin") < B[2]) & (pc.field("bbox", "xmax") > B[0]) & (pc.field("bbox", "ymin") < B[3]) & (pc.field("bbox", "ymax") > B[1])
        cols = [c for c in ["subtype", "class", "names", "geometry"] if c in d.schema.names]
        out[typ] = [{"subtype": r.get("subtype"), "class": r.get("class"), "nom": (r.get("names") or {}).get("primary"),
                     "geo": wkb.loads(r["geometry"]).__geo_interface__} for r in d.to_table(filter=filtre, columns=cols).to_pylist()]
    cache.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(out))
    return out


def anneaux(geo):
    """Les anneaux extérieurs (et trous) d'un Polygon ou MultiPolygon."""
    if geo["type"] == "Polygon":
        return [geo["coordinates"]]
    if geo["type"] == "MultiPolygon":
        return geo["coordinates"]
    return []


def lignes(geo):
    if geo["type"] == "LineString":
        return [geo["coordinates"]]
    if geo["type"] == "MultiLineString":
        return geo["coordinates"]
    return []


def occupation(cache: Path, projeter, W, H, pas_masque):
    D = extraire(cache)

    def P(c):
        return projeter(c[0], c[1])

    def chemin_poly(geos, simplifie=1.2):
        d = []
        for g in geos:
            for poly in anneaux(g):
                for ring in poly:
                    pts = [P(c) for c in ring]
                    if len(pts) < 3:
                        continue
                    garde = [pts[0]]
                    for p in pts[1:]:
                        if math.hypot(p[0] - garde[-1][0], p[1] - garde[-1][1]) >= simplifie:
                            garde.append(p)
                    if len(garde) >= 3:
                        d.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in garde) + "Z")
        return "".join(d)

    def chemin_lignes(geos, simplifie=1.5):
        d = []
        for g in geos:
            for l in lignes(g):
                pts = [P(c) for c in l]
                garde = [pts[0]]
                for p in pts[1:]:
                    if math.hypot(p[0] - garde[-1][0], p[1] - garde[-1][1]) >= simplifie:
                        garde.append(p)
                if len(garde) >= 2:
                    d.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in garde))
        return "".join(d)

    land, lu, lc, eau, div, seg = (D.get(k, []) for k in ("land", "land_use", "land_cover", "water", "division", "segment"))
    choisir = lambda rows, f: [r["geo"] for r in rows if f(r)]
    ile = choisir(land, lambda r: r["class"] == "island" and r["nom"] == "Île d'Yeu")
    ilots = choisir(land, lambda r: r["class"] == "islet")
    # Seulement ce qui vient d'OpenStreetMap (thème base/land) : la couverture « land_cover » d'Overture vient de
    # satellites (ESA WorldCover) et peint presque toute l'île en forêt.
    bois = choisir(land, lambda r: r["subtype"] == "forest")
    lande = choisir(land, lambda r: r["class"] == "heath")
    fourres = choisir(land, lambda r: r["class"] == "scrub")
    humide = choisir(land, lambda r: r["subtype"] == "wetland")
    etangs = choisir(eau, lambda r: r["class"] in ("pond", "reservoir", "water") and r["geo"]["type"] != "Point")
    plages = choisir(land, lambda r: r["class"] == "beach")
    rochers = choisir(land, lambda r: r["subtype"] == "rock" and r["geo"]["type"] != "Point")
    prairies = choisir(lu, lambda r: r["class"] in ("meadow", "farmland", "grass"))
    bati = choisir(lu, lambda r: r["subtype"] == "residential")
    ruisseaux = choisir(eau, lambda r: r["class"] in ("stream", "drain"))
    point = lambda geo: P(geo["coordinates"]) if geo["type"] == "Point" else P(np.mean(np.array(anneaux(geo)[0][0]), axis=0))
    nommes = {r["nom"]: r for r in div + land + lu if r["nom"]}
    lieux = {}
    for cle, nom in [("port", "Port-Joinville"), ("bourg", "Saint-Sauveur"), ("meule", "Port de La Meule"), ("chateau", None)]:
        if nom and nom in nommes:
            lieux[cle] = [round(v, 1) for v in point(nommes[nom]["geo"])]
    for r in D.get("infrastructure", []):
        if r["nom"] == "Le Vieux Château":  # point d'information au pied du Vieux-Château (et de sa tour octogonale)
            lieux["chateau"] = [round(v, 1) for v in point(r["geo"])]
        if r["nom"] == "Gros Moulin":  # arrêt de car au carrefour des rues du Gros Moulin, Moulin Cassé, Moulin Maingourd
            lieux["moulin"] = [round(v, 1) for v in point(r["geo"])]
    grottes = [[round(v, 1) for v in P(r["geo"]["coordinates"])] + [r["nom"]] for r in land if r["class"] == "cave_entrance" and r["geo"]["type"] == "Point"]
    caps = [[round(v, 1) for v in P(r["geo"]["coordinates"])] + [r["nom"]] for r in eau if r["class"] in ("cape", "bay") and r["geo"]["type"] == "Point" and r["nom"] and "Gascogne" not in r["nom"]]

    # Un masque des milieux, une case par pas_masque unités : 1 bois, 2 lande, 3 fourrés, 4 humide, 5 eau douce, 6 bâti,
    # 7 prairie. Tracé en sur-échantillonné puis réduit, l'ordre fait que l'eau et le bois l'emportent.
    k = 2
    w, h = int(W / pas_masque) + 1, int(H / pas_masque) + 1
    im = Image.new("L", (w * k, h * k), 0); dr = ImageDraw.Draw(im)
    for code, geos in [(7, prairies), (6, bati), (2, lande), (3, fourres), (1, bois), (4, humide), (5, etangs)]:
        for g in geos:
            for poly in anneaux(g):
                for i, ring in enumerate(poly):
                    pts = [(P(c)[0] / pas_masque * k, P(c)[1] / pas_masque * k) for c in ring]
                    if len(pts) >= 3:
                        dr.polygon(pts, fill=code if i == 0 else 0)
    masque = np.asarray(im)[::k, ::k].astype(np.uint8)

    def masque_ile(pas, sur=4):
        """La terre de l'île (et des îlots) en booléens, une case par `pas` unités."""
        wi, hi = int(W / pas) + 1, int(H / pas) + 1
        m = Image.new("L", (wi * sur, hi * sur), 0); dm = ImageDraw.Draw(m)
        for g in ile + ilots:
            for poly in anneaux(g):
                for i, ring in enumerate(poly):
                    pts = [(P(c)[0] / pas * sur, P(c)[1] / pas * sur) for c in ring]
                    if len(pts) >= 3:
                        dm.polygon(pts, fill=255 if i == 0 else 0)
        return np.asarray(m.resize((wi, hi), Image.BOX)) > 127

    # Les milieux peints (Victor, 2026-12-16 : « plutôt des dégradés ») : une image RGBA, une case par 2 unités, aux
    # bords fondus, au lieu de milliers de polygones. Bois, fourrés, lande, zones humides, rochers, plages, eau douce.
    pas_im, sur = 2, 3
    wi, hi = int(W / pas_im) + 1, int(H / pas_im) + 1
    couche = np.zeros((hi, wi, 4), np.float64)
    for geos, coul, alpha, flou in [(fourres, (138, 160, 56), 0.5, 1.6), (lande, (206, 140, 72), 0.55, 1.6),
                                    (bois, (84, 138, 48), 0.72, 1.4), (humide, (160, 166, 70), 0.6, 1.0),
                                    (rochers, (158, 148, 132), 0.8, 0.6), (plages, (255, 226, 150), 0.92, 0.6),
                                    (etangs, (31, 187, 194), 1.0, 0.5)]:
        m = Image.new("L", (wi * sur, hi * sur), 0); dm = ImageDraw.Draw(m)
        for g in geos:
            for poly in anneaux(g):
                for i, ring in enumerate(poly):
                    pts = [(P(c)[0] / pas_im * sur, P(c)[1] / pas_im * sur) for c in ring]
                    if len(pts) >= 3:
                        dm.polygon(pts, fill=255 if i == 0 else 0)
        m = m.resize((wi, hi), Image.BOX).filter(ImageFilter.GaussianBlur(flou))
        a = np.asarray(m, np.float64)[..., None] / 255 * alpha
        couche[..., :3] = np.array(coul) * a + couche[..., :3] * (1 - a)  # couleurs prémultipliées, « par-dessus »
        couche[..., 3:] = a + couche[..., 3:] * (1 - a)
    rgb = couche[..., :3] / np.maximum(couche[..., 3:], 1e-6)
    img = np.concatenate([np.clip(rgb, 0, 255), np.clip(couche[..., 3:] * 255, 0, 255)], axis=2).astype(np.uint8)
    b = io.BytesIO(); Image.fromarray(img, "RGBA").save(b, "PNG")
    milieux = {"x": 0, "y": 0, "l": (wi - 1) * pas_im, "h": (hi - 1) * pas_im, "png": base64.b64encode(b.getvalue()).decode()}

    # Les ovales qui servent au jeu (quêtes de forêt et de marais, abords de l'étang) : posés sur le plus grand
    # massif réel de chaque milieu.
    def massif(codes):
        sel = np.isin(masque, codes); vu = np.zeros_like(sel); best = []
        for y0, x0 in zip(*np.nonzero(sel)):
            if vu[y0, x0]:
                continue
            pile, comp = [(y0, x0)], []; vu[y0, x0] = True
            while pile:
                y, x = pile.pop(); comp.append((y, x))
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        yy, xx = y + dy, x + dx
                        if 0 <= yy < sel.shape[0] and 0 <= xx < sel.shape[1] and sel[yy, xx] and not vu[yy, xx]:
                            vu[yy, xx] = True; pile.append((yy, xx))
            if len(comp) > len(best):
                best = comp
        if not best:
            return None
        a = np.array(best, np.float64) * pas_masque
        cy, cx = a.mean(0); sy, sx = a.std(0)
        return [round(cx, 1), round(cy, 1), round(max(8, 1.6 * sx), 1), round(max(6, 1.6 * sy), 1)]
    zones = {k: v for k, v in (("bois", massif([1])), ("marais", massif([4, 5])), ("lac", massif([5]))) if v}

    return {
        "terre": chemin_poly(ile + ilots, 0.8),
        "milieux": milieux, "zones": zones, "ruisseaux": chemin_lignes(ruisseaux),
        "routes": {"grandes": chemin_lignes(choisir(seg, lambda r: r["class"] in ("tertiary", "secondary", "primary")), 2.5),
                   "petites": chemin_lignes(choisir(seg, lambda r: r["class"] in ("unclassified", "residential", "living_street")), 2.5)},
        "lieux": lieux, "grottes": grottes, "caps": caps,
        "masque": {"pas": pas_masque, "l": int(w), "h": int(h), "d": base64.b64encode(masque.tobytes()).decode()},
    }, masque_ile
