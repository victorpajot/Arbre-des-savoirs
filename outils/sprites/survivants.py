# Les survivants de l'île (âge des survivants, vers -40 000) : Néandertaliens et Homo sapiens, vêtus de peaux.
# Chaque dessin suit la fiche sourcée de packs/ile/donnees/ile.json › survivants (morphologie, habit, blessure).
from gab import *
PEAU_BETE=(150,108,70); FOURRURE=(196,170,128)
def cape(s,c1=PEAU_BETE,c2=FOURRURE):
    """Néandertaliens : peaux drapées, sans couture ajustée (aucun outil de couture trouvé chez eux), bras nus."""
    a=C(s,'habit',c1,False); o=C(s,'habit2',tuple(int(v*0.62) for v in c1)); f=C(s,'fourrure',c2,False); l=C(s,'lacet',(90,64,44)); cu=C(s,'cuir',(110,78,52),False)
    s.rect('peau',16,66,22,80); s.rect('peau',26,66,32,80); s.px('peau2',(17,72),(21,74),(27,73),(31,75))
    s.poly(cu,(14,80),(23,80),(23,84),(13,84)); s.poly(cu,(25,80),(34,80),(35,84),(25,84)); s.line(l,15,81,22,82); s.line(l,26,81,33,82)
    cou(s); torse(s,C(s,'corps',tuple(int(v*0.9) for v in c1),False),'peau',bas=68)
    s.poly(a,(12,38),(36,38),(38,72),(10,72)); s.poly(a,(16,34),(32,34),(36,40),(12,40))
    s.px(o,*[(x,72) for x in range(11,38,3)]); s.line(o,17,44,14,70); s.line(o,31,44,34,70); s.line(o,24,46,24,70)
    s.poly(f,(14,34),(34,34),(37,41),(24,44),(11,41)); s.rect(l,23,43,25,46)
    s.poly('peau',(8,46),(12,46),(12,61),(8,61)); s.poly('peau',(36,46),(40,46),(40,61),(36,61)); s.rect('peau',8,62,12,65); s.rect('peau',36,62,40,65)
    s.px('peau2',(9,50),(11,55),(37,52),(39,57))
def peaux(s,c1=PEAU_BETE,c2=FOURRURE,trapu=False,jupe=False,capuche=False):
    """Homo sapiens : tunique ajustée, cousue à l'alêne, bord de fourrure, jambières lacées, pieds emmaillotés de cuir."""
    a=C(s,'habit',c1,False); m=C(s,'manche',tuple(min(255,int(v*1.08)+6) for v in c1),False); o=C(s,'habit2',tuple(int(v*0.62) for v in c1))
    f=C(s,'fourrure',c2,False); l=C(s,'lacet',(90,64,44)); cu=C(s,'cuir',(110,78,52),False)
    jb=C(s,'jambiere',tuple(int(v*0.85) for v in c1),False)
    s.rect(jb,16,65,22,80); s.rect(jb,26,65,32,80)
    for y in (68,72,76): s.line(l,16,y,22,y+1); s.line(l,26,y,32,y+1)
    s.poly(cu,(14,80),(23,80),(23,84),(13,84)); s.poly(cu,(25,80),(34,80),(35,84),(25,84))
    cou(s); torse(s,a,m,bas=66)
    if trapu: s.poly(a,(12,42),(36,42),(37,64),(11,64))
    # bas de la tunique effrangé, plus long pour une jupe de peau
    yb=76 if jupe else 70
    s.poly(a,(13,62),(35,62),(36,yb),(12,yb))
    s.px(o,*[(x,yb) for x in range(13,36,3)]); s.px(o,(24,64),(24,67),(20,66),(28,66))
    # col de fourrure et coutures grossières
    s.poly(f,(15,35),(33,35),(35,40),(24,43),(13,40)); s.px(C(s,'fourrure2',tuple(int(v*0.8) for v in c2)),(16,38),(20,40),(28,40),(32,38),(24,42))
    s.line(o,19,44,21,60); s.line(o,29,44,27,60)
    s.rect(f,8,58,12,61); s.rect(f,36,58,40,61)
    return a
def survivant(teint,ch,coif,face,nez,neand=False,obj=None,objc=None,barbe=None,moust=None,cb=None,rides=False,sourcil=None,iris=None,trapu=False,jupe=False,extra=None,bouche='droite',c1=PEAU_BETE,c2=FOURRURE,yeux='normal',orb=1):
    te=TEINTS[teint] if isinstance(teint,str) else teint; cv=CHEVEUX[ch] if isinstance(ch,str) else ch
    pal=dict(BASE); pal.update(peau=te[0],peau2=te[1],cheveux=cv[0],cheveux2=cv[1])
    if iris: pal['iris']=iris
    s=Sprite(pal); s.plat|=PLAT|{'cheveux','cheveux2'}
    if coif in ('long','milong','boucles'): coif_dos(s,coif,face)
    if neand: cape(s,c1,c2)
    else: peaux(s,c1,c2,trapu,jupe)
    if obj: objet_prehisto(s,obj,objc)
    if coif not in ('long','milong','boucles'): coif_dos(s,coif,face)
    if coif not in ('long','milong','boucles','afro'): oreilles(s,face)
    yb=visage(s,face)
    coif_face(s,coif,face)
    y=traits(s,face,yb,orb,None,None,rides,sourcil,None,False,nez,bouche,yeux,False,False,None)
    poils(s,face,yb,y,barbe,moust,cb or cv)
    if extra: extra(s)
    return s
