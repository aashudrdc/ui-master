"""ui.py tokens DIR: the design as CSS variables, W3C design tokens, a Tailwind theme and DESIGN.md."""
import json,os,re
def solid(v,V,n=0):
    """The first plain colour in a value, following var()."""
    if n>6:return None
    m=re.search(r'#[0-9a-fA-F]{3,8}\b|var\(--([\w-]+)',v or '')
    return None if not m else m[0] if m[0][0]=='#' else solid(V.get(m[1],''),V,n+1)
def split(t):
    o=[];d=a=0
    for i,c in enumerate(t):
        d+=c=='(';d-=c==')'
        if c==';' and not d:o.append(t[a:i]);a=i+1
    return o+[t[a:]]
def read(css):
    V={}
    for m in re.finditer(r'(?m)(?:^|\})\s*:root\{([^}]*)\}',css):
        for x in split(m[1]):
            if x.strip().startswith('--'):k,v=x.split(':',1);V[k.strip()[2:]]=v.strip()
    return V
NAMES=dict(ink=('text','Main text'),mu=('text-soft','Second text'),bg=('page','Page'),card=('surface','Raised card'),well=('sunk','Pressed-in tray and field'),a1=('accent-light','Top light of the button'),a2=('accent','Main action'),a3=('accent-deep','Lower edge of the button'),on=('on-accent','Text on the accent'),bad=('danger','Error text'),good=('success','Success text'))
def write(d,sp,t):
    V=read(open(os.path.join(d,'ui/style.css'),encoding='utf-8').read());col={n:(solid(V.get(k),V),w,k) for k,(n,w) in NAMES.items() if solid(V.get(k),V)};R={k:V[v] for k,v in dict(card='cr',button='br',bar='nr').items() if v in V};S={'card':'csh','button':'bsh','button-pressed':'bsh2','sunk':'wsh'};out=os.path.join(d,'tokens');os.makedirs(out,exist_ok=True);w=lambda n,x:open(os.path.join(out,n),'w',encoding='utf-8').write(x)
    fnt=[t['font'],t['head']];w('tokens.css',css_file(V,col,R,S))
    w('tokens.json',json.dumps({'$description':f"{sp['name']}: theme {t['no']} {t['name']}",'color':{'$type':'color',**{n:{'$value':c,'$description':x} for n,(c,x,_) in col.items()}},'radius':{'$type':'dimension',**{k:{'$value':{'value':float(v[:-2]),'unit':'px'}} for k,v in R.items() if v.endswith('px')}},'space':{'$type':'dimension',**{str(n):{'$value':{'value':n,'unit':'px'}} for n in(4,8,12,16,24,32,48)}},'font':{'$type':'fontFamily','body':{'$value':[fnt[0],'system-ui','sans-serif']},'head':{'$value':[fnt[1],'system-ui','sans-serif']}}},indent=1,ensure_ascii=False)+'\n')
    w('tailwind.css','/* Tailwind 4: @import "tailwindcss"; then this file. */\n@theme{\n'+''.join(f'  --color-{n}: {c};\n' for n,(c,_,_) in col.items())+''.join(f'  --radius-{k}: {v};\n' for k,v in R.items())+'}\n')
    w('DESIGN.md',f"""# {sp['name']}: design rules

{sp['what']}. Theme {t['no']} {t['name']}: {t['about']}.

## Colours

| Name | Value | Use |
|---|---|---|
"""+''.join(f'| `{n}` | `{c}` | {x} |\n' for n,(c,x,_) in col.items())+f"""
Fonts: body {fnt[0]}, headings {fnt[1]}. Corners: """+', '.join(f'{k} {v}' for k,v in R.items())+f""". Mode: {sp.get('mode') or 'one mode'}.

## Rules

- Buttons and icons are raised: light top edge, deep lower edge, shadow in their own colour. They sink when pressed. Fields are pressed in.
- One main button on a screen, with a verb. Every icon has a word.
- Space in steps of 4 and 8. Body text 16px or more, contrast 4.5 or more, touch areas 44px or more.
- Two fonts at most. One accent for actions. Other colours only for categories.
- Every screen that loads data also has loading, empty and error.
- No invented reviews, customer numbers or awards.

Use the classes in `ui/style.css`: `bt` button, `bt two` second button, `ic` icon tile, `card`, `well`, `fld` field, `chip`, `nav`. Change the design in `spec.json` and build again, not here.
""")
    return out
def css_file(V,col,R,S):
    return '/* Made by ui.py tokens. */\n:root{\n'+''.join(f'  --color-{n}: {c}; /* {x} */\n' for n,(c,x,_) in col.items())+''.join(f'  --radius-{k}: {v};\n' for k,v in R.items())+'  /* what the shadows below are made of */\n'+''.join(f'  --{k}: {V[k]};\n' for k in('a1','a2','a3','ink') if k in V)+''.join(f'  --shadow-{k}: {V[v]};\n' for k,v in S.items() if v in V)+'}\n'
