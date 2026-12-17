# Sprites dessinés directement en pixels (48×88), formes simples. Le moteur pose seul : bandes d'ombre et de lumière
# (lumière en haut à gauche), ombre de contact sous ce qui passe devant, contour extérieur teinté, ombre au sol.
import numpy as np, math
from PIL import Image, ImageDraw
W,H=48,88
class Sprite:
    def __init__(s, pal): s.pal=pal; s.noms=list(pal); s.im=Image.new('L',(W,H),0); s.d=ImageDraw.Draw(s.im); s.prof=np.zeros((H,W),int); s.n=0; s.plat=set()
    def _maj(s, avant): s.n+=1; a=np.array(s.im); s.prof[a!=avant]=s.n
    def _f(s, fn, m): avant=np.array(s.im); fn(s.noms.index(m)+1); s._maj(avant)
    def ell(s,m,x0,y0,x1,y1): s._f(lambda i: s.d.ellipse((x0,y0,x1,y1),fill=i),m)
    def rect(s,m,x0,y0,x1,y1): s._f(lambda i: s.d.rectangle((x0,y0,x1,y1),fill=i),m)
    def poly(s,m,*p): s._f(lambda i: s.d.polygon(p,fill=i),m)
    def line(s,m,x0,y0,x1,y1,w=1): s._f(lambda i: s.d.line((x0,y0,x1,y1),fill=i,width=w),m)
    def px(s,m,*p,miroir=False):
        def fn(i):
            for x,y in p:
                s.im.putpixel((x,y),i)
                if miroir: s.im.putpixel((W-x,y),i)
        s._f(fn,m)
    def chord(s,m,box,a0,a1): s._f(lambda i: s.d.chord(box,a0,a1,fill=i),m)
    def tent(s,m,p0,p1,p2,p3,r0,r1,vent=None):
        pts=[]
        for k in range(41):
            t=k/40; u=1-t; x=u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0]; y=u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1]; pts.append((x,y,r0+(r1-r0)*t))
        def fn(i):
            for x,y,r in pts: s.d.ellipse((round(x-r),round(y-r),round(x+r),round(y+r)),fill=i)
        s._f(fn,m)
        if vent: s.px(vent,*[(round(x),round(y)) for k,(x,y,r) in enumerate(pts) if k%6==3 and k>10 and r>=1])
    def rendu(s):
        a=np.array(s.im); out=np.zeros((H,W,4),np.uint8)
        def ton(c,k):
            c=np.array(c,float)
            if k=='o': return c*(np.array([0.74,0.74,0.80]) if c.mean()>60 else 0.7)
            if k=='l': return c+(np.array([255,246,226])-c)*0.32
            if k=='c': return c*np.array([0.38,0.33,0.42]) if c.mean()>70 else c*0.4+np.array([14,8,20])
            return c
        col={i+1:np.array(s.pal[n],float) for i,n in enumerate(s.noms)}
        t=np.full((H,W),'b',object)
        for y in range(H):                                   # bandes par rangée : lumière à gauche, ombre à droite
            x=0
            while x<W:
                if a[y,x]==0: x+=1; continue
                x1=x
                while x1+1<W and a[y,x1+1]==a[y,x]: x1+=1
                L=x1-x+1
                if s.noms[a[y,x]-1] not in s.plat:
                    so=1 if L>=4 else 0; so=2 if L>=9 else so; so=3 if L>=17 else so; sl=1 if L>=7 else 0; sl=2 if L>=17 else sl
                    for k in range(so): t[y,x1-k]='o'
                    for k in range(sl): t[y,x+k]='l'
                x=x1+1
        for y in range(1,H):                                 # ombre de contact : ce qui est devant, à gauche ou au-dessus
            for x in range(1,W):
                if a[y,x] and ((a[y,x-1] and a[y,x-1]!=a[y,x] and s.prof[y,x-1]>s.prof[y,x]) or (a[y-1,x] and a[y-1,x]!=a[y,x] and s.prof[y-1,x]>s.prof[y,x])) and s.noms[a[y,x]-1] not in s.plat: t[y,x]='o'
        for y in range(H):
            for x in range(W):
                if a[y,x]: out[y,x,:3]=np.clip(ton(col[a[y,x]],t[y,x]),0,255); out[y,x,3]=255
        res=out.copy()                                       # contour extérieur teinté
        for y in range(H):
            for x in range(W):
                if a[y,x]: continue
                v=[(yy,xx) for yy,xx in ((y,x-1),(y,x+1),(y-1,x),(y+1,x)) if 0<=yy<H and 0<=xx<W and a[yy,xx]]
                if v: yy,xx=v[0]; res[y,x,:3]=np.clip(ton(col[a[yy,xx]],'c'),0,255); res[y,x,3]=255
        bas=np.where(a.any(1))[0].max(); xs=np.where(a[bas-3:bas+1].any(0))[0]
        for y,r in ((bas,3),(bas+1,4),(bas+2,2)):            # ombre au sol
            for x in range(max(0,xs.min()-r),min(W,xs.max()+r+1)):
                if y<H and not res[y,x,3]: res[y,x]=(122,122,126,255)
        return Image.fromarray(res,'RGBA')

def newton():
    s=Sprite(dict(perruque=(176,174,178),peau=(240,204,176),peau2=(212,166,138),blanc=(246,243,236),noir=(52,40,48),sourcil=(120,104,100),bouche=(190,96,84),manteau=(150,92,54),
                  or_=(226,178,60),manche=(160,100,60),culotte=(128,110,96),soulier=(92,60,44),pomme=(208,58,48),feuille=(86,150,70),iris=(70,110,150)))
    s.plat|={'noir','bouche','or_','iris','peau2','feuille','sourcil','peau'}
    s.ell('perruque',10,4,37,26); s.ell('perruque',7,13,19,38); s.ell('perruque',28,13,40,38)
    s.rect('peau',22,31,25,39)
    s.ell('peau',18,9,29,29); s.poly('peau',(18,22),(29,22),(26,32),(24,34),(23,34),(21,32))
    s.px('noir',(23,5),(23,6),(24,7),(24,8))
    # visage : sourcils arqués fins, yeux en amande sous une paupière, nez droit, petite bouche
    s.px('sourcil',(19,16),(20,15),(21,15),(22,16),(25,16),(26,15),(27,15),(28,16))
    s.rect('noir',19,18,21,18); s.rect('noir',26,18,28,18)
    s.px('blanc',(19,19),(21,19),(26,19),(28,19)); s.px('iris',(20,19),(27,19))
    # ombres posées à la main : une seule joue dans l'ombre, arête du nez courte, dessous du menton
    a=np.array(s.im); iv=s.noms.index('peau')+1
    s.px('peau2',*[(int(np.where(a[y]==iv)[0].max())-k,y) for y in range(11,33) if (a[y]==iv).any() for k in range(2 if 14<=y<=24 else 1)])
    s.px('peau2',(25,22),(25,23),(25,24),(24,25),(25,25)); s.rect('peau2',22,34,25,35)
    s.px('bouche',(23,29),(24,29),(25,29))
    # corps : épaules tombantes
    s.ell('manteau',13,37,34,52); s.poly('manteau',(14,45),(33,45),(36,65),(11,65))
    s.poly('blanc',(21,37),(26,37),(25,46),(22,46)); s.rect('blanc',22,46,25,52); s.px('blanc',(20,38),(27,38))
    s.line('noir',23,53,23,65); s.px('or_',(20,47),(20,53),(20,59))
    s.ell('manche',10,39,15,45); s.line('manche',12,42,10,57,4); s.rect('blanc',8,58,11,59); s.rect('peau',8,60,11,62)
    s.ell('manche',32,39,37,45); s.line('manche',35,43,40,50,3); s.line('manche',40,50,41,43,3); s.rect('blanc',39,41,42,42); s.rect('peau',39,38,42,40)
    s.ell('pomme',37,30,44,37); s.px('blanc',(39,32)); s.px('noir',(41,29)); s.px('feuille',(42,28),(43,28))
    s.rect('culotte',16,66,22,71); s.rect('culotte',25,66,31,71); s.rect('or_',17,72,21,72); s.rect('or_',26,72,30,72)
    s.rect('blanc',17,73,21,80); s.rect('blanc',26,73,30,80)
    s.rect('soulier',15,81,22,83); s.rect('soulier',25,81,32,83); s.px('or_',(18,81),(28,81))
    return s