def objet_prehisto(s,k,c=None):
    x=38
    def main(): s.rect('peau',x-2,62,x+2,65)
    if k=='epieu': a=C(s,'bois',(130,92,58)); s.rect(a,x,24,x,84); s.poly(C(s,'silex',(120,118,112)),(x,16),(x+2,22),(x,25),(x-2,22)); main()
    elif k=='biface': a=C(s,'silex',(150,146,136)); s.poly(a,(x,56),(x+3,60),(x+2,66),(x-2,66),(x-3,60)); s.px(C(s,'silex2',(110,106,98)),(x,59),(x-1,62),(x+1,63)); main()
    elif k=='feuille': a=C(s,'silex',(150,146,136)); s.poly(a,(x,53),(x+3,58),(x+2,64),(x,66),(x-2,64),(x-3,58)); s.px(C(s,'silex2',(110,106,98)),(x,56),(x,59),(x,62)); main()
    elif k=='baton': a=C(s,'bois',(120,86,56)); s.rect(a,x,40,x,84); main()
    elif k=='alene': a=C(s,'os',(230,222,200)); s.rect(a,x,54,x,61); s.px(a,(x,53)); main()
    elif k=='peau_roulee': a=C(s,'cuirR',(160,118,80)); s.rect(a,x-4,63,x+4,70); s.px(C(s,'fourrure',(196,170,128)),(x-3,64),(x,64),(x+3,64)); main()
def cicatrice(s):  # entaille cicatrisée de 68 mm sur le haut du crâne, côté droit (Saint-Césaire) : la raie où rien ne repousse
    k=C(s,'cicatrice',(214,140,124)); s.px(k,(27,4),(28,5),(29,6),(30,7),(31,8),(32,9),(33,10),(34,11)); s.px('peau',(27,5),(28,6),(29,7),(30,8),(31,9),(32,10),(33,11))
def perles(s):    # perles d'ivoire en panier cousues sur le col (Abri Castanet)
    k=C(s,'ivoire',(246,236,206)); s.px(k,(15,41),(18,42),(21,43),(24,44),(27,43),(30,42),(33,41))
def coquillages(s):
    k=C(s,'coquille',(236,214,190)); s.px(k,(18,42),(22,44),(26,44),(30,42))
def arcade(s):    # bourrelet au-dessus des yeux, d'une tempe à l'autre (NHM : « prominent brow ridge »)
    k=C(s,'arcade',tuple(int(v*0.82) for v in s.pal['peau2'])); s.rect(k,15,15,33,16); s.px(k,(14,16),(34,16))
def sans_menton(s):
    s.px('peau2',*[(x,32) for x in range(20,29)])
def voute(s): pass
S={
 # Néandertalien jeune adulte, modèle : La Roche-à-Pierrot, Saint-Césaire ; roux comme au moins 1 % d'entre eux (gène MC1R)
 'balafre':lambda:survivant('clair','roux','ebouriffe','large','large',neand=True,obj='epieu',barbe='pleine',extra=lambda s:(arcade(s),cicatrice(s)),orb=2,c1=(132,104,76)),
 # Néandertalien âgé, modèle : La Chapelle-aux-Saints (droit, pas voûté ; arthrose)
 'doyen':lambda:survivant('hale','gris','degarni','large','large',neand=True,obj='baton',barbe='longue',cb=CHEVEUX['blanc'],rides=True,extra=arcade,orb=2,c1=(120,110,96),c2=(170,160,140)),
 # Homo sapiens, femme, modèle : Zlatý kůň (peau, cheveux foncés, yeux bruns), pointe en feuille comme à Ranis
 'pionniere':lambda:survivant('fonce','noir','long','ovale','droit',obj='feuille',iris=(70,44,30),jupe=True,extra=coquillages,c1=(160,118,78)),
 # Homo sapiens, homme, modèle : Oase 1 (un ancêtre néandertalien 4 à 6 générations plus tôt)
 'arriere':lambda:survivant('brun','noir','court','carre','fort',obj='epieu',barbe='courte',iris=(70,44,30),c1=(140,100,66),c2=(120,96,72)),
 # Homo sapiens, femme, modèle : Abri Castanet (perles d'ivoire cousues), alêne d'os
 'perliere':lambda:survivant('fonce','noir','chignon','coeur','droit',obj='alene',iris=(70,44,30),jupe=True,extra=perles,bouche='sourire',c1=(176,140,98),c2=(230,220,200)),
}
