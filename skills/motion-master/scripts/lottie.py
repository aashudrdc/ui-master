#!/usr/bin/env python3
"""Write small Lottie animations by hand, no After Effects.  lottie.py OUTDIR   makes the six clay icons.
Import it to make your own: L(name, shapes, p=, s=, r=, o=) with a value, or [(frame, value), ...] to move it."""
import json,os,sys
FR=60
def rgb(c):c=c.strip('#');return[round(int(c[i:i+2],16)/255,4) for i in(0,2,4)]+[1]
def val(v,back=0):
    if not(isinstance(v,list) and v and isinstance(v[0],tuple)):return{'a':0,'k':v}
    out=[]
    for i,(f,x) in enumerate(v):
        x=x if isinstance(x,list) else [x];k={'t':f,'s':x}
        if i<len(v)-1:n=len(x) if len(x)<3 else 1;k['i']={'x':[.3],'y':[1.45 if back else 1]};k['o']={'x':[.4],'y':[0]}
        out.append(k)
    return{'a':1,'k':out}
G=lambda items:{'ty':'gr','it':items+[{'ty':'tr','p':{'a':0,'k':[0,0]},'a':{'a':0,'k':[0,0]},'s':{'a':0,'k':[100,100]},'r':{'a':0,'k':0},'o':{'a':0,'k':100}}]}
fill=lambda c:{'ty':'fl','c':{'a':0,'k':rgb(c)},'o':{'a':0,'k':100}}
def shade(c,d,h):return{'ty':'gf','o':{'a':0,'k':100},'r':1,'t':1,'s':{'a':0,'k':[0,-h/2]},'e':{'a':0,'k':[0,h/2]},'g':{'p':2,'k':{'a':0,'k':[0,*rgb(c)[:3],1,*rgb(d)[:3]]}}}
stroke=lambda c,w:{'ty':'st','c':{'a':0,'k':rgb(c)},'o':{'a':0,'k':100},'w':{'a':0,'k':w},'lc':2,'lj':2}
rect=lambda w,h,r,f,x=0,y=0:G([{'ty':'rc','p':{'a':0,'k':[x,y]},'s':{'a':0,'k':[w,h]},'r':{'a':0,'k':r}},f])
oval=lambda w,h,f,x=0,y=0:G([{'ty':'el','p':{'a':0,'k':[x,y]},'s':{'a':0,'k':[w,h]}},f])
def path(pts,f,closed=True,trim=None,i=None,o=None):
    it=[{'ty':'sh','ks':{'a':0,'k':{'c':closed,'v':pts,'i':i or[[0,0]]*len(pts),'o':o or[[0,0]]*len(pts)}}}]
    if trim:it.append({'ty':'tm','s':{'a':0,'k':0},'e':val(trim),'o':{'a':0,'k':0},'m':1})
    return G(it+[f])
def L(nm,shapes,p=(150,150),s=100,r=0,o=100,a=(0,0),back=1):
    P=val([(f,[*x,0]) for f,x in p],back) if isinstance(p,list) else{'a':0,'k':[*p,0]}
    S=val([(f,[x,x,100] if not isinstance(x,(list,tuple)) else [*x,100]) for f,x in s],back) if isinstance(s,list) else{'a':0,'k':[s,s,100]}
    return dict(ty=4,nm=nm,sr=1,ks=dict(p=P,a={'a':0,'k':[*a,0]},s=S,r=val(r,back),o=val(o)),ao=0,shapes=shapes,ip=0,bm=0,st=0)
def save(out,name,layers,end=120):
    for i,l in enumerate(layers):l['ind']=i+1;l['op']=end
    json.dump(dict(v='5.9.0',fr=FR,ip=0,op=end,w=300,h=300,nm=name,ddd=0,assets=[],layers=layers),open(os.path.join(out,name+'.json'),'w'),separators=(',',':'))