def socrate():
    s=Sprite(dict(peau=(214,160,118),peau2=(176,122,88),barbe=(222,220,214),nez=(204,134,104),noir=(60,46,44),blanc=(250,248,242),iris=(110,74,46),bouche=(186,92,78),drap=(236,226,198),drap2=(196,182,150),bras=(218,164,122)))
    s.plat|={'noir','iris','bouche','peau2','drap2'}
    s.ell('barbe',10,12,15,21); s.ell('barbe',32,12,37,21)
    s.ell('peau',9,14,14,23); s.ell('peau',33,14,38,23); s.px('peau2',(11,17),(11,18),(11,19),(36,17),(36,18),(36,19))
    s.ell('peau',13,4,34,30)
    s.px('peau2',(19,9),(20,9),(21,9),(22,9),(25,10),(26,10),(27,10),(28,10))
    s.rect('noir',14,12,20,13); s.px('noir',(13,13),(21,14),(20,14)); s.rect('noir',27,14,33,15); s.px('noir',(26,15),(34,14))
    s.ell('blanc',14,15,20,21); s.rect('blanc',28,17,32,20); s.rect('iris',18,17,19,18); s.rect('iris',31,18,32,19); s.px('noir',(19,18),(32,19)); s.px('peau2',(15,22),(16,23),(17,23),(18,23),(28,22),(29,22),(30,22),(31,22),(17,7),(30,6))
    # corps : épaules rondes et tombantes
    s.ell('peau',15,39,35,54); s.poly('peau',(16,47),(33,47),(34,58),(15,58)); s.px('peau2',(18,49),(19,49),(20,50),(21,50))
    s.poly('drap',(29,41),(33,40),(36,45),(37,77),(15,77),(15,59),(20,55),(25,49))
    s.line('drap2',31,44,16,60); s.line('drap2',33,48,20,77); s.line('drap2',34,54,28,77); s.line('drap2',23,60,18,77)
    s.ell('bras',9,40,14,46); s.rect('bras',9,43,13,64); s.rect('bras',9,65,13,69); s.px('peau2',(10,69),(12,69),(9,64),(13,64))
    s.line('bras',35,44,40,50,4); s.rect('bras',38,39,41,50); s.rect('bras',37,34,42,38); s.rect('bras',39,28,40,34); s.px('peau2',(38,36),(38,37),(41,36))
    s.poly('barbe',(13,21),(16,24),(20,25),(23,24),(24,24),(27,25),(31,24),(34,21),(35,31),(31,41),(24,46),(23,46),(16,41),(12,31))
    s.rect('blanc',17,27,30,28); s.px('bouche',(22,30),(23,30),(24,31),(25,31),(26,30))
    s.ell('nez',21,18,27,26); s.ell('nez',19,22,22,26); s.ell('nez',26,22,29,26); s.px('noir',(21,25),(22,25),(26,25),(27,25)); s.px('blanc',(23,20))
    s.rect('peau',17,78,21,82); s.rect('peau',27,78,31,82); s.rect('peau',14,83,22,84); s.rect('peau',26,83,34,84)
    return s
def alyca():
    # Alyca : un masque dans une grande cape à capuche qui enveloppe tout, d'un seul tenant ; dessous, un poulpe dont
    # on ne voit que le bout des tentacules. Silhouette en cloche, pas d'épaules ni de membres humains.
    s=Sprite(dict(orange=(232,134,46),masque=(174,198,162),or_=(226,178,60),vert=(84,160,92),blanc=(252,250,242),noir=(40,26,46),plume=(52,160,160),plume2=(36,120,132),
                  cape=(98,68,110),cape2=(66,44,80),pel=(120,86,132),rouge=(200,64,58),canne=(226,178,60),tent=(64,150,150),tent2=(46,118,128),vent=(244,206,196)))
    s.plat|={'orange','vert','noir','blanc','or_','rouge','canne','vent','cape2','plume2'}
    # bouts de tentacules au sol
    s.tent('tent2',(18,74),(17,82),(12,88),(10,83),2.2,0.8); s.tent('tent2',(30,74),(31,82),(36,88),(38,83),2.2,0.8)
    s.tent('tent',(12,74),(10,82),(3,87),(3,80),2.4,0.8,'vent'); s.tent('tent',(36,74),(38,82),(45,87),(45,80),2.4,0.8,'vent')
    s.tent('tent',(23,74),(22,82),(20,88),(16,85),2.2,0.8,'vent'); s.tent('tent',(26,74),(27,82),(30,88),(33,85),2.2,0.8,'vent')
    # dos du tentacule qui passe derrière le bâton, puis le bâton
    # cape : capuche ronde, puis cloche évasée ; ourlet en grands festons soulevés par les tentacules
    s.ell('cape',8,3,40,44); s.poly('cape',(11,36),(37,36),(41,52),(43,66),(44,76),(4,76),(5,66),(7,52))
    s.ell('cape',3,70,15,80); s.ell('cape',12,72,25,82); s.ell('cape',23,72,36,82); s.ell('cape',33,70,45,80)
    # plis : creux en pointe qui montent de l'ourlet
    for xb,xt,yt in ((9,12,54),(14,15,60),(20,21,56),(28,27,56),(34,33,60),(39,36,54)): s.poly('cape2',(xb-1,81),(xb+1,81),(xt,yt))
    # pan croisé sur le devant
    s.line('cape2',24,50,18,81)
    # le bâton est planté devant la cape, tenu au pied par un tentacule du sol
    s.rect('canne',6,41,7,85)
    for y in range(43,86,4): s.rect('cape2',6,y,7,y+1)
    s.ell('or_',5,37,8,41)
    s.tent('tent',(12,79),(9,76),(5,77),(3,74),1.8,0.8)            # un tentacule du sol s'enroule au pied du bâton
    s.px('vent',(8,77))
    # pèlerine : petite cape d'épaules, plus claire, en pointe sur le devant, bordée d'un galon doré
    s.ell('pel',9,35,39,54); s.poly('pel',(12,50),(36,50),(25,60),(23,60))
    a=np.array(s.im); ip=s.noms.index('pel')+1                     # galon doré le long du bord bas
    s.px('or_',*[(x,int(np.where(a[:,x]==ip)[0].max())) for x in range(W) if (a[40:,x]==ip).any()])
    # creux de la capuche autour du masque
    # plumes du masque, en éventail, devant la capuche
    for i,ang in enumerate(range(-216,37,18)):
        c,si=math.cos(math.radians(ang)),math.sin(math.radians(ang)); nx,ny=-si,c
        p=lambda r,o: (round(24+c*r+nx*o),round(21+si*r+ny*o))
        s.poly('plume' if i%2 else 'plume2',p(8,0),p(14,-2.6),p(20,0),p(14,2.6)); x,y=p(16,0); s.px('orange',(x,y))
    # boucles d'oreilles : anneaux d'or pendus aux côtés du masque
    s.ell('or_',7,27,11,32); s.ell('or_',37,27,41,32); s.px('cape2',(9,29),(9,30),(39,29),(39,30))
    # le masque est posé DEVANT la capuche : plus large qu'elle par endroits, il la cache
    s.ell('masque',12,7,36,33); s.poly('masque',(14,27),(34,27),(25,40),(23,40))
    s.chord('or_',(12,7,36,27),197,343); s.rect('or_',23,3,25,8); s.px('or_',(24,2),(24,1))
    s.ell('orange',14,16,22,23); s.ell('orange',26,16,34,23); s.ell('vert',15,17,21,22); s.ell('vert',27,17,33,22)
    s.rect('blanc',16,19,20,20); s.rect('blanc',28,19,32,20); s.px('noir',(19,19),(19,20),(31,19),(31,20))
    s.line('blanc',24,15,24,24); s.px('blanc',(23,25),(22,26),(21,26),(20,25),(20,24),(21,23),miroir=True)
    s.rect('noir',19,30,29,31); s.rect('noir',21,32,27,32); s.px('noir',(18,29),(30,29),(18,30),(30,30),(17,28),(31,28))
    s.rect('or_',23,45,25,47); s.px('rouge',(24,46))
    return s
def joue(s, m='peau', o='peau2', y0=11, y1=33):
    # ombre de visage posée à la main : la joue de droite seulement
    a=np.array(s.im); iv=s.noms.index(m)+1
    s.px(o,*[(int(np.where(a[y]==iv)[0].max())-k,y) for y in range(y0,y1) if (a[y]==iv).any() for k in range(2 if y0+3<=y<=y1-9 else 1)])
