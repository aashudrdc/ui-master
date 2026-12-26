#!/usr/bin/env python3
"""UI Master engine. One line in, a finished design out.

  ui.py make "kirana app"            design it: choose everything, write code, take pictures
  ui.py make "bank app" --theme 66 --accent neela --as web --out DIR
  ui.py ideas "salon app" -n 6       several different designs side by side in one picture
  ui.py build DIR                    rebuild after editing DIR/spec.json
  ui.py parts --theme 71 --out DIR   one page with every component in every state
  ui.py add DIR login otp signup results filters cart checkout track profile settings 404
                                     put ready screens into a design
  ui.py tokens DIR                   CSS variables, design token JSON, Tailwind theme and DESIGN.md
  ui.py themes | accents | kinds | icons | objects | blocks | count
"""
import argparse, colorsys, hashlib, html, json, os, random, re, shutil, subprocess, sys, math
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE); A=os.path.join(HERE,'..','assets'); J=lambda *p:os.path.join(A,*p)
rd=lambda p:open(p,encoding='utf-8').read()
import modes,parts,tokens
TH=json.loads(rd(J('themes.json'))); IC=json.loads(rd(J('icons.json'))); FONTS=json.loads(rd(J('fonts','fonts.json')))
OBJ=sorted(f[:-5] for f in os.listdir(J('emoji')) if f.endswith('.webp'))
# accent families: light, main, deep
ACC=dict(neela='5b9dff 1f5fe0 0b2f86',aasmani='6fd0ff 0b78b8 04456e',jamuni='a88bff 6a3fe0 351596',baingani='c08be0 7d3aa8 431260',rani='ff86bd c92573 720a3c',gulaab='ff9bb0 cf3560 7a1030',laal='ff8478 cf2c22 7c0f08',sindoori='ff9a6b cb4312 721d00',narangi='ffb45e b95600 6b2f00',haldi='ffdf6b 936400 573a00',sona='f5d48a 8a6212 523704',paalak='7fd48f 1f7f3a 0a451b',mehndi='b9cf6a 5d7414 333f05',totaa='a8e060 4a7d0c 284702',firozi='6fe3d8 0b7f7a 034744',samundar='74c4d8 14708a 064152',raat='8b9be0 3a4aa0 1a2560',syahi='7f97c4 2b4478 11213f',mitti='e0a384 9a5230 552812',chai='d9b48c 85592c 4a2e10',jaamun='c98aa8 86355c 4a1530',slate='a3afc0 4c5b70 253041',kajal='7d7d88 2c2c33 08080a',anaar='f58a8f a82238 5c0a18')
SHAPES=['squircle','round','soft','leaf','drop']; CORNERS=['own','sharp','soft','round']; DENS=['own','tight','airy']; NAVS=['float','dock','flat','mini']
HEROES=['banner','object','ask','dial','stat','split']
BODY=['cats','six','items','list','rows','stats','steps','bars','meters','switches','quick','offer','place','days','slots','form','plans','table','gallery','player','keypad','summary','search','cta']
CALM=['figtree','manrope','onest','plus-jakarta-sans','hanken-grotesk','geist','red-hat-display','lexend','public-sans','schibsted-grotesk','instrument-sans','overpass']; SOFT=['nunito','quicksand','rubik','baloo-2','work-sans','bricolage-grotesque']; SWAP=CALM+SOFT
esc=lambda s:html.escape(str(s),quote=True)
hx=lambda c:[int(c.strip('#')[i:i+2],16)/255 for i in(0,2,4)]
def lum(c): return sum(k*(v/12.92 if v<=.04045 else((v+.055)/1.055)**2.4) for k,v in zip((.2126,.7152,.0722),hx(c)))
def con(a,b): a,b=sorted((lum(a),lum(b)));return(b+.05)/(a+.05)
def mix(a,b,t): return '#'+''.join('%02x'%round(255*(x*(1-t)+y*t)) for x,y in zip(hx(a),hx(b)))
def full(c): c=c.strip('# ');return '#'+(''.join(x*2 for x in c) if len(c)==3 else c)
def theme(k):
    k=str(k).lower()
    for t in TH:
        if k in(t['no'],t['no'].lstrip('0'),t['id'],t['name'].lower()):return t
    sys.exit(f'No theme "{k}". Run: ui.py themes')
def accent_vars(t,name):
    if not name or name=='own':return ''
    if name in ACC:l,m,d=['#'+x for x in ACC[name].split()]
    elif re.fullmatch(r'#?[0-9a-fA-F]{6}',name):                      # a brand colour
        m='#'+name.strip('#');h,li,s=colorsys.rgb_to_hls(*hx(m));f=lambda L:'#'+''.join('%02x'%round(255*v) for v in colorsys.hls_to_rgb(h,L,s))
        l=f(min(.82,li+.24));d=f(max(.08,li*.45))
    else:sys.exit(f'No accent "{name}". Use one of: {", ".join(ACC)} or a hex colour')
    own=[full(x) for x in t['accent']]
    if own[0]=='#ffffff':a=('#ffffff',mix('#ffffff',l,.3),d,mix(d,'#000000',.15))
    elif lum(own[3])<.2:
        a2=mix(l,m,.35)
        while con(mix(d,'#000000',.72),a2)<6:a2=mix(a2,'#ffffff',.12)
        a=(mix(l,'#ffffff',.35),a2,d,mix(d,'#000000',.72))
    else:
        while con('#ffffff',m)<4.6:m=mix(m,'#000000',.08)
        a=(l if con('#ffffff',l)>1.7 else mix(l,m,.35),m,d,'#ffffff')
    return ':root{--a1:%s;--a2:%s;--a3:%s;--on:%s}'%a
# ---------------------------------------------------------------- content packs
def kinds():
    out=[]
    for sec in re.split(r'^\[',rd(J('kinds.txt')),flags=re.M)[1:]:
        head,*L=sec.strip().splitlines();n,words,th,mode,like=(head.rstrip(']').split('|')+[''])[:5];d=dict(l.split('=',1) for l in L if '=' in l and not l.startswith('#'))
        C=lambda s:[x.replace('\u2236',':').strip() for x in s.split(':')]
        P=lambda s:re.sub(r'(?<!_\d)(?<=\d):(?=\d\d\b)','\u2236',s)
        k=dict(kind=n,like=like or n,words=words.split(),themes=th.split(','),mode=mode,name=d['name'],what=d['what'],q=d['q'],h=d['h'])
        t,s,p,e=d['hero'].split(';');k['hero']=dict(title=t,sub=s,big=p,obj=e);c,i=d['cta'].split(';');k['cta']=dict(text=c,icon=i)
        k['cats']=[dict(c=x[0],i=x[1],t=x[2]) for x in map(C,d['cats'].split(','))]
        k['items']=[dict(obj=x[0],t=x[1],s=x[2],p=x[3]) for x in map(C,re.split(r',(?=[a-z]+:)',P(d['items'])))]
        k['rows']=[dict(c=x[0],i=x[1],t=x[2],s=x[3],r=x[4] if len(x)>4 else '') for x in map(C,re.split(r',(?=(?:r|o|y|gr|te|bl|vi|pi|nv|ac):)',P(d['rows'])))]
        k['stats']=[dict(v=x[0],t=x[1],i=x[2]) for x in map(C,re.split(r'(?<!\d),(?! )|,(?!\d{3}| )',P(d['stats'])))]
        k['steps']=[x.strip() for x in d['steps'].split(',')];k['tabs']=[dict(i=x[0],t=x[1]) for x in map(C,d['tabs'].split(','))];out.append(k)
    return out
