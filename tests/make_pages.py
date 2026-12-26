"""One good page and one page broken in a single way for each check. test_audit.py runs them."""
import os
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'pages');os.makedirs(H,exist_ok=True)
CSS='body{margin:0;padding:20px;font:17px/1.4 system-ui;color:#14203a;background:#fff}a,button,input{min-height:48px;min-width:48px;font:inherit}button{border:0;border-radius:12px;padding:0 18px;background:#1f55e0;color:#fff;box-shadow:0 4px 0 #0e2f8c}a{display:inline-flex;align-items:center;color:#0e2f8c}input{width:100%;box-sizing:border-box}:focus-visible{outline:3px solid #0e2f8c;outline-offset:3px}.card{padding:16px;border-radius:16px;box-shadow:0 4px 14px #0002;margin:16px 0}label{display:block}h1{font-size:30px}h2{font-size:22px}'
def page(body,css='',lang=' lang="en"',js=''):return f'<!doctype html><html{lang}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>t</title><style>{CSS}{css}</style></head><body>{body}{f"<script>{js}</script>" if js else ""}</body></html>'
OK='<h1>Fresh vegetables at home</h1><p>Order before 9 in the morning.</p><button>Order now</button>'
DLG='<button data-open="d" onclick="d.showModal()">Open</button><dialog id="d"><h2>Sure?</h2><button onclick="d.close()">Close</button></dialog>'
P={                                                               # name: (good, broken, words the report must have)
'contrast':(page(OK),page(OK,'p{color:#b9bfcc}'),'weak contrast'),
'hover':(page(OK,'button:hover{background:#1846bd}'),page(OK,'button:hover{background:#cfdcff}'),'weak contrast when hover'),
'focus-contrast':(page(OK),page(OK,'button:focus{background:#cfdcff}'),'weak contrast when focus'),
'pressed':(page(OK,'button:active{background:#0e2f8c}'),page(OK,'button:active{background:#dbe5ff}'),'weak contrast when pressed'),
'disabled':(page(OK+'<button disabled>Sold out</button>','button:disabled{background:#dfe3ea;color:#5a6476}'),page(OK+'<button disabled>Sold out</button>','button:disabled{background:#eee;color:#e2e2e2}'),'weak contrast when disabled'),
'error':(page(OK+'<label for="a">Phone</label><input id="a" aria-invalid="true" aria-describedby="e" value="12"><p id="e">Enter 10 digits</p>'),page(OK+'<label for="a">Phone</label><input id="a" aria-invalid="true" value="12">'),'error without an explanation'),
'dark':(page(OK,'@media(prefers-color-scheme:dark){body{background:#10141f;color:#f0f3fa}}'),page(OK,'@media(prefers-color-scheme:dark){body{background:#10141f}}'),'dark'),
'focus':(page(OK),page(OK,':focus-visible{outline:0}'),'no visible focus'),
'trap':(page(OK+'<a href="#x">Help</a>'),page(OK+'<a href="#x">Help</a>',js='const b=document.querySelector("button");b.onkeydown=e=>{if(e.key==="Tab")e.preventDefault()}'),'keyboard is trapped'),
'unreachable':(page(OK+'<a href="#x">Help</a>'),page(OK+'<a href="#x">Help</a>',js='document.querySelector("button").onfocus=()=>document.querySelector("a").inert=true'),'Tab never reaches it'),
'dialog':(page(OK+DLG),page(OK+DLG.replace('d.showModal()','d.show()'),js='d.addEventListener("keydown",e=>{if(e.key==="Escape")d.close()})'),'dialog'),
'sideways':(page(OK),page(OK+'<div style="width:460px;background:#eee">wide</div>'),'page scrolls sideways'),
'small-screen':(page(OK),page(OK+'<div style="width:300px;background:#eee">wide</div>'),'280px'),
'zoom':(page(OK),page(OK,'h1{height:42px;overflow:hidden;white-space:nowrap}'),'text cut at 200%'),
'long-name':(page(OK+'<div class="card"><b class="t">Tea</b></div>','.t{overflow-wrap:anywhere}'),page(OK+'<div class="card"><b class="t">Tea</b></div>','.t{white-space:nowrap}'),'long name or price'),
'motion':(page(OK+'<i class="m">x</i>','@keyframes a{to{translate:9px}}.m{display:block;width:40px;animation:a 1s infinite}@media(prefers-reduced-motion:reduce){.m{animation:none}}'),page(OK+'<i class="m">x</i>','@keyframes a{to{translate:9px}}.m{display:block;width:40px;animation:a 1s infinite}'),'reduced motion'),
'headings':(page(OK+'<h2>Today</h2>'),page(OK+'<h4>Today</h4>'),'heading level skipped'),
'label':(page(OK+'<label for="a">Name</label><input id="a">'),page(OK+'<input>'),'field without a label'),
'alt':(page(OK+'<img alt="" src="data:," width="9" height="9">'),page(OK+'<img src="data:," width="9" height="9">'),'picture without alt'),
'lang':(page(OK),page(OK,lang=''),'page language missing'),
'small-text':(page(OK),page(OK,'p{font-size:11px}'),'too small'),
'tap':(page(OK),page(OK+'<button class="s">x</button>','.s{min-width:20px;min-height:20px;padding:0;height:20px}'),'tap area'),
'spacing':(page(OK+'<section class="card">a</section>'*8),page(OK+''.join(f'<section class="card" style="padding:{x}px {x+4}px;margin-top:{x+8}px">a</section>' for x in(10,14,18,22,26,30,34,38))),'spacing has no rhythm'),
'sizes':(page(OK),page(OK+''.join(f'<p style="font-size:{15+x*.5}px">size</p>' for x in range(8))),'font sizes too alike'),
'colours':(page(OK),page(OK+''.join(f'<p style="color:{c}">a</p>' for c in('#14203a','#16223c','#12213b','#152239'))),'text colours nearly the same'),
'purple':(page('<section style="padding:80px 16px;background:linear-gradient(#0e2f8c,#1f55e0);color:#fff"><h1>Tea</h1></section>'+OK.replace('h1','h2')),page('<section style="padding:80px 16px;background:linear-gradient(135deg,#5b2be0,#7b3ff2);color:#fff"><h1>Tea</h1></section>'+OK.replace('h1','h2')),'purple gradient'),
'emoji':(page(OK),page(OK+'<h2>\U0001F680</h2>'),'emoji used as an icon'),
'eyebrow':(page(OK),page('<p style="font-size:13px;text-transform:uppercase">Why us</p>'+OK),'tiny capital label'),
'three-cards':(page(OK),page(OK+'<div style="display:grid;grid-template-columns:1fr 1fr 1fr">'+'<div class="card"><i>*</i><h2>Fast</h2><p>Good</p></div>'*3+'</div>'),'three identical cards'),
'invented':(page(OK),page(OK+'<p>10,000+ happy customers</p>'),'may be invented'),
'sample':(page(OK),page(OK+'<p>Riya Sharma</p>'),'sample content left in'),
}
for k,(g,b,_) in P.items():
    for n,x in(('good',g),('bad',b)):open(os.path.join(H,f'{k}.{n}.html'),'w',encoding='utf-8').write(x)