def ananke():
    # Ananké : même famille qu'Alyca (un masque, un voile, quelque chose dessous), mais froide et sombre. Capuche en pointe,
    # masque d'os sans sourire, bouche cousue, halo d'épines, câbles coupés au sol, et une prise qu'elle vient de débrancher.
    s=Sprite(dict(epine=(30,28,42),voile=(44,46,68),voile2=(26,26,42),os=(224,222,210),os2=(168,166,160),noir=(16,14,24),froid=(110,232,242),
                  cable=(34,34,44),cuivre=(224,134,60),tent=(70,82,108),veille=(244,150,40)))
    s.plat|={'voile2','os2','noir','froid','cuivre','veille','epine','cable'}
    for ang in range(-205,26,14):
        c,si=math.cos(math.radians(ang)),math.sin(math.radians(ang)); nx,ny=-si,c
        p=lambda r,o: (round(24+c*r+nx*o),round(22+si*r+ny*o))
        s.poly('epine',p(9,-1.3),p(21,0),p(9,1.3))
    for x0,x1 in ((12,2),(20,10),(28,38),(36,46)):
        s.tent('cable',(x0,80),(x0,86),((x0+x1)/2,88),(x1,84),1.0,1.0); s.px('cuivre',(x1,83),(x1,84))
    s.tent('tent',(37,60),(44,60),(46,50),(43,44),1.8,1.2)
    s.line('cable',44,40,46,58); s.line('cable',46,58,45,66)
    s.rect('os',42,38,45,42); s.px('cuivre',(42,36),(42,37),(45,36),(45,37))
    s.poly('voile',(24,1),(32,7),(37,20),(39,40),(42,82),(6,82),(9,40),(11,20),(16,7))
    for x in range(6,42,4): s.poly('voile',(x,82),(x+4,82),(x+1,87))
    for xb,xt,yt in ((10,13,50),(16,17,58),(22,22,52),(27,27,60),(33,32,54),(38,35,48)): s.poly('voile2',(xb-1,86),(xb+1,86),(xt,yt))
    s.poly('voile2',(24,3),(30,9),(34,22),(33,40),(26,48),(22,48),(15,40),(14,22),(18,9))
    s.ell('os',16,11,32,34); s.poly('os',(17,28),(31,28),(26,45),(22,45))
    s.px('os2',(24,11),(24,12),(23,13),(23,14),(24,15),(25,16),(25,17),(24,18))
    s.px('noir',(17,20),(18,20),(19,21),(20,21),(21,22),(22,22),(18,21),(19,22),(20,22),miroir=True); s.px('froid',(19,21),(20,21),miroir=True)
    s.px('os2',(19,24),(19,25),(19,26),(19,27),(19,28),(20,29),miroir=True)
    s.rect('noir',21,36,27,36); s.px('noir',(21,35),(23,35),(25,35),(27,35),(21,37),(23,37),(25,37),(27,37))
    s.px('os2',(23,40),(24,41),(25,40),(30,30),(31,29),(30,28))
    s.px('veille',(24,54))
    return s
def hoshi():
    # Hoshi, le préposé (Victor, 2026-12-17 : plus de visière, « c'est un employé ») : son long manteau noir et son livre
    # gardés, visage découvert aux cernes marqués, cheveux gris plaqués à raie, lunettes fines, badge numéroté du programme.
    s=Sprite(dict(peau=(226,214,204),peau2=(186,170,164),iris=(70,72,80),bouche=(160,112,108),blanc=(246,243,236),noir=(40,34,44),
                  gris=(150,148,150),gris2=(120,118,122),monture=(200,200,206),manteau=(52,52,68),manteau2=(34,34,46),manche=(60,60,78),col=(220,222,226),
                  livre=(128,52,56),or_=(226,178,60),botte=(30,28,36),badge=(232,232,226),num=(52,52,68)))
    s.plat|={'peau','peau2','noir','iris','bouche','blanc','gris2','manteau2','or_','monture','num'}
    s.rect('botte',15,79,22,83); s.rect('botte',26,79,33,83)
    s.ell('manteau',11,35,37,52); s.poly('manteau',(12,45),(36,45),(38,78),(10,78))
    s.line('manteau2',24,40,24,78); s.px('or_',(22,50),(22,58),(22,66))
    s.poly('manteau',(15,30),(33,30),(35,38),(13,38)); s.poly('col',(21,31),(27,31),(24,37)); s.poly('manteau2',(22,33),(26,33),(24,38))
    s.rect('badge',27,41,33,45); s.px('num',(28,43),(29,43),(31,43),(32,43))
    s.ell('manche',7,38,13,45); s.rect('manche',7,42,11,61); s.rect('peau',7,62,11,65)
    s.ell('manche',35,38,41,45); s.rect('manche',37,42,41,55); s.rect('livre',33,54,42,66); s.rect('blanc',34,66,41,66); s.rect('or_',36,57,39,58); s.rect('peau',38,59,41,62)
    s.ell('peau',13,16,15,23); s.ell('peau',33,16,35,23)
    s.ell('peau',16,8,32,30); menton(s,y0=20,y1=32); joue(s,y0=9,y1=32)
    s.poly('gris',(15,17),(15,9),(19,5),(26,4),(31,6),(33,10),(33,17),(31,11),(20,10),(17,13)); s.line('gris2',18,7,30,7); s.px('peau2',(20,6),(20,7),(20,8),(20,9))
    orbites(s,17,2)
    s.rect('noir',18,19,20,19); s.rect('noir',28,19,30,19); s.px('blanc',(18,20),(20,20),(28,20),(30,20)); s.px('iris',(19,20),(29,20))
    s.px('peau2',(18,22),(19,22),(20,22),(28,22),(29,22),(30,22))
    s.px('peau2',(25,21),(25,22),(25,23),(25,24),(24,25),(25,25))
    s.rect('bouche',21,28,27,28); s.px('peau2',(23,30),(24,30),(25,30))
    s.rect('monture',16,18,22,18); s.rect('monture',26,18,32,18); s.rect('monture',16,21,22,21); s.rect('monture',26,21,32,21)
    s.px('monture',(16,19),(16,20),(22,19),(22,20),(26,19),(26,20),(32,19),(32,20),(23,19),(24,19),(25,19),(14,19),(15,19),(33,19),(34,19))
    return s
def kouyate():
    # Kouyaté : griot mandingue, grand boubou indigo brodé, coiffe, large sourire, une kora dans les bras.
    s=Sprite(dict(peau=(124,80,56),peau2=(94,58,40),blanc=(250,246,236),noir=(34,24,26),barbe=(214,210,204),coiffe=(214,160,48),motif=(176,62,44),boubou=(44,92,168),boubou2=(30,64,128),
                  manche=(54,104,180),or_=(232,186,70),calebasse=(196,146,84),bois=(112,72,44),corde=(240,236,220)))
    s.plat|={'peau','peau2','blanc','noir','motif','or_','corde','boubou2','bois'}
    s.ell('peau',12,17,15,23); s.ell('peau',33,17,36,23)
    s.ell('peau',14,8,34,32); joue(s,y0=9,y1=32)
    s.chord('barbe',(14,8,34,32),15,165); s.ell('peau',16,10,32,28)
    s.chord('coiffe',(13,3,35,25),185,355); s.rect('motif',15,11,33,12); s.px('or_',(17,8),(21,7),(25,7),(29,8),(19,5),(24,4),(28,5))
    s.rect('noir',18,16,21,16); s.rect('noir',27,16,30,16)
    s.rect('blanc',18,18,21,19); s.rect('blanc',27,18,30,19); s.px('noir',(20,18),(20,19),(29,18),(29,19))
    s.px('peau2',(23,21),(24,22),(25,21),(23,22),(25,22))
    s.rect('noir',19,24,29,27); s.rect('blanc',20,25,28,26)
    s.rect('peau',15,80,22,83); s.rect('peau',26,80,33,83); s.rect('motif',15,82,22,82); s.rect('motif',26,82,33,82)
    s.poly('boubou',(15,35),(33,35),(38,78),(10,78))
    s.poly('manche',(15,35),(4,54),(8,62),(14,56)); s.poly('manche',(33,35),(44,54),(40,62),(34,56))
    s.poly('or_',(20,35),(28,35),(24,44)); s.poly('boubou',(22,35),(26,35),(24,40)); s.px('or_',(24,47),(24,50),(23,53),(25,53))
    s.line('boubou2',16,58,13,78); s.line('boubou2',32,58,35,78); s.rect('or_',11,76,37,77)
    s.rect('bois',30,26,31,56); s.px('or_',(30,26),(31,26),(29,30),(32,30),(29,34),(32,34))
    s.ell('calebasse',22,50,39,68); s.line('corde',29,36,29,62); s.line('corde',32,36,32,62)
    s.rect('peau',19,55,24,58); s.rect('peau',36,52,40,55)
    return s
