"""Every broken page must be caught for its own fault, every good page must pass clean of it."""
import json,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);import make_pages as M
A=os.path.join(H,'../skills/ui-master/scripts/audit.js')
def run(f,*x):
    r=subprocess.run(['node',A,f,'--json','--final',*x],capture_output=True,text=True,timeout=180)
    try:return json.loads(r.stdout)
    except ValueError:sys.exit((r.stdout+r.stderr)[-600:])
def one(k):
    want=M.P[k][2];g=run(f'{M.H}/{k}.good.html');b=run(f'{M.H}/{k}.bad.html');t=lambda r:[f"{p['what']} {p['where']}" for p in r['problems']];e=[]
    if not g['ok'] or any(want in x for x in t(g)):e.append(f'good page faulted: {t(g)}')
    if not any(want in x for x in t(b)):e.append(f'broken page missed, got: {t(b)}')
    return k,e
with ThreadPoolExecutor(3) as x:R=list(x.map(one,M.P))
for k,e in R:
    for y in e:print('FAIL',k,y)
n=sum(not e for _,e in R);print(f'audit: {n} of {len(R)} pairs right');sys.exit(n<len(R))
