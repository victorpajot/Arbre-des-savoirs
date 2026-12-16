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


# Les sites historiques de l'île (thème places d'Overture, qui reprend OpenStreetMap et d'autres sources) : nom exact
# du lieu → identifiant utilisé par l'interface.
SITES = {"Dolmen de la Planche à Puare": "dolmen-planche-puare", "Dolmen des Petits Fradets": "dolmen-petits-fradets",
         "Dolmen des Landes": "dolmen-landes", "Menhir du Sud": "menhir-sud", "Vieux-Château de l'Île d'Yeu": "vieux-chateau",
         "Phare de l'île d'Yeu": "grand-phare", "Phare de la Pointe des Corbeaux": "phare-corbeaux",
         "Fort de Pierre-Levée": "fort-pierre-levee", "Église Saint-Sauveur": "eglise-saint-sauveur",
         "Chapelle de la Meule": "chapelle-meule", "Moulin du Camp": "moulin-camp"}


def lieux_historiques(cache: Path):
    f = cache / f"places_{VERSION}.json"
    if not f.exists():
        import pyarrow.dataset as ds, pyarrow.compute as pc, pyarrow.fs as pfs
        from shapely import wkb
        s3 = pfs.S3FileSystem(anonymous=True, region="us-west-2"); B = BBOX
        d = ds.dataset(f"overturemaps-us-west-2/release/{VERSION}/theme=places/type=place/", filesystem=s3, format="parquet")
        filtre = (pc.field("bbox", "xmin") < B[2]) & (pc.field("bbox", "xmax") > B[0]) & (pc.field("bbox", "ymin") < B[3]) & (pc.field("bbox", "ymax") > B[1])
        out = []
        for r in d.to_table(filter=filtre, columns=["names", "basic_category", "geometry"]).to_pylist():
            g = wkb.loads(r["geometry"])
            out.append({"nom": (r.get("names") or {}).get("primary"), "bc": r.get("basic_category"), "lon": g.x, "lat": g.y})
        f.write_text(json.dumps(out))
    return json.loads(f.read_text())


def batiments(cache: Path):
    """Les emprises des bâtiments (thème buildings d'Overture, issues d'OpenStreetMap), en cache."""
    f = cache / f"buildings_{VERSION}.json"
    if not f.exists():
        import pyarrow.dataset as ds, pyarrow.compute as pc, pyarrow.fs as pfs
        from shapely import wkb
        s3 = pfs.S3FileSystem(anonymous=True, region="us-west-2"); B = BBOX
        d = ds.dataset(f"overturemaps-us-west-2/release/{VERSION}/theme=buildings/type=building/", filesystem=s3, format="parquet")
        filtre = (pc.field("bbox", "xmin") < B[2]) & (pc.field("bbox", "xmax") > B[0]) & (pc.field("bbox", "ymin") < B[3]) & (pc.field("bbox", "ymax") > B[1])
        f.write_text(json.dumps([{"geo": wkb.loads(r["geometry"]).__geo_interface__} for r in d.to_table(filter=filtre, columns=["geometry"]).to_pylist()]))
    return json.loads(f.read_text())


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


# Le coût d'un mètre selon la voie : les liaisons entre quartiers préfèrent les routes aux sentiers.
COUT_VOIE = {"primary": 1.0, "secondary": 1.0, "tertiary": 1.0, "unclassified": 1.1, "residential": 1.1, "living_street": 1.15,
             "track": 1.25, "service": 1.4, "path": 1.5, "footway": 1.6, "cycleway": 1.6, "pedestrian": 1.6, "unknown": 1.6}


def liaisons(seg, P, quartiers):
    """Le plus court chemin par les vraies voies (OpenStreetMap) entre chaque paire de quartiers : {"a|b": [x, y, …]}.
    Chaque quartier se raccroche au nœud le plus proche du plus grand réseau connexe."""
    import heapq
    voisins, pos = {}, {}
    def noeud(p):
        k = (round(p[0] * 10), round(p[1] * 10)); pos[k] = p; return k
    for r in seg:
        c = COUT_VOIE.get(r["class"])
        if c is None:
            continue
        for l in lignes(r["geo"]):
            ks = [noeud(P(q)) for q in l]
            for a, b in zip(ks, ks[1:]):
                if a == b:
                    continue
                d = math.hypot(pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]) * c
                voisins.setdefault(a, []).append((b, d)); voisins.setdefault(b, []).append((a, d))
    # Le plus grand réseau connexe.
    comp, vu = [], set()
    for k in voisins:
        if k in vu:
            continue
        pile, c = [k], []
        vu.add(k)
        while pile:
            n = pile.pop(); c.append(n)
            for m, _ in voisins[n]:
                if m not in vu:
                    vu.add(m); pile.append(m)
        if len(c) > len(comp):
            comp = c
    reseau = np.array([pos[k] for k in comp])
    def accroche(xy):
        i = int(np.argmin(((reseau - np.array(xy)) ** 2).sum(1))); return comp[i]
    def dijkstra(a, b):
        dist, prec, tas = {a: 0.0}, {}, [(0.0, a)]
        while tas:
            d, n = heapq.heappop(tas)
            if n == b:
                break
            if d > dist[n]:
                continue
            for m, w in voisins[n]:
                nd = d + w
                if nd < dist.get(m, 1e18):
                    dist[m] = nd; prec[m] = n; heapq.heappush(tas, (nd, m))
        ch = [b]
        while ch[-1] != a:
            ch.append(prec[ch[-1]])
        return ch[::-1]
    out, ids = {}, list(quartiers)
    for i, qa in enumerate(ids):
        for qb in ids[i + 1:]:
            ch = [pos[k] for k in dijkstra(accroche(quartiers[qa]), accroche(quartiers[qb]))]
            garde = [ch[0]]
            for p in ch[1:-1]:
                if math.hypot(p[0] - garde[-1][0], p[1] - garde[-1][1]) >= 0.8:
                    garde.append(p)
            garde.append(ch[-1])
            out[qa + "|" + qb] = [round(v, 1) for p in garde for v in p]
    return out


