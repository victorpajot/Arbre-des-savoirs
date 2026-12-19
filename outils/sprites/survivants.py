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

# ── Les nouveaux habitants (Victor, 2026-12-19 : « en adaptant leur look à la période ») : outils/arrivants_ile.py ──
# Campement (Paléolithique supérieur) : peaux cousues, parures de coquillages et de dents, ocre.
# Village (Mésolithique, Néolithique) : coiffes de coquillages de Téviec, épingles d'os ; Ötzi en peaux à bandes.
class Enfant:
    """Un enfant : le dessin d'un adulte réduit aux deux tiers, posé sur les mêmes pieds (pixels entiers, sans lissage)."""
    def __init__(s, sp, k=0.66): s.sp=sp; s.k=k
    def rendu(s):
        from PIL import Image
        im=s.sp.rendu(); w,h=im.size; nw,nh=int(w*s.k),int(h*s.k)
        petit=im.resize((nw,nh),Image.NEAREST); out=Image.new('RGBA',(w,h),(0,0,0,0)); im=im.convert('RGBA'); petit=petit.convert('RGBA')
        out.paste(petit,((w-nw)//2,int(round(85*(1-s.k)))),petit); return out
def lesion_front(s):  # Cro-Magnon 1 : lésion de l'os frontal
    k=C(s,'lesion',(186,112,96)); s.px(k,(21,12),(22,12),(22,13),(23,13))
def coiffe_coquillages(s,cols=((236,214,190),(214,176,150),(190,96,80),(232,190,90),(120,150,170))):  # coiffe de coquillages percés (Il Principe, Téviec)
    fond=C(s,'filet',(96,70,50),False); s.ell(fond,14,2,34,16); s.rect(fond,14,9,15,18); s.rect(fond,33,9,34,18)
    ks=[C(s,'coq%d'%i,c) for i,c in enumerate(cols)]; i=0
    for y in range(3,18,2):
        for x in range(14+(y//2)%2,35,2):
            if ((x-24)/10.5)**2+((y-9)/7.5)**2<=1 or (y>=9 and (x<=15 or x>=33)): s.px(ks[i%len(ks)],(x,y)); i+=1
def dents_cerf(s,n=9):  # canines de cerf percées, en rang sur le col
    k=C(s,'dent',(244,234,206)); s.px(k,*[(15+2*i,41+(1 if 3<=i<=5 else 0)) for i in range(n)])
def pendentifs(s):
    k=C(s,'ivoire',(246,236,206)); s.px(k,(22,45),(22,46),(26,45),(26,46))
def ocre_corps(s):  # traînées d'ocre rouge
    k=C(s,'ocre',(176,64,44)); s.px(k,(18,24),(19,25),(29,24),(30,25),(10,52),(11,53),(37,54),(38,55))
def epingle_cheveux(s):
    k=C(s,'os',(236,226,200)); s.line(k,30,2,36,10)
def chien(s):  # le chien de Bonn-Oberkassel, assis à côté de son maître
    b=C(s,'chien',(176,140,98),False); b2=C(s,'chien2',(120,90,60)); n=C(s,'truffe',(40,30,26))
    s.poly(b,(37,84),(47,84),(47,74),(44,70),(39,72)); s.rect(b,38,63,46,71); s.poly(b,(35,67),(38,65),(38,70),(35,70))
    s.poly(b,(39,63),(40,58),(42,63)); s.poly(b,(43,63),(45,58),(46,63)); s.px(b2,(40,60),(44,60),(41,75),(45,78),(38,82),(46,82))
    s.px(n,(35,67),(40,65),(43,65)); s.rect(b2,36,69,38,69)
def trous_crane(s):  # deux trépanations refermées (Ensisheim) : creux lisses sur le crâne nu
    k=C(s,'trou',(200,150,118)); s.rect(k,20,6,24,8); s.px(k,(21,5),(23,5)); s.rect(k,27,8,32,11); s.px(k,(28,7),(31,7))
def manteau_bandes(s):  # Ötzi : manteau de bandes de peaux de chèvre et de mouton cousues, claires et foncées
    k1=C(s,'bande1',(186,150,108)); k2=C(s,'bande2',(96,70,50))
    for i,x in enumerate(range(14,35,3)): s.rect(k1 if i%2 else k2,x,44,x+1,69)
def bonnet_ours(s):  # bonnet en peau d'ours, en calotte, attaché sous le menton
    k=C(s,'ours',(122,84,52),False); k2=C(s,'ours2',(156,116,76)); k3=C(s,'ours3',(78,52,34)); s.ell(k,14,0,34,16); s.rect(k,14,8,34,13); s.rect(k3,14,13,34,14)
    s.px(k2,(18,3),(22,2),(27,3),(31,6),(16,7),(20,6),(25,5),(29,9)); l=C(s,'lacet',(90,64,44)); s.line(l,15,15,19,33); s.line(l,33,15,29,33)
def cape_herbe(s):  # natte d'herbe tressée sur les épaules (peut-être une cape)
    k=C(s,'herbe',(196,176,96),False); k2=C(s,'herbe2',(150,132,64)); s.poly(k,(12,37),(36,37),(39,50),(9,50))
    for x in range(10,39,2): s.line(k2,x,40,x,50)
def tatouages(s):
    k=C(s,'tatou',(60,64,80)); s.px(k,(17,70),(17,72),(18,70),(18,72),(30,74),(31,74),(30,76),(31,76))
def objet_village(s,k):
    x=38
    def main(): s.rect('peau',x-2,62,x+2,65)
    if k=='arc': a=C(s,'bois',(130,92,58)); s.line(a,x+2,22,x+4,40); s.line(a,x+4,40,x+4,60); s.line(a,x+4,60,x+2,80); s.line(C(s,'corde',(220,210,190)),x+2,22,x+2,80); main()
    elif k=='herminette': a=C(s,'bois',(130,92,58)); s.rect(a,x,50,x,72); s.poly(C(s,'pierre',(110,116,112)),(x,50),(x+5,48),(x+6,51),(x,53)); main()
    elif k=='hache_cuivre': a=C(s,'bois',(120,86,56)); s.rect(a,x,46,x,72); s.poly(C(s,'cuivre',(196,112,64)),(x,46),(x+5,44),(x+6,50),(x,50)); main()
S.update({
 # Campement
 'vieillard':lambda:survivant('vieux','gris','degarni','long','long',obj='baton',barbe='courte',cb=CHEVEUX['blanc'],rides=True,extra=lambda s:(lesion_front(s),coquillages(s),pendentifs(s)),c1=(118,104,92),c2=(200,196,186)),
 'prince':lambda:survivant('brun','noir','court','ovale','droit',obj='feuille',iris=(70,44,30),extra=lambda s:(coiffe_coquillages(s),dents_cerf(s,5),pendentifs(s)),c1=(156,112,74)),
 'dame-canines':lambda:survivant('brun','brun','long','coeur','droit',obj='alene',iris=(70,44,30),jupe=True,extra=lambda s:(dents_cerf(s,9),ocre_corps(s)),c1=(150,82,60),c2=(210,190,160)),
 'maitre-chien':lambda:survivant('hale','brun','court','large','fort',obj=None,barbe='pleine',rides=True,extra=chien,c1=(130,96,66),c2=(176,150,110)),
 'enfant-ocre':lambda:Enfant(survivant('brun','noir','ebouriffe','rond','droit',iris=(70,44,30),extra=lambda s:(ocre_corps(s),coquillages(s)),c1=(160,118,78))),
 # Village
 'chasseur':lambda:survivant('fonce','brun','court','long','fort',barbe='courte',iris=(80,140,200),extra=lambda s:objet_village(s,'arc'),c1=(110,96,70),c2=(150,130,96)),
 'enfant-perles':lambda:Enfant(survivant('clair','chatain','court','rond','droit',extra=lambda s:(coquillages(s),dents_cerf(s,9),ocre_corps(s)),c1=(176,140,98),c2=(236,214,190))),
 'dame-teviec':lambda:survivant('hale','noir','long','ovale','droit',iris=(70,44,30),jupe=True,extra=lambda s:(coiffe_coquillages(s),epingle_cheveux(s),coquillages(s)),bouche='sourire',c1=(118,120,96),c2=(190,184,150)),
 'trepane':lambda:survivant('hale','gris','degarni','carre','large',barbe='pleine',cb=CHEVEUX['sel'],rides=True,extra=lambda s:(trous_crane(s),objet_village(s,'herminette')),c1=(140,110,80)),
 'otzi':lambda:survivant('hale','noir','court','long','long',barbe='pleine',iris=(70,44,30),rides=True,extra=lambda s:(manteau_bandes(s),cape_herbe(s),bonnet_ours(s),tatouages(s),objet_village(s,'hache_cuivre')),c1=(150,116,80)),
})
