# Gabarit commun des savants : un personnage se décrit par son teint, sa coiffure, sa barbe, sa tenue et son objet.
# Mêmes règles que sprite.py : cou caché et en ombre, pas de sourcils en arc (orbites ombrées), pas de narines,
# moustaches tombantes coupées par le bas du nez, épaules en pente, objet dont la prise se comprend.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from sprite import Sprite, W, H, joue, torse, jambes, BASE, PLAT
TEINTS=dict(clair=((240,206,184),(206,166,146)), rose=((244,214,200),(212,176,162)), pale=((238,216,200),(204,178,162)), hale=((222,176,138),(184,136,102)),
            olive=((208,164,124),(170,124,90)), brun=((178,126,92),(140,94,66)), fonce=((130,88,64),(98,62,44)), asie=((236,204,170),(202,164,132)), vieux=((232,198,176),(198,160,140)))
CHEVEUX=dict(noir=((40,34,38),(78,68,70)), brun=((70,48,38),(108,80,62)), chatain=((112,80,54),(150,114,80)), blond=((204,170,104),(170,134,76)), roux=((170,92,50),(206,130,78)),
             gris=((150,148,148),(112,110,112)), blanc=((232,230,226),(190,188,188)), poudre=((204,202,206),(160,158,166)), sel=((104,100,102),(160,158,158)))
def C(s,n,c,plat=True):
    if n not in s.pal: s.pal[n]=c; s.noms.append(n)
    if plat: s.plat.add(n)
    return n
FACES=dict(ovale=(16,32,9), rond=(14,34,9), carre=(14,34,10), long=(16,32,7), fin=(17,31,10), large=(13,35,10), coeur=(15,33,9), joufflu=(14,34,10))
def visage(s,f):
    x0,x1,y0=FACES[f]
    if f=='ovale': s.ell('peau',16,9,32,30); s.poly('peau',(16,21),(32,21),(30,28),(27,33),(21,33),(18,28)); yb=33
    elif f=='rond': s.ell('peau',14,9,34,33); yb=33
    elif f=='carre': s.poly('peau',(16,10),(32,10),(34,13),(34,27),(31,33),(17,33),(14,27),(14,13)); yb=33
    elif f=='long': s.ell('peau',16,7,32,28); s.poly('peau',(16,19),(32,19),(31,29),(27,35),(21,35),(17,29)); yb=35
    elif f=='large': s.poly('peau',(16,10),(32,10),(35,14),(35,28),(31,34),(17,34),(13,28),(13,14)); yb=34
    elif f=='coeur': s.ell('peau',15,9,33,27); s.poly('peau',(15,19),(33,19),(30,27),(25,33),(23,33),(18,27)); yb=33
    elif f=='joufflu': s.ell('peau',14,10,34,30); s.ell('peau',14,20,34,34); yb=34
    else: s.ell('peau',17,10,31,29); s.poly('peau',(17,21),(31,21),(30,27),(27,32),(21,32),(18,27)); yb=32
    joue(s,y0=y0+1,y1=yb)
    return yb
def oreilles(s,f):
    x0,x1,y0=FACES[f]
    s.poly('peau',(x0-2,18),(x0,18),(x0,23),(x0-1,23),(x0-2,21)); s.poly('peau',(x1+2,18),(x1,18),(x1,23),(x1+1,23),(x1+2,21))
# ---------- coiffures : dos() avant le visage, face() après
def coif_dos(s,k,f):
    x0,x1,y0=FACES[f]; L=x0-1; R=x1+1; T=y0-4; c='cheveux'
    if k in ('court','raie','arriere','cote'): s.ell(c,L,T,R,T+16)
    elif k=='chignon': s.ell(c,L,T,R,T+16); s.ell(c,19,T-5,29,T+3)
    elif k=='chignon_bas': s.ell(c,L,T,R,T+16); s.ell(c,L-2,T+14,L+3,T+22); s.ell(c,R-3,T+14,R+2,T+22)
    elif k=='long': s.ell(c,L-1,T,R+1,T+18); s.poly(c,(L-2,T+9),(L+4,T+9),(L+3,44),(L-4,44)); s.poly(c,(R+2,T+9),(R-4,T+9),(R-3,44),(R+4,44))
    elif k=='milong': s.ell(c,L-1,T,R+1,T+18); s.poly(c,(L-2,T+9),(L+4,T+9),(L+3,36),(L-3,36)); s.poly(c,(R+2,T+9),(R-4,T+9),(R-3,36),(R+3,36))
    elif k=='carre': s.ell(c,L-1,T,R+1,T+18); s.rect(c,L-1,T+9,L+3,30); s.rect(c,R-3,T+9,R+1,30)
    elif k=='boucles':
        s.ell(c,L-3,T-2,R+3,T+18)
        for y in range(T+10,44,6): s.ell(c,L-6,y,L+4,y+9); s.ell(c,R-4,y,R+6,y+9)
    elif k=='perruque': s.ell(c,L-1,T-1,R+1,T+16); s.ell(c,L-4,T+11,L+2,T+17); s.ell(c,L-4,T+16,L+2,T+22); s.ell(c,R-2,T+11,R+4,T+17); s.ell(c,R-2,T+16,R+4,T+22)
    elif k=='afro': s.ell(c,L-3,T-3,R+3,T+18)
    elif k=='crepu': s.ell(c,L,T+1,R,T+15)
    elif k=='bouffant': s.ell(c,L-2,T-2,R+2,T+17); s.ell(c,L-3,T+6,L+3,T+18); s.ell(c,R-3,T+6,R+3,T+18)
    elif k=='ebouriffe':
        s.ell(c,L-1,T-1,R+1,T+16); s.px(c,(L-2,T+5),(L-3,T+8),(L-2,T+11),(L-3,T+13),(R+2,T+5),(R+3,T+8),(R+2,T+11),(R+3,T+13),(L+5,T-2),(R-6,T-2))
    elif k in ('degarni','couronne'): s.ell(c,L-1,T+9,L+4,T+22); s.ell(c,R-4,T+9,R+1,T+22)
    elif k=='tonsure': s.ell(c,L,T+3,R,T+18)
    elif k=='touffes': s.ell(c,L-5,T+7,L+4,T+22); s.ell(c,R-4,T+7,R+5,T+22); s.px(c,(L-5,T+9),(R+5,T+9),(L-3,T+6),(R+3,T+6))
    elif k=='queue': s.ell(c,L,T,R,T+16); s.rect(c,R-1,T+12,R+2,T+26)
