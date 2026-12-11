from gab import *
CR=(236,228,206)
S=dict(
 imhotep=lambda:perso(teint='brun',coif='chauve',chapeau='calotte',cc=(40,60,110),tn='toge',c1=(244,240,228),c2=(244,240,228),obj='parchemin'),
 euclide=lambda:perso(teint='hale',ch='sel',coif='crepu',barbe='pleine',moust='tombante',tn='toge',c1=(110,130,170),c2=CR,obj='compas'),
 **{'pythagore':lambda:perso(teint='hale',ch='blanc',coif='court',barbe='longue',moust='tombante',nez='long',chapeau='foulard',cc=(236,228,206),cc2=(206,196,170),tn='toge',c1=CR,c2=CR,obj='lyre')},
 clisthene=lambda:perso(teint='hale',ch='brun',coif='crepu',barbe='courte',tn='toge',c1=(170,84,60),c2=CR,obj='tablette'),
 simonide=lambda:perso(teint='hale',ch='gris',coif='degarni',barbe='pleine',moust='tombante',rides=True,chapeau='laurier',cc=(96,150,80),tn='toge',c1=(120,150,120),c2=CR,obj='lyre'),
 **{'metrodore-scepsis':lambda:perso(teint='hale',ch='noir',coif='crepu',barbe='courte',tn='toge',c1=(200,160,80),c2=CR,obj='disque')},
 **{'aspasie':lambda:perso(teint='hale',ch='brun',coif='raie',face='ovale',nez='droit',bouche='pleine',chapeau='voile',cc=(226,214,190),levres=(176,90,84),tn='robe_f',c1=(226,214,190),c2=(226,190,90),col='decollete',obj='rouleau')},
 brahmagupta=lambda:perso(teint='brun',ch='noir',coif='chignon',barbe='pleine',moust='tombante',tn='toge',c1=(220,150,60),c2=(244,240,228),obj='ardoise'),
 **{'zhang-heng':lambda:perso(teint='asie',ch='noir',coif='chignon',barbe='pointe',moust='tombante',chapeau='toque',cc=(40,40,48),tn='hanfu',c1=(60,70,110),c2=(226,216,186),obj='sphere')},
 **{'shen-kuo':lambda:perso(teint='asie',ch='noir',coif='court',barbe='bouc',moust='tombante',chapeau='chine',cc=(36,36,44),tn='hanfu',c1=(150,50,50),c2=(236,226,196),obj='disque')},
 **{'hugues-saint-victor':lambda:perso(ch='brun',coif='tonsure',face='ovale',tn='bure',c1=(62,58,68),obj='livre')},
 **{'pierre-herigone':lambda:perso(ch='brun',coif='milong',moust='fine',barbe='bouc',tn='pourpoint',c1=(60,70,60),obj='feuille')},
 **{'platon-athenes':lambda:perso(teint='hale',ch='gris',coif='court',face='large',barbe='longue',moust='tombante',nez='fort',orb=2,chapeau='bandeau',cc=(226,214,190),tn='toge',c1=(140,60,60),c2=CR,obj='rouleau')},
)