# Words that say nothing about the business. They only decide app, web or dash, or break a dead heat.
WEAK=set('site website web app apps application page landing portal service services company shop store dukaan ki ka online offline management manage system software platform digital best new india indian near nearby centre center'.split())
# Words that name the form a business takes, not the business. A dentist clinic is a dentist first.
FORM=set('clinic doctor daktar portfolio report reports learn repair ticket tickets booking class classes admin dashboard sale dealer trip travel wedding shaadi website_maker student students children kids home ghar delivery video'.split())
STOP=set('a an the and or for of to in on at by with from my our your me we i is are like small big all every good some please make want need chahiye banao bana do ke ki ka ko se mein me hai aur ek ya liye wala wali wale waali mera meri apna hum mujhe app per par pe'.split())-{'app'}
VOW=dict(zip('अआइईउऊऋएऐओऔ',('a','a','i','i','u','u','ri','e','e','o','o')));SGN=dict(zip('ािीुूृेैोौॉॅ',('a','i','i','u','u','ri','e','e','o','o','o','e')))
CON=dict(zip('कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसह','k kh g gh n ch ch j jh n t th d dh n t th d dh n p f b bh m y r l v s s s h'.split()))
def latin(w):
    """Devanagari to rough Hinglish, enough to compare with the keywords."""
    o='';w=w.replace('\u093c','')
    for i,c in enumerate(w):
        if c in CON:o+=CON[c]+('' if i+1>=len(w) or w[i+1] in SGN or w[i+1]=='\u094d' else 'a')
        else:o+=VOW.get(c) or SGN.get(c) or ('n' if c in 'ंँ' else '')
    return o
def norm(w):
    """One spelling for doodh, dudh and doodhh, kapde and kapday."""
    if re.search('[\u0900-\u097f]',w):w=latin(w)
    if len(w)>3 and w!='news' and w[-1]=='s' and w[-2]!='s':w=w[:-1]
    for a,b in(('ph','f'),('aa','a'),('ee','i'),('oo','u'),('ck','k'),('w','v'),('z','j'),('q','k'),('sh','s'),('ay','e')):w=w.replace(a,b)
    return re.sub(r'(.)\1+',r'\1',w)
def near(a,b):
    """True when one letter differs, or one is added or left out."""
    if abs(len(a)-len(b))>1:return False
    i=0
    while i<min(len(a),len(b)) and a[i]==b[i]:i+=1
    return a[i+1:]==b[i+1:] or a[i:]==b[i+1:] or a[i+1:]==b[i:]
bone=lambda w:re.sub('[aeiouy]','',w)
_K=[]
def index():
    if not _K:
        ks=kinds();df={}
        for k in ks:
            k['one']={norm(w):w for w in k['words'] if '_' not in w};k['one'][norm(k['kind'])]=k['kind'] if '-' not in k['kind'] else ''
            k['many']=[[norm(x) for x in w.split('_')] for w in k['words'] if '_' in w]
            for w in k['one']:df[w]=df.get(w,0)+1
        _K.extend((ks,df))
    return _K
def rank(brief):
    """Every kind with its score, best first."""
    ks,df=index();raw=[w for w in re.findall(r'[a-z0-9]+|[\u0900-\u097f]+',brief.lower())];W=[(norm(w),w) for w in raw if w not in STOP]
    dev={norm(w) for w in raw if re.search('[\u0900-\u097f]',w)};N=[n for n,_ in W];weak={norm(x) for x in WEAK};form={norm(x) for x in FORM};out=[]
    for i,k in enumerate(ks):
        s=0;done=set()
        for p in sorted(k['many'],key=len,reverse=True):
            q=[x for x in p if x not in STOP];n=len(q)
            for j in range(len(N)-n+1):
                if n and N[j:j+n]==q and not done&set(range(j,j+n)):s+=1 if all(x in weak for x in q) else 3*n+.5 if n>1 else 2;done|=set(range(j,j+n))
        for j,w in enumerate(N):
            if j in done:continue
            if w in k['one']:s+=(.4 if w in weak else (3 if norm(k['kind'])==w else 2)/df[w]**.5*(.6 if w in form else 1));continue
            if w in weak:continue
            if len(w)>5 and any(len(y)>5 and near(w,y) for y in k['one']):s+=1.3
            elif len(w)>4 and any(len(y)>4 and(w.startswith(y) or y.startswith(w)) for y in k['one']):s+=.8
            elif w in dev and len(bone(w))>2 and any(bone(w)==bone(y) and y not in weak for y in k['one']):s+=1.1
        out.append((round(s,2),-i,k))
    out.sort(key=lambda x:x[:2],reverse=True);return[(s,k) for s,_,k in out]
def find(n):
    for k in kinds():
        if k['kind']==n:return k
    sys.exit(f'No kind "{n}". Run: ui.py kinds')
def match(brief,say=False):
    R=rank(brief);s,k=R[0];sure=s>=1.2 and s>=R[1][0]*1.12
    if say and not sure:print('NOT SURE. Best guesses:',', '.join(f"{x['kind']} {n:g}" for n,x in R[:3] if n) or 'none','| choose with --kind')
    if s==0:k=next(x for x in kinds() if x['kind']=='company')
    if s<.8:s=0                                                # only a filler word fitted: use it, but say so
    return k,s
# ---------------------------------------------------------------- small pieces
used=set();OWN={}                                                 # OWN: project pictures from DIR/art
def I(n):
    if n not in IC:sys.exit(f'No icon "{n}". Close: {", ".join([x for x in IC if n[:4] in x][:8]) or "run ui.py icons"}')
    v,d=IC[n];return f'<svg class="i" viewBox="{v}" aria-hidden="true"><path d="{d}"/></svg>'
def O(n,sz,cls='ob'):
    if n in OWN:used.add(n);return f'<img class="{cls}" src="ui/{OWN[n]}" alt="" width="{sz}" height="{sz}" style="width:{sz}px;height:{sz}px;object-fit:contain">'
    if n not in OBJ:sys.exit(f'No 3D object "{n}". Close: {", ".join([x for x in OBJ if n[:3] in x][:8]) or "run ui.py objects"}')
    used.add(n);return f'<img class="{cls}" src="ui/{n}.webp" alt="" width="{sz}" height="{sz}" style="width:{sz}px;height:{sz}px">'
def tile(i,c='ac',sz=70):
    if i.startswith('@'):
        n=i[1:];O(n,1);g=f'<img src="ui/{OWN.get(n,n+chr(46)+"webp")}" alt="">'
    else:g=I(i)
    return f'<span class="ic {c}" style="--sz:{sz}px">{g}</span>'
