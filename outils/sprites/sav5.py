from gab import *
from sav4 import grec,xix,xx,xviii,xvii,fraise,N,G,CR
def etoiles(s): k=C(s,'or_',(240,210,90)); s.px(k,(16,46),(30,50),(20,62),(32,70),(15,72),(27,44),(22,76),(34,60),(18,54))
def rayures(s): k=C(s,'ray',(240,236,226)); [s.line(k,x,42,x,64) for x in (15,18,30,33)]
S={
 'sophiste':lambda:grec((120,40,90),'balance',ch='noir',barbe='pointe',chapeau='bandeau',cc=(226,190,90)),
 'platiste':lambda:perso(ch='brun',coif='court',barbe='courte',chapeau='casquette',cc=(190,60,50),cc2=(140,40,36),tn='pull',c1=(80,90,70),c2=(70,80,110),obj='disque',objc=(90,150,190)),
 'influenceur':lambda:perso(teint='hale',ch='blond',coif='bouffant',tn='pull',c1=(236,150,170),c2=(240,240,236),obj='fiole',objc=(120,200,90)),
 'astrologue':lambda:perso(ch='gris',coif='milong',barbe='longue',moust='tombante',chapeau='toque',cc=(40,44,100),tn='robe',c1=(40,44,100),c2=(226,190,90),obj='sphere',extra=etoiles),
 'mesmer':lambda:xviii('baton',(122,112,124),face='joufflu',menton='double',nez='fort'),
 'lyssenko':lambda:xx('fleur',ch='brun',coif='cote',face='fin',orb=2,cernes=True,nez='long',bouche='fine',tn='veste',col='haut',c1=(46,46,50),c2=(46,46,50),objc=(230,200,80)),
 'complotiste':lambda:perso(ch='brun',coif='court',lun='n',barbe='courte',chapeau='capuche',cc=(50,52,60),tn='pull',c1=(50,52,60),c2=(60,64,84),obj='carte'),
 'charlatan':lambda:perso(ch='noir',coif='cote',moust='guidon',chapeau='haut',cc=(34,32,38),cc2=(170,50,50),tn='redingote',c1=(150,50,50),col='noeud',obj='fiole',objc=(150,90,200),extra=rayures),
 'pline':lambda:perso(teint='hale',ch='brun',coif='crepu',face='carre',nez='fort',tn='toge',c1=(150,50,50),c2=CR,obj='rouleau'),
 'gall':lambda:xix('crane',ch='gris',coif='degarni',face='joufflu',nez='fort',bouche='fine',col='haut'),
 'ussher':lambda:perso(teint='rose',ch='gris',coif='court',barbe='courte',moust='tombante',face='ovale',chapeau='calotte',cc=(34,32,38),tn='robe',c1=(34,32,38),c2=(240,240,236),obj='livre'),
 'diafoirus':lambda:perso(ch='brun',coif='boucles',face='long',chapeau='haut',cc=(34,32,38),tn='robe',c1=(34,32,38),c2=(240,240,236),obj='eprouvette',objc=(190,170,90)),
 'bessler':lambda:perso(ch='chatain',coif='boucles',face='ovale',nez='long',bouche='sourire',tn='habit',c1=(70,90,70),c2=(70,90,70),obj='engrenage'),
 'raconteur':lambda:perso(ch='chatain',coif='court',moust='grosse',chapeau='beret',cc=(110,50,50),tn='veste',c1=(120,96,70),c2=(80,74,70),col='ouvert',obj='livre',objc=(60,90,130)),
 'lombroso':lambda:xix('crane',teint='vieux',ch='gris',coif='court',barbe='pointe',moust='grosse',cb=CHEVEUX['blanc'],lun='rond',face='rond'),
 'tribun':lambda:perso(teint='hale',ch='brun',coif='crepu',face='carre',chapeau='laurier',cc=(226,190,90),tn='toge',c1=(244,240,230),c2=(244,240,230),c3=(170,40,50),obj='rouleau'),
}
