#!/usr/bin/env python3
"""The company's board.   board.py init [DIR]   make company/ without touching files already there
                       board.py check [DIR]  faults in the plan, and which tasks can start now"""
import os,sys
HEAD='| id | wave | task | owner | files | depends on | status | result |\n|---|---|---|---|---|---|---|---|\n'
FILES={'BOARD.md':'# Board\n\nFinished means:\n\n- [ ] \n\n'+HEAD+'\nNext step: \n','CONTRACT.md':'# Contract\n\nShared decisions. Only the Director changes this.\n\n- Names:\n- Data shapes:\n- Folders:\n- Look:\n','LOG.md':'# Log\n\n'}
STATUS={'waiting','working','review','fix','done','blocked'}
def rows(p):
    out=[]
    for l in open(p,encoding='utf-8'):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if l.strip().startswith('|') and len(c)==8 and c[0] not in('id','') and set(c[0])-set('-: '):out.append(dict(zip(('id','wave','task','owner','files','needs','status','result'),c)))
    return out
sp=lambda s:[x.strip(' `') for x in s.replace(';',',').split(',') if x.strip(' `-')]
def check(T):
    bad=[];ids={t['id'] for t in T}
    if len(ids)<len(T):bad.append('an id is used twice')
    own={}
    for t in T:
        if t['status'] not in STATUS:bad.append(f"{t['id']}: status \"{t['status']}\" is not one of {', '.join(sorted(STATUS))}")
        if t['status']=='done' and not t['result']:bad.append(f"{t['id']}: done without a result")
        for f in sp(t['files']):
            o=own.setdefault((t['wave'],f),t['id'])
            if o!=t['id']:bad.append(f"wave {t['wave']}: {o} and {t['id']} both own {f}")
        for n in sp(t['needs']):
            if n not in ids:bad.append(f"{t['id']} needs {n}, which is not on the board")
    need={t['id']:sp(t['needs']) for t in T}
    def loop(i,path):
        if i in path:return path[path.index(i):]+[i]
        for n in need.get(i,[]):
            r=loop(n,path+[i])
            if r:return r
    for i in need:
        r=loop(i,[])
        if r:bad.append('circle: '+' -> '.join(r));break
    st={t['id']:t['status'] for t in T}
    return bad,[t for t in T if t['status']=='waiting' and all(st.get(n)=='done' for n in need[t['id']])]
def main(a):
    d=os.path.join(a[1] if len(a)>1 else '.','company')
    if a[:1]==['init']:
        os.makedirs(os.path.join(d,'reports'),exist_ok=True)
        for f,x in FILES.items():
            p=os.path.join(d,f)
            if not os.path.exists(p):open(p,'w',encoding='utf-8').write(x);print('made',p)
        return 0
    if a[:1]==['check']:
        T=rows(os.path.join(d,'BOARD.md'));bad,go=check(T);n={}
        for t in T:n[t['status']]=n.get(t['status'],0)+1
        print(len(T),'tasks:',', '.join(f'{k} {v}' for k,v in n.items()) or 'none')
        for b in bad:print('FIX',b)
        for t in go:print('START',t['id'],t['task'])
        return 1 if bad else 0
    print(__doc__);return 2
if __name__=='__main__':sys.exit(main(sys.argv[1:]))