def btn(t,i='',cls='',tag='button'):return f'<{tag} class="bt {cls}"{" href=detail.html" if tag=="a" else ""}>{f"<i class=bk>{I(i)}</i>" if i else ""}<span>{esc(t)}</span></{tag}>'
def rnd(i,l,href=''):return f'<a class="ct" href="{href}" aria-label="{l}">{I(i)}</a>' if href else f'<button class="ct" aria-label="{l}">{I(i)}</button>'
def tl(i,t,c,sz=70):return f'<a class="tile" href="detail.html">{tile(i,c,sz)}<b>{esc(t)}</b></a>'
def row(d,sz=56):
    r=d.get('r','');end='<button class="sw" role="switch" aria-checked="%s" aria-label="%s"><i></i></button>'%('true' if r=='on' else 'false',esc(d['t'])) if r in('on','off') else f'<span class="pr">{esc(r)}</span>' if r else ''
    ob=f'<span class="well" style="width:{sz+4}px;height:{sz+4}px;flex:none">{O(d["obj"],sz-10)}</span>' if d.get('obj') else tile(d['i'],d.get('c','ac'),sz)
    return f'<div class="card row">{ob}<span class="g"><b class="t">{esc(d["t"])}</b>{f"<small>{esc(d[chr(115)])}</small>" if d.get("s") else ""}</span>{end}</div>'
H3=lambda b:f'<h3 role="heading" aria-level="2">{esc(b["h"])}</h3>' if b.get('h') else ''
def arc(v,r=126,a0=135,sw=270):
    c=150;p=lambda a:(c+r*math.cos(math.radians(a)),c+r*math.sin(math.radians(a)));A=lambda s:'M%.1f %.1fA%d %d 0 %d 1 %.1f %.1f'%(*p(a0),r,r,1 if s>180 else 0,*p(a0+s));x,y=p(a0+sw*v)
    return f'<svg viewBox="0 0 300 300" width="270" height="270" style="position:absolute" aria-hidden="true"><path d="{A(sw)}" fill="none" stroke="var(--track)" stroke-width="20" stroke-linecap="round"/><path d="{A(max(6,sw*v))}" fill="none" stroke="var(--dial,var(--a2))" stroke-width="16" stroke-linecap="round"/><circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="#fff" stroke="var(--a3)" stroke-width="4"/></svg>'
# ---------------------------------------------------------------- blocks: each one says its own data
def b_banner(b):
    c=b.get('cta');act=btn(c['text'],c['icon'],'only-big',tag='span') if c else ''
    return f'<a class="card hero row" href="detail.html" style="min-height:164px;padding:20px;overflow:hidden"><span class="g"><h1>{esc(b["title"])}</h1><p style="font-size:17px;margin-top:8px" class="mu">{esc(b["sub"])}</p><p class="pr" style="margin-top:9px">{esc(b["big"])}</p>{act}</span>{O(b["obj"],128)}</a>'
def b_object(b):return f'<div class="well hero" style="height:{b.get("tall",236)}px">{O(b["obj"],int(b.get("tall",236)*.82))}</div><div class="sb"><span><h1 style="font-size:27px">{esc(b["title"])}</h1><small>{esc(b["sub"])}</small></span><b class="pr" style="font-size:23px">{esc(b["big"])}</b></div>'
def b_ask(b):return f'<div class="ask" style="display:grid;gap:14px;padding:4px 0"><h1>{esc(b["title"])}</h1><p class="mu" style="font-size:18px">{esc(b["sub"])}</p>{b_search(b)}</div>'
def b_search(b):return f'<label class="fld">{I("search")}<input type="search" placeholder="{esc(b["q"])}" aria-label="{esc(b["q"])}"></label>'
def b_dial(b):return f'<div style="display:grid;place-items:center;height:262px;position:relative">{arc(b.get("v",.62))}<div class="card" style="width:190px;height:190px;border-radius:50%;display:grid;place-content:center;justify-items:center;text-align:center;padding:14px"><b class="big" style="font-size:{44 if len(str(b["big"]))<7 else 31}px">{esc(b["big"])}</b><small style="line-height:1.2">{esc(b["title"])}</small></div></div>'
def b_stat(b):return f'<div class="card hero" style="padding:20px;min-height:164px;display:grid;align-content:center"><p style="font-size:17px" class="mu">{esc(b["title"])}</p><b class="big" style="font-size:44px;margin-top:4px">{esc(b["big"])}</b><p style="font-size:17px;margin-top:8px;max-width:230px">{esc(b["sub"])}</p><span style="position:absolute;right:16px;bottom:14px">{O(b["obj"],84)}</span></div>'
def b_split(b):return f'<div class="card hero" style="padding:14px;display:grid;gap:12px"><div class="well" style="height:138px">{O(b["obj"],124)}</div><div class="sb"><span><h1 style="font-size:25px">{esc(b["title"])}</h1><small>{esc(b["sub"])}</small></span><b class="pr">{esc(b["big"])}</b></div></div>'
def b_cats(b):return H3(b)+f'<div class="g4 cats">{"".join(tl(x["i"],x["t"],x["c"]) for x in b["data"])}</div>'
def b_six(b):return H3(b)+f'<div class="g3" style="row-gap:18px">{"".join(tl(x["i"],x["t"],x["c"],80) for x in b["data"])}</div>'
def b_items(b):return H3(b)+'<div class="g2 items">'+''.join(f'<div class="card" style="padding:12px"><div class="well" style="height:106px">{O(x["obj"],90)}</div><b class="t" style="margin-top:11px">{esc(x["t"])}</b><small>{esc(x["s"])}</small><div class="sb" style="margin-top:8px"><span class="pr" style="font-size:{19 if len(x["p"])<8 else 17}px">{esc(x["p"])}</span><button class="pl" aria-label="{esc(x["t"])}">{I("add" if "₹" in x["p"] else "arrow_forward")}</button></div></div>' for x in b['data'])+'</div>'
def b_list(b):return H3(b)+'<div class="list" style="display:grid;gap:12px">'+''.join(row(dict(obj=x['obj'],t=x['t'],s=x['s'],r=x['p'])) for x in b['data'])+'</div>'
def b_rows(b):return H3(b)+f'<div class="list n{len(b["data"])}" style="display:grid;gap:12px">'+''.join(row(x) for x in b['data'])+'</div>'
def b_stats(b):return H3(b)+f'<div class="g3 stats">'+''.join(f'<div class="card" style="padding:14px 6px;display:grid;justify-items:center;gap:13px;text-align:center">{tile(x["i"],x.get("c","ac"),52)}<span><b class="t">{esc(x["v"])}</b><small>{esc(x["t"])}</small></span></div>' for x in b['data'])+'</div>'
def b_steps(b):return H3(b)+'<div class="g3">'+''.join(f'<div class="tile" style="font-size:16px"><span class="ic {c}" style="--sz:62px;font:800 27px var(--fh)"><span style="position:relative;z-index:2">{n+1}</span></span><b>{esc(x)}</b></div>' for n,(x,c) in enumerate(zip(b['data'],('bl','vi','gr'))))+'</div>'
def b_bars(b):
    m=max(x['v'] for x in b['data']);return f'<div class="card" style="padding:18px"><div class="sb" style="margin-bottom:14px"><b class="t">{esc(b["h"])}</b><b class="pr">{esc(b["big"])}</b></div><div class="cols">'+''.join(f'<span class="{"hi" if x["v"]==m else ""}"><u><i style="height:{round(100*x["v"]/m)}%"></i></u>{esc(x["t"])}</span>' for x in b['data'])+'</div></div>'