def crane(s,f):
    x0,x1,y0=FACES[f]; s.ell('peau',x0,y0-3,x1,y0+12)
def coif_face(s,k,f,raie=None):
    x0,x1,y0=FACES[f]; L=x0-1; R=x1+1; T=y0-4; c='cheveux'; c2='cheveux2'
    if k in ('court','cote','queue'):
        s.poly(c,(L,T+14),(L,T+5),(L+5,T),(R-5,T),(R,T+5),(R,T+14),(R-2,T+8),(L+9,T+6),(L+5,T+8),(L+2,T+14))
        s.px('peau2',(L+7,T+1),(L+7,T+2),(L+8,T+3),(L+8,T+4),(L+8,T+5)); s.px(c2,(24,T+2),(27,T+2),(R-5,T+3),(R-3,T+6),(L+3,T+4))
    elif k in ('raie','chignon','chignon_bas','long','milong','carre'):
        s.poly(c,(L+1,T+13),(L+1,T+5),(24,T+2),(R-1,T+5),(R-1,T+13),(R-3,T+7),(24,T+5),(L+3,T+7)); s.px('peau2',(24,T+3),(24,T+4)); s.px(c2,(L+5,T+4),(R-5,T+4),(L+3,T+7),(R-3,T+7))
    elif k in ('arriere','boucles','perruque','bouffant'):
        s.poly(c,(L,T+14),(L,T+6),(L+4,T+1),(R-4,T+1),(R,T+6),(R,T+14),(R-2,T+8),(R-5,T+4),(L+5,T+4),(L+2,T+8)); s.px(c2,(L+6,T+2),(24,T+2),(R-6,T+2),(L+2,T+7),(R-2,T+7))
    elif k in ('afro','crepu'):
        s.poly(c,(L,T+13),(L,T+5),(L+4,T+1),(R-4,T+1),(R,T+5),(R,T+13),(R-2,T+7),(L+2,T+7)); s.px(c2,(L+4,T+3),(24,T+1),(R-4,T+3),(L+8,T+5),(R-8,T+5))
    elif k=='ebouriffe':
        s.poly(c,(L,T+14),(L,T+6),(L+4,T+1),(R-4,T+1),(R,T+6),(R,T+14),(R-2,T+8),(R-6,T+5),(24,T+7),(L+6,T+5),(L+2,T+8)); s.px(c2,(L+4,T+2),(L+9,T+1),(R-9,T+3),(R-4,T+2),(L+1,T+8),(R-1,T+8),(24,T+4))
    elif k=='degarni': s.px(c2,(L,T+13),(R,T+13),(L+1,T+18),(R-1,T+18)); s.px('blanc',(x0+5,y0),(x0+6,y0))
    elif k=='couronne': s.px(c2,(L,T+13),(R,T+13)); s.px(c,(22,T+3),(24,T+2),(26,T+3)); s.px('blanc',(x0+5,y0))
    elif k in ('chauve','touffes'): s.px('blanc',(x0+5,y0),(x0+6,y0)); s.px(c2,(L-2,T+12),(R+2,T+12),(L-3,T+17),(R+3,T+17)) if k=='touffes' else None
    elif k=='tonsure': s.poly(c,(L+1,T+12),(L+1,T+7),(R-1,T+7),(R-1,T+12),(R-3,T+9),(L+3,T+9)); s.ell('peau',19,T+1,29,T+6)
    if raie=='d' and k in ('court','cote'): pass
