# React, Next, Vue

`templates/react/tested-example.jsx` ran with motion 15.0.3, react and @gsap/react: staggered list, tilt card, card that opens in place, split heading.

## Which
- Components entering, leaving, reordering, gestures: **Motion**. `npm i motion`, `import {motion, AnimatePresence} from 'motion/react'`. The old name `framer-motion` still exists in many projects; keep the one that is installed.
- Scroll stories, text splitting, SVG: **GSAP** with `useGSAP` from `@gsap/react`.
- 3D: `@react-three/fiber` + `drei` if the project is built on them; otherwise mount the engine's stage.

## Motion rules
- Wrap the app: `<MotionConfig reducedMotion="user">`.
- `whileInView` with `viewport={{once: true, amount: .3}}`. `AnimatePresence` needs a stable `key`; `mode="wait"` for page changes.
- Pointer and scroll values live in `useMotionValue`, `useSpring`, `useTransform`, `useScroll`, never in React state.
- Same thing in two places: one `layoutId`. Text inside a `layout` element: give it `layout="position"` or it stretches.
- Smaller download: `LazyMotion` with `m` and `domAnimation`.

## Next.js
- Files that animate start with `'use client'`; keep pages on the server and animate small children.
- Text must be in the server HTML and visible if scripts fail: do not hide headings with `initial={{opacity: 0}}` on the first screen; move them with `y` only, or use CSS.
- 3D: `dynamic(() => import('./Scene'), {ssr: false})` in a client component, with a sized box so nothing jumps.

## The Motion Master engine in React
Copy `motion/` into `public/`, load the scripts with `next/script` `strategy="afterInteractive"`, then:
```jsx
'use client';
export function Move({children}) {
  const box = useRef(null);
  useEffect(() => {
    let on = true, el = box.current;
    const go = () => on && (window.MO ? (MO.start(el), window.STAGE?.start(el), window.GLFX?.start(el)) : setTimeout(go, 60));
    go();
    return () => { on = false; el.querySelectorAll('[data-mo]').forEach(e => window.MO?.stop(e)) };
  }, []);
  return <div ref={box}>{children}</div>;
}
```
Use it around content that React does not re-render: text effects change the DOM inside.

## Vue
`motion-v` has the same names. GSAP: `gsap.context()` in `onMounted`, `ctx.revert()` in `onUnmounted`.