def b_meters(b):return f'<div class="card" style="display:grid;gap:15px;padding:18px">{H3(b)}'+''.join(f'<div class="{x["c"]}"><div class="sb" style="margin-bottom:8px"><b>{esc(x["t"])}</b><b>{x["v"]}%</b></div><span class="bar" role="img" aria-label="{esc(x["t"])} {x["v"]}%"><i style="width:{x["v"]}%"></i></span></div>' for x in b['data'])+'</div>'
def b_quick(b):return f'<div class="card" style="padding:16px 10px"><div class="g4">{"".join(tl(x["i"],x["t"],x["c"],58) for x in b["data"])}</div></div>'
def b_offer(b):return f'<div class="card row" style="padding:15px 18px">{O(b["obj"],62)}<span class="g"><b class="t">{esc(b["t"])}</b><small>{esc(b["s"])}</small></span><span class="pr" style="font-size:18px">{esc(b["p"])}</span></div>'
def b_place(b):return f'<div class="card" style="padding:10px"><div class="well" style="height:118px;position:relative;background:#cfe3c4"><svg viewBox="0 0 340 118" width="100%" height="118" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M0 84q90-30 170-8t170-22v64H0z" fill="#a9d4ee"/><path d="M-10 40h360M90-10v90M230-10v96" stroke="#fff" stroke-width="13"/><path d="M-10 40h240V-10" stroke="#ffc247" stroke-width="6" fill="none"/></svg><span style="position:absolute;top:12px">{tile("location_on","r",50)}</span></div><div style="padding:11px 8px 4px"><b class="t">{esc(b["t"])}</b><small>{esc(b["s"])}</small></div></div>'
def pick(b,cols,big=0):return H3(b)+f'<div class="pick {cols}">'+''.join(f'<button class="chip {"on" if n==b.get("on",1) else ""}" data-one aria-pressed="{"true" if n==b.get("on",1) else "false"}" style="{"min-height:84px" if big else ""}">'+(f'<span style="font-size:16px">{esc(x["s"])}</span><span class="n">{esc(x["t"])}</span>' if big else (f'<span style="font-size:15px">{esc(x["t"])}</span>' if len(x['t'])>9 else esc(x['t']))+(f'<small>{esc(x["s"])}</small>' if x.get('s') else ''))+'</button>' for n,x in enumerate(b['data']))+'</div>'
b_days=lambda b:pick(b,'g4',1); b_slots=lambda b:pick(b,'g3'); b_plans=lambda b:pick(b,'g3')
def b_form(b):return H3(b)+''.join(f'<div><label class="lb" for="f{n}">{esc(x["t"])}</label><span class="fld"><input id="f{n}" placeholder="{esc(x["s"])}"></span></div>' for n,x in enumerate(b['data']))
def b_table(b):return f'<div class="card" style="padding:16px 18px">{H3(b)}'+''.join(f'<div class="sb" style="padding:11px 0;{"border-top:1.5px solid var(--track)" if n or b.get("h") else ""};font-size:17px"><span>{esc(x["t"])} <span class="mu">{esc(x["s"])}</span></span><b style="white-space:nowrap">{esc(x["p"])}</b></div>' for n,x in enumerate(b['data']))+'</div>'
def b_gallery(b):return H3(b)+'<div class="g4" style="gap:10px">'+''.join(f'<a class="tile" href="detail.html" style="gap:7px"><span class="well" style="width:100%;height:82px">{O(x["obj"],62)}</span><b style="font-size:{13 if len(x["t"].split()[0])>10 else 15}px">{esc(x["t"].split()[0].rstrip(","))}</b></a>' for x in b['data'])+'</div>'
def b_player(b):return f'<div class="card" style="padding:14px 16px"><div class="row"><span class="well" style="width:64px;height:64px;flex:none">{O(b["obj"],50)}</span><span class="g"><b class="t">{esc(b["t"])}</b><small>{esc(b["s"])}</small></span><button class="pl" style="width:56px;height:56px;font-size:32px" aria-label="Play">{I("play_arrow")}</button></div></div>'
def b_keypad(b):return '<div class="g3" style="gap:12px">'+''.join(f'<button class="chip key" aria-label="{k}">{I("backspace") if k=="delete" else k}</button>' for k in[*'123456789','.','0','delete'])+'</div>'
def b_summary(b):
    d=b['data'];return '<div class="card" style="padding:16px 18px;font-size:18px;display:grid;gap:9px">'+''.join(f'<div class="sb" style="{"font-size:23px;font-weight:800" if n==len(d)-1 else ""}"><span>{esc(x["t"])}</span><b>{esc(x["p"])}</b></div>' for n,x in enumerate(d))+'</div>'
def b_cta(b):return btn(b['text'],b.get('icon',''),b.get('cls',''))
b_switches=b_rows
WIDE={'banner','object','ask','stat','split','cats','items','gallery','cta','search','steps','stats'}
def pair(bs,mode):
    '''Half-width blocks must come in twos, or a hole opens beside them.'''
    run=[]
    for b in bs+[None]:
        if b and width(b,mode)=='half':run.append(b);continue
        if len(run)%2:run[-1]['width']='wide'
        run=[]
    return bs
def width(b,mode):return b.get('width') or ('wide' if b['type'] in(WIDE if mode!='dash' else {'stats','cats','items','cta','gallery'}) else 'half')
def block(b):
    f=globals().get('b_'+b['type']) or sys.exit(f'No block "{b["type"]}". Blocks: {", ".join(HEROES+BODY+PARTS)}')
    return f(b)
PB,parts_page,screens=parts.setup(globals());globals().update(PB);PARTS=[k[2:] for k in PB]
def render(b,mode):
    w=width(b,mode)
    return f'<section class="b {w}">{block(b)}</section>'
# ---------------------------------------------------------------- pages
def font_css(sp,t):
    f=sp.get('font');b,h=(t['font'],t['head']) if f in(None,'','own') else (f,t['head'] if t['head']!=t['font'] else f)
    for x in(b,h):
        if x not in FONTS:sys.exit(f'No font "{x}". Fonts: {", ".join(FONTS)}')
    R={'latin':'U+0000-00FF,U+2000-206F,U+20AC,U+2190-2193,U+2212','latin-ext':'U+0100-02BA,U+1E00-1EFF,U+20A0-20AB,U+20AD-20C0'};o='';files=[]
    for nm,x in dict([('Body',b),('Head',h)]).items():
        for s,w,p in FONTS[x]:o+=f"@font-face{{font-family:{nm};src:url({p}) format('woff2');font-weight:{w};font-display:swap;unicode-range:{R[s]}}}\n";files.append(p)
    for w in(400,700):
        p=f'mukta-devanagari-{w}-normal.woff2';o+=f"@font-face{{font-family:Deva;src:url({p}) format('woff2');font-weight:{w};font-display:swap;unicode-range:U+0900-097F,U+200C-200D}}\n";files.append(p)
    return o+':root{--f:Body,system-ui,sans-serif;--fh:Head,Body,system-ui,sans-serif}\n',files,{b,h,'mukta'}
