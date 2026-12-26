"""The other half of every theme: a real dark version of a light theme and a real light version of a dark one.
Surfaces, rims and shadows are made again from the theme's own hue. Buttons and icons keep their own paint."""
import colorsys,re
hexes=lambda s:re.findall(r'#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b',s)
rgb=lambda c:[int((c.strip('#') if len(c)>4 else ''.join(x*2 for x in c.strip('#')))[i:i+2],16)/255 for i in(0,2,4)]
lum=lambda c:sum(k*(v/12.92 if v<=.04045 else((v+.055)/1.055)**2.4) for k,v in zip((.2126,.7152,.0722),rgb(c)))
def H(h,l,s):return '#'+''.join('%02x'%round(255*v) for v in colorsys.hls_to_rgb(h,l,s))
def var(css,n):m=re.search(r'--'+n+r':([^;}]*)',css);return m[1] if m else ''
def native(css):return 'dark' if lum(hexes(var(css,'ink'))[0])>.4 else 'light'
MORE={'14':'@ .card small{color:var(--mu)}','20':'@ :is(.sc>.top,.b>h3,.tile b,.b>.sb,.ask){background:var(--card);box-shadow:0 0 0 2px #e0ab48}'}
KEEP={'16'}                                                       # Comic keeps its yellow tags in both modes
def partner(no,css):
    """Variables and small repairs for the mode this theme does not have by itself."""
    dark=native(css)=='light';src=hexes(var(css,'ink') if dark else var(css,'bg') or '#223');h,l,s=colorsys.rgb_to_hls(*rgb(src[-1]));s=min(s,.34) if dark else min(s,.5)
    if no in('76','03') and dark:s=min(s,.06)
    c=lambda L,k=1:H(h,L,s*k)
    if dark:
        v=dict(ink=c(.955,.8),mu=c(.77,.7),bg=f'radial-gradient(90% 46% at 50% 0,{c(.15)},transparent),{c(.085)}',card=f'linear-gradient({c(.195)},{c(.15)})',csh=f'0 0 0 1.5px {c(.3)},0 13px 21px rgb(0 0 0/.5),inset 0 1.5px 0 rgb(255 255 255/.15)',well=c(.06),wsh=f'inset 0 4px 9px #000,0 0 0 1px {c(.24)}',track='rgb(255 255 255/.2)',bad='#ffd2cd',good='#8ff0ac',cs='dark',fo='#fff')
        v['lnk']='color-mix(in srgb,var(--a1) 60%,#fff)'
    else:
        q=[round(255*x) for x in colorsys.hls_to_rgb(h,.28,s)];sh=f'{q[0]} {q[1]} {q[2]}'
        v=dict(ink=c(.12),mu=c(.31,.75),bg=f'linear-gradient({c(.975,.7)},{c(.925,.7)})',card=f'linear-gradient(#fff,{c(.98,.7)})',csh=f'0 0 0 1.5px {c(.85,.6)},0 13px 21px rgb({sh}/.17),inset 0 2px 1px #fff',well=c(.9,.6),wsh=f'inset 0 4px 8px rgb({sh}/.24)',track=f'color-mix(in srgb,{c(.12)} 16%,transparent)',bad='#8a0f08',good='#07522a',cs='light',fo=c(.2),lnk='color-mix(in srgb,var(--a3) 80%,var(--ink))')
    v.update(fld='var(--well)',fsh='var(--wsh)',nb='var(--card)',nsh='var(--csh)',nc='var(--ink)',chip='var(--card)',chsh='var(--csh)',ct='var(--card)',ctc='var(--ink)',ctsh='var(--csh)',ctb='0 solid transparent',cb='0 solid transparent',scene='none',ts='none',blur='none',swoff='var(--track)')
    fix=''
    if no not in KEEP:fix='@ :is(h1,h2,h3,.big,.top small,.tile b){background:none;color:var(--ink);box-shadow:none;text-shadow:none;-webkit-text-fill-color:currentColor}@ .top small{color:var(--mu)}'
    else:fix='@ :is(.top h2,h3,.top small,.tile b,.cats .tile span+*){color:#111}@ .cal .t{color:var(--ink)}'
    fix+=MORE.get(no,'')
    return ';'.join(f'--{k}:{x}' for k,x in v.items()),fix,'dark' if dark else 'light'
def css(no,theme,mode):
    """Extra CSS for spec.json "mode". Nothing at all when the mode is the theme's own."""
    if not mode:return ''
    v,fix,other=partner(no,theme);one=lambda p:f'{p}{{color-scheme:{other};{v}}}'+fix.replace('@',p)
    if mode==other:return one(f':root[data-mode={other}]')
    if mode=='both':return one(f':root[data-mode={other}]')      # both are there, the page decides
    if mode!='auto':return ''
    mine='light' if other=='dark' else 'dark'
    return one(f':root[data-mode={other}]')+f'@media(prefers-color-scheme:{other}){{'+one(f':root:not([data-mode={mine}])')+'}'
EARLY="<script>try{const m=localStorage.getItem('ui-mode');if(m)document.documentElement.dataset.mode=m}catch{}</script>"