W='#ffffff'
def icons(out):
    sh=lambda y=262,w=150:L('shadow',[oval(w,16,fill('#0b1740'))],p=(150,y),o=16)
    save(out,'web',[L('hand',[path([[0,0],[0,44],[11,34],[19,52],[29,47],[21,30],[36,29]],G and stroke('#101a3c',9)),path([[0,0],[0,44],[11,34],[19,52],[29,47],[21,30],[36,29]],fill(W))],p=[(0,(270,280)),(50,(158,212)),(120,(158,212))],s=[(56,100),(63,80),(74,100)],back=0),
      L('btn',[rect(96,32,14,shade('#ffd05c','#f29a00',32))],p=(128,204),s=[(22,0),(40,100),(58,100),(64,88),(76,100)]),L('l1',[path([[-58,0],[58,0]],stroke('#101a3c',15),False,[(8,0),(34,100)])],p=(136,134)),L('l2',[path([[-58,0],[22,0]],stroke('#a9b8e4',11),False,[(16,0),(40,100)])],p=(136,163)),
      L('pic',[rect(58,58,14,shade('#ff8aa3','#ee4168',58))],p=(228,152),s=[(14,0),(36,100)],r=[(14,-40),(36,0)]),L('bar',[oval(11,11,fill(W),-98),oval(11,11,fill('#ffc531'),-80),rect(236,34,14,shade('#4d78ff','#1a45ec',34))],p=(150,88)),L('page',[rect(236,176,20,shade(W,'#dfe8ff',176))],p=[(0,(150,170)),(18,(150,156))],s=[(0,82),(20,100)]),sh()])
    save(out,'app',[L('dot',[oval(12,12,fill(W)),oval(40,40,shade('#ff8aa3','#ee4168',40))],p=(206,72),s=[(44,0),(60,100),(78,100),(84,122),(94,100)]),L('c1',[rect(92,40,12,shade('#ffd05c','#f29a00',40))],p=[(10,(150,320)),(34,(150,122))],back=1),L('c2',[rect(92,40,12,shade('#5fdca2','#12a463',40))],p=[(18,(150,330)),(42,(150,170))]),L('home',[rect(38,8,4,fill('#a9b8e4'))],p=(150,222)),L('screen',[rect(112,176,18,shade(W,'#e3ebff',176))],p=(150,154)),L('body',[rect(132,206,28,shade('#4d78ff','#1a45ec',206))],p=(150,150),r=[(0,-7),(22,0),(80,0),(85,-4),(90,4),(95,-3),(102,0)]),sh(264,120)])
    # keep the phone's contents inside the screen on their way up
    d=json.load(open(out+'/app.json'));
    for l in d['layers']:
        if l['nm'] in('c1','c2'):l['ks']['o']=val([(l['nm']=='c1' and 16 or 24,0),(l['nm']=='c1' and 26 or 34,100)])
    json.dump(d,open(out+'/app.json','w'),separators=(',',':'))
    save(out,'shop',[L('face',[path([[-24,0],[0,17],[24,0]],stroke(W,9),False,[(46,0),(70,100)],i=[[0,0],[-14,0],[0,12]],o=[[0,12],[14,0],[0,0]])],p=(150,178)),L('eyes',[oval(12,16,fill(W),-26),oval(12,16,fill(W),26)],p=(150,156),s=[(80,[100,100]),(85,[100,10]),(91,[100,100])],back=0),L('bag',[path([[-78,-58],[78,-58],[92,72],[-92,72]],shade('#4d78ff','#1a45ec',140)),path([[-78,-58],[78,-58],[92,72],[-92,72]],stroke('#2a56f5',22))],p=(150,180),s=[(0,[100,100]),(24,[100,100]),(31,[108,90]),(44,[100,100])],a=(0,0)),L('item',[rect(12,58,0,fill('#ee4168')),rect(58,58,14,shade('#ffd05c','#f29a00',58))],p=[(0,(150,-40)),(26,(150,130))],r=[(0,-50),(26,8)],back=0),L('handle',[path([[-38,0],[0,-46],[38,0]],stroke('#101a3c',13),False,i=[[0,0],[-26,0],[0,-30]],o=[[0,-30],[26,0],[0,0]])],p=(150,118),r=[(24,0),(32,7),(42,-4),(54,0)]),sh(270,170)])
    save(out,'ai',[L('eyes',[oval(24,30,fill('#6ff0ff'),-32),oval(24,30,fill('#6ff0ff'),32)],p=[(0,(150,156)),(30,(138,156)),(56,(162,156)),(84,(150,156))],s=[(0,[100,100]),(6,[100,12]),(12,[100,100]),(92,[100,100]),(97,[100,12]),(103,[100,100])],back=0),L('mouth',[path([[-16,0],[0,9],[16,0]],stroke('#6ff0ff',7),False,i=[[0,0],[-9,0],[0,6]],o=[[0,6],[9,0],[0,0]])],p=(150,184)),L('visor',[rect(140,84,34,shade('#1b2856','#0a1130',84))],p=(150,164)),L('head',[rect(178,130,48,shade(W,'#cfdcff',130))],p=(150,164),r=[(0,0),(30,-5),(56,5),(84,0)]),L('ears',[rect(26,52,12,shade('#ffd05c','#f29a00',52),-96),rect(26,52,12,shade('#ffd05c','#f29a00',52),96)],p=(150,164)),L('bulb',[oval(30,30,shade('#ff8aa3','#ee4168',30))],p=(150,66),s=[(0,100),(20,130),(40,100),(60,130),(80,100)],back=0),L('rod',[rect(9,36,4,fill('#8fa3dd'))],p=(150,88)),sh(256)])
    save(out,'video',[L('play',[path([[-16,-22],[24,0],[-16,22]],fill(W)),path([[-16,-22],[24,0],[-16,22]],stroke(W,9))],p=(153,180),s=[(36,0),(56,100),(84,100),(90,118),(100,100)]),L('btn',[oval(92,92,shade('#ff8aa3','#ee4168',92))],p=(150,180),s=[(28,0),(50,100)]),L('board',[rect(212,130,22,shade('#4d78ff','#1a45ec',130))],p=(150,184)),L('clap',[path([[24+k*52,-18],[46+k*52,-18],[32+k*52,18],[10+k*52,18]],fill(W)) for k in range(4)]+[rect(212,36,10,shade('#26356e','#101a3c',36),106)],p=(44,104),r=[(0,-26),(16,-26),(26,0),(34,-7),(42,0)],back=0),sh(264,190)])
    wave=lambda n,x,t:L('w%d'%n,[path([[0,-26-n*10],[12+n*4,0],[0,26+n*10]],stroke('#ffb51f',11),False,i=[[0,0],[0,-16-n*5],[8,-12]],o=[[8,12],[0,16+n*5],[0,0]])],p=(x,122),o=[(t,0),(t+8,100),(t+26,100),(t+36,0),(t+46,100),(t+66,100),(t+76,0)],s=[(t,70),(t+12,100)])
    save(out,'ads',[wave(0,232,12),wave(1,250,20),L('horn',[path([[-62,-24],[56,-66],[56,66],[-62,24]],shade('#ff8aa3','#ee4168',132)),path([[-62,-24],[56,-66],[56,66],[-62,24]],stroke('#f25277',16)),oval(34,134,shade(W,'#d6e1ff',134),58)],p=(146,138),r=[(0,-10),(12,-16),(18,-6),(24,-14),(30,-8),(40,-10),(58,-16),(64,-6),(70,-14),(78,-10)],back=0),L('back',[rect(48,64,18,shade('#4d78ff','#1a45ec',64))],p=(76,152),r=-10),L('grip',[rect(28,74,12,shade('#26356e','#101a3c',74))],p=(104,206),r=8),sh(262,140)])
if __name__=='__main__':
    o=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','lottie');os.makedirs(o,exist_ok=True);icons(o)
    # One script with all of them, so pages also work when opened straight from a folder.
    n=sorted(f for f in os.listdir(o) if f.endswith('.json'));open(os.path.join(o,'icons.js'),'w').write('window.MO_LOTTIE={'+',\n'.join(json.dumps(f[:-5])+':'+open(os.path.join(o,f)).read() for f in n)+'};\n');print(*n)