def turing():
    # Turing, d'après la photo de référence fournie par Victor : visage carré, oreilles décollées, bouche fermée et droite,
    # sourcils épais, yeux bleus, cheveux bruns à raie (à droite pour nous) plaqués vers la gauche, veste de tweed gris,
    # gilet sombre, cravate bleu nuit à pois. Un ruban perforé à la main.
    s=Sprite(dict(cheveux=(104,70,48),cheveux2=(140,98,66),peau=(240,204,180),peau2=(210,164,140),oreille=(232,186,164),blanc=(246,243,236),noir=(44,34,40),sourcil=(84,58,44),iris=(96,150,200),
                  bouche=(178,104,96),veste=(126,122,120),veste2=(88,86,88),tweed=(160,156,150),manche=(134,130,128),gilet=(44,44,54),cravate=(34,62,104),pois=(90,130,170),
                  pantalon=(84,82,88),soulier=(52,40,40),papier=(246,238,210)))
    s.plat|={'peau','peau2','noir','iris','bouche','veste2','cravate','cheveux','cheveux2','sourcil','tweed','pois','gilet'}
    # oreilles décollées, bien dégagées de chaque côté
    s.ell('oreille',9,17,15,26); s.ell('oreille',33,17,39,26); s.px('peau2',(11,20),(11,21),(12,22),(37,20),(37,21),(36,22))
    s.poly('peau',(16,9),(32,9),(34,12),(34,27),(31,33),(17,33),(14,27),(14,12)); joue(s,y0=10,y1=33); s.px('peau2',(18,33),(19,33),(29,33),(30,33),(15,28),(16,30))
    # cheveux : raie à droite, masse plaquée vers la gauche, tempes courtes
    s.poly('cheveux',(13,18),(13,10),(17,5),(24,3),(31,4),(35,9),(35,18),(33,18),(33,13),(29,11),(27,12),(19,12),(15,14),(15,18))
    s.px('peau2',(29,5),(29,6),(28,7),(28,8),(28,9),(28,10),(28,11))
    s.line('cheveux2',17,7,26,6); s.line('cheveux2',16,10,26,9); s.px('cheveux2',(15,12),(31,7),(32,9))
    s.poly('cheveux',(15,12),(27,12),(22,14),(17,16),(15,17))
    s.rect('sourcil',17,17,21,17); s.rect('sourcil',27,17,31,17); s.px('sourcil',(18,16),(19,16),(29,16),(30,16))
    s.rect('noir',18,19,20,19); s.rect('noir',28,19,30,19); s.px('blanc',(18,20),(20,20),(28,20),(30,20)); s.px('iris',(19,20),(29,20))
    s.px('peau2',(25,21),(25,22),(25,23),(25,24),(23,25),(24,25),(25,25))
    # bouche fermée, droite, lèvres fines, un coin à peine relevé
    s.rect('bouche',21,28,27,28); s.px('bouche',(28,27)); s.px('peau2',(23,30),(24,30),(25,30))
    s.rect('peau',19,33,29,38); s.rect('peau2',19,34,29,34); s.px('peau2',(29,35),(29,36))
    s.rect('pantalon',16,65,22,80); s.rect('pantalon',26,65,32,80); s.rect('soulier',15,81,22,83); s.rect('soulier',26,81,33,83)
    s.poly('veste',(17,39),(31,39),(35,42),(35,65),(13,65),(13,41))
    s.poly('gilet',(21,40),(27,40),(26,58),(22,58)); s.rect('blanc',19,36,29,38); s.poly('blanc',(18,37),(30,37),(24,48)); s.px('veste2',(21,39),(22,40),(27,39),(26,40)); s.rect('cravate',23,38,25,40); s.poly('cravate',(23,41),(25,41),(26,48),(24,51),(22,48)); s.px('pois',(24,43),(23,46),(25,46),(24,49))
    s.line('veste2',18,40,22,58); s.line('veste2',30,40,26,58); s.line('veste2',24,59,24,65)
    s.poly('manche',(14,39),(10,41),(8,46),(8,61),(12,61),(13,47)); s.rect('peau',8,62,12,65)
    s.poly('manche',(34,39),(38,41),(40,46),(40,61),(36,61),(35,47)); s.rect('peau',36,62,40,65)
    s.px('tweed',(15,44),(17,49),(15,54),(18,58),(16,62),(31,45),(33,50),(30,55),(32,60),(29,63),(10,48),(11,54),(9,58),(38,47),(37,53),(39,57))
    s.rect('papier',41,60,43,76); s.px('papier',(44,77),(45,78),(44,59),(45,58)); s.px('noir',(42,62),(42,65),(42,67),(42,70),(42,73))
    return s
# ---- lot 3 : outils communs aux humains (épaules en pente, visage ombré à la main) ----
BASE=dict(peau=(240,204,180),peau2=(210,164,140),blanc=(246,243,236),noir=(44,34,40),iris=(96,70,50),bouche=(178,104,96))
PLAT={'peau','peau2','noir','iris','bouche','blanc'}
def humain(**pal):
    d=dict(BASE); d.update(pal); s=Sprite(d); s.plat|=PLAT; return s
def yeux(s,y=19): s.rect('noir',18,y,20,y); s.rect('noir',28,y,30,y); s.px('blanc',(18,y+1),(20,y+1),(28,y+1),(30,y+1)); s.px('iris',(19,y+1),(29,y+1))
def nez(s,y=21): s.px('peau2',(25,y),(25,y+1),(25,y+2),(24,y+3),(25,y+3))
def torse(s,v,m,bas=65,main='peau'):
    s.poly(v,(17,39),(31,39),(35,42),(35,bas),(13,bas),(13,42)); s.poly(v,(18,34),(30,34),(33,40),(15,40))   # le col remonte : jamais de cou en rectangle
    s.poly(m,(14,39),(10,41),(8,46),(8,61),(12,61),(13,47)); s.rect(main,8,62,12,65)
    s.poly(m,(34,39),(38,41),(40,46),(40,61),(36,61),(35,47)); s.rect(main,36,62,40,65)
