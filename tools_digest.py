import re,os,glob,collections,json,sys
import yaml
class L(yaml.SafeLoader): pass
L.add_constructor('tag:yaml.org,2002:value', lambda l,n: l.construct_scalar(n))
def load(p): return yaml.load(open(p),Loader=L)
def walk(node,parent=None,depth=0):
    for ch in node.get('Children',[]) or []:
        (name,spec),=ch.items()
        yield name,spec,parent,depth
        yield from walk(spec,name,depth+1)
out=[]; nav=collections.defaultdict(set); ds=collections.Counter(); ctypes=collections.Counter(); per={}
screens={}
for p in sorted(glob.glob('src/screens/*.pa.yaml')):
    d=load(p); (sname,sspec),=d['Screens'].items(); screens[sname]=sspec
for sname,sspec in screens.items():
    rows=[]; cnt=collections.Counter(); emptysel=0
    props=sspec.get('Properties',{}) or {}
    for k,v in props.items(): rows.append(f'  [screen] {k}: {str(v)[:300]}')
    for name,spec,par,dep in walk(sspec):
        c=spec.get('Control','?'); cnt[c]+=1; ctypes[c]+=1
        pr=spec.get('Properties',{}) or {}
        beh={k:v for k,v in pr.items() if k in ('OnSelect','OnChange','OnVisible','Items','Default','DefaultSelectedItems','Visible','DisplayMode','Text','Value','DataSource','Item','Update','OnSuccess','OnFailure','OnTimerEnd','Duration','Image','Document','Tooltip','AccessibleLabel','DefaultMode','Value','HintText','Placeholder') }
        if pr.get('OnSelect','').strip() in ('=',''): 
            if c.endswith('Button@0.0.45') or 'Button' in c: emptysel+= ('OnSelect' in pr)
        s=[]
        for k,v in beh.items():
            v=str(v)
            if k=='Image' and v.startswith('="data:image'): v='="data:image/svg… ('+str(len(v))+' chars)"'
            s.append(f'{k}={v.strip()[:260]}')
        rows.append('  '*dep+f'- {name} <{c}> '+' | '.join(s))
        allv=' '.join(str(v) for v in pr.values())
        for m in re.findall(r"Navigate\(\s*'?([\w ]+?)'?\s*[,)]",allv): nav[sname].add(m.strip())
    txt=open([p for p in glob.glob('src/screens/*.pa.yaml') if load(p)['Screens'].get(sname) is not None][0]).read()
    for m in re.findall(r"'(HEL-[\w-]+|Helora - [^']+|Liste des [^']+|Heloise[^']*|PRISME|[A-Z][\w ]+ - [^']+)'",txt): ds[m]+=1
    for m in re.findall(r"\b(Office365Users|Office365Outlook|Office365Groupes|PRISME|SharePoint)\.",txt): ds[m]+=1
    per[sname]=dict(controls=sum(cnt.values()),types=dict(cnt.most_common(8)))
    out.append(f'\n## {sname}  ({sum(cnt.values())} contrôles)\n'+'\n'.join(rows))
open('analysis/digest.md','w').write('# Digest fonctionnel NoraH V2 (formules de comportement uniquement)\n'+'\n'.join(out))
summ={'screens':per,'navigation':{k:sorted(v) for k,v in nav.items()},'datasources':ds.most_common(),'control_types':ctypes.most_common()}
json.dump(summ,open('analysis/summary.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(summ,ensure_ascii=False,indent=1)[:6000])
