#!/usr/bin/env python3
"""Makes everything that is copied from somewhere else, so nothing falls behind.
  tools/build.py           theme table and rules in the any-AI guide, numbers in the README, both .skill files
  tools/build.py --check   change nothing, fail if something is out of date"""
import json,os,re,sys,zipfile
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');P=lambda *a:os.path.join(R,*a);rd=lambda p:open(p,encoding='utf-8').read()
sys.path.insert(0,P('skills/ui-master/scripts'));sys.dont_write_bytecode=True
import ui
SAY=dict(dukaan='shop',bachche='children',sehat='health',khana='food',kitab='books',tyohar='festival',mithai='sweets',kapde='clothes',darzi='tailor',shaadi='wedding',dhyan='meditation',mandir='temple',mausam='weather',bijli='electricity',raashan='groceries',sabzi='vegetables',bartan='utensils',sarkari='government',kisan='farmer',lawperty='law, property',dhaba='roadside restaurant',mela='fair',panchayat='village council',share='stocks')
def between(s,a,b,new):
    i=s.index(a);j=s.index(b,i+len(a));return s[:i]+new+s[j:]
def guide():
    s=rd(P('UI-MASTER-for-any-AI.md'));sk=rd(P('skills/ui-master/SKILL.md'));rc=rd(P('skills/ui-master/references/recipe.md'))
    row=lambda t:f"| {t['no']} | {t['name']} | {t['about']} | {t['font']+('' if t['font']==t['head'] else ' / '+t['head'])} | {' '.join(ui.full(x) for x in t['accent'])} | {', '.join(SAY.get(x,x) for x in t['fit'])} |\n"
    s=between(s,'## What makes this style','## A phone screen',sk[sk.index('## What makes this style'):sk.index('## Themes')])
    s=between(s,'Three tones of one colour','## 40 themes',rc[rc.index('Three tones of one colour'):].rstrip()+'\n\n')
    h='| No | Name |';i=s.index(h);j=s.index('\n',s.index('|---',i))+1;k=s.index('\nFonts are free',j);return s[:j]+''.join(map(row,ui.TH))+s[k:]
def numbers():
    T=rd(P('tests/briefs.txt'));return dict(themes=len(ui.TH),kinds=len(ui.kinds()),briefs=sum(l.count('|')+1 for l in T.splitlines() if ':' in l and l[0]!='#'),parts=len(ui.PARTS),screens=len(ui.screens(ui.kinds()[0])),objects=len(ui.OBJ),icons=len(ui.IC),examples=len([d for d in os.listdir(P('examples')) if os.path.isdir(P('examples',d))]),guides=len(os.listdir(P('skills/ui-master/references/build'))))
def readme():
    N=numbers();return re.sub(r'<!--n:(\w+)-->[^<]*<!--/n-->',lambda m:f'<!--n:{m[1]}-->{N[m[1]]}<!--/n-->',rd(P('README.md')))
SKILLS=sorted(os.listdir(P('skills')))
def files(s):
    for d,ds,fs in os.walk(P('skills',s)):
        ds[:]=sorted(x for x in ds if x!='__pycache__')
        for f in sorted(fs):
            if not f.endswith('.pyc'):p=os.path.join(d,f);yield p,os.path.relpath(p,P('skills')).replace(os.sep,'/')
def main(check):
    old=[]
    for f,x in(('UI-MASTER-for-any-AI.md',guide()),('README.md',readme())):
        if rd(P(f))!=x:
            old.append(f)
            if not check:open(P(f),'w',encoding='utf-8').write(x)
    for s in SKILLS:
        z=P('download',s+'.skill');want={n:open(p,'rb').read() for p,n in files(s)}
        try:
            with zipfile.ZipFile(z) as q:same={i.filename:q.read(i) for i in q.infolist()}==want
        except(OSError,zipfile.BadZipFile):same=False
        if not same:
            old.append('download/'+s+'.skill')
            if not check:
                with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as q:
                    for n,b in want.items():i=zipfile.ZipInfo(n,(2026,1,1,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;i.external_attr=0o644<<16;q.writestr(i,b)
    for s in SKILLS:
        d=re.search(r'^description: (.*)$',rd(P('skills',s,'SKILL.md')),re.M)[1]
        if len(d)>1024:sys.exit(f'{s}: description is {len(d)} letters, 1024 is the most')
    print(('out of date: ' if check else 'made again: ')+', '.join(old) if old else 'everything is up to date');return 1 if check and old else 0
if __name__=='__main__':sys.exit(main('--check' in sys.argv))