def jambes(s,p,so,y=65): s.rect(p,16,y,22,80); s.rect(p,26,y,32,80); s.rect(so,15,81,22,83); s.rect(so,26,81,33,83)
def curie():
    # Marie Curie, d'après sa photo des années 1920 (Wikimedia Commons, Marie_Curie_c._1920s.jpg) : cheveux gris frisottants
    # tirés en arrière, front haut, visage long et creusé, regard las, bouche mince tombante, veste sombre sur un chemisier à damier.
    s=humain(peau=(236,206,188),peau2=(204,170,152),iris=(96,104,112),bouche=(170,112,106),cheveux=(190,186,180),cheveux2=(148,144,140),robe=(52,50,60),robe2=(34,32,42),manche=(60,58,70),fiole=(206,232,240),radium=(150,242,170))
    s.plat|={'cheveux2','robe2','radium','fiole','cheveux'}
    s.rect('noir',17,82,22,84); s.rect('noir',26,82,31,84)
    s.poly('robe',(13,56),(35,56),(39,82),(9,82))
    for xb,xt in ((14,16),(20,21),(28,27),(34,32)): s.poly('robe2',(xb-1,82),(xb+1,82),(xt,62))
    s.rect('peau2',20,31,28,37); torse(s,'robe','manche',bas=58)
    s.poly('blanc',(20,35),(28,35),(24,51)); s.px('noir',(22,35),(24,35),(26,35),(21,36),(23,36),(25,36),(27,36),(22,37),(24,37),(26,37),(22,38),(24,38),(26,38),(21,39),(23,39),(25,39),(27,39),(21,40),(23,40),(25,40),(27,40),(22,41),(24,41),(26,41),(23,42),(25,42),(22,43),(24,43),(26,43),(23,44),(25,44),(24,45),(23,46),(25,46),(24,47),(24,49))
    s.line('robe2',19,34,24,52); s.line('robe2',29,34,24,52)
    s.rect('fiole',37,55,39,61); s.rect('radium',37,58,39,61); s.px('radium',(38,53),(36,56),(40,56))
    for b in ((13,5,35,22),(11,10,17,22),(31,10,37,22),(26,3,34,10)): s.ell('cheveux',*b)
    s.px('cheveux',(11,24),(12,25),(36,24),(37,23),(10,16),(38,15),(14,4),(22,3))
    s.ell('peau',16,9,32,30); s.poly('peau',(16,22),(32,22),(29,29),(26,32),(22,32),(19,29)); joue(s,y0=10,y1=32)
    s.poly('cheveux',(15,17),(15,10),(24,6),(33,10),(33,17),(30,12),(24,10),(18,12))
    s.px('cheveux2',(24,7),(24,8),(24,9),(17,8),(20,6),(28,6),(31,8),(13,13),(35,13),(12,18),(36,18),(29,5),(31,6),(14,20),(34,20))
    # pas de sourcils : des orbites creusées, dans l'ombre, et des paupières lourdes
    s.rect('peau2',17,18,21,19); s.rect('peau2',27,18,31,19); s.px('peau2',(22,19),(26,19),(17,20),(21,20),(27,20),(31,20))
    s.rect('noir',18,20,20,20); s.rect('noir',28,20,30,20); s.px('iris',(19,21),(29,21)); s.px('blanc',(18,21),(20,21),(28,21),(30,21))
    s.px('peau2',(17,22),(18,22),(19,22),(20,22),(21,22),(27,22),(28,22),(29,22),(30,22),(31,22),(18,27),(30,27))
    s.px('peau2',(25,22),(25,23),(25,24),(25,25),(24,26),(25,26)); s.rect('bouche',22,28,26,28); s.px('peau2',(23,30),(24,30),(25,30))
    return s
def einstein():
    # Einstein, d'après sa photo de 1947 (Wikimedia Commons, Albert_Einstein_Head.jpg) : grand front ridé, cheveux blancs qui
    # partent en arrière et s'ébouriffent sur les côtés, sourcils sombres tombants, grosse moustache grise, veste de laine grise à col.
    s=humain(peau=(232,198,176),peau2=(198,160,140),cheveux=(240,238,232),cheveux2=(196,194,192),moustache=(128,124,122),sourcil=(92,86,84),pull=(134,132,130),pull2=(96,94,94),tweed=(166,164,160),manche=(142,140,138),pantalon=(78,76,80),soulier=(60,48,44))
    s.plat|={'cheveux2','pull2','moustache','sourcil','tweed'}
    jambes(s,'pantalon','soulier'); s.rect('peau',20,33,28,39); torse(s,'pull','manche')
    s.poly('pull2',(17,35),(22,34),(24,42),(26,34),(31,35),(30,43),(24,50),(18,43)); s.poly('peau',(22,34),(26,34),(24,38)); s.px('peau2',(22,34),(23,34),(24,34),(25,34),(26,34),(23,35),(24,35),(25,35)); s.line('pull2',24,50,24,65); s.px('noir',(23,54),(23,60))
    s.px('tweed',(15,46),(17,52),(15,58),(18,62),(31,47),(33,53),(30,58),(32,62),(10,48),(11,55),(38,49),(37,56))
    for b in ((6,9,18,27),(30,9,42,27),(9,3,19,14),(29,3,39,14),(14,1,34,12),(4,15,11,24),(37,15,44,24)): s.ell('cheveux',*b)
    s.px('cheveux',(5,12),(4,19),(43,12),(44,20),(12,2),(36,2),(8,27),(40,27),(20,0),(28,0))
    s.px('cheveux2',(9,12),(12,7),(17,4),(31,4),(36,7),(39,12),(7,19),(41,19),(10,24),(38,24),(24,3),(21,5),(27,5),(13,16),(35,16),(11,20),(37,20))
    s.ell('peau',15,7,33,33); joue(s,y0=8,y1=33)
    s.px('cheveux',(16,10),(17,9),(31,9),(32,10),(15,13),(33,13))
    s.px('peau2',(19,10),(20,10),(21,10),(22,10),(23,10),(25,11),(26,11),(27,11),(28,11),(29,11),(20,13),(21,13),(22,13),(23,13),(24,13),(25,13),(26,13),(27,13),(22,15),(23,15),(24,15),(25,15),(26,15))
    s.px('sourcil',(17,19),(18,18),(19,17),(20,17),(21,17),(22,17),(26,17),(27,17),(28,17),(29,17),(30,18),(31,19))
    s.rect('peau2',18,19,20,19); s.rect('peau2',28,19,30,19); yeux(s,20); s.px('peau2',(17,22),(18,23),(19,23),(20,23),(28,23),(29,23),(30,23),(31,22))
    s.px('peau2',(25,21),(25,22),(25,23),(25,24),(23,25),(24,25),(25,25),(26,25),(22,24),(27,24))
    s.rect('moustache',19,26,29,28); s.px('moustache',(18,27),(30,27),(18,28),(30,28),(17,29),(31,29),(18,29),(30,29)); s.px('peau',(24,26)); s.px('bouche',(23,29),(24,29),(25,29))
    return s
def galilee():
    # Galilée, d'après le portrait de Sustermans, 1636 (Wikimedia Commons) : front dégarni, cheveux gris-bruns courts, teint
    # rougeaud, barbe grise carrée et moustache, robe noire, grand col blanc à plat, la lunette à la main.
    s=humain(peau=(230,184,158),peau2=(196,140,116),cheveux=(150,138,128),barbe=(214,210,204),barbe2=(168,162,156),robe=(42,40,46),robe2=(26,24,30),manche=(50,48,56),laiton=(214,164,70),laiton2=(140,96,40),verre=(170,220,240)); s.plat|={'robe2','barbe2','laiton2','cheveux','verre'}
    s.rect('noir',16,80,22,83); s.rect('noir',26,80,32,83)
    # corps large, épaules hautes : la tête s'enfonce dedans
    s.poly('robe',(11,56),(37,56),(39,80),(9,80)); s.poly('robe',(15,33),(33,33),(38,35),(37,58),(11,58),(10,35))
    s.poly('manche',(11,34),(7,35),(5,39),(6,61),(10,61),(11,45)); s.rect('blanc',6,60,10,61); s.rect('peau',6,62,10,65)
    s.poly('manche',(37,34),(41,35),(43,39),(42,61),(38,61),(37,45)); s.rect('blanc',38,60,42,61)
    s.line('robe2',24,46,24,80); s.px('robe2',(16,70),(15,78),(32,70),(33,78))
    # la lunette : tube de laiton en deux tirages, tenu en travers du corps, bien lisible sur le noir
    s.line('laiton',41,65,34,57,5); s.line('laiton',34,57,26,48,3); s.px('laiton2',(37,61),(38,60),(36,62),(33,56),(34,55),(32,57),(29,52),(30,51)); s.px('verre',(25,47),(26,46),(25,46)); s.px('laiton2',(42,66),(43,65),(41,67))
    s.rect('peau',38,62,42,65)
    s.poly('blanc',(8,37),(14,33),(34,33),(40,37),(35,42),(24,39),(13,42))
    # tête plus petite ; crâne haut, bombé et dégarni, cheveux gris-bruns en touffes sur les tempes et à l'arrière
    s.ell('cheveux',13,12,19,25); s.ell('cheveux',29,12,35,25)
    s.ell('peau',16,6,32,24); s.ell('peau',17,12,31,29); joue(s,y0=7,y1=29); s.px('blanc',(20,9),(21,9),(20,10)); s.px('cheveux',(16,14),(16,15),(17,16),(32,14),(32,15),(31,16))
    s.px('peau2',(21,12),(22,12),(23,12),(25,13),(26,13),(27,13))
    s.rect('peau2',18,17,22,18); s.rect('peau2',26,17,30,18)
    s.rect('noir',19,19,21,19); s.rect('noir',27,19,29,19); s.px('blanc',(19,20),(21,20),(27,20),(29,20)); s.px('iris',(20,20),(28,20))
    s.px('peau2',(24,20),(24,21),(24,22),(23,23),(24,23),(25,23))
    s.poly('barbe',(17,22),(20,25),(24,24),(28,25),(31,22),(32,30),(29,37),(24,40),(19,37),(16,30)); s.px('barbe2',(23,24),(22,24),(22,25),(21,25),(21,26),(20,26),(20,27),(19,27),(19,28),(25,24),(26,24),(26,25),(27,25),(27,26),(28,26),(28,27),(29,27),(29,28)); s.px('peau2',(24,24)); s.px('bouche',(22,27),(23,27),(24,27),(25,27),(26,27))
    s.px('barbe2',(19,31),(21,34),(24,36),(27,34),(29,31),(18,28),(30,28))
    return s
