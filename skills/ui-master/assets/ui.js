// Switches, chips, steppers and every pop-up part. Native dialog, popover and details do the hard work.
(()=>{const D=document,$=(s,r=D)=>r.querySelector(s),$$=(s,r=D)=>[...r.querySelectorAll(s)];
// light and dark: the page's own script in <head> sets the mode before the first paint
const mode=()=>D.documentElement.dataset.mode||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');
const label=()=>$$('[data-toggle-mode]').forEach(b=>{const t=mode()==='dark'?'Light':'Dark';b.setAttribute('aria-label','Switch to '+t.toLowerCase()+' mode');const s=$('span',b);if(s)s.textContent=t});
D.addEventListener('click',e=>{const t=e.target,on=s=>t.closest(s);let x;
if(x=on('.sw'))return x.setAttribute('aria-checked',x.getAttribute('aria-checked')!=='true');
if(x=on('.chip[data-one]')){$$('.chip',x.closest('.pick')).forEach(c=>{c.classList.toggle('on',c===x);c.setAttribute('aria-pressed',c===x)});return}
if(x=on('[data-step]')){const p=x.parentElement,n=$('output',p),lo=+(p.dataset.min||1),hi=+(p.dataset.max||99);n.value=Math.min(hi,Math.max(lo,+n.value+ +x.dataset.step));$$('[data-step]',p).forEach(b=>b.disabled=+b.dataset.step<0?+n.value<=lo:+n.value>=hi);p.dispatchEvent(new CustomEvent('change',{bubbles:true,detail:+n.value}));return}
if(x=on('[data-toggle-mode]')){const m=mode()==='dark'?'light':'dark';D.documentElement.dataset.mode=m;try{localStorage.setItem('ui-mode',m)}catch{}label();return}
if(x=on('[data-open]')){$('#'+x.dataset.open)?.showModal();return}
if(x=on('[data-close]')){x.closest('dialog')?.close();return}
if(t.matches?.('dialog.pop')){const r=t.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)t.close();return}
if(x=on('[data-toast]')){UI.toast(x.dataset.toast,{bad:'bad' in x.dataset});return}
if(x=on('.tbl th button')){const th=x.closest('th'),tb=th.closest('table'),i=[...th.parentElement.children].indexOf(th),up=th.getAttribute('aria-sort')!=='ascending';$$('th',tb).forEach(h=>h.removeAttribute('aria-sort'));th.setAttribute('aria-sort',up?'ascending':'descending');const v=r=>r.children[i].dataset.v||r.children[i].textContent.trim(),B=$('tbody',tb);[...B.rows].sort((a,b)=>(isNaN(v(a))||isNaN(v(b))?v(a).localeCompare(v(b)):v(a)-v(b))*(up?1:-1)).forEach(r=>B.append(r));return}
if(x=on('.cal .gr7 button')){$$('button',x.parentElement).forEach(b=>b.setAttribute('aria-pressed',b===x));return}
if(x=on('.tabs [role=tab]'))return tab(x);
if(x=on('.menu [role=menuitem]'))x.closest('[popover]')?.hidePopover()});
const tab=x=>{$$('[role=tab]',x.parentElement).forEach(b=>{const s=b===x;b.setAttribute('aria-selected',s);b.tabIndex=s?0:-1;const p=$('#'+b.getAttribute('aria-controls'));if(p)p.hidden=!s});x.focus()};
const move=(L,k)=>{const i=L.indexOf(D.activeElement),n={ArrowDown:i+1,ArrowRight:i+1,ArrowUp:i-1,ArrowLeft:i-1,Home:0,End:L.length-1}[k];return n===undefined?null:L[(n+L.length)%L.length]};
D.addEventListener('keydown',e=>{const t=e.target;let n;
if(t.matches('.tabs [role=tab]')){n=move($$('[role=tab]:not(:disabled)',t.parentElement),e.key);if(n){e.preventDefault();tab(n)}}
else if(t.matches('.menu [role=menuitem]')){n=move($$('[role=menuitem]',t.parentElement),e.key);if(n){e.preventDefault();n.focus()}}
else if(t.matches('.cal .gr7 button')){const L=$$('button',t.parentElement),i=L.indexOf(t)+({ArrowRight:1,ArrowLeft:-1,ArrowDown:7,ArrowUp:-7}[e.key]||0);if(L[i]&&L[i]!==t){e.preventDefault();L[i].focus()}}
else if(t.matches('.otp input')&&e.key==='Backspace'&&!t.value)t.previousElementSibling?.focus()});
// a menu opens under its button and stays on the screen
D.addEventListener('toggle',e=>{const m=e.target;if(!m.matches?.('.menu[popover]')||e.newState!=='open')return;const b=$(`[popovertarget="${m.id}"]`),r=b.getBoundingClientRect(),w=m.offsetWidth,h=m.offsetHeight;m.style.left=Math.max(12,Math.min(innerWidth-w-12,r.left))+'px';m.style.top=(r.bottom+h+12>innerHeight&&r.top>h+12?r.top-h-8:r.bottom+8)+'px';$('[role=menuitem]',m)?.focus()},true);
D.addEventListener('input',e=>{const t=e.target;if(!t.matches('.otp input'))return;const L=$$('input',t.parentElement);let i=L.indexOf(t);const v=t.value.replace(/\D/g,'');t.value='';for(const c of v)if(L[i])L[i++].value=c;L[Math.min(i,L.length-1)].focus()});
D.addEventListener('change',e=>{const t=e.target;if(t.matches?.('.drop input')&&t.files.length){const o=$('small',t.parentElement);if(o)o.textContent=[...t.files].map(f=>f.name).join(', ')}});
const combo=c=>{const i=$('input',c),m=$('[role=listbox]',c);if(!i||!m||m.classList.contains('open'))return;const O=$$('[role=option]',m);let at=-1;const vis=()=>O.filter(o=>!o.hidden),show=s=>{m.hidden=!s;i.setAttribute('aria-expanded',s);if(!s)mark(-1)},mark=n=>{at=n;O.forEach(o=>o.classList.remove('at'));const o=vis()[n];if(o){o.classList.add('at');o.scrollIntoView({block:'nearest'});i.setAttribute('aria-activedescendant',o.id)}else i.removeAttribute('aria-activedescendant')},take=o=>{i.value=o.textContent.trim();O.forEach(x=>x.setAttribute('aria-selected',x===o));show(false)};
i.addEventListener('input',()=>{const q=i.value.toLowerCase();O.forEach(o=>o.hidden=!o.textContent.toLowerCase().includes(q));show(vis().length>0);mark(-1)});i.addEventListener('focus',()=>show(true));i.addEventListener('blur',()=>setTimeout(()=>show(false),120));m.addEventListener('mousedown',e=>{const o=e.target.closest('[role=option]');if(o){e.preventDefault();take(o)}});i.addEventListener('keydown',e=>{const n=vis().length;if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();show(true);mark((at+(e.key==='ArrowDown'?1:-1)+n)%n)}else if(e.key==='Enter'&&at>=0){e.preventDefault();take(vis()[at])}else if(e.key==='Escape')show(false)})};
const net=()=>$$('[data-offline]').forEach(x=>x.hidden=navigator.onLine);addEventListener('online',net);addEventListener('offline',net);
addEventListener('message',e=>{if(e.data?.uiMode==='light'||e.data?.uiMode==='dark'){D.documentElement.dataset.mode=e.data.uiMode;label()}});
window.UI={toast(text,{bad=false,ms=5000}={}){let b=$('.toasts');if(!b){b=D.createElement('div');b.className='toasts';b.setAttribute('role','status');D.body.append(b)}const t=D.createElement('div');t.className='toast'+(bad?' bad':'');const s=D.createElement('span');s.textContent=text;const c=D.createElement('button');c.textContent='Close';c.onclick=()=>t.remove();t.append(s,c);b.append(t);setTimeout(()=>t.matches(':hover,:focus-within')||t.remove(),ms)},start(r=D){$$('.combo',r).forEach(combo);net();label()}};UI.start()})();
