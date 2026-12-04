"""Le griot, fan du joueur (Victor, 2026-12-04) : jeune, souriant, boubou orange à rayures, bandeau jaune,
une harpe-luth à calebasse dans les bras. Pixel art 40 × 48 dans la palette de l'avatar.
Usage : python3 outils/griot_portrait.py  → écrit packs/griot/donnees/ia.json › griot.portrait"""
import json, pathlib
W, H = 40, 48
g = [["."] * W for _ in range(H)]; ch = [["."] * W for _ in range(H)]
def rect(t, x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if 0 <= x < W and 0 <= y < H: t[y][x] = c
# Manche de l'instrument, derrière le corps : monte à droite de la tête.
for i in range(0, 26):
    x, y = 31 - i // 6, 6 + i
    if y < 34: rect(g, x, y, x + 1, y, "B")
rect(g, 30, 3, 33, 5, "H"); g[4][29] = g[4][34] = "j"       # tête du manche, chevilles
# Tête ronde, peau brune, ombre à droite.
for y in range(6, 23):
    r = 3 if y in (6, 22) else 2 if y in (7, 21) else 1 if y in (8, 20) else 0
    x0, x1 = 12 + r, 27 - r
    for x in range(x0, x1 + 1): g[y][x] = "L" if x < 23 else "J"
    g[y][x0 - 1] = g[y][x1 + 1] = "8"
for x in range(15, 25): g[5][x] = g[23][x] = "8"
rect(g, 10, 13, 10, 16, "L"); rect(g, 29, 13, 29, 16, "J"); g[12][10] = g[17][10] = g[12][29] = g[17][29] = "8"   # oreilles
# Yeux grands ouverts, sourcils hauts : le fan émerveillé.
rect(g, 14, 11, 17, 14, "w"); rect(g, 22, 11, 25, 14, "w"); rect(g, 15, 12, 16, 14, "k"); rect(g, 23, 12, 24, 14, "k")
g[12][16] = g[12][24] = "w"
rect(g, 14, 9, 17, 9, "8"); rect(g, 22, 9, 25, 9, "8")
# Joues et grand sourire, bouche ouverte qui chante.
g[16][13] = g[16][26] = "m"
rect(g, 16, 17, 23, 17, "8"); rect(g, 17, 18, 22, 19, "1"); rect(g, 17, 18, 22, 18, "w"); g[19][19] = g[19][20] = "f"
g[16][19] = g[16][20] = "J"
# Cou, boubou orange à rayures jaunes, col brodé.
rect(g, 17, 23, 22, 25, "J")
rect(g, 8, 25, 31, 41, "o"); rect(g, 7, 27, 7, 41, "O"); rect(g, 32, 27, 32, 41, "O")
for x in range(9, 31): g[24][x] = "O"
for y in (29, 33, 37):
    rect(g, 8, y, 31, y, "y")
    for x in range(9, 31, 3): g[y + 1][x] = "Y"
rect(g, 15, 25, 24, 26, "y"); rect(g, 16, 26, 23, 26, "U"); g[27][19] = g[27][20] = "U"
# Calebasse de l'instrument contre le ventre, cordes qui montent vers le manche.
for y in range(30, 42):
    r = 3 if y in (30, 41) else 2 if y in (31, 40) else 1 if y in (32, 39) else 0
    for x in range(14 + r, 27 - r): g[y][x] = "t" if x < 21 else "b"
rect(g, 18, 33, 21, 36, "V"); rect(g, 19, 37, 20, 38, "B")
for y in range(25, 34):
    for x in (21, 23, 25): g[y][x] = "j"
rect(g, 20, 33, 26, 33, "H")
# Mains sur l'instrument.
rect(g, 11, 31, 13, 33, "L"); rect(g, 26, 26, 28, 28, "J"); g[30][11] = g[34][12] = "8"
# Jambes, sandales.
rect(g, 9, 42, 30, 42, "O")
rect(g, 13, 43, 18, 45, "J"); rect(g, 21, 43, 26, 45, "J")
rect(g, 12, 46, 18, 47, "H"); rect(g, 21, 46, 27, 47, "H")
# Cheveux : petites tresses courtes, bandeau jaune.
for y in range(2, 10):
    r = 4 if y == 2 else 2 if y == 3 else 1 if y == 4 else 0
    for x in range(11 + r, 29 - r):
        if y < 8 or x < 14 or x > 25: ch[y][x] = "8" if (x + y) % 3 else "0"
rect(ch, 11, 7, 28, 8, "y"); rect(ch, 11, 8, 28, 8, "Y")
racine = pathlib.Path(__file__).resolve().parent.parent
p = racine / "packs/griot/donnees/ia.json"; d = json.loads(p.read_text())
d["griot"]["portrait"] = {"couleurs": {}, "base": ["".join(l) for l in g], "cheveux": ["".join(l) for l in ch]}
p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
if __name__ == "__main__" and "--png" in __import__("sys").argv:
    from PIL import Image
    pal = json.loads((racine / "packs/socle/donnees/avatar.json").read_text())["palette"]
    im = Image.new("RGBA", (W, H), (240, 236, 226, 255))
    for t in (g, ch):
        for y in range(H):
            for x in range(W):
                c = t[y][x]
                if c != ".": im.putpixel((x, y), tuple(int(pal[c][i:i + 2], 16) for i in (1, 3, 5)) + (255,))
    im.resize((W * 8, H * 8), Image.NEAREST).save(__import__("sys").argv[-1])
