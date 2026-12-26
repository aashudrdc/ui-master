"""Every brief in briefs.txt must reach its kind. Run: python3 tests/test_match.py [-v]"""
import importlib.util,os,sys
H=os.path.dirname(os.path.abspath(__file__));sp=importlib.util.spec_from_file_location('ui',os.path.join(H,'../skills/ui-master/scripts/ui.py'));ui=importlib.util.module_from_spec(sp);sp.loader.exec_module(ui)
def run(name,need):
    good=n=0;bad=[]
    for l in open(os.path.join(H,name),encoding='utf-8'):
        if l[0]=='#' or ':' not in l:continue
        want,b=l.split(':',1)
        for x in b.split('|'):
            x=x.strip();k,s=ui.match(x);got=k['kind'] if s else 'NOT RECOGNISED';n+=1
            if got==want:good+=1
            else:bad.append(f'  {x!r}: got {got}, want {want}')
    p=100*good/n;print(f'{name}: {good} of {n} right, {p:.1f}%');print('\n'.join(bad));return p>=need
ok=run('briefs.txt',95)
if os.path.exists(os.path.join(H,'briefs-unseen.txt')):ok&=run('briefs-unseen.txt',85)
MUST={'matrimony site':'matrimony','laundry service':'laundry','car rental':'rental','water purifier RO company':'ro','dating app':'dating','astrology kundli app':'astrology','library management':'library','society apartment management':'society'}
for b,w in MUST.items():
    if ui.match(b)[0]['kind']!=w:ok=False;print('MUST PASS failed:',b)
n=len(ui.kinds());print(n,'kinds');ok&=n>=100
for b in('xyzzy','zorgle blat'):ok&=ui.match(b)[1]==0
sys.exit(0 if ok else 1)
