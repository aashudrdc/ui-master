# Next.js

> **Not run** here, and not compared with this month's docs. Check version-sensitive lines in the official docs, build it and look before you call it done.

Same components as `react.md`.

**Load it.** App Router: import the CSS once in `app/layout.jsx`. Keep `ui/` in the project, for example `app/ui/`, so that the fonts beside the CSS are found.

```jsx
import './ui/style.css';
const early = `try{const m=localStorage.getItem('ui-mode');if(m)document.documentElement.dataset.mode=m}catch{}`;
export default function Layout({ children }) {
  return <html lang="en" suppressHydrationWarning><head><script dangerouslySetInnerHTML={{ __html: early }} /></head><body className="web">{children}</body></html>;
}
```

`Button` with `onClick`, and `Dialog`, live in a file that starts with `'use client'`. `Card` and `Field` without handlers can stay on the server.

Nav with the current page:

```jsx
'use client';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
export function Nav({ links }) {
  const at = usePathname();
  return <nav className="nav">{links.map(l => <Link key={l.href} href={l.href} className={l.href === at ? 'on' : undefined} aria-current={l.href === at ? 'page' : undefined}><span>{l.icon}</span>{l.text}</Link>)}</nav>;
}
```

**Pictures.** `next/image` needs width and height, or `fill` in a `well` with a height.

## Three common mistakes

1. `localStorage` read while rendering: server and browser then differ. Read it in the early script or in an effect.
2. `suppressHydrationWarning` left out: the mode set early causes a warning.
3. `use client` on the whole page for one button.