def darwin():
    # Darwin âgé, d'après la photo fournie par Victor : chapeau sombre à large bord, cheveux blancs sur les tempes, sourcils
    # blancs broussailleux, yeux enfoncés dans l'ombre du bord, nez large, longue barbe blanche, manteau sombre boutonné haut.
    s=humain(peau=(226,196,178),peau2=(186,152,136),barbe=(240,238,232),barbe2=(198,196,192),sourcil=(198,196,194),chapeau=(52,46,52),chapeau2=(30,26,32),manteau=(54,50,56),manteau2=(36,32,38),manche=(64,58,66),pantalon=(70,66,70),soulier=(46,38,38),bois=(122,82,52))
    s.plat|={'barbe2','manteau2','bois','chapeau2','sourcil'}
    s.rect('pantalon',16,72,22,80); s.rect('pantalon',26,72,32,80); s.rect('soulier',15,81,22,83); s.rect('soulier',26,81,33,83)
    torse(s,'manteau','manche',bas=73); s.rect('manteau',18,36,30,40); s.line('manteau2',24,48,24,73); s.px('noir',(22,54),(22,60),(22,66))
    s.rect('bois',9,60,10,84); s.rect('peau',8,61,12,64)
    # cheveux blancs qui s'échappent de sous le chapeau, en touffes sur les tempes
    s.ell('barbe',9,12,16,25); s.ell('barbe',32,12,39,25); s.px('barbe',(8,15),(8,19),(9,23),(40,15),(40,19),(39,23),(10,26),(38,26))
    s.px('barbe2',(10,15),(11,18),(10,21),(12,23),(38,15),(37,18),(38,21),(36,23),(13,14),(35,14))
    s.ell('peau',15,8,33,32); joue(s,y0=9,y1=32)
    # yeux enfoncés sous des sourcils blancs broussailleux ; nez long, large du bout, sans narines
    s.rect('peau2',17,18,21,20); s.rect('peau2',27,18,31,20); s.px('blanc',(18,19),(20,19),(28,19),(30,19)); s.px('noir',(19,19),(29,19))
    s.rect('sourcil',16,16,22,17); s.rect('sourcil',26,16,32,17); s.px('sourcil',(15,17),(33,17))
    s.px('peau2',(25,20),(25,21),(25,22),(25,23),(25,24),(25,25),(26,26),(23,27),(24,27),(25,27),(26,27))
    # barbe : part des favoris, laisse les pommettes, couvre la bouche, s'arrondit et descend en pointe douce sur la poitrine
    s.poly('barbe',(12,23),(15,25),(18,28),(21,29),(27,29),(30,28),(33,25),(36,23),(37,31),(35,39),(32,45),(28,49),(24,51),(20,49),(16,45),(13,39),(11,31))
    s.px('barbe',(10,28),(38,29),(12,41),(36,42),(15,47),(33,47),(22,52),(26,52))
    s.px('peau2',(23,28),(24,28),(25,28),(26,28)); s.px('barbe2',(22,28),(21,28),(21,29),(20,29),(20,30),(19,30),(19,31),(18,31),(18,32),(17,33),(27,28),(28,28),(28,29),(29,29),(29,30),(30,30),(30,31),(31,31),(31,32),(32,33),(16,36),(20,39),(24,37),(28,39),(32,35),(22,45),(26,45),(24,48),(14,30),(34,30))
    # chapeau : calotte ronde, ruban, large bord posé haut sur le front
    s.ell('chapeau',14,-3,34,14); s.rect('chapeau2',15,7,33,8); s.ell('chapeau',6,8,42,13); s.px('chapeau2',(8,12),(40,12))
    return s
def lovelace():
    # Ada Lovelace, d'après le daguerréotype de Claudet, 1843 (Wikimedia Commons) : cheveux sombres lisses à raie au milieu,
    # grappes de boucles et de fleurs sur les oreilles, visage long, nez long, robe sombre et fichu de dentelle claire en V.
    s=humain(peau=(240,214,200),peau2=(208,176,162),iris=(84,76,80),cheveux=(46,36,38),cheveux2=(88,70,66),robe=(50,56,82),robe2=(32,36,56),manche=(58,64,92),dentelle=(232,226,210),dentelle2=(190,182,164),fleur=(244,240,230),carte=(242,232,204))
    s.plat|={'cheveux','cheveux2','robe2','fleur','dentelle2'}
    s.poly('robe',(17,56),(31,56),(41,82),(7,82)); s.ell('robe',7,78,41,85)
    for xb,xt in ((11,17),(18,20),(24,24),(30,28),(37,31)): s.poly('robe2',(xb-1,84),(xb+1,84),(xt,60))
    s.rect('peau',19,34,29,38); torse(s,'robe','manche',bas=58)
    s.poly('dentelle',(15,40),(18,34),(24,46),(30,34),(33,40),(30,50),(24,60),(18,50)); s.poly('peau',(20,35),(28,35),(24,42))
    s.px('dentelle2',(17,42),(19,46),(21,50),(23,54),(25,54),(27,50),(29,46),(31,42),(24,57),(18,44),(30,44))
    s.rect('carte',34,57,43,63); s.px('noir',(36,59),(38,59),(41,59),(37,61),(39,61),(41,61)); s.rect('peau',36,60,39,63)
    s.ell('cheveux',14,6,34,26); s.ell('cheveux',9,16,17,32); s.ell('cheveux',31,16,39,32); s.ell('cheveux',26,3,33,9)
    s.px('cheveux2',(10,22),(11,27),(13,30),(37,22),(38,27),(35,30),(12,19),(36,19))
    s.px('fleur',(11,20),(13,23),(10,25),(12,27),(37,20),(35,23),(38,25),(36,27),(14,19),(34,19))
    s.ell('peau',16,9,32,33); s.poly('peau',(16,22),(32,22),(29,34),(26,36),(22,36),(19,34)); joue(s,y0=10,y1=36)
    s.poly('cheveux',(15,20),(15,11),(24,7),(33,11),(33,20),(30,13),(24,10),(18,13)); s.px('peau2',(24,8),(24,9)); s.px('cheveux2',(19,9),(29,9),(17,12),(31,12))
    s.rect('peau2',17,18,21,19); s.rect('peau2',27,18,31,19); yeux(s,20)
    s.px('peau2',(25,22),(25,23),(25,24),(25,25),(25,26),(24,27),(25,27)); s.px('bouche',(23,30),(24,30),(25,30)); s.px('peau2',(24,32))
    return s