# ---------- coiffes
def coiffe(s,k,f,c1,c2=None):
    x0,x1,y0=FACES[f]; L=x0-1; R=x1+1; T=y0-4
    a=C(s,'coiffe',c1,False); b=C(s,'coiffe2',c2 or tuple(int(v*0.75) for v in c1))
    if k=='turban':
        s.ell(a,L-3,T-4,R+3,T+11); s.ell(a,L-2,T-6,R+2,T+6); s.line(b,L-1,T+8,R-2,T-2); s.line(b,L+3,T+9,R+1,T+1); s.line(b,L-2,T+3,24,T-5)
    elif k=='calotte': s.chord(a,(L-2,T-1,R+2,T+17),180,360); s.rect(b,L-1,T+7,R+1,T+7)
    elif k=='bonnet_f': s.ell(a,L-3,T-2,R+3,T+18); s.rect(a,L-2,T+12,L+2,T+26); s.rect(a,R-2,T+12,R+2,T+26); s.px(b,(L-2,T+6),(R+2,T+6),(L,T),(R,T),(24,T-2),(L-2,T+16),(R+2,T+16),(L-1,T+22),(R+1,T+22))
    elif k=='voile': s.ell(a,L-3,T-1,R+3,T+20); s.poly(a,(L-3,T+10),(R+3,T+10),(R+6,44),(L-6,44))
    elif k=='capuche': s.ell(a,L-4,T-3,R+4,T+22); s.poly(a,(L-4,T+10),(R+4,T+10),(R+5,40),(L-5,40))
    elif k=='beret': s.ell(a,L-4,T-3,R+1,T+7); s.rect(b,L,T+6,R,T+7)
    elif k=='melon': s.chord(a,(L+1,T-5,R-1,T+13),180,360); s.rect(a,L-3,T+4,R+3,T+5); s.rect(b,L+1,T+2,R-1,T+3)
    elif k=='haut': s.rect(a,L+2,T-10,R-2,T+4); s.rect(a,L-3,T+4,R+3,T+5); s.rect(b,L+2,T+1,R-2,T+3)
    elif k=='toque': s.poly(a,(L,T+7),(L-1,T-2),(R+1,T-2),(R,T+7)); s.rect(b,L,T+5,R,T+7)
    elif k=='foulard': s.chord(a,(L-2,T-4,R+2,T+22),180,360); s.px(b,*[(x+(y%2),y) for x in range(L+1,R,3) for y in range(T-1,T+9,2)]); s.ell(a,R-1,T+6,R+4,T+11)
    elif k=='bonnet': s.chord(a,(L-1,T-4,R+1,T+16),180,360); s.rect(b,L-1,T+6,R+1,T+8)
    elif k=='barrette': s.poly(a,(L-2,T+6),(L+1,T-2),(R-1,T-2),(R+2,T+6)); s.rect(b,L-2,T+5,R+2,T+6)
    elif k=='chine': s.rect(a,L+2,T-3,R-2,T+6); s.rect(a,L-1,T+4,R+1,T+7); s.rect(b,L-5,T+5,L-2,T+6); s.rect(b,R+2,T+5,R+5,T+6)
    elif k=='nemes': s.poly(a,(L-2,T+8),(L+2,T-1),(R-2,T-1),(R+2,T+8),(R+5,40),(R-1,40),(R-1,T+12),(L+1,T+12),(L+1,40),(L-5,40)); [s.rect(b,L-4,y,L,y) for y in range(T+14,40,4)]; [s.rect(b,R,y,R+4,y) for y in range(T+14,40,4)]; s.rect(b,L+1,T+6,R-1,T+7)
    elif k=='laurier': s.px(a,*[(x,T+7-(abs(x-24)//4)) for x in range(L,R+1,2)]); s.px(b,*[(x,T+8-(abs(x-24)//4)) for x in range(L+1,R,2)])
    elif k=='bandeau': s.rect(a,L,T+7,R,T+8)
    elif k=='casquette': s.chord(a,(L-2,T-5,R+2,T+13),180,360); s.rect(b,L-1,T+4,R+1,T+6); s.rect(b,L+2,T+7,R-2,T+7); s.px(C(s,'or_',(226,178,60)),(24,T+5),(23,T+5),(25,T+5))
    elif k=='chapeau': s.ell(a,L-6,T+2,R+6,T+8); s.chord(a,(L+1,T-6,R-1,T+12),180,360); s.rect(b,L+1,T+1,R-1,T+2)
    elif k=='feutre': s.ell(a,L-5,T+3,R+5,T+8); s.poly(a,(L+1,T+4),(L+3,T-5),(R-3,T-5),(R-1,T+4)); s.rect(b,L+1,T+1,R-1,T+3)
# ---------- traits
def traits(s,f,yb,orb=1,lun=None,levres=None,rides=False,sourcil=None,ye=None,clos=False,nez='droit',bouche='droite',yeux='normal',cernes=False,pom=False,menton=None):
    y=ye or (20 if f!='long' else 19)
    if orb: s.rect('peau2',17,y-orb-1,21,y-2); s.rect('peau2',27,y-orb-1,31,y-2)
    if sourcil:
        k=C(s,'sourcil',sourcil); s.rect(k,17,y-3,21,y-3); s.rect(k,27,y-3,31,y-3); s.px(k,(16,y-2),(32,y-2))
    if yeux=='petits': s.px('noir',(19,y),(20,y),(28,y),(29,y)); s.px('iris',(19,y+1),(29,y+1)); s.px('blanc',(20,y+1),(28,y+1))
    elif yeux=='plisses': s.rect('noir',18,y+1,20,y+1); s.rect('noir',28,y+1,30,y+1); s.px('peau2',(17,y+2),(21,y+2),(27,y+2),(31,y+2))
    else:
        s.rect('noir',18,y,20,y); s.rect('noir',28,y,30,y)
        if yeux=='tombants': s.px('noir',(17,y+1),(31,y+1))
        if not clos:
            s.px('blanc',(18,y+1),(20,y+1),(28,y+1),(30,y+1)); s.px('iris',(19,y+1),(29,y+1))
            if yeux=='grands': s.px('blanc',(18,y+2),(19,y+2),(20,y+2),(28,y+2),(29,y+2),(30,y+2)); s.px('iris',(19,y+2),(29,y+2)); s.px('noir',(17,y),(31,y))
    if cernes: s.px('peau2',(18,y+3),(19,y+3),(20,y+3),(28,y+3),(29,y+3),(30,y+3))
    if pom: C(s,'fard',(226,150,140)); s.px('fard',(17,y+4),(18,y+4),(18,y+5),(30,y+4),(31,y+4),(30,y+5))
    if nez=='droit': s.px('peau2',(25,y+2),(25,y+3),(25,y+4),(24,y+5),(25,y+5))
    elif nez=='long': s.px('peau2',(25,y+1),(25,y+2),(25,y+3),(25,y+4),(25,y+5),(24,y+6),(25,y+6))
    elif nez=='court': s.px('peau2',(25,y+3),(24,y+4),(25,y+4))
    elif nez=='fort': s.px('peau2',(25,y+2),(25,y+3),(25,y+4),(26,y+4),(23,y+5),(24,y+5),(25,y+5),(26,y+5))
    elif nez=='aquilin': s.px('peau2',(24,y+1),(25,y+2),(26,y+3),(26,y+4),(25,y+5),(24,y+5))
    elif nez=='retrousse': s.px('peau2',(25,y+3),(26,y+4),(24,y+5),(25,y+5))
    elif nez=='large': s.px('peau2',(25,y+2),(25,y+3),(23,y+5),(24,y+5),(25,y+5),(26,y+5),(22,y+4),(27,y+4))
    if rides: s.px('peau2',(18,y+3),(19,y+3),(29,y+3),(30,y+3),(20,y-6),(21,y-6),(22,y-6),(26,y-6),(27,y-6),(28,y-6))
    b=y+9; cb='bouche'
    if levres: C(s,'levres',levres); cb='levres'
    if bouche=='droite': s.rect(cb,22,b,26,b)
    elif bouche=='fine': s.rect(cb,23,b,25,b)
    elif bouche=='large': s.rect(cb,21,b,27,b)
    elif bouche=='sourire': s.px(cb,(21,b-1),(22,b),(23,b),(24,b),(25,b),(26,b),(27,b-1))
    elif bouche=='moue': s.px(cb,(21,b+1),(22,b),(23,b),(24,b),(25,b),(26,b),(27,b+1))
    elif bouche=='pleine': s.rect(cb,22,b,26,b); s.rect(cb,23,b+1,25,b+1)
    if levres and bouche in ('droite','sourire'): s.px('levres',(23,b+1),(24,b+1),(25,b+1))
    if menton=='fossette': s.px('peau2',(24,b+3))
    elif menton=='double': s.px('peau2',*[(x,yb-1) for x in range(20,29)])
    if lun:
        k=C(s,'lun',{'or':(190,150,70),'n':(60,52,56),'fin':(120,112,116)}.get(lun,(60,52,56)))
        if lun=='rond':
            for x in (16,26): s.rect(k,x+1,y-2,x+5,y-2); s.rect(k,x+1,y+3,x+5,y+3); s.rect(k,x,y-1,x,y+2); s.rect(k,x+6,y-1,x+6,y+2)
        elif lun=='gros':
            for x in (15,26): s.rect(k,x,y-3,x+7,y-3); s.rect(k,x,y+4,x+7,y+4); s.rect(k,x,y-3,x,y+4); s.rect(k,x+7,y-3,x+7,y+4)
        elif lun=='demi':
            for x in (16,26): s.rect(k,x,y+3,x+6,y+3); s.rect(k,x,y+1,x,y+3); s.rect(k,x+6,y+1,x+6,y+3)
        else:
            for x in (16,26): s.rect(k,x,y-2,x+6,y-2); s.rect(k,x,y+3,x+6,y+3); s.rect(k,x,y-2,x,y+3); s.rect(k,x+6,y-2,x+6,y+3)
        s.px(k,(23,y),(24,y),(25,y),(15,y),(33,y))
    return y
def poils(s,f,yb,y,barbe=None,moust=None,cb=None):
    if not (barbe or moust): return
    c=C(s,'barbe',cb[0],False); c2=C(s,'barbe2',cb[1]); x0,x1,_=FACES[f]; m=y+7
    if barbe=='longue': s.poly(c,(x0,m-3),(x0+3,m+1),(21,m+2),(27,m+2),(x1-3,m+1),(x1,m-3),(x1,yb),(x1-4,yb+7),(24,yb+11),(x0+4,yb+7),(x0,yb))
    elif barbe=='pleine': s.poly(c,(x0,m-3),(x0+3,m+1),(21,m+2),(27,m+2),(x1-3,m+1),(x1,m-3),(x1,yb-2),(x1-4,yb+3),(24,yb+5),(x0+4,yb+3),(x0,yb-2))
    elif barbe=='courte': s.poly(c,(x0,m-3),(x0+3,m+1),(21,m+2),(27,m+2),(x1-3,m+1),(x1,m-3),(x1-1,yb-2),(x1-4,yb+1),(24,yb+2),(x0+4,yb+1),(x0+1,yb-2))
    elif barbe=='pointe': s.poly(c,(x0+2,m),(21,m+2),(27,m+2),(x1-2,m),(x1-3,yb),(24,yb+7),(x0+3,yb))
    elif barbe=='bouc': s.poly(c,(21,m+3),(27,m+3),(27,yb),(24,yb+4),(21,yb))
    elif barbe=='favoris': s.rect(c,x0,m-6,x0+1,yb-5); s.rect(c,x1-1,m-6,x1,yb-5); s.px(c,(x0+2,yb-6),(x1-2,yb-6))
    elif barbe=='collier': s.rect(c,x0,m-2,x0+1,yb-3); s.rect(c,x1-1,m-2,x1,yb-3); s.poly(c,(x0,yb-4),(x0+4,yb),(24,yb+2),(x1-4,yb),(x1,yb-4),(x1-3,yb-4),(24,yb-2),(x0+3,yb-4))
    if barbe in ('longue','pleine','courte'): s.px(c2,(x0+3,yb-3),(x1-3,yb-3),(24,yb+1),(21,yb),(27,yb))
    if barbe in ('longue',): s.px(c2,(22,yb+5),(26,yb+5),(24,yb+8))
    if moust=='fine': s.px(c2,(23,m),(22,m),(21,m+1),(25,m),(26,m),(27,m+1))
    elif moust=='tombante': s.px(c2,(23,m),(22,m),(21,m),(20,m+1),(20,m+2),(19,m+2),(25,m),(26,m),(27,m),(28,m+1),(28,m+2),(29,m+2))
    elif moust=='grosse': s.rect(c2,20,m,28,m+1); s.px(c2,(19,m+1),(29,m+1),(19,m+2),(20,m+2),(28,m+2),(29,m+2)); s.px('peau',(24,m-1))
    elif moust=='guidon': s.rect(c2,20,m,28,m); s.px(c2,(19,m),(18,m-1),(17,m-2),(29,m),(30,m-1),(31,m-2))
    if moust: s.px('peau2',(24,m))
    if barbe or moust=='grosse': s.px('bouche',(23,m+2),(24,m+2),(25,m+2))
# ---------- tenues (mains : gauche 8..12, droite 36..40, y 62..65)
def cou(s): s.rect('peau2',20,30,28,38)
def tenue(s,k,c1,c2=None,c3=None,col=None,f=False):
    a=C(s,'habit',c1,False); m=C(s,'manche',tuple(min(255,int(v*1.1)+6) for v in c1),False); o=C(s,'habit2',tuple(int(v*0.62) for v in c1))
    b=C(s,'habitB',c2 or (60,58,66),False); d=C(s,'habitC',c3 or (40,40,52))
    if k in ('costume','redingote','blouse','gilet','pull','veste'):
        jambes(s,b,C(s,'soulier',(40,34,36),False)); cou(s); torse(s,a,m)
        if k=='pull': s.rect(o,19,34,29,36); s.rect(o,13,62,35,64)
        else:
            if k=='gilet': g=C(s,'gilet',c3 or (48,46,54)); s.poly(g,(21,40),(27,40),(26,58),(22,58))
            if col=='haut': s.poly('blanc',(19,33),(29,33),(28,37),(24,39),(20,37)); s.line(o,19,38,23,52); s.line(o,29,38,25,52); s.line(o,24,52,24,65)
            elif col=='noeud': s.poly('blanc',(19,34),(29,34),(27,40),(21,40)); s.poly(d,(19,39),(24,41),(29,39),(29,44),(24,42),(19,44)); s.line(o,18,44,23,56); s.line(o,30,44,25,56); s.line(o,24,56,24,65)
            elif col=='ouvert': s.poly('blanc',(19,34),(29,34),(24,44)); s.poly('peau2',(22,34),(26,34),(24,38)); s.line(o,19,38,23,56); s.line(o,29,38,25,56); s.line(o,24,57,24,65)
            elif col=='roule': s.rect(d,19,33,29,37); s.poly(d,(20,38),(28,38),(24,48)); s.line(o,19,38,23,56); s.line(o,29,38,25,56); s.line(o,24,57,24,65)
            else: s.poly('blanc',(20,34),(28,34),(24,46)); s.poly(d,(23,37),(25,37),(26,45),(24,48),(22,45)); s.line(o,19,38,22,58); s.line(o,29,38,26,58); s.line(o,24,59,24,65)
            if k=='blouse': s.rect(a,13,65,35,72); s.line(o,24,59,24,72); s.rect(o,28,52,31,52); s.px(o,(22,62),(22,68))
            if k=='redingote': s.rect(a,13,65,35,71); s.line(o,24,59,24,71)
    elif k=='habit':     # XVIIIe : habit, jabot, culotte, bas blancs
        cu=C(s,'culotte',c2 or (128,110,96),False); s.rect(cu,16,66,22,71); s.rect(cu,26,66,32,71); s.rect('blanc',17,72,21,80); s.rect('blanc',27,72,31,80)
        so=C(s,'soulier',(60,44,40),False); s.rect(so,15,81,22,83); s.rect(so,26,81,33,83); orr=C(s,'or_',(226,178,60)); s.px(orr,(18,81),(29,81))
        cou(s); torse(s,a,m); s.rect(a,13,65,35,68)
        g=C(s,'gilet',c3 or tuple(int(v*0.8) for v in c1)); s.poly(g,(20,40),(28,40),(27,62),(21,62)); s.poly('blanc',(20,34),(28,34),(27,44),(24,47),(21,44)); s.px('peau2',(23,40),(25,42),(24,44)) if False else None
        s.line(o,19,38,20,65); s.line(o,29,38,28,65); s.px(orr,(22,50),(22,55),(22,60)); s.rect('blanc',8,60,12,61); s.rect('blanc',36,60,40,61)
    elif k=='pourpoint':  # XVIe-XVIIe : pourpoint sombre, col blanc plat ou fraise, culotte, bas
        cu=C(s,'culotte',c2 or c1,False); s.ell(cu,14,62,24,74); s.ell(cu,24,62,34,74); ba=C(s,'bas',c3 or (70,66,72),False); s.rect(ba,17,74,21,80); s.rect(ba,27,74,31,80)
        so=C(s,'soulier',(50,40,38),False); s.rect(so,15,81,22,83); s.rect(so,26,81,33,83)
        cou(s); torse(s,a,m); s.line(o,24,42,24,65); s.px(o,(22,46),(22,52),(22,58))
        if col=='fraise': s.ell('blanc',14,32,34,39); s.px('peau2',(16,35),(20,36),(24,37),(28,36),(32,35),(18,33),(30,33))
        else: s.poly('blanc',(15,36),(19,33),(24,40),(29,33),(33,36),(31,42),(24,41),(17,42)); s.px('peau2',(24,41),(24,42))
    elif k in ('robe','bure','hanfu','caftan'):   # longue robe jusqu'au sol, manches amples
        s.rect('noir',17,83,22,84); s.rect('noir',26,83,31,84)
        s.poly(a,(13,56),(35,56),(38,82),(10,82))
        for xb,xt in ((14,16),(21,22),(27,26),(34,32)): s.poly(o,(xb-1,82),(xb+1,82),(xt,62))
        cou(s); torse(s,a,m,bas=58); s.poly(m,(8,50),(13,50),(14,61),(6,61)); s.poly(m,(35,50),(40,50),(42,61),(34,61))
        if k=='bure': co=C(s,'corde',(226,214,180)); s.rect(co,13,55,35,56); s.rect(co,20,56,21,68); s.poly(o,(16,34),(32,34),(29,42),(24,45),(19,42))
        elif k=='hanfu': s.poly(b,(17,34),(21,34),(27,56),(23,56)); s.poly(b,(31,34),(27,34),(24,42),(26,46)); s.rect(b,13,54,35,57); s.rect(b,7,59,13,61); s.rect(b,35,59,41,61)
        elif k=='caftan': s.poly(b,(21,34),(27,34),(26,82),(22,82)); s.rect(d,13,54,35,56); s.poly('blanc',(21,34),(27,34),(24,40))
        else: s.poly(b,(20,34),(28,34),(24,42)); s.rect(d,13,55,35,56)
    elif k=='toge':      # Antiquité : tunique longue et manteau drapé en diagonale
        pe=C(s,'pied','peau' and s.pal['peau'],False); s.rect(pe,17,79,21,82); s.rect(pe,27,79,31,82); s.rect(pe,15,83,22,84); s.rect(pe,26,83,33,84)
        s.poly(b,(14,56),(34,56),(36,78),(12,78)); cou(s); torse(s,b,C(s,'bras',s.pal['peau'],False),bas=58)
        s.poly(b,(14,39),(10,41),(8,46),(8,52),(13,52)); s.poly(b,(34,39),(38,41),(40,46),(40,52),(35,52))
        s.poly(a,(28,34),(33,38),(36,44),(37,76),(13,76),(13,60),(19,54),(25,46)); s.line(o,31,42,15,60); s.line(o,33,48,20,76); s.line(o,34,56,28,76); s.line(o,23,60,18,76)
        s.poly('peau2',(21,34),(27,34),(24,39))
        if c3: s.line(d,30,40,14,58,2)
    elif k in ('robe_f','crinoline'):   # robe à jupe longue
        s.rect('noir',17,83,22,84); s.rect('noir',26,83,31,84); e=6 if k=='crinoline' else 0
        ju=C(s,'jupe',c3,False) if (c3 and k=='robe_f' and col=='blouse') else a
        s.poly(ju,(14,56),(34,56),(40+e,82),(8-e,82)); s.ell(ju,8-e,78,40+e,85)
        for xb,xt in ((12-e//2,17),(19,21),(24,24),(29,27),(36+e//2,31)): s.poly(o,(xb-1,84),(xb+1,84),(xt,62))
        cou(s); torse(s,a,m,bas=58); s.line(o,24,42,24,56)
        if col=='dentelle': s.poly('blanc',(14,39),(19,34),(24,39),(29,34),(34,39),(31,44),(24,42),(17,44)); s.px('peau2',(19,41),(29,41),(24,43))
        elif col=='fichu': s.poly('blanc',(15,40),(18,34),(24,46),(30,34),(33,40),(30,50),(24,58),(18,50)); s.poly('peau',(20,35),(28,35),(24,42))
        elif col=='decollete': s.poly('peau',(18,34),(30,34),(31,40),(24,45),(17,40)); s.px(b,(17,40),(19,42),(22,44),(24,45),(26,44),(29,42),(31,40))
        elif col=='blouse': s.rect(a,19,33,29,36); s.poly('noir',(20,37),(24,39),(28,37),(28,41),(24,39),(20,41))
        else: s.rect('blanc',19,34,29,36); s.px(d,(24,37),(24,38))
        s.rect(b,14,55,34,56)
    elif k in ('tailleur','robe_c'):   # XXe : veste ou robe au genou, jambes, escarpins
        s.rect('peau',18,72,21,80); s.rect('peau',27,72,30,80); so=C(s,'soulier',(50,40,44),False); s.rect(so,17,81,22,83); s.rect(so,26,81,31,83)
        ju=b if k=='tailleur' else a; s.poly(ju,(14,60),(34,60),(35,73),(13,73)); cou(s); torse(s,a,m,bas=62)
        if col=='ouvert' or col is None: s.poly('blanc',(19,34),(29,34),(24,45)); s.poly('peau2',(22,34),(26,34),(24,38)); s.line(o,19,38,23,58); s.line(o,29,38,25,58)
        elif col=='rond': s.rect('blanc',18,34,30,36); s.px('blanc',(17,36),(31,36),(18,37),(30,37)); s.px(d,(24,37))
        elif col=='perles': s.poly('peau',(19,34),(29,34),(24,42)); s.px('blanc',(20,36),(21,38),(23,40),(25,40),(27,38),(28,36))
        elif col=='blouse': s.poly('blanc',(18,34),(30,34),(29,62),(19,62)); s.line(o,24,38,24,62)
        if k=='robe_c': s.rect(b,14,57,34,58)
    return a
# ---------- objets : la prise doit se comprendre
def objet(s,k,cote='d',c=None):
    x=38 if cote=='d' else 10; sg=1 if cote=='d' else -1
    def main(): s.rect('peau',x-2,62,x+2,65)
    def doigts(): s.rect('peau',x-2,62,x+2,66); s.px('peau2',(x-2,66),(x,66),(x+2,66))
    if k=='livre': a=C(s,'livre',c or (140,48,44)); s.rect(a,x-5,64,x+5,77); s.rect('blanc',x-4,76,x+4,77); s.px(C(s,'or_',(226,178,60)),(x-2,69),(x,69),(x+2,69),(x-2,71),(x,71),(x+2,71)); doigts()
    elif k=='ardoise': a=C(s,'bois',(150,104,62)); s.rect(a,x-6,64,x+6,79); s.rect(C(s,'ardoise',(52,64,60)),x-5,66,x+5,78); s.px('blanc',(x-3,68),(x-2,68),(x,68),(x+1,68),(x+3,68),(x-3,71),(x-1,71),(x,72),(x+2,71),(x-2,75),(x-1,75),(x+1,75),(x+2,75)); doigts()
    elif k=='mallette': a=C(s,'cuir',c or (120,76,48)); s.rect(a,x-6,69,x+6,78); s.rect(a,x-2,66,x+2,68); s.px(C(s,'or_',(226,178,60)),(x,72)); main()
    elif k=='rouleau': a=C(s,'papier',(240,230,200)); s.rect(a,x-1,54,x+1,73); s.rect(C(s,'bois',(150,104,62)),x-2,53,x+2,54); s.rect('bois',x-2,73,x+2,74); main()
    elif k=='parchemin': a=C(s,'papier',(240,230,200)); s.rect(a,x-4,65,x+4,78); s.px('noir',(x-2,68),(x,68),(x+2,68),(x-2,71),(x,71),(x+1,71),(x-2,74),(x,74)); s.rect(C(s,'bois',(150,104,62)),x-5,64,x+5,65); doigts()
    elif k=='feuille': a=C(s,'papier',(244,240,226)); s.rect(a,x-4,65,x+4,77); s.px('noir',(x-2,68),(x,68),(x+2,68),(x-2,71),(x,71),(x+1,71),(x-2,74),(x,74)); doigts()
    elif k=='canne': a=C(s,'bois',c or (110,74,48)); s.rect(a,x+sg*0,58,x+sg*0,84); s.px(C(s,'or_',(226,178,60)),(x,57),(x,58)); main()
    elif k=='baton': a=C(s,'bois',c or (130,92,58)); s.rect(a,x,36,x,84); main()
    elif k=='lunette': a=C(s,'laiton',(204,160,70)); s.rect(a,x-1,46,x+1,61); s.rect(a,x-2,44,x+2,47); s.px('blanc',(x,44)); s.rect(C(s,'bois',(110,74,48)),x-1,62,x+1,70); main()
    elif k=='plume': a=C(s,'plume',(246,243,236)); s.line(a,x,61,x+sg*3,48,1); s.line(a,x+sg*1,58,x+sg*4,49,1); s.px('noir',(x,62),(x,66)); main()
    elif k=='fiole': a=C(s,'verre',(216,234,242)); s.rect(a,x-1,53,x+1,56); s.ell(a,x-3,55,x+3,61); s.rect(C(s,'liquide',c or (120,190,120)),x-2,58,x+2,60); s.px('blanc',(x-1,56)); main()
    elif k=='eprouvette': a=C(s,'verre',(216,234,242)); s.rect(a,x-1,50,x+1,61); s.rect(C(s,'liquide',c or (200,90,90)),x-1,56,x+1,61); s.px('blanc',(x-1,51)); main()
    elif k=='ballon': a=C(s,'verre',(216,234,242)); s.rect(a,x-1,51,x+1,54); s.ell(a,x-4,53,x+4,61); s.rect(C(s,'liquide',c or (204,150,86)),x-3,58,x+3,60); s.px('blanc',(x-2,55)); main()
    elif k=='globe': a=C(s,'globe',c or (70,120,170)); s.ell(a,x-4,53,x+4,61); s.px(C(s,'terre',(110,160,90)),(x-2,55),(x-1,55),(x-1,56),(x+1,57),(x+2,57),(x+1,58),(x-2,59)); main()
    elif k=='sphere': a=C(s,'laiton',(204,160,70)); s.ell(a,x-4,53,x+4,61); s.ell(C(s,'vide',s.pal['habit'] if 'habit' in s.pal else (60,60,60)),x-3,54,x+3,60); s.rect(a,x-4,57,x+4,57); s.rect(a,x,53,x,61); main()
    elif k=='crane': a=C(s,'os',(236,230,212)); s.ell(a,x-3,54,x+3,60); s.rect(a,x-2,60,x+2,61); s.px('noir',(x-2,57),(x+1,57),(x,59)); main()
    elif k=='fleur': a=C(s,'tige',(86,150,70)); s.rect(a,x,54,x,61); s.px(a,(x+1,57)); s.ell(C(s,'petale',c or (220,90,110)),x-2,50,x+2,54); s.px(C(s,'or_',(226,178,60)),(x,52)); main()
    elif k=='pomme': a=C(s,'pomme',(208,58,48)); s.ell(a,x-3,55,x+3,61); s.px('blanc',(x-1,57)); s.px(C(s,'tige',(86,150,70)),(x,54),(x+1,53)); main()
    elif k=='ampoule': a=C(s,'ampoule',(255,240,150)); s.ell(a,x-3,53,x+3,60); s.px('blanc',(x-1,55),(x-1,56)); s.rect(C(s,'laiton',(190,150,70)),x-1,60,x+1,62); main()
    elif k=='bougie': a=C(s,'cire',(240,232,210)); s.rect(a,x-1,55,x+1,61); s.px(C(s,'flamme',(255,200,80)),(x,52),(x,53),(x,54)); main()
    elif k=='lanterne': a=C(s,'laiton',(214,164,70)); s.px(a,(x,66),(x-1,67),(x+1,67)); s.rect(a,x-2,68,x+2,69); s.ell(C(s,'flamme',(255,222,120)),x-3,70,x+3,77); s.px('blanc',(x,72),(x,73)); s.rect(a,x-2,77,x+2,78); main()
    elif k=='compas': a=C(s,'acier',(54,54,72)); main(); s.rect(a,x-1,63,x,65); s.line(a,x-1,65,x-6,78); s.line(a,x,65,x+1,78)
    elif k=='balance': a=C(s,'laiton',(204,160,70)); main(); s.rect(a,x,66,x,68); s.rect(a,x-5,68,x+5,68); s.px(a,(x-5,69),(x-5,70),(x+5,69),(x+5,70)); s.rect(a,x-7,71,x-3,72); s.rect(a,x+3,71,x+7,72)
    elif k=='pendule': a=C(s,'acier',(54,54,72)); main(); s.rect(a,x,66,x,74); s.ell(C(s,'laiton',(204,160,70)),x-2,74,x+2,78)
    elif k=='cloche': a=C(s,'laiton',(204,160,70)); main(); s.rect(a,x,66,x,67); s.poly(a,(x-2,68),(x+2,68),(x+4,75),(x-4,75)); s.px('noir',(x,76))
    elif k=='marteau': a=C(s,'bois',(130,92,58)); s.rect(a,x,50,x,70); s.rect(C(s,'acier',(90,90,104)),x-3,48,x+3,51); main()
    elif k=='regle': a=C(s,'bois',(214,180,110)); s.rect(a,x-1,44,x+1,74); s.px('noir',*[(x+1,y) for y in range(46,74,3)]); main()
    elif k=='pipette': a=C(s,'verre',(216,234,242)); s.rect(a,x,48,x,61); s.px(C(s,'liquide',c or (200,90,90)),(x,50),(x,51)); main()
    elif k=='boite': a=C(s,'boite',c or (150,104,62)); s.rect(a,x-5,66,x+5,76); s.rect(C(s,'or_',(226,178,60)),x-5,69,x+5,69); doigts()
    elif k=='disque': a=C(s,'disque',c or (204,160,70)); s.ell(a,x-5,65,x+5,76); s.px('noir',(x,70),(x-2,68),(x+2,72)); doigts()
    elif k=='lyre': a=C(s,'bois',(170,120,66)); s.rect(a,x-4,50,x-3,61); s.rect(a,x+3,50,x+4,61); s.rect(a,x-4,49,x+4,50); s.rect(a,x-3,60,x+3,62); s.px(C(s,'or_',(226,178,60)),*[(xx,y) for xx in (x-1,x+1) for y in range(51,60)]); main()
    elif k=='violon': a=C(s,'bois',(160,90,50)); s.rect(a,x,44,x,53); s.ell(a,x-3,52,x+3,57); s.ell(a,x-3,56,x+3,62); s.px('noir',(x,55),(x,58)); main()
    elif k=='partition': a=C(s,'papier',(244,240,226)); s.rect(a,x-5,65,x+5,77); [s.rect('noir',x-4,y,x+4,y) for y in (68,71,74)]; s.px('noir',(x-2,67),(x+1,70),(x+3,73)); doigts()
    elif k=='pinceau': a=C(s,'bois',(130,92,58)); s.rect(a,x,50,x,66); s.px(C(s,'liquide',c or (200,60,60)),(x,48),(x,49)); main()
    elif k=='loupe': a=C(s,'laiton',(204,160,70)); s.rect(C(s,'bois',(110,74,48)),x,58,x,66); s.ell(a,x-3,50,x+3,57); s.ell(C(s,'verre',(216,234,242)),x-2,51,x+2,56); main()
    elif k=='fossile': a=C(s,'os',(226,216,190)); s.ell(a,x-4,53,x+4,61); s.px(C(s,'pierre',(150,138,120)),(x,57),(x-1,56),(x+1,56),(x+2,57),(x+1,58),(x-1,59),(x-2,57),(x,55),(x+2,59)); main()
    elif k=='micro': a=C(s,'laiton',(204,160,70)); s.rect(a,x-3,60,x+3,61); s.rect(a,x-2,52,x-1,60); s.line(a,x-2,52,x+2,49,2); s.rect(C(s,'acier',(54,54,72)),x+1,50,x+2,55); main()
    elif k=='boulier': a=C(s,'bois',(150,104,62)); s.rect(a,x-6,65,x+6,77); s.rect(C(s,'vide',(240,230,200)),x-5,66,x+5,76); [s.rect('bois',x-5,y,x+5,y) for y in (69,73)]; s.px(C(s,'perle',(190,60,50)),(x-4,67),(x-2,67),(x+3,67),(x-3,71),(x+1,71),(x+4,71),(x-4,75),(x,75),(x+2,75)); doigts()
    elif k=='carte': a=C(s,'papier',(242,232,204)); s.rect(a,x-5,66,x+5,74); s.px('noir',(x-3,68),(x-1,68),(x+2,68),(x-2,70),(x,70),(x+3,70),(x-3,72),(x+1,72)); doigts()
    elif k=='radio': a=C(s,'boite',(96,92,100)); s.rect(a,x-5,67,x+5,77); s.ell(C(s,'laiton',(204,160,70)),x-3,69,x+1,73); s.rect(a,x+4,60,x+4,67); doigts()
    elif k=='de': a=C(s,'os',(244,240,230)); s.rect(a,x-3,55,x+3,61); s.px('noir',(x-2,56),(x,58),(x+2,60)); main()
    elif k=='abeille': a=C(s,'cire',(230,180,60)); s.poly(a,(x-4,56),(x-2,53),(x+2,53),(x+4,56),(x+2,60),(x-2,60)); s.px('noir',(x,55),(x-2,57),(x+2,57),(x,59)); main()
    elif k=='horloge': a=C(s,'laiton',(204,160,70)); main(); s.px(a,(x,66)); s.ell(a,x-4,67,x+4,75); s.ell('blanc',x-3,68,x+3,74); s.px('noir',(x,71),(x,70),(x,69),(x+1,71))
    elif k=='navette': a=C(s,'bois',(170,120,66)); s.poly(a,(x-6,58),(x-3,56),(x+3,56),(x+6,58),(x+3,60),(x-3,60)); s.rect(C(s,'fil',(200,60,60)),x-2,57,x+2,59); main()
    elif k=='engrenage': a=C(s,'laiton',(204,160,70)); s.ell(a,x-4,53,x+4,61); s.px(a,(x,52),(x,62),(x-5,57),(x+5,57),(x-4,53),(x+4,53),(x-4,61),(x+4,61)); s.ell(C(s,'vide',(60,60,60)),x-1,56,x+1,58); main()
    elif k=='cerveau': a=C(s,'cerveau',(232,160,160)); s.ell(a,x-4,53,x+4,60); s.px(C(s,'cerveau2',(190,110,116)),(x,54),(x,56),(x-2,56),(x+2,55),(x-1,58),(x+2,58)); s.rect(a,x,60,x,61); main()
    elif k=='plan': a=C(s,'papier',(160,190,220)); s.rect(a,x-5,65,x+5,77); s.px('blanc',(x-3,68),(x-2,68),(x-1,68),(x+2,70),(x+2,71),(x-3,73),(x-2,73),(x,73),(x+3,75)); doigts()
    elif k=='cadenas': a=C(s,'acier',(120,120,134)); main(); s.px(a,(x-1,66),(x+1,66),(x-1,67),(x+1,67),(x,68),(x,69),(x-1,70),(x+1,70),(x,71)); s.rect(C(s,'laiton',(204,160,70)),x-2,72,x+2,76); s.px('noir',(x,74))
    elif k=='prisme': a=C(s,'verre',(216,234,242)); s.poly(a,(x,52),(x+4,61),(x-4,61)); s.px('blanc',(x-1,57)); s.px(C(s,'r1',(220,70,60)),(x+4,56),(x+5,56)); s.px(C(s,'r2',(240,200,60)),(x+4,57),(x+5,58)); s.px(C(s,'r3',(70,120,200)),(x+4,58),(x+5,60)); main()
    elif k=='cliche': a=C(s,'boite',(40,40,48)); s.rect(a,x-5,65,x+5,76); s.px('blanc',(x-3,67),(x-2,68),(x-1,69),(x+1,71),(x+2,72),(x+3,73),(x+3,67),(x+2,68),(x+1,69),(x-1,71),(x-2,72),(x-3,73),(x,66),(x,74),(x-4,70),(x+4,70)); doigts()
    elif k=='poupee': a=C(s,'poupee',(120,84,60)); main(); s.ell(a,x-2,66,x+2,70); s.rect(C(s,'tissu',(230,120,130)),x-2,71,x+2,76); s.px(a,(x-3,72),(x+3,72),(x-1,77),(x+1,77)); s.px('noir',(x-1,68),(x+1,68))
    elif k=='papillon': a=C(s,'aile',c or (230,140,50)); s.poly(a,(x,57),(x-5,52),(x-5,60)); s.poly(a,(x,57),(x+5,52),(x+5,60)); s.px('noir',(x,55),(x,56),(x,57),(x,58),(x,59),(x-3,56),(x+3,56)); main()
    elif k=='tube': a=C(s,'verre',(216,234,242)); s.rect(a,x,40,x,61); s.rect(C(s,'liquide',(150,150,160)),x,48,x,61); s.rect(a,x-2,60,x+2,62); main()
    elif k=='braille': a=C(s,'papier',(240,232,210)); s.rect(a,x-5,66,x+5,76); s.px(C(s,'point',(150,130,100)),(x-3,68),(x-3,70),(x-1,68),(x+1,70),(x+3,68),(x+3,72),(x-1,72),(x-3,74),(x+1,74)); doigts()
    elif k=='chien': pass
    elif k=='tablette': a=C(s,'cire',(170,130,90)); s.rect(a,x-4,65,x+4,76); s.rect(C(s,'vide',(220,200,150)),x-3,66,x+3,75); s.px('noir',(x-2,68),(x,68),(x+2,68),(x-1,71),(x+1,71),(x-2,73)); doigts()
def perso(teint='clair',ch='brun',coif='court',face='ovale',barbe=None,moust=None,cb=None,lun=None,orb=1,rides=False,levres=None,sourcil=None,iris=None,
          tn='costume',c1=(58,58,68),c2=None,c3=None,col=None,obj=None,objc=None,obj2=None,chapeau=None,cc=(60,60,70),cc2=None,oreil=True,avant=None,extra=None,clos=False,nez='droit',bouche='droite',yeux='normal',cernes=False,pom=False,menton=None):
    te=TEINTS[teint] if isinstance(teint,str) else teint; cv=CHEVEUX[ch] if isinstance(ch,str) else ch
    pal=dict(BASE); pal.update(peau=te[0],peau2=te[1],cheveux=cv[0],cheveux2=cv[1])
    if iris: pal['iris']=iris
    s=Sprite(pal); s.plat|=PLAT|{'cheveux','cheveux2'}
    if avant: avant(s)
    if coif not in ('long','milong','boucles','voile') or True:
        pass
    # corps d'abord quand la coiffure tombe devant les épaules ? non : cheveux longs derrière le corps
    if coif in ('long','milong','boucles') : coif_dos(s,coif,face)
    if chapeau in ('voile','capuche','nemes'): coiffe(s,chapeau,face,cc,cc2)
    tenue(s,tn,c1,c2,c3,col)
    if obj: objet(s,obj,'d',objc)
    if obj2: objet(s,obj2,'g')
    if coif not in ('long','milong','boucles'): coif_dos(s,coif,face)
    if oreil and coif not in ('long','milong','carre','boucles','perruque','bouffant','afro') and chapeau not in ('voile','capuche','nemes','bonnet_f'): oreilles(s,face)
    if chapeau=='bonnet_f': coiffe(s,chapeau,face,cc,cc2)
    yb=visage(s,face)
    if coif in ('chauve','degarni','couronne','touffes'): crane(s,face); joue(s,y0=FACES[face][2]-2,y1=yb)
    coif_face(s,coif,face)
    y=traits(s,face,yb,orb,lun,levres,rides,sourcil,None,clos,nez,bouche,yeux,cernes,pom,menton)
    poils(s,face,yb,y,barbe,moust,cb or cv)
    if chapeau and chapeau not in ('voile','capuche','nemes','bonnet_f'): coiffe(s,chapeau,face,cc,cc2)
    if chapeau in ('voile','capuche'):  # le bord du voile revient sur le front
        x0,x1,y0=FACES[face]; s.poly('coiffe',(x0-2,y0+8),(x0-2,y0),(24,y0-4),(x1+2,y0),(x1+2,y0+8),(x1-1,y0+2),(24,y0-1),(x0+1,y0+2))
    if extra: extra(s)
    return s
