# Génère les SVG de coupe à partir des données réelles relevées le 8/12/2026
BLOCS = {  # étages réels (Helora - Business Units), sans NA/TOUS
 'A':'S-3 S-2 S-1 N00 N01 N02 N03 N04 N05 N06 N07 N08','Add':'S-2 S-1 N00 N01','AdG':'S-2 S-1 N00 N01 N02',
 'B':'S-3 S-2 S-1 N00 N01 N02 N03 N04 N05 N06 N07 N08','C':'S-1 N00 N01 N02 N03','CH':'S-1 N00 N01 N02 N03',
 'CR':'S-1 N00 N01 N02','CU':'S-2 S-1 N00 N01','D':'S-2 S-1 N00 N01 N02 N03 N04','E':'S-1 N00 N01 N02 N03 N04',
 'EBT':'S-3 S-2 S-1 N00 N01','EC':'S-2 S-1 N00 N01','EG':'S-1 N00','F':'S-3 S-2 S-1 N00',
 'G':'S-3 S-2 S-1 N00 N01 N02 N03 N04 N05 N06','H':'S-3 S-2 S-1 N00 N01 N02 N03','M':'S-3',
 'N':'S-2 S-1 N00 N01 N02 N03 N04','P':'S-1','S':'N00','T':'S-3 S-2 S-1 N00 N01','V':'S-1 N00 N01','ZL':'S-2'}
# défauts (Nok + Disparu) par étage, Helora - Extincteurs
DEF = {
 'A':{'N00':4,'N01':3,'N02':1,'N03':2,'N04':2,'N07':2,'N08':2,'S-1':2,'S-2':2,'S-3':15},
 'B':{'N00':3,'N03':1,'N04':2,'N05':3,'N08':2,'S-1':6,'S-2':4},
 'C':{'N00':4,'N01':2,'N03':2,'S-1':12},'CH':{'N00':4,'N01':3,'N02':1,'N03':3},
 'D':{'N00':1,'N01':3,'N02':3,'N03':3,'S-1':5,'S-2':3},'E':{'N00':1,'N03':5,'S-1':3},
 'AdG':{'N00':2,'N01':2,'S-1':3,'S-2':2},'CR':{'N01':2,'N02':2,'S-1':1},'CU':{'N00':2,'N01':2,'S-1':6,'S-2':6},
 'EBT':{'N00':5,'N01':1,'S-1':5,'S-2':5},'EC':{'N00':10,'S-1':2}}
def rang(e): return -int(e[2:]) if e.startswith('S-') else int(e[1:])
assert sum(sum(d.values()) for d in DEF.values())==172, sum(sum(d.values()) for d in DEF.values())

def silhouette(W=700, H=150, sel='A', danger='#B3261E', trait='#4A6166', sol='#0F2A2F', chaud='#B8610F', label='#4A6166'):
    blocs=list(BLOCS); n=len(blocs); cw=W/n; lh=8; base=H-30-3*lh
    o=[]; d_=[]; lb=[]
    for i,b in enumerate(blocs):
        x=round(i*cw+3); w=round(cw-6)
        for e in BLOCS[b].split():
            r=rang(e); y=round(base-(r+1)*lh+1)+(3 if r<0 else -1)
            o.append(f'M{x} {y}h{w}v{lh-2}h-{w}z')
            d=DEF.get(b,{}).get(e,0)
            if d: d_.append(f'M{x} {y}h{round(w*min(d,6)/6)}v{lh-2}h-{round(w*min(d,6)/6)}z')
        lb.append(f'<text x="{x+w//2}" y="{H-8}">{b}</text>')
        if b==sel: sx=(x,w)
    x,w=sx
    return (f'<svg width="100%" viewBox="0 0 {W} {H}" role="img" aria-label="Coupe schématique de Jolimont : 23 blocs, extincteurs en défaut par étage" style="display:block">'
            f'<path d="{"".join(o)}" fill="none" stroke="{trait}" stroke-width="0.8"/>'
            f'<path d="{"".join(d_)}" fill="{danger}"/>'
            f'<path d="M0 {base}h{W}" stroke="{sol}" stroke-width="1.5"/>'
            f'<path d="M{x-2} {H-22}h{w+4}M{x-2} {H-25}v6M{x+w+2} {H-25}v6" stroke="{chaud}" stroke-width="1.5"/>'
            f'<g font-size="9" text-anchor="middle" fill="{label}" font-family="Segoe UI, system-ui, sans-serif">{"".join(lb)}</g></svg>')

if __name__=='__main__':
    s=silhouette(); print(len(s))
    open('/home/claude/norah/maquette/gen/silhouette_clair.svg','w').write(s)
