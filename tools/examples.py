#!/usr/bin/env python3
"""Builds examples/: twelve finished designs, each with its words, spec and picture. Needs Playwright and Pillow."""
import json,os,shutil,subprocess,sys,tempfile
from PIL import Image
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');U=os.path.join(R,'skills/ui-master/scripts/ui.py')
L=[('grocery','kirana app','Fresh Grocery',[]),('salon','salon app','Roop Salon',[]),('water-purifier','water purifier RO company website','Neer RO',[]),('hotel','hotel website','Hillside Hotel',[]),('coaching','coaching institute website','Lakshya Classes',[]),('blood-test','blood test at home app','Jaanch Lab',['--theme','70']),('crm','sales crm','Leadline',['--look','dark']),('jewellery','jewellery shop website','Sona Chandi House',[]),('taxi','taxi booking app','Chalo Cab',[]),('farm','mandi bhav app for farmers','My Farm',[]),('gaming','gaming cafe website','Dera Gaming',[]),('society','society apartment app','Hamari Society',['--look','dark'])]
E=os.path.join(R,'examples');bad=0
for d in os.listdir(E):
    if os.path.isdir(os.path.join(E,d)):shutil.rmtree(os.path.join(E,d))
out='# Examples\n\nMade with one line each. The words, prices and names are samples.\n\n'
for n,b,name,x in L:
    with tempfile.TemporaryDirectory() as t:
        r=subprocess.run([sys.executable,U,'make',b,'--name',name,'--out',t+'/d',*x],capture_output=True,text=True)
        if r.returncode:bad+=1;print(n,r.stdout[-400:],r.stderr[-300:])
        o=os.path.join(E,n);os.makedirs(o);shutil.copy(t+'/d/spec.json',o);p=Image.open(t+'/d/design.png').convert('RGB');w=1000;p.resize((w,round(w*p.height/p.width)),Image.LANCZOS).save(o+'/design.jpg',quality=84)
    out+=f'## {name}\n\n```\nui.py make "{b}" --name "{name}"{"".join(" "+i for i in x)}\n```\n\n![{name}]({n}/design.jpg)\n\n';print(n)
open(E+'/README.md','w',encoding='utf-8').write(out);sys.exit(bad)
