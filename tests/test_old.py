"""Projects made with version 2 must still build, in the theme's own mode, with no sign of the new modes."""
import os,shutil,subprocess,sys,tempfile
H=os.path.dirname(os.path.abspath(__file__));U=os.path.join(H,'../skills/ui-master/scripts/ui.py');n=0;L=sorted(os.listdir(H+'/old'))
for f in L:
    with tempfile.TemporaryDirectory() as t:
        shutil.copy(os.path.join(H,'old',f),t+'/spec.json');r=subprocess.run([sys.executable,U,'build',t,'--no-shots'],capture_output=True,text=True)
        h=open(t+'/home.html',encoding='utf-8').read() if r.returncode==0 else '';c=open(t+'/ui/style.css',encoding='utf-8').read() if h else ''
        if h and 'data-mode' not in h and 'prefers-color-scheme' not in c and ':root[data-mode' not in c:n+=1
        else:print('FAIL',f,r.stderr[-400:])
print(f'old projects: {n} of {len(L)} right');sys.exit(n<len(L))
