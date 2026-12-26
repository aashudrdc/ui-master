# React

> The code below was compiled and rendered in the tests of this repo (React 19, server rendering).

**Load it.** Copy `ui/` to `public/ui` and link `/ui/style.css` in `index.html`, or import the CSS once in the entry file.

```jsx
// ui.jsx
import { useEffect, useId, useRef } from 'react';
const cx = (...a) => a.filter(Boolean).join(' ');

export function Button({ children, second, danger, busy, className, type = 'button', ...p }) {
  return <button type={type} aria-busy={busy || undefined} className={cx('bt', second && 'two', danger && 'bad', className)} {...p}>{busy && <i className="spin" />}<span>{children}</span></button>;
}
export function Card({ children, className, ...p }) { return <div className={cx('card', className)} {...p}>{children}</div>; }
export function Field({ label, error, hint, ...p }) {
  const id = useId(), note = error || hint;
  return <div><label className="lb" htmlFor={id}>{label}</label><span className="fld"><input id={id} aria-invalid={error ? true : undefined} aria-describedby={note ? id + 'n' : undefined} {...p} /></span>{note && <p className={cx('hint', error && 'bad')} id={id + 'n'}>{note}</p>}</div>;
}
export function Nav({ links, at }) {
  return <nav className="nav">{links.map(l => <a key={l.href} href={l.href} className={l.href === at ? 'on' : undefined} aria-current={l.href === at ? 'page' : undefined}><span>{l.icon}</span>{l.text}</a>)}</nav>;
}
export function Dialog({ open, onClose, title, children }) {
  const ref = useRef(null), id = useId();
  useEffect(() => { const d = ref.current; if (open && !d.open) d.showModal(); if (!open && d.open) d.close(); }, [open]);
  return <dialog ref={ref} className="pop" aria-labelledby={id} onClose={onClose}><h2 id={id}>{title}</h2>{children}</dialog>;
}
```

Skip `ui.js`, or load it once for tabs, menus and switches that React does not control.

**Modes.** Put the early script in `index.html`. To switch: `document.documentElement.dataset.mode = 'dark'` and save the same word under `ui-mode` in `localStorage`, inside `try`.

## Three common mistakes

1. Two owners of one state: `ui.js` flips a switch that React also controls. Let React own it and do not use the `sw` class handler there.
2. `<dialog open>` instead of `showModal()`: no focus trap, no backdrop.
3. Shadows rewritten as inline styles. Use the classes.
