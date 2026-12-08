import sys
sys.path.insert(0, '/home/claude/norah/tools')
from design import PAL, PAL_SOMBRE
def lum(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def cr(a,b):
    la,lb=sorted([lum(a),lum(b)],reverse=True); return (la+0.05)/(lb+0.05)
paires=[('Encre2','Surface','texte 9-10pt'),('Encre2','Fond','texte'),('Encre','Surface','texte'),
 ('Chaud','Surface','trait cote 3:1'),('Chaud','Fond','trait'),('Picto','Surface','picto 3:1'),
 ('AccentTexte','Selection','rail actif texte'),('AccentTexte','Surface','texte'),('SurMarque','Marque','fil ariane'),
 ('Accent','Marque','focus recherche'),('Accent','Surface','focus/survol bord'),
 ('Marque','Surface','anneau focus tuile'),('Marque','Fond','anneau focus tuile ext'),('Marque','Selection','focus rail actif'),
 ('Surface','Marque','limite champ recherche'),('Encre2','Inactif','')]
for nom,P in (('CLAIR',PAL),('SOMBRE',PAL_SOMBRE)):
    print('==',nom)
    for f,b,u in paires:
        print(f"{f:12}{P[f]} sur {b:10}{P[b]} : {cr(P[f],P[b]):5.2f}  {u}")
print('Blanc sur Marque sombre', round(cr('#FFFFFF',PAL_SOMBRE['Marque']),2))
print('AccentTexte sombre comme focus sur Surface/Fond', round(cr('#5FD0CA','#15272A'),2), round(cr('#5FD0CA','#0E1B1D'),2))
print('Encre2 sombre comme bord champ sur Marque sombre', round(cr('#A3B8BA','#061F24'),2))