def build(d):
    sp=json.loads(rd(os.path.join(d,'spec.json')));t=theme(sp['theme']);u=os.path.join(d,'ui');shutil.rmtree(u,ignore_errors=True);os.makedirs(u);used.clear();OWN.clear();mode=sp['as'];art=os.path.join(d,'art')
    if os.path.isdir(art):OWN.update({os.path.splitext(f)[0]:f for f in sorted(os.listdir(art)) if f.lower().endswith(('.png','.webp','.jpg','.jpeg','.svg'))})
    fc,files,fam=font_css(sp,t)
    tc=rd(J('themes',f'{t["no"]}-{t["id"]}.css'));md=sp.get('mode');own=modes.native(tc)
    if md not in(None,'light','dark','auto','both'):sys.exit('mode must be light, dark or auto')
    open(u+'/style.css','w',encoding='utf-8').write(rd(J('base.css'))+rd(J('parts.css'))+(':root{--bad:#ffd2cd;--good:#a6f5be;--cs:dark;--lnk:color-mix(in srgb,var(--a1) 60%,#fff)}' if own=='dark' else '')+tc+fc+accent_vars(t,sp.get('accent'))+modes.css(t['no'],tc,md))
    ha=f' data-mode="{md}"' if md in('light','dark') else '';early=modes.EARLY if md=='auto' else '';flip='<button class="ct" data-toggle-mode aria-label="Dark or light">'+I('dark_mode')+'</button>' if md=='auto' and sp.get('toggle') else ''
    for f in set(files):shutil.copy(J('fonts',f),u)
    for f in fam:
        if os.path.exists(J('fonts',f'LICENSE-{f}.txt')):shutil.copy(J('fonts',f'LICENSE-{f}.txt'),u)
    for f in('LICENSE-MaterialSymbols.txt','emoji/LICENSE.txt'):shutil.copy(J(*f.split('/')),u)
    shutil.copy(J('ui.js'),u);att=''
    for k,a in(('shape','ic'),('corner','cor'),('density','den'),('nav','nav')):
        if sp.get(k) and sp[k] not in('own','float'):att+=f' data-{a}="{sp[k]}"'
    for s in sp['screens']:
        home=s['file']=='home.html';nav='<nav class="nav" data-name="%s">'%esc(sp['name'])+''.join(f'<a href="home.html" class="{"on" if n==s.get("tab",0) else ""}"{" aria-current=page" if n==s.get("tab",0) else ""}><span>{I(x["i"])}</span>{esc(x["t"])}</a>' for n,x in enumerate(sp['tabs']))+'</nav>'
        links=''.join(f'<a href="home.html">{esc(x["t"])}</a>' for x in sp['tabs'][1:])
        left=rnd('menu','Menu') if home else rnd('arrow_back','Back','home.html')
        body=parts_page(t) if sp.get('raw') else chr(10).join(render(b,mode) for b in pair(s["blocks"],mode));top='' if '<h1' in body else ' role="heading" aria-level="1"'
        pg=f'''<!doctype html>
<html lang="{sp.get("lang","en")}"{ha}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(s["title"])}: {esc(s["sub"])}</title>{early}<link rel="stylesheet" href="ui/style.css"></head>
<body class="{mode}{" nonav" if s.get("nonav") else ""}"{att}><div class="scene"></div><div class="sc"><header class="top">{left}<div class="g"><h2{top}>{esc(s["title"])}</h2><small>{esc(s["sub"])}</small></div><div class="links">{links}</div>{flip}{rnd(s.get("right","notifications"),s.get("rightLabel","Alerts"))}</header>
<main class="flow">
{body}
</main><footer class="foot"><span>{esc(sp["name"])}</span><span>{esc(sp["what"])}</span></footer></div>{nav}<script src="ui/ui.js"></script></body></html>'''
        open(os.path.join(d,s['file']),'w',encoding='utf-8').write(pg)
    z=sp['kit'];kit=f'<div class="kit"><div class="kr">{"".join(tl(x["i"],x["t"],x["c"],112) for x in z["icons"][:5])}</div><div class="kb"><div>{btn(z["cta"]["text"],z["cta"]["icon"])}<p>Button</p></div><div>{btn(z["cta"]["text"],z["cta"]["icon"],"dn")}<p>When pressed</p></div></div></div>'
    st='body{width:1080px;padding:52px 54px 56px;position:relative}.scene{position:absolute}.hh{display:flex;justify-content:space-between;align-items:end;margin-bottom:36px;text-shadow:var(--ts)}.hh h1{font-size:70px}.hh p{font-size:29px;margin-top:9px}.ph{width:470px;border-radius:62px;background:#0c0d12;padding:13px;box-shadow:0 30px 50px rgb(5 8 25/.36),inset 0 0 0 2px #40434d}.ph img{width:444px;border-radius:50px}.dv{display:flex;justify-content:space-between;align-items:end}.wb{border-radius:22px;overflow:hidden;box-shadow:0 0 0 9px #0c0d12,0 30px 50px rgb(5 8 25/.36);margin:0 9px 40px}.wb img{width:954px}.kit{margin-top:42px;display:grid;gap:26px;border-radius:40px;padding:30px 32px;background:var(--bg);position:relative;box-shadow:0 0 0 1.5px var(--track),0 16px 34px rgb(5 8 25/.16)}.kr{display:flex;justify-content:space-between}.kr .tile{font-size:21px;gap:16px}.kb{display:grid;grid-template-columns:1fr 1fr;gap:34px;text-align:center;font-size:21px}.kb .bt{min-height:88px;font-size:26px;margin-bottom:16px;border-radius:calc(var(--br)*1.33)}.kb .bk{width:62px;height:62px;font-size:35px}'
    web=mode!='app';sh=[f'<div class="ph"><img src="shots/{s["file"][:-5]}-phone.png" alt=""></div>' for s in sp['screens']]
    wide='body{width:%dpx}.dv{gap:40px}'%(108+len(sh)*510-40) if len(sh)>2 else ''
    open(os.path.join(d,'board.html'),'w',encoding='utf-8').write(f'<!doctype html><html{ha}><meta charset="utf-8"><link rel="stylesheet" href="ui/style.css"><style>{st}{wide}</style><body{att}><div class="scene"></div><div class="hh"><div><h1>{esc(sp["name"])}</h1><p>{esc(sp["what"])}</p></div></div>{"<div class=wb><img src=shots/home-desktop.png></div>" if web else ""}<div class="dv">{"".join(sh)}</div>{kit}</body>')
    for n in used:shutil.copy(os.path.join(art,OWN[n]) if n in OWN else J('emoji',n+'.webp'),u)
    return sp