def hypatie():
    # Hypatie : cheveux sombres relevés sous un bandeau, tunique claire, manteau bleu drapé sur une épaule, un astrolabe.
    s=humain(peau=(214,160,118),peau2=(176,122,88),bouche=(170,62,54),fard=(204,128,100),bras=(218,164,122),cheveux=(48,36,34),cheveux2=(84,64,56),or_=(226,178,60),tunique=(240,234,220),tunique2=(198,190,170),bleu=(62,112,172),bleu2=(40,80,134),laiton=(206,156,64),laiton2=(150,104,40))
    s.plat|={'cheveux','cheveux2','or_','tunique2','bleu2','laiton2','fard'}
    s.rect('peau',16,81,22,83); s.rect('peau',26,81,32,83); s.rect('or_',16,82,22,82); s.rect('or_',26,82,32,82)
    s.rect('peau',19,33,29,38)
    s.poly('tunique',(18,39),(30,39),(33,42),(35,80),(13,80),(15,42)); s.poly('tunique',(18,34),(30,34),(33,40),(15,40)); s.poly('peau',(21,34),(27,34),(24,38)); s.line('tunique2',16,56,14,80); s.line('tunique2',20,58,19,80); s.rect('or_',15,54,24,55)
    s.poly('bleu',(27,34),(30,34),(33,42),(34,60),(32,80),(22,80),(17,64),(23,52)); s.line('bleu2',31,44,24,58); s.line('bleu2',32,52,26,80); s.line('bleu2',30,60,29,80)
    s.poly('bras',(16,39),(13,41),(11,45),(11,61),(14,61),(15,47)); s.poly('bleu',(32,39),(35,41),(37,45),(37,56),(34,56),(33,47)); s.rect('bras',34,57,37,64)
    s.ell('laiton',3,55,13,65); s.ell('tunique',6,58,10,62); s.px('laiton2',(8,56),(4,60),(12,60),(8,64),(8,60),(7,59),(9,61)); s.ell('laiton',7,52,9,54); s.rect('bras',11,60,14,64)
    s.ell('cheveux',12,4,36,27); s.ell('cheveux',26,0,35,9); s.px('cheveux2',(29,2),(32,4),(30,6),(13,14),(35,14),(14,20),(34,20))
    s.ell('peau',16,9,32,30); s.poly('peau',(16,21),(32,21),(29,31),(26,35),(22,35),(19,31)); joue(s,y0=10,y1=35)
    s.poly('cheveux',(14,19),(14,10),(24,6),(34,10),(34,19),(31,13),(24,11),(17,13)); s.rect('or_',14,10,34,10); s.px('cheveux',(15,20),(15,21),(33,20),(33,21))
    s.rect('peau2',17,17,21,18); s.rect('peau2',27,17,31,18); yeux(s)
    # maquillage : yeux cernés de khôl étiré vers les tempes, lèvres et pommettes rougies à l'ocre
    s.px('noir',(17,19),(21,19),(16,18),(27,19),(31,19),(32,18),(18,21),(19,21),(20,21),(28,21),(29,21),(30,21)); nez(s)
    s.rect('bouche',22,29,26,29); s.px('bouche',(23,30),(24,30),(25,30)); s.px('fard',(17,23),(18,23),(30,23),(31,23)); s.px('peau2',(18,26),(19,27),(19,28),(30,26),(29,27),(29,28),(24,33))
    return s
# ---- lot 4 : d'après portraits (Wikimedia Commons). Règles : cou caché et dans l'ombre, orbites ombrées plutôt que sourcils,
# moustaches tombantes coupées par le nez, pas de narines, accessoire clair sur vêtement sombre.
def orbites(s,y=17,l=2): s.rect('peau2',17,y,21,y+l-1); s.rect('peau2',27,y,31,y+l-1)
def menton(s,y0=21,y1=33,x0=16,x1=32): s.poly('peau',(x0,y0),(x1,y0),(x1-3,y1-3),(x1-6,y1),(x0+6,y1),(x0+3,y1-3))
def tesla():
    # Tesla vers 1890 (Tesla_circa_1890.jpeg) : cheveux sombres ondulés à raie au milieu, visage étroit, oreilles dégagées,
    # fine moustache tombante, haut col blanc, veston sombre boutonné haut ; une ampoule allumée à la main.
    s=humain(peau=(238,206,184),peau2=(204,166,146),cheveux=(42,36,38),cheveux2=(84,72,70),moustache=(50,42,42),veste=(58,58,68),veste2=(36,36,46),manche=(66,66,78),pantalon=(50,50,60),soulier=(40,34,36),ampoule=(255,240,150),laiton=(190,150,70))
    s.plat|={'cheveux','cheveux2','moustache','veste2','ampoule','laiton'}
    jambes(s,'pantalon','soulier'); s.rect('peau2',20,31,28,37); torse(s,'veste','manche')
    s.poly('blanc',(19,33),(29,33),(28,37),(24,39),(20,37)); s.line('veste2',19,38,23,52); s.line('veste2',29,38,25,52); s.line('veste2',24,52,24,65); s.px('noir',(22,55),(22,60))
    s.ell('ampoule',35,53,41,60); s.px('blanc',(37,55),(37,56)); s.rect('laiton',37,60,39,62)
    s.poly('peau',(13,18),(15,18),(15,22),(14,22),(13,20)); s.poly('peau',(35,18),(33,18),(33,22),(34,22),(35,20))
    s.ell('cheveux',14,5,34,20)
    s.ell('peau',16,9,32,30); menton(s); joue(s,y0=10,y1=33)
    s.poly('cheveux',(15,17),(15,10),(24,7),(33,10),(33,17),(31,12),(24,10),(17,12)); s.px('peau2',(24,8),(24,9)); s.px('cheveux2',(18,8),(21,7),(27,7),(30,8),(16,12),(32,12),(19,10),(29,10))
    orbites(s); yeux(s,19); nez(s,21); s.px('peau2',(18,26),(30,26))
    s.px('moustache',(23,26),(22,26),(21,27),(25,26),(26,26),(27,27)); s.px('peau2',(24,26)); s.px('bouche',(23,28),(24,28),(25,28))
    return s
def nightingale():
    # Florence Nightingale (photo H. Hering, NPG x82368) : cheveux sombres lisses à raie au milieu, coiffe de dentelle blanche
    # qui encadre le visage, bouche droite et sérieuse, robe sombre à grand col de dentelle ; la lampe à la main.
    s=humain(peau=(240,212,196),peau2=(206,172,156),iris=(90,96,104),cheveux=(60,46,42),coiffe=(246,242,232),coiffe2=(204,198,186),robe=(64,62,72),robe2=(40,38,48),manche=(72,70,82),laiton=(214,164,70),flamme=(255,222,120))
    s.plat|={'cheveux','coiffe2','robe2','laiton','flamme'}
    s.rect('noir',17,82,22,84); s.rect('noir',26,82,31,84)
    s.poly('robe',(13,56),(35,56),(40,82),(8,82))
    for xb,xt in ((13,16),(20,21),(28,27),(35,32)): s.poly('robe2',(xb-1,82),(xb+1,82),(xt,62))
    s.rect('peau2',20,32,28,37); torse(s,'robe','manche',bas=58); s.line('robe2',24,42,24,56); s.px('coiffe',(24,46),(24,50),(24,54))
    s.px('laiton',(38,66),(37,67),(39,67)); s.rect('laiton',36,68,40,69); s.ell('flamme',35,70,41,77); s.px('blanc',(38,72),(38,73)); s.rect('laiton',36,77,40,78)
    s.ell('coiffe',10,6,38,30); s.rect('coiffe',11,20,15,33); s.rect('coiffe',33,20,37,33)
    s.px('coiffe',(9,14),(9,20),(39,14),(39,20),(12,7),(36,7),(18,5),(30,5),(24,4),(10,26),(38,26))
    s.px('coiffe2',(12,12),(11,18),(12,24),(13,29),(36,12),(37,18),(36,24),(35,29),(16,8),(32,8),(22,6),(26,6))
    s.ell('cheveux',14,8,34,24)
    s.ell('peau',16,10,32,31); menton(s,21,34); joue(s,y0=11,y1=34)
    s.poly('cheveux',(15,19),(15,11),(24,8),(33,11),(33,19),(30,13),(24,11),(18,13)); s.px('peau2',(24,9),(24,10))
    s.poly('coiffe',(14,39),(19,34),(24,39),(29,34),(34,39),(31,44),(24,42),(17,44)); s.px('coiffe2',(17,40),(20,38),(28,38),(31,40),(19,42),(29,42)); s.px('robe2',(23,34),(25,34),(24,35),(24,36),(24,37))
    orbites(s,18); yeux(s,20); nez(s,22); s.rect('bouche',22,29,26,29); s.px('peau2',(23,31),(24,31),(25,31))
    return s
