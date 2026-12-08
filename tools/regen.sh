#!/bin/bash
# régénère toutes les pièces et les fichiers compressés
cd /home/claude/norah/tools
python3 -c "
import build
build.build_formulas(); open(build.OUT+'/screens/Scr_Menu.pa.yaml','w').write(build.scr_menu()); open(build.OUT+'/screens/Scr_Recherche.pa.yaml','w').write(build.scr_recherche())"
python3 transform.py > /tmp/tr.log
python3 pieces.py
python3 - <<'P'
import json,zlib,base64
items=json.load(open('/home/claude/norah/atelier/pieces.json'))
for i,it in enumerate(items):
    c=zlib.compressobj(9,zlib.DEFLATED,-15,9); z=c.compress(it['code'].encode())+c.flush()
    open(f"/home/claude/norah/atelier/b64/{i:02d}_{it['id']}.txt",'w').write(base64.b64encode(z).decode())
    h=0
    for ch in it['code']: h=(h*31+ord(ch))&0xffffffff
    open(f"/home/claude/norah/atelier/b64/{i:02d}_{it['id']}.hash",'w').write(f"{len(it['code'])}:{h}")
P