# ---------------------------------------------------------------- choosing
HT=dict(banner=168,object=300,ask=196,dial=262,stat=168,split=246);BT=dict(cats4=97,cats8=212,six=258,items2=300,list2=190,rows1=90,rows2=192,stats=140,steps=108,bars=262,meters=196,quick=128,offer=94,place=196,days=122,slots=164,plans=110,gallery=152,player=94,search=58)
def data(k,ty,r):
    b=dict(type=ty.rstrip('0123456789'));n=int(re.sub(r'\D','',ty) or 0)
    if b['type'] in HEROES:b.update(k['hero'],q=k['q'])
    elif ty[:4]=='cats':b['data']=k['cats'][:n or 4]
    elif ty=='six':b['data']=k['cats'][:6]
    elif ty=='quick':b['data']=k['cats'][4:8]
    elif b['type'] in('items','list'):b.update(h=k['h'],data=k['items'][:n])
    elif b['type']=='rows':b['data']=k['rows'][:n]
    elif ty=='stats':b['data']=[dict(x,c=c) for x,c in zip(k['stats'],('bl','o','gr','vi'))]
    elif ty=='steps':b.update(h='How it works',data=k['steps'])
    elif ty=='gallery':b.update(h=k['h'],data=k['items'][:4])
    elif ty=='search':b['q']=k['q']
    elif ty=='offer':b.update(k['items'][r.randrange(4)])
    elif ty=='player':b.update({x:y for x,y in k['items'][0].items() if x!='p'})
    elif ty=='place':b.update(t='Civil Lines, Jaipur',s='800 m away, open now')
    elif ty=='days':b.update(h='Which day?',data=[dict(s=a,t=c) for a,c in(('Tue','22'),('Wed','23'),('Thu','24'),('Fri','25'))])
    elif ty=='slots':b.update(h='What time?',on=2,data=[dict(t=x) for x in('10:30','12:00','2:30','4:00','5:15','7:00')])
    elif ty=='plans':b.update(h='What do you need?' if '₹' in ''.join(x['p'] for x in k['items']) else 'More like this',data=[dict(t=t.rstrip(','),s=p) for t,p in list({x['t'].split()[0]:x['p'] for x in k['items']}.items())[:3]])
    elif ty=='bars':b.update(h='This week',big=k['stats'][0]['v'],data=[dict(t=t,v=v) for t,v in zip(('Mo','Tu','We','Th','Fr','Sa','Su'),(42,58,35,71,64,88,52))])
    elif ty=='meters':b.update(h='Goals this month',data=[dict(t=x['t'],c=x['c'],v=v) for x,v in zip(k['cats'],(82,64,37))])
    elif ty in('switches',):b['data']=[dict(x,r='on' if n<2 else 'off') for n,x in enumerate(k['rows'])]
    elif ty=='table':b.update(h=k['h'],data=k['items'])
    elif ty=='cta':b.update(k['cta'])
    elif ty=='form':b['data']=[dict(t='Name',s='Your name'),dict(t='Phone number',s='10 digits')]
    elif ty=='summary':b['data']=[dict(t=k['items'][0]['t'],p=k['items'][0]['p']),dict(t='Delivery',p='Free'),dict(t='Total',p=k['items'][0]['p'])]
    return b
HFIT=dict(mausam='dial stat',ghar='dial stat',bank='stat banner',gym='dial stat',scooter='dial banner split',dashboard='stat',ai='ask',music='split banner object',school='banner ask',kisan='stat banner',shaadi='split banner',news='split banner')
BFIT=dict(mausam='stats list2 rows1 rows2 quick',ghar='switches rows1 rows2 stats cats4 list2 cats8',bank='cats4 rows2 rows1 cats8 bars quick',gym='stats rows1 rows2 bars cats4 items2 list2',salon='six cats4 rows1 rows2 items2 list2 days',doctor='cats8 cats4 rows1 rows2 items2 list2 stats',music='cats4 items2 list2 rows2 gallery player',ticket='list2 rows1 rows2 cats4 cats8 stats',ai='cats8 list2 rows2 items2 cats4',news='list2 rows1 rows2 cats4 cats8',kisan='cats4 cats8 list2 rows1 stats items2',vakeel='cats8 cats4 rows1 rows2 steps list2')
DETAIL=dict(book='salon doctor travel ghar-kharid pet vakeel naukri event',pay='bank')
def compose(k,mode,r,wild,room=0):
    if mode=='web':
        bl=['banner','cats8','items4',*r.choice([['rows3','table'],['rows3','steps'],['steps','rows3']]) ,'cta']
        if not r.randrange(3):bl[1],bl[2]=bl[2],bl[1]
        out=[data(k,b,r) for b in bl];out[0]['cta']=k['cta'];return out
    if mode=='dash':
        a=[data(k,b,r) for b in('stats','bars','rows3',*r.sample(['meters','table','steps'],2),'cats8')];a[0]['data']=(k['stats']+[dict(v=k['items'][0]['p'],t=k['items'][0]['t'].split(',')[0],i=k['cats'][1]['i'].strip('@') if k['cats'][1]['i'][0]!='@' else 'sell')])[:4]
        for n,x in enumerate(a[0]['data']):x['c']=('bl','gr','o','vi')[n]
        return a
    kd=k['like'];no=set()                                           # wild still has to make sense
    if kd not in('music','news','bachche','school'):no.add('player')
    if kd not in 'salon doctor travel ghar-kharid pet vakeel event gym school'.split():no|={'days','slots'}
    if kd not in 'gym school dashboard bank construction bachche music'.split():no|={'meters','bars'}
    if kd in 'mausam ghar shaadi news ai gym music ticket scooter'.split():no.add('plans')
    if kd not in 'salon doctor vakeel pet ghar-kharid event travel furniture mithai'.split():no.add('place')
    if kd in 'music mausam ghar'.split():no.add('steps')
    H=[h for h in HT if h!='dial' or re.search(r'[%°]|^[\d,]+$',k['hero']['big'])] if wild else HFIT.get(kd,'banner banner split object ask').split();B=[b for b in BT if re.sub(r'\d','',b) not in no] if wild else BFIT.get(kd,'cats4 cats4 cats8 items2 items2 list2 rows1 rows2 gallery search').split();best=None
    for _ in range(500):
        h=r.choice(H);left=608+room-HT[h]-(20 if len(k['what'])>25 else 0);p=[];pool=r.sample(sorted(set(B)),len(set(B)))
        for x in pool:
            z=re.sub(r'\d','',x)
            if any(re.sub(r'\d','',y)==z for y in p) or(z in('items','list','gallery','plans','offer','player') and any(re.sub(r'\d','',y) in('items','list','gallery','plans','offer','player') for y in p)) or(z in('cats','six','quick') and any(y[:4] in('cats','six','quic') for y in p)) or(z=='search' and h=='ask'):continue
            q=BT.get(x,300)+16
            if q<=left:p.append(x);left-=q
        o=['search','cats','six','quick','days','slots','plans','items','gallery','list','stats','bars','meters','steps','player','offer','switches','rows','place'];p.sort(key=lambda x:o.index(re.sub(r'\d','',x)))
        s=left+(0 if len(p)>1 else 60)
        if best is None or s<best[0]:best=(s,h,p)
        if s<14:break
    return [data(k,x,r) for x in[best[1],*best[2]]]
def detail(k,r):
    it=k['items'][0];kind=k['like'];ob=dict(type='object',title=it['t'],sub=it['s'],big=it['p'],obj=it['obj'],tall=292)
    if k['kind'] in DETAIL['pay'].split():return dict(title=k['cta']['text'],sub='To Riya Sharma',blocks=[dict(type='rows',data=[dict(i='person',c='vi',t='Riya Sharma',s='State Bank, account 7730')]),dict(type='slots',h='How much to send?',on=2,data=[dict(t=x) for x in('₹100','₹500','₹750')]),dict(type='keypad'),dict(type='cta',text='Send ₹750',icon='send')])
    if kind in DETAIL['book'].split():return dict(title='Pick a time',sub=it['t'],blocks=[dict(type='rows',data=[dict(obj=it['obj'],t=it['t'],s=it['s'],r=it['p'])]),data(k,'days',r),data(k,'slots',r),dict(type='rows',data=k['rows'][:2]),data(k,'cta',r)])
    if k['mode']=='dash' or kind in('ghar','mausam','gym'):return dict(title=k['hero']['title'],sub=k['hero']['sub'],blocks=[dict(data(k,'dial',r),title=k['stats'][0]['t'],big=k['stats'][0]['v']),data(k,'steps',r),data(k,'rows2',r),data(k,'cta',r)])
    return dict(title=it['t'],sub=k['name'],blocks=[ob,data(k,'plans',r),data(k,'rows1',r),data(k,'cta',r)])