def chatelet():
    # Émilie du Châtelet (portrait par Maurice Quentin de La Tour) : cheveux poudrés relevés, visage rond aux joues roses,
    # léger sourire, ruban bleu au cou, robe d'or bordée de fourrure, nœud bleu, manchettes de dentelle ; un compas à la main.
    s=humain(peau=(246,218,204),peau2=(214,178,164),iris=(80,70,66),bouche=(200,104,104),cheveux=(204,202,206),cheveux2=(160,158,166),robe=(216,162,62),robe2=(170,118,40),fourrure=(112,76,52),bleu=(62,112,184),bleu2=(38,78,140),dentelle=(242,238,228),fard=(238,160,150),compas=(54,54,72))
    s.plat|={'cheveux2','robe2','bleu2','fard','compas','fourrure'}
    s.poly('robe',(16,56),(32,56),(43,82),(5,82)); s.ell('robe',5,78,43,85)
    for xb,xt in ((9,17),(17,20),(24,24),(31,28),(39,31)): s.poly('robe2',(xb-1,84),(xb+1,84),(xt,60))
    s.rect('peau2',20,29,28,32); s.rect('peau',20,33,28,35); s.poly('peau',(20,35),(28,35),(37,41),(37,50),(11,50),(11,41))
    s.rect('peau',9,54,12,62); s.rect('peau',36,54,39,62)
    s.poly('robe',(13,40),(16,40),(18,46),(21,49),(24,50),(27,49),(30,46),(32,40),(35,40),(31,57),(24,60),(17,57))
    s.px('dentelle',(16,41),(17,44),(18,46),(19,48),(21,49),(22,50),(24,50),(26,50),(27,49),(29,48),(30,46),(31,44),(32,41)); s.px('peau2',(24,45),(24,46),(24,47))
    s.line('fourrure',13,41,16,56,2); s.line('fourrure',35,41,32,56,2)
    s.poly('bleu',(19,51),(24,54),(29,51),(29,58),(24,55),(19,58)); s.px('bleu2',(24,54),(24,55),(21,54),(27,54))
    s.ell('robe',6,40,14,52); s.ell('robe',34,40,42,52); s.ell('dentelle',6,49,15,56); s.ell('dentelle',33,49,42,56)
    s.rect('peau',36,59,39,62); s.rect('compas',37,63,38,65); s.line('compas',37,65,32,78); s.line('compas',38,65,39,78); s.px('blanc',(37,63))
    s.rect('bleu',20,32,28,33); s.px('bleu2',(24,33),(23,34),(25,34))
    s.ell('cheveux',14,3,34,24); s.ell('cheveux',17,0,31,11)
    s.ell('peau',17,10,31,29); s.poly('peau',(17,21),(31,21),(30,27),(27,31),(21,31),(18,27)); joue(s,y0=11,y1=32)
    s.poly('cheveux',(15,18),(15,10),(24,7),(33,10),(33,18),(30,12),(24,10),(18,12)); s.px('cheveux2',(20,3),(24,2),(28,3),(17,7),(31,7),(22,6),(26,6),(15,13),(33,13),(20,9),(28,9))
    orbites(s,17,1); yeux(s,19); nez(s,21); s.px('bouche',(22,27),(23,28),(24,28),(25,28),(26,27)); s.px('fard',(18,24),(19,24),(19,25),(29,24),(30,24),(29,25))
    return s
def pasteur():
    # Pasteur (photo de l'atelier Nadar, Louis_Pasteur.jpg) : cheveux gris courts rejetés en arrière, visage carré, regard
    # sévère sous l'arcade, barbe grise taillée, col blanc et nœud noir, redingote sombre ; un ballon à col de cygne.
    s=humain(peau=(234,200,180),peau2=(198,158,138),iris=(96,100,108),cheveux=(192,190,188),cheveux2=(148,146,146),barbe=(198,196,194),barbe2=(146,144,142),veste=(52,50,58),veste2=(32,30,38),manche=(60,58,68),pantalon=(60,58,64),soulier=(40,34,36),verre=(216,234,242),liquide=(204,150,86))
    s.plat|={'cheveux','cheveux2','barbe2','veste2','verre','liquide'}
    jambes(s,'pantalon','soulier'); s.rect('peau2',20,32,28,37); torse(s,'veste','manche')
    s.poly('blanc',(19,34),(29,34),(27,40),(21,40)); s.poly('noir',(19,39),(24,41),(29,39),(29,44),(24,42),(19,44)); s.line('veste2',18,44,23,56); s.line('veste2',30,44,25,56); s.line('veste2',24,56,24,65)
    s.px('verre',(39,52),(39,51),(39,50),(40,49),(41,49),(42,50),(43,51),(44,52),(45,52)); s.ell('verre',35,53,43,62); s.rect('liquide',36,58,42,60); s.px('liquide',(37,61),(38,61),(39,61),(40,61),(41,61)); s.px('blanc',(37,55))
    s.ell('peau',12,18,15,24); s.ell('peau',33,18,36,24)
    s.poly('peau',(17,5),(31,5),(34,10),(34,27),(31,32),(17,32),(14,27),(14,10)); joue(s,y0=8,y1=32)
    s.poly('cheveux',(13,19),(13,10),(15,6),(18,4),(22,3),(27,2),(32,3),(35,6),(36,10),(35,19),(33,13),(31,8),(26,6),(20,7),(17,8),(15,12)); s.px('peau2',(18,5),(18,6),(19,6),(19,7)); s.line('cheveux2',21,5,27,3); s.line('cheveux2',25,5,31,5); s.line('cheveux2',31,6,34,9); s.px('cheveux2',(15,9),(14,13),(34,14),(35,16))
    s.rect('peau2',16,16,22,18); s.rect('peau2',26,16,32,18); yeux(s,19); nez(s,21)
    s.poly('barbe',(14,23),(17,27),(21,28),(27,28),(31,27),(34,23),(34,31),(30,36),(24,38),(18,36),(14,31))
    s.rect('barbe2',19,26,29,27); s.px('barbe2',(18,27),(30,27),(18,28),(19,28),(20,28),(28,28),(29,28),(30,28),(18,29),(30,29),(20,33),(24,35),(28,33),(16,30),(32,30)); s.px('peau',(24,25)); s.px('peau2',(24,26)); s.px('bouche',(23,29),(24,29),(25,29))
    return s
def ramanujan():
    # Ramanujan (Srinivasa_Ramanujan_-_OPC_-_1.jpg) : visage rond et plein, grands yeux, cheveux noirs courts à raie de côté,
    # veste sombre, gilet, col clair et cravate ; son ardoise couverte de formules.
    s=humain(peau=(178,126,92),peau2=(140,94,66),bouche=(132,72,62),cheveux=(38,32,34),cheveux2=(74,64,64),veste=(62,58,66),veste2=(38,34,42),manche=(70,66,74),gilet=(48,46,54),cravate=(40,40,52),pantalon=(56,52,60),soulier=(40,34,36),ardoise=(52,64,60),bois=(150,104,62))
    s.plat|={'cheveux','cheveux2','veste2','gilet','cravate','bois','ardoise'}
    jambes(s,'pantalon','soulier'); s.rect('peau2',20,32,28,37); torse(s,'veste','manche')
    s.poly('gilet',(21,40),(27,40),(26,58),(22,58)); s.poly('blanc',(20,34),(28,34),(24,46)); s.poly('cravate',(23,37),(25,37),(26,45),(24,48),(22,45))
    s.line('veste2',19,38,22,58); s.line('veste2',29,38,26,58); s.line('veste2',24,59,24,65); s.px('blanc',(24,51),(24,55))
    s.rect('bois',2,64,14,80); s.rect('ardoise',3,66,13,79); s.px('blanc',*[(x,y+13) for x,y in ((4,55),(5,55),(7,55),(8,55),(9,55),(4,57),(5,58),(6,57),(8,57),(9,58),(10,57),(4,60),(5,60),(7,60),(8,61),(9,60),(11,60),(4,63),(5,63),(6,63),(8,63),(9,63))])
    s.rect('peau',8,62,12,66); s.px('peau2',(8,66),(10,66),(12,66))
    s.ell('peau',11,18,14,24); s.ell('peau',34,18,37,24)
    s.ell('peau',14,9,34,33); joue(s,y0=10,y1=33)
    s.poly('cheveux',(13,19),(13,10),(18,5),(30,5),(35,10),(35,19),(33,13),(22,11),(18,13),(15,19)); s.px('peau2',(20,6),(20,7),(21,8),(21,9),(21,10)); s.px('cheveux2',(24,7),(27,7),(30,8),(32,11),(16,9))
    orbites(s,17); s.rect('noir',17,19,21,19); s.rect('noir',27,19,31,19); s.rect('blanc',17,20,21,20); s.rect('blanc',27,20,31,20); s.px('noir',(19,20),(29,20)); s.px('iris',(20,20),(30,20))
    nez(s,22); s.rect('bouche',22,28,26,28); s.px('bouche',(23,29),(24,29),(25,29)); s.px('peau2',(24,31))
    return s
