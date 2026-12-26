import importlib.util,os,sys
H=os.path.dirname(os.path.abspath(__file__));s=importlib.util.spec_from_file_location('b',H+'/../skills/ai-company/scripts/board.py');b=importlib.util.module_from_spec(s);s.loader.exec_module(b)
T=lambda i,w,f,n,st,r='':dict(id=i,wave=w,task='t',owner='o',files=f,needs=n,status=st,result=r)
ok=b.check([T('A','1','a.js','','done','ok'),T('B','2','b.js','A','waiting'),T('C','2','c.js','B','waiting')])
assert ok[0]==[] and [t['id'] for t in ok[1]]==['B'],ok
for bad,word in(([T('A','1','a.js','','waiting'),T('B','1','a.js','','waiting')],'both own'),([T('A','1','a','B','waiting'),T('B','1','b','A','waiting')],'circle'),([T('A','1','a','Z','waiting')],'not on the board'),([T('A','1','a','','done')],'without a result'),([T('A','1','a','','finished')],'is not one of')):
    assert any(word in x for x in b.check(bad)[0]),word
print('board: 6 of 6 right')