def make_spec(brief,a,n=0,avoid=(),room=0):
    k,score=(find(a.kind),9) if a.kind else match(brief,n==0 and not room and not avoid);own=k['mode']=='dash';seed=f'{brief}|{a.seed}|{n}';r=random.Random(int(hashlib.sha256(seed.encode()).hexdigest(),16));low=brief.lower()
    pro=a.pro or bool(re.search(r'\b(professional|corporate|formal|office|b2b|serious|company)\b',low))
    for w in('dashboard','admin','panel','crm','erp'):
        if w in low:k=dict(k,mode='dash')
    if re.search(r'\b(website|site|web|landing)\b',low) and k['mode']!='dash':k=dict(k,mode='web')
    elif re.search(r'\b(app|android|ios|mobile)\b',low) and k['mode']!='dash':k=dict(k,mode='app')
    mode=a.mode or k['mode']
    if mode=='dash' and not own:g=next(x for x in kinds() if x['kind']=='dashboard');k=dict(g,name=k['name'],themes=g['themes'][:3]+k['themes'][:2]) if k['kind']!='company' else g
    C=[theme(x) for x in k['themes']]
    if pro:C=[t for t in C if t['no']>'70'];C+=[t for t in TH if t not in C and t['no']>'70']
    C=[t for t in C if t['no'] not in avoid] or [t for t in TH if t['no'] not in avoid and(t['pro'] or not pro)] or TH
    t=theme(a.theme) if a.theme else (r.choice(TH) if a.wild else C[0] if n==0 and not avoid else C[min(n,len(C)-1)] if n<len(C) else r.choice([x for x in TH if not pro or x['pro']]))
    first=n==0 and not a.wild
    acc=a.accent or('own' if first or r.random()<.45 else r.choice(list(ACC)));fnt=a.font or('own' if first or t['head']!=t['font'] or r.random()<.6 else r.choice(CALM if t['pro'] else SOFT+CALM[:5]))
    k=dict(k,name=a.name or k['name'],mode=mode)
    dt=detail(k,r);S=[dict(file='home.html',title=k['name'],sub=k['what'],blocks=compose(k,mode,r,a.wild,room)),dict(file='detail.html',nonav=True,right='share',rightLabel='Share',**dt)]
    return dict(brief=brief,**(dict(mode=a.look,toggle=a.toggle) if a.look else {}),matched=k['kind'] if score else None,name=k['name'],what=k['what'],theme=t['no'],themeName=t['name'],accent=acc,font=fnt,shape='own' if first or r.random()<.7 else r.choice(SHAPES),corner='own' if first or r.random()<.75 else r.choice(CORNERS),density='own',nav='float' if first else r.choice(['float','float','float','dock','flat']),**{'as':mode},tabs=k['tabs'],kit=dict(icons=k['cats'],cta=k['cta']),screens=S)
def shoot(d):
    r=subprocess.run(['node',os.path.join(HERE,'shoot.js'),d]);return r.returncode==0
def fit(jobs):
    '''Themes differ in height. Measure the first screen, then choose blocks again until it ends just above the bar.'''
    best={}
    for _ in range(5):
        todo=[j for j in jobs if j['spec']['as']=='app' and not j.get('ok')]
        if not todo:break
        try:over=json.loads(subprocess.run(['node',os.path.join(HERE,'shoot.js'),'--measure',*[j['dir'] for j in todo]],capture_output=True,text=True,timeout=120).stdout.strip().splitlines()[-1])
        except Exception:return
        for j,o in zip(todo,over):
            cost=o*4 if o>4 else -o
            if j['dir'] not in best or cost<best[j['dir']][0]:best[j['dir']]=(cost,j['spec'])
            if -75<o<=4:j['ok']=1;continue
            j['room']=j.get('room',0)-(o+12 if o>4 else max(-60,o+30)) if o>4 or o<-75 else 0;j['spec']=j['again'](j['room']);write(j['dir'],j['spec'])
    for j in jobs:
        if not j.get('ok') and j['dir'] in best:j['spec']=best[j['dir']][1];write(j['dir'],j['spec'])
def write(d,sp):
    os.makedirs(d,exist_ok=True);json.dump(sp,open(os.path.join(d,'spec.json'),'w',encoding='utf-8'),indent=1,ensure_ascii=False);build(d)