def occupation(cache: Path, projeter, W, H, pas_masque, quartiers=None):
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

    # Victor (2026-12-16) : « les dégradés ne sont pas esthétiques », « être sur une échelle réelle ». Plus d'image
    # floue : un masque fin des milieux, une case par unité de carte (9,4 m), en PNG à niveaux de gris (la valeur est
    # le code du milieu ; 8 rochers, 9 plage, 10 aérodrome en plus). L'interface y peint ses aplats nets et plante les arbres à leur
    # taille réelle.
    sur = 2
    fin = Image.new("L", (W * sur, H * sur), 0); df = ImageDraw.Draw(fin)
    for code, geos in [(7, prairies), (6, bati), (2, lande), (3, fourres), (1, bois), (4, humide), (9, plages), (8, rochers), (5, etangs)]:
        for g in geos:
            for poly in anneaux(g):
                for i, ring in enumerate(poly):
                    pts = [(P(c)[0] * sur, P(c)[1] * sur) for c in ring]
                    if len(pts) >= 3:
                        df.polygon(pts, fill=code if i == 0 else 0)
    fin = fin.resize((W, H), Image.NEAREST)
    # Victor (2026-12-16) : la croix de l'aérodrome se voyait dès les premiers âges. L'emprise de l'aérodrome (OSM
    # aeroway=aerodrome) a son propre code, 10, là où elle n'est ni bois ni bâti ni eau : l'interface la peint en lande
    # avant l'âge de l'atome (comme les landes qui l'entourent), en prairie ensuite.
    aero = choisir(D.get("infrastructure", []), lambda r: r["class"] == "airport" and r["geo"]["type"] in ("Polygon", "MultiPolygon"))
    if aero:
        ma = Image.new("L", (W, H), 0); dma = ImageDraw.Draw(ma)
        for g in aero:
            for poly in anneaux(g):
                pts = [P(c) for c in poly[0]]
                if len(pts) >= 3:
                    dma.polygon(pts, fill=1)
        fa = np.asarray(fin).copy(); fa[(np.asarray(ma) == 1) & np.isin(fa, [0, 2, 7])] = 10
        fin = Image.fromarray(fa)
    b = io.BytesIO(); fin.save(b, "PNG", optimize=True)
    milieux = {"pas": 1, "l": W, "h": H, "png": base64.b64encode(b.getvalue()).decode()}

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
    def parcelles():
        """Les prés et les cultures d'OpenStreetMap : [cx, cy, aire (unités²), contour, "pre" | "culture"], du plus grand au
        plus petit."""
        out = []
        for r in lu:
            if r["class"] not in ("meadow", "farmland"):
                continue
            for poly in anneaux(r["geo"]):
                pts = [P(c) for c in poly[0]]
                if len(pts) < 4:
                    continue
                a = 0.5 * abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1])))
                if a < 6:
                    continue
                cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
                out.append([round(cx, 1), round(cy, 1), round(a), "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z", "pre" if r["class"] == "meadow" else "culture"])
        return sorted(out, key=lambda q: -q[2])
    zones = {k: v for k, v in (("bois", massif([1])), ("marais", massif([4, 5])), ("lac", massif([5]))) if v}

    return {
        "terre": chemin_poly(ile + ilots, 0.8),
        "milieux": milieux, "zones": zones, "ruisseaux": chemin_lignes(ruisseaux),
        "routes": {"grandes": chemin_lignes(choisir(seg, lambda r: r["class"] in ("tertiary", "secondary", "primary")), 2.5),
                   "petites": chemin_lignes(choisir(seg, lambda r: r["class"] in ("unclassified", "residential", "living_street")), 2.5)},
        "lieux": lieux, "grottes": grottes, "caps": caps,
        "liaisons": liaisons(seg, P, quartiers) if quartiers else {},
        "parcelles": parcelles(), "haies": chemin_lignes(choisir(D.get("infrastructure", []), lambda r: r["class"] == "hedge") + choisir(land, lambda r: r["class"] == "tree_row"), 0.6),
        "murets": chemin_lignes(choisir(D.get("infrastructure", []), lambda r: r["class"] == "wall"), 0.6),
        "sites": {SITES[r["nom"]]: [round(v, 1) for v in P((r["lon"], r["lat"]))] for r in lieux_historiques(cache) if r["nom"] in SITES},
    }, masque_ile
