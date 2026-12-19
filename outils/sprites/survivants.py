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

# Lot 2 (Victor, 2026-12-19) : cité des scribes (âge du bronze) et cité des philosophes (âge du fer, Rome).
def coiffe_puabi(s):  # vingt feuilles d'or, lapis et cornaline, grand peigne d'or
    o=C(s,'or',(232,186,60)); o2=C(s,'or2',(180,132,30)); la=C(s,'lapis',(40,70,170)); co=C(s,'cornaline',(196,70,40))
    for i,x in enumerate(range(13,36,2)): s.px(o if i%2 else o2,(x,8),(x,10)); 
    s.rect(la,14,12,34,12); s.rect(co,14,13,34,13); s.poly(o,(18,2),(30,2),(32,6),(16,6)); s.px(o2,(19,0),(22,0),(25,0),(28,0),(20,1),(24,1),(28,1))
def ornements_or(s):  # deux ornements de cheveux en or (Amesbury)
    o=C(s,'or',(232,186,60)); s.rect(o,13,16,14,19); s.rect(o,34,16,35,19)
def brassard(s):
    k=C(s,'brassard',(40,40,48)); s.rect(k,8,58,12,60)
def disque_ceinture(s):  # disque de bronze à spirales (Egtved)
    b=C(s,'bronze',(196,140,60)); b2=C(s,'bronze2',(140,96,40)); s.ell(b,19,54,29,63); s.ell(b2,22,57,26,60); s.px(b,(24,58)); s.px(b2,(20,58),(28,58))
def jupe_cordes(s):
    k=C(s,'cordes',(150,120,80)); k2=C(s,'cordes2',(110,86,56)); s.rect(k,13,62,35,72)
    for x in range(14,35,2): s.line(k2,x,63,x,72)
    s.rect('peau',16,73,22,79); s.rect('peau',26,73,32,79)
def torque(s,c=(232,186,60)):
    o=C(s,'or',c); s.line(o,18,35,24,38); s.line(o,24,38,30,35); s.px(o,(17,34),(31,34))
def bracelets(s,c=(214,128,40)):
    k=C(s,'ambre',c); s.rect(k,8,59,12,60); s.rect(k,36,59,40,60)
def chapeau_ecorce(s):  # chapeau conique d'écorce de bouleau (Hochdorf)
    k=C(s,'ecorce',(232,226,210),False); k2=C(s,'ecorce2',(60,56,52)); s.poly(k,(14,11),(34,11),(28,1),(20,1)); s.rect(k,13,10,35,12); s.px(k2,(18,8),(22,5),(26,9),(30,7),(24,3),(16,11),(32,11))