def compare(d,L):
    """One offline page to look at the ideas side by side and pick one."""
    web=L[0]['as']!='app';cards=''.join(f'<article tabindex="0" id="i{n+1}"><div class="f"><iframe src="idea-{n+1}/home.html" title="Design {n+1}" loading="lazy" tabindex="-1"></iframe></div><p><b>{n+1}</b><span>{esc(s["themeName"])}</span><button data-full="{n+1}">Full size</button><button class="go" data-pick="{n+1}">Select</button></p></article>' for n,s in enumerate(L))
    open(os.path.join(d,'compare.html'),'w',encoding='utf-8').write('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Choose a design</title><style>
*{box-sizing:border-box}body{margin:0;font:600 17px/1.35 system-ui,sans-serif;color:#15181f;background:#d9dde5}header{position:sticky;top:0;z-index:2;display:flex;flex-wrap:wrap;gap:10px;align-items:center;padding:12px 18px;background:#fff;box-shadow:0 4px 14px #0002}h1{font-size:21px;margin:0 auto 0 0}button{font:inherit;min-height:46px;padding:0 16px;border:0;border-radius:13px;cursor:pointer;color:#15181f;background:linear-gradient(#fff,#e9edf4);box-shadow:0 0 0 1px #aeb7c6,0 3px 0 1px #aeb7c6}button:active{transform:translateY(2px)}button[aria-pressed=true],.go{background:#1f55e0;color:#fff;box-shadow:0 0 0 1px #0e2f8c,0 3px 0 1px #0e2f8c}:focus-visible{outline:3px solid #0e2f8c;outline-offset:4px}main{display:flex;gap:26px;padding:26px 18px;overflow-x:auto;scroll-snap-type:x proximity}article{flex:none;scroll-snap-align:center;border-radius:24px}.f{width:calc(390px*var(--s));height:calc(844px*var(--s));overflow:hidden;border-radius:calc(44px*var(--s));box-shadow:0 0 0 8px #0d0e13,0 18px 30px #0005;background:#fff;--s:.72}iframe{border:0;width:390px;height:844px;transform:scale(var(--s));transform-origin:0 0}.desk .f{width:calc(1440px*var(--s));height:calc(900px*var(--s));border-radius:14px;--s:.5}.desk iframe{width:1440px;height:900px}p{display:flex;flex-wrap:wrap;width:min-content;min-width:100%;gap:10px;align-items:center;margin:20px 4px 4px}p b{font-size:27px}p span{margin-right:auto}dialog{border:0;padding:0;width:100vw;height:100dvh;max-width:none;max-height:none}dialog iframe{width:100%;height:100%;transform:none!important}dialog button{position:fixed;right:18px;top:12px}#say{min-height:24px;width:100%;margin:0}</style>
<header><h1>Choose a design</h1><button data-v="phone">Phone</button><button data-v="desk">Desktop</button><button data-m="light">Light</button><button data-m="dark">Dark</button><p id="say" role="status">Left and right arrows move. Enter opens it at full size.</p></header><main>'''+cards+'''</main><dialog aria-label="Full size"><iframe title="Full size"></iframe><button autofocus>Close</button></dialog><script>
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],say=$('#say'),dl=$('dialog');let mode='';
const view=v=>{document.body.classList.toggle('desk',v==='desk');$$('[data-v]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===v))},tell=f=>mode&&f.contentWindow?.postMessage({uiMode:mode},'*'),full=n=>{const f=$('dialog iframe');f.src='idea-'+n+'/home.html';dl.showModal()};
$$('iframe').forEach(f=>f.onload=()=>tell(f));$$('[data-v]').forEach(b=>b.onclick=()=>view(b.dataset.v));$$('[data-m]').forEach(b=>b.onclick=()=>{mode=b.dataset.m;$$('[data-m]').forEach(x=>x.setAttribute('aria-pressed',x===b));$$('iframe').forEach(tell)});
$$('[data-full]').forEach(b=>b.onclick=()=>full(b.dataset.full));$('dialog button').onclick=()=>dl.close();
$$('[data-pick]').forEach(b=>b.onclick=async()=>{const t='I choose design '+b.dataset.pick;try{await navigator.clipboard.writeText(t);say.textContent='Copied: "'+t+'". Paste it in the chat.'}catch{say.textContent='Write this in the chat: '+t}});
onkeydown=e=>{if(dl.open)return;const A=$$('article'),i=A.findIndex(a=>a.contains(document.activeElement)),k={ArrowRight:1,ArrowLeft:-1}[e.key];if(k){e.preventDefault();const a=A[Math.max(0,Math.min(A.length-1,i+k))];a.focus();a.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',inline:'center',block:'nearest'})}else if(e.key==='Enter'&&document.activeElement.matches('article'))full(i+1)};view("'''+('desk' if web else 'phone')+'''")</script></html>''')
    print('COMPARE',os.path.join(d,'compare.html'))
def nperm(n,k):return math.prod(range(n-k+1,n+1))
def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);p.add_argument('cmd');p.add_argument('brief',nargs='?',default='');p.add_argument('more',nargs='*');p.add_argument('--out');p.add_argument('--look',choices=['light','dark','auto']);p.add_argument('--toggle',action='store_true');p.add_argument('--theme');p.add_argument('--accent');p.add_argument('--font');p.add_argument('--as',dest='mode',choices=['app','web','dash']);p.add_argument('--name');p.add_argument('--kind');p.add_argument('--seed',default='1');p.add_argument('--pro',action='store_true');p.add_argument('--wild',action='store_true');p.add_argument('-n',type=int,default=6);p.add_argument('--no-shots',action='store_true');a=p.parse_args()
    if a.cmd=='themes':
        for t in TH:print(t['no'],t['name'].ljust(18),('pro ' if t['pro'] else '    ')+t['mode'].ljust(6),t['about'],'|',' '.join(t['fit']))
    elif a.cmd=='accents':print('\n'.join(f'{k}: #{v.split()[1]}' for k,v in ACC.items()))
    elif a.cmd=='kinds':print('\n'.join(f"{k['kind']}: {' '.join(k['words'])}" for k in kinds()))
    elif a.cmd=='icons':print(' '.join(IC))
    elif a.cmd=='objects':print(' '.join(OBJ))
    elif a.cmd=='blocks':print('top of screen:',*HEROES);print('below:',*BODY);print('parts:',*PARTS)
    elif a.cmd=='count':
        parts=dict(themes=len(TH),accents=len(ACC)+1,fonts=len(SWAP)+1,icon_shapes=len(SHAPES)+1,corners=len(CORNERS),spacing=len(DENS),bars=len(NAVS),tops=len(HEROES),orders_of_5_blocks=nperm(len(BODY),5));t=math.prod(parts.values());print(parts);print(f'{t:,} different combinations (about {t/1e12:.0f} trillion), before counting {len(kinds())} kinds of business')
    elif a.cmd=='make':
        d=a.out or os.path.join('ui-design',re.sub(r'\W+','-',a.brief.lower()).strip('-')[:40] or 'design');sp=make_spec(a.brief,a);write(d,sp);j=dict(dir=d,spec=sp,again=lambda m:make_spec(a.brief,a,room=m));a.no_shots or fit([j]);sp=j['spec']
        print(f"kind {sp['matched'] or 'NOT RECOGNISED: rewrite all words in spec.json'} | theme {sp['theme']} {sp['themeName']} | {sp['as']} | {d}/spec.json")
        if not a.no_shots:sys.exit(0 if shoot(d) else 1)
    elif a.cmd=='parts':
        d=a.out or 'ui-parts';t=theme(a.theme or '71');b=find(a.kind or 'kirana');sp=dict(name='Parts',what=t['name'],theme=t['no'],accent=a.accent or 'own',mode=a.look,toggle=a.toggle,tabs=b['tabs'],kit=dict(icons=b['cats'],cta=b['cta']),screens=[dict(file='home.html',title='Every part',sub=t['name'],nonav=True,blocks=[])],raw=1)
        sp['as']='web';write(d,sp);print(d+'/home.html')
    elif a.cmd=='add':
        f=os.path.join(a.brief,'spec.json');sp=json.loads(rd(f));k=find(sp.get('matched') or 'company');have=screens(dict(k,name=sp['name'],tabs=sp['tabs']));L=a.more or list(have)
        for n in L:
            if n not in have:sys.exit(f'No screen "{n}". There are: {" ".join(have)}')
            sp['screens']=[s for s in sp['screens'] if s['file']!=n+'.html']+[have[n]]
        write(a.brief,sp);print('added',*L,'| sample words are in spec.json, make them real')
        if not a.no_shots:sys.exit(0 if shoot(a.brief) else 1)
    elif a.cmd=='tokens':sp=build(a.brief);print(tokens.write(a.brief,sp,theme(sp['theme'])))
    elif a.cmd=='build':
        build(a.brief)
        if not a.no_shots:sys.exit(0 if shoot(a.brief) else 1)
    elif a.cmd=='ideas':
        d=a.out or 'ui-ideas';os.makedirs(d,exist_ok=True);L=[];jobs=[];seen=set()
        for n in range(a.n):
            av=() if a.theme else tuple(seen) if a.wild or n>=6 else ();sp=make_spec(a.brief,a,n,av);seen.add(sp['theme']);e=os.path.join(d,f'idea-{n+1}');write(e,sp);jobs.append(dict(dir=e,spec=sp,again=lambda m,n=n,av=av:make_spec(a.brief,a,n,av,m)));sp.setdefault('mode','both');write(e,sp);L.append(sp);print(n+1,sp['theme'],sp['themeName'],sp['accent'],sp['font'])
        a.no_shots or fit([dict(j,again=lambda m,f=j['again']:dict(f(m),mode=j['spec'].get('mode'))) for j in jobs])
        compare(d,L)
        json.dump([dict(n=i+1,name=s['themeName']) for i,s in enumerate(L)],open(d+'/ideas.json','w'))
        if not a.no_shots:sys.exit(subprocess.run(['node',os.path.join(HERE,'shoot.js'),d,'--ideas']).returncode)
    else:p.print_help()
if __name__=='__main__':main()
