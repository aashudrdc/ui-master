#!/usr/bin/env python3
"""Runs everything. python3 tests/run.py [--quick]   --quick leaves out the 40 themes and the browser tests of 3D"""
import json,os,re,subprocess,sys,tempfile,time
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..');S=os.path.join(R,'skills/ui-master/scripts');quick='--quick' in sys.argv;os.environ['PYTHONDONTWRITEBYTECODE']='1';bad=[]
def go(name,*c,t=900):
    a=time.time();r=subprocess.run(c,capture_output=True,text=True,cwd=R,timeout=t);o=(r.stdout+r.stderr).strip();last=[l for l in o.splitlines() if 'right' in l or 'up to date' in l or 'skipped' in l]
    print(('ok   ' if r.returncode==0 else 'FAIL ')+name.ljust(20),f'{time.time()-a:4.0f} s ',' | '.join(last)[:160],flush=True)
    if r.returncode:bad.append(name);print(o[-1500:])
py=sys.executable
go('any-AI files',py,'tools/build.py','--check')
go('business matching',py,'tests/test_match.py')
go('agent board',py,'tests/test_board.py')
go('old projects',py,'tests/test_old.py')
go('framework guides','node','tests/test_guides.mjs')
go('audit',py,'tests/test_audit.py')
def design(b,*x):
    with tempfile.TemporaryDirectory() as t:
        m=subprocess.run([py,S+'/ui.py','make',b,'--out',t+'/d',*x],capture_output=True,text=True);a=subprocess.run(['node',S+'/audit.js',t+'/d'],capture_output=True,text=True)
        return b,m.returncode==0 and a.returncode==0,(m.stdout+a.stdout+m.stderr+a.stderr)[-900:]
def part(n):
    with tempfile.TemporaryDirectory() as t:
        subprocess.run([py,S+'/ui.py','parts','--theme',n,'--look','auto','--toggle','--out',t,'--no-shots'],check=True,capture_output=True);a=subprocess.run(['node',S+'/audit.js',t,'--quick'],capture_output=True,text=True);return n,a.returncode==0,a.stdout[-900:]
def many(name,f,L):
    a=time.time()
    with ThreadPoolExecutor(3) as x:Q=list(x.map(f,L))
    w=[q for q in Q if not q[1]];print(('FAIL ' if w else 'ok   ')+name.ljust(20),f'{time.time()-a:4.0f} s ',f'{len(Q)-len(w)} of {len(Q)} right',flush=True)
    for q in w:bad.append(f'{name} {q[0]}');print(q[0],q[2])
many('six designs',design,['kirana app','salon app','furniture website','company website','business dashboard','bank app'])
if not quick:
    many('parts in all themes',part,[t['no'] for t in json.load(open(os.path.join(S,'../assets/themes.json'),encoding='utf-8'))])
    go('3D','node','tests/test_3d.js')
print('\nALL PASSED' if not bad else '\nFAILED: '+', '.join(bad));sys.exit(1 if bad else 0)