def coiffe_ukok(s):  # haute coiffe de feutre sur cadre de bois, félins dorés ; jupe rayée rouge et blanc
    f=C(s,'feutre',(60,48,40),False); o=C(s,'or',(232,186,60)); s.rect(f,15,7,33,12); s.poly(f,(20,8),(28,8),(26,0),(22,0))
    s.px(o,(24,1),(23,3),(25,3),(24,5),(23,7),(25,7),(18,10),(30,10))
    r=C(s,'rouge',(190,40,50)); w=C(s,'blanc2',(236,232,222))
    for i,x in enumerate(range(15,34,2)): s.line(r if i%2 else w,x,62,x+(x-24)//2,81)
def tatouage_cerf(s):
    k=C(s,'tatou',(50,60,90)); s.px(k,(9,50),(10,51),(11,50),(10,53),(9,54),(11,54))
def bonnet_pointu(s):  # bonnet de peau (Tollund)
    k=C(s,'bonnet',(120,90,60),False); k2=C(s,'bonnet2',(90,66,44)); s.ell(k,15,3,33,15); s.rect(k,15,9,33,13); s.poly(k,(22,4),(26,4),(24,0)); s.line(k2,24,1,24,12); s.line(k2,15,12,33,12)
def bagues(s):
    o=C(s,'or',(232,186,60)); r=C(s,'rubis',(170,30,40)); s.px(o,(8,63),(10,63),(12,63)); s.px(r,(10,63)); s.rect(o,8,58,12,58); s.px(o,(14,24),(34,24))
def pagne_lin(s):  # Égypte : pagne de lin blanc, torse nu
    l=C(s,'lin',(242,238,226),False); l2=C(s,'lin2',(206,198,180)); s.poly(l,(14,56),(34,56),(35,72),(13,72)); s.line(l2,24,57,22,72); s.line(l2,26,57,30,72)
    s.rect('peau',16,73,22,80); s.rect('peau',26,73,32,80); s.rect(C(s,'sandale',(150,110,70)),15,81,22,83); s.rect(C(s,'sandale',(150,110,70)),26,81,33,83)
S.update({
 'puabi':lambda:perso('olive','noir','long','ovale',tn='robe_f',c1=(40,70,170),c2=(30,52,130),iris=(60,40,30),extra=lambda s:(coiffe_puabi(s),torque(s,(196,70,40)))),
 'archer':lambda:survivant('hale','brun','court','carre','fort',barbe='courte',iris=(70,90,60),extra=lambda s:(ornements_or(s),brassard(s),objet_village(s,'arc')),c1=(120,104,86),c2=(150,130,104)),
 'kha':lambda:perso('brun','noir','carre','long',tn='toge',c1=(242,238,226),c2=(230,224,210),iris=(60,40,30),obj='regle',extra=lambda s:None),
 'merit':lambda:perso('brun','noir','long','coeur',tn='robe_f',c1=(242,238,226),c2=(220,212,196),iris=(60,40,30),obj='fleur',extra=lambda s:torque(s,(40,120,150))),
 'egtved':lambda:survivant('clair','blond','long','ovale','droit',iris=(90,110,140),extra=lambda s:(jupe_cordes(s),disque_ceinture(s)),c1=(150,120,84),c2=(150,120,84)),
 'hochdorf':lambda:perso('clair','chatain','court','long',tn='robe',c1=(150,40,40),c2=(110,30,30),barbe='courte',moust='tombante',iris=(90,110,140),extra=lambda s:(chapeau_ecorce(s),torque(s))),
 'vix':lambda:perso('clair','chatain','long','ovale',tn='robe_f',c1=(120,60,90),c2=(90,40,66),iris=(90,110,140),extra=lambda s:(torque(s),bracelets(s))),
 'ukok':lambda:perso('asie','noir','long','ovale',tn='robe_f',c1=(232,196,70),c2=(200,160,50),iris=(60,40,30),extra=lambda s:(coiffe_ukok(s),tatouage_cerf(s))),
 'tollund':lambda:survivant('clair','brun','court','long','long',barbe=None,iris=(90,110,140),extra=lambda s:bonnet_pointu(s),c1=(110,100,84),c2=(140,126,100)),
 'bagues':lambda:perso('olive','brun','chignon','ovale',tn='robe_f',c1=(200,170,140),c2=(170,140,110),iris=(60,40,30),rides=True,extra=bagues),
})

# Lot 3 (Victor, 2026-12-19) : le royaume (500-1500) et le temps des découvertes (1500-1750).
def fibules(s):
    o=C(s,'or',(232,186,60)); g=C(s,'grenat',(150,30,40)); s.ell(o,17,38,21,42); s.ell(o,27,38,31,42); s.px(g,(19,40),(29,40)); s.rect(o,13,56,35,57)
def boucles_boules(s):
    o=C(s,'or',(232,186,60)); s.ell(o,13,22,15,25); s.ell(o,33,22,35,25)
def bonnet_soie(s):  # bonnet de samit (Birka)
    k=C(s,'samit',(90,60,110),False); k2=C(s,'samit2',(232,186,60)); s.ell(k,15,3,33,14); s.rect(k,15,9,33,12); s.line(k2,15,12,33,12)
def epee_hache(s):
    l=C(s,'lame',(180,184,190)); b=C(s,'bois',(110,80,50)); s.rect(l,38,40,39,66); s.rect(b,35,66,42,67); s.rect(b,38,68,39,72); s.rect('peau',36,62,40,65)
def dents_bleues(s):
    s.px(C(s,'lapisd',(40,70,190)),(23,30),(25,30))
def voile_nonne(s):
    pass
def pinceau(s):
    b=C(s,'bois',(150,110,70)); s.line(b,38,50,38,64); s.px(C(s,'bleu',(40,70,190)),(38,49),(38,48)); s.rect('peau',36,62,40,65)
def couronne(s):
    o=C(s,'or',(232,186,60)); s.rect(o,15,6,33,9); s.px(o,(15,4),(15,5),(20,4),(20,5),(24,3),(24,4),(24,5),(28,4),(28,5),(33,4),(33,5)); s.px(C(s,'rubis',(170,30,40)),(19,7),(24,7),(29,7))
def epaule_haute(s):  # scoliose : épaule droite plus haute
    pass
def brassard_cuir(s):
    s.rect(C(s,'brassard',(110,70,40)),8,56,12,60); s.px(C(s,'rose',(200,40,50)),(10,58))
def arc_long(s):
    a=C(s,'bois',(130,92,58)); s.line(a,41,10,43,40); s.line(a,43,40,41,82); s.line(C(s,'corde',(220,210,190)),41,10,41,82); s.rect('peau',36,62,40,65)
def bonnet_rouge(s):
    k=C(s,'rouge',(186,40,40),False); k2=C(s,'rouge2',(140,28,30)); s.ell(k,15,4,33,15); s.rect(k,15,10,33,13); s.line(k2,15,13,33,13)
def baton_cdt(s):
    b=C(s,'bois',(120,86,56)); f=C(s,'fer',(110,116,124)); s.rect(b,40,18,40,84); s.poly(f,(40,8),(42,14),(40,18),(38,14)); s.rect(f,37,15,43,15); s.rect('peau',36,62,40,65)
def fraise(s):  # col plissé du début du XVIIe
    w=C(s,'fraise',(240,236,226)); s.ell(w,14,33,34,40); s.px(C(s,'fraise2',(200,196,186)),(17,36),(21,37),(25,37),(29,36))
S.update({
 'aregonde':lambda:perso('vieux','blanc','chignon','ovale',tn='robe_f',c1=(110,60,130),c2=(150,70,50),iris=(90,110,140),rides=True,chapeau='voile',cc=(230,222,200),extra=lambda s:(fibules(s),boucles_boules(s))),
 'birka':lambda:perso('clair','blond','long','long',tn='robe',c1=(70,90,110),c2=(52,66,82),iris=(90,110,140),extra=lambda s:(bonnet_soie(s),epee_hache(s))),
 'enlumineuse':lambda:perso('clair','brun','court','ovale',tn='robe',c1=(60,56,60),c2=(40,38,42),iris=(90,90,70),rides=True,chapeau='voile',cc=(30,30,34),bouche='sourire',extra=lambda s:(pinceau(s),dents_bleues(s))),
 'richard':lambda:perso('clair','brun','milong','long',tn='pourpoint',c1=(120,30,40),c2=(232,186,60),iris=(90,110,140),extra=couronne),
 'archer-royal':lambda:perso('brun','noir','court','carre',tn='pourpoint',c1=(190,40,40),c2=(232,220,190),iris=(60,40,30),barbe='courte',extra=lambda s:(arc_long(s),brassard_cuir(s))),
 'gertrud':lambda:perso('clair','blond','long','ovale',tn='robe_f',c1=(90,96,110),c2=(70,76,88),iris=(80,130,190),extra=bonnet_rouge),
 'capitaine':lambda:perso('clair','chatain','court','long',tn='redingote',c1=(40,44,60),c2=(200,170,100),iris=(90,110,140),barbe='pointe',moust='fine',extra=lambda s:(fraise(s),baton_cdt(s))),
})

# Lot 4 (Victor, 2026-12-19, « Jusqu'à l'âge de l'atome ») : l'âge des machines (1750-1900) et l'âge de l'atome (1900-1970).
def tissu_visage(s):  # Torrington : rien de plus qu'une chemise claire, les manches retroussées
    k=C(s,'pli',(190,184,170)); s.px(k,(13,56),(14,57),(34,56),(33,57))
def shako(s):  # shako de fantassin de la Grande Armée, plaque de cuivre
    k=C(s,'shako',(36,34,40),False); p=C(s,'plaque',(200,150,70)); s.rect(k,16,-1,32,9); s.rect(k,15,8,33,10); s.poly(p,(22,3),(26,3),(27,6),(24,8),(21,6))
    s.rect(C(s,'visiere',(20,18,22)),15,10,33,11)
def boutons_capote(s):
    b=C(s,'bouton',(214,214,220)); s.px(b,(22,42),(26,42),(22,47),(26,47),(22,52),(26,52))
    e=C(s,'echarpe',(150,40,40),False); s.rect(e,18,33,30,37); s.poly(e,(26,37),(30,37),(31,48),(28,48))
def bonnet_laine(s):
    k=C(s,'tricot',(196,180,150),False); k2=C(s,'tricot2',(160,144,116)); s.ell(k,15,2,33,15); s.rect(k,15,9,33,13); s.line(k2,15,13,33,13); s.px(k2,(18,6),(22,5),(26,5),(30,6),(20,9),(24,9),(28,9))
def croix_fleurs(s):
    v=C(s,'tige',(70,120,60)); f=C(s,'fleur',(190,150,210)); f2=C(s,'fleur2',(250,246,236))
    s.line(v,24,44,24,56); s.line(v,20,48,28,48); s.px(f,(24,43),(20,48),(28,48),(24,57),(23,46),(25,51)); s.px(f2,(24,45),(22,48),(26,48),(24,53))
def montre_chaine(s):
    o=C(s,'or',(232,186,60)); s.px(o,(19,50),(20,51),(21,52),(22,52),(23,51)); s.rect(o,17,49,18,51)
def piece_main(s):
    o=C(s,'or',(232,186,60)); s.ell(o,35,59,40,64); s.rect('peau',36,63,40,66)
def pinceau_vert(s):
    b=C(s,'bois',(150,110,70)); g=C(s,'radium',(170,240,150)); s.line(b,39,52,39,63); s.px(g,(39,50),(39,51),(38,49)); s.rect('peau',36,62,40,65)
    s.px(g,(36,66),(38,66),(40,66))  # ongles peints
def chapeau_aus(s):  # chapeau australien à bord relevé sur le côté, insigne du soleil levant
    k=C(s,'feutreK',(150,126,84),False); k2=C(s,'feutreK2',(110,92,60)); s.ell(k,11,7,37,12); s.poly(k,(16,9),(18,0),(30,0),(32,9)); s.rect(k2,17,6,31,8)
    s.poly(k,(32,10),(37,2),(38,9)); s.px(C(s,'laiton',(200,170,90)),(35,6),(36,5),(36,7))
def cartouchiere(s):
    k=C(s,'cuir',(110,86,52)); s.line(k,14,38,34,62,2)
def col_fourrure(s):
    f=C(s,'fourrure',(200,190,176)); s.rect(f,15,33,33,37); s.px(f,(14,35),(34,35)); s.rect(f,10,63,14,65); s.rect(f,34,63,38,65)
def corde_taille(s):
    k=C(s,'corde',(206,184,120)); s.rect(k,14,57,34,58); s.px(k,(35,59),(36,61),(36,63),(37,66))
def bonnet_lunettes(s):  # casque de cuir doublé, lunettes relevées
    k=C(s,'cuirc',(96,70,46),False); s.ell(k,15,2,33,14); s.rect(k,15,8,17,22); s.rect(k,31,8,33,22)
    l=C(s,'lunette',(60,70,70)); g=C(s,'verre',(150,190,200)); s.rect(l,17,8,31,10); s.ell(g,18,7,22,11); s.ell(g,26,7,30,11)
S.update({
 'torrington':lambda:perso('pale','brun','milong','long',tn='blouse',c1=(222,216,200),c2=(70,72,84),col='ouvert',iris=(90,90,100),cernes=True,extra=tissu_visage),
 'conscrit':lambda:perso('clair','chatain','court','ovale',tn='redingote',c1=(44,58,112),c2=(220,216,206),col='roule',c3=(150,40,40),iris=(90,110,140),cernes=True,extra=lambda s:(shako(s),boutons_capote(s))),
 'peterson':lambda:perso('fonce','noir','court','ovale',tn='robe_f',c1=(238,234,222),iris=(60,40,30),extra=bonnet_laine),
 'edith':lambda:Enfant(perso('clair','blond','long','rond',tn='robe_f',c1=(246,242,234),col='dentelle',iris=(80,110,150),extra=croix_fleurs)),
 'dixon':lambda:perso('clair','chatain','court','long',tn='redingote',c1=(120,120,118),c2=(96,96,94),iris=(90,110,140),moust='fine',extra=lambda s:(montre_chaine(s),piece_main(s))),
 'fryer':lambda:perso('clair','brun','carre','ovale',tn='robe_f',c1=(236,232,222),c2=(70,60,60),c3=(80,70,90),col='blouse',iris=(90,70,50),extra=pinceau_vert),
 'clingan':lambda:perso('clair','brun','court','carre',tn='veste',c1=(140,120,80),c2=(126,108,72),col='haut',iris=(90,110,140),extra=lambda s:(cartouchiere(s),chapeau_aus(s))),
 'goodwin':lambda:Enfant(perso('clair','blond','court','rond',tn='redingote',c1=(134,134,138),c2=(120,86,56),col='roule',c3=(200,190,176),iris=(80,110,150),extra=col_fourrure),k=0.5),
 'mallory':lambda:perso('clair','brun','court','long',tn='veste',c1=(120,98,72),c2=(96,84,70),col='roule',c3=(200,190,170),iris=(90,110,140),extra=lambda s:(corde_taille(s),bonnet_lunettes(s))),
})
