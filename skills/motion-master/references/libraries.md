# Which tool, and how to use it well

| Need | Use | Cost |
|---|---|---|
| hover, press, simple loops, progress bar, page transitions | CSS | none |
| sequences, scroll, text, SVG, layout moves, dragging | GSAP 3.15 | about 45 KB gz with ScrollTrigger |
| React components entering, leaving, changing place | Motion 15 (was Framer Motion) | see react.md |
| small drawn icons and scenes | Lottie | 40 KB gz + file |
| character or control with states reacting to input | Rive | about 2.4 MB wasm before gz |
| 3D from a designer without code | Spline | heavy, load late |
| 3D you control | Three.js r188 | about 170 KB gz |
| full-area colour, liquid, picture effects | small WebGL shader | 4 KB |

One main library a page. Do not add GSAP to a project that already does the job with Motion. Versions here were current in December 2026; check the project's own version before using new features.

## CSS
- `animation-timeline: view()` / `scroll()` inside `@supports`; page must look finished without it.
- Springs: `linear(0, .6 12%, 1.12 24%, ...)`. Animatable custom values: `@property`.
- `@starting-style` for elements that appear; `interpolate-size: allow-keywords` for opening to auto height, as an extra only.
- Individual `translate`, `rotate`, `scale` so two animations do not fight.

## GSAP
All plugins are free, also commercially. No token, no `.npmrc`.
- `gsap.registerPlugin()` once. Use `x, y, scale, rotation, autoAlpha`.
- Pointer followers: `gsap.quickTo(el, 'x', {duration: .4, ease: 'power3'})`, never a new tween for each move.
- ScrollTrigger belongs on the top timeline, not on tweens inside it. `scrub` or `toggleActions`, not both. Create in page order. `ScrollTrigger.refresh()` after fonts, images or new content.
- Do not animate the pinned element, animate its children. Prefer `position: sticky` in a tall box to `pin`: no jump, works in every layout.
- Sideways sections: `ease: 'none'`; triggers inside use `containerAnimation`.
- `SplitText.create(el, {type: 'lines', mask: 'lines', autoSplit: true, onSplit: s => gsap.from(s.lines, ...)})`. Return the tween from `onSplit`. Masks cut letters like g and y: add bottom padding to the mask.
- `gsap.from()` twice on one element: `immediateRender: false` on the later one. Animating `filter` from none: give a start value with `fromTo`, or it starts black.
- `Flip.getState()` → change the DOM → `Flip.from(state, {absolute: true, nested: true})`.
- `gsap.matchMedia()` for sizes and `(prefers-reduced-motion: reduce)`. `gsap.context()` and `revert()` on leaving.
- No `markers: true` in finished work.

## Three.js r188
- Changed: `Clock` → `Timer`; `PostProcessing` → `RenderPipeline`; last pass is `OutputPass`; SSAO, SAO, GTAO passes and `GammaCorrectionShader` are gone. Many online examples are older.
- Light comes from `scene.environment` (RoomEnvironment through PMREM) plus one soft sun with shadow. Without an environment, everything looks like plastic from 2010.
- `RoundedBoxGeometry` and bevelled `ExtrudeGeometry`: real things have no razor edges.
- Pixel ratio at most 1.75, shadow map 1024, instancing above about 50 equal objects, one shadow light.
- `ColorManagement` is on: picture textures need `colorSpace = SRGBColorSpace`; own shaders end with `#include <colorspace_fragment>`.
- Dispose geometry, material, texture and renderer when leaving. Browsers allow about 16 contexts.
- Models: `.glb`, compressed with `npx @gltf-transform/cli optimize in.glb out.glb --texture-compress webp`, aim under 1.5 MB. The engine reads Meshopt and Draco packing, not KTX2 textures. `motion.py model FILE.glb` measures a file and prints the right command.

## WebGL shaders
- `assets/shader.js` holds the frame: size, pointer, pictures, pausing. Add an effect to `FS` as one `main()`.
- Loops of at most 48 steps, 4 noise layers. Draw heavy ones at 0.75 size.
- `precision highp float`. Test on a real phone, desktop hides slowness.

## Lottie
- `lottie_light` (svg) for icons. For many or long ones `@lottiefiles/dotlottie-web` with `.lottie` files, themes and state machines.
- Expressions and effects from After Effects do not work in the light player. Embedded pictures make files huge.
- Play when seen, pause when not, run again on hover. File over 150 KB: simplify it.
- Free files on the internet have their own licences: check, and match colours to the site.

## Rive (tested with runtime 2.61)
```html
<canvas id="r" width="600" height="400"></canvas>
<script src="https://cdn.jsdelivr.net/npm/@rive-app/canvas@2.61.0/rive.js"></script>
<script>
const r = new rive.Rive({src: 'character.riv', canvas: document.getElementById('r'), stateMachine: 'State Machine 1', autoplay: true,
  layout: new rive.Layout({fit: rive.Fit.Contain}),
  onLoad() { r.resizeDrawingSurfaceToCanvas(); console.log(r.stateMachineNames, r.animationNames) }});
</script>
```
- The state machine name must match the file: print the names first. Newer files use data binding (view model) in place of inputs.
- Page needs http, not `file://`. Self-host: `rive.RuntimeLoader.setWasmUrl('/rive.wasm')`. `r.cleanup()` when leaving; `r.pause()` when off screen.
- React: `@rive-app/react-canvas`, `useRive`.

## Spline (from its documentation, needs the owner's scene)
```js
import {Application} from '@splinetool/runtime';
const app = new Application(canvas); await app.load('/scene.splinecode');
app.findObjectByName('Cube').rotation.y = 1; app.emitEvent('mouseHover', 'Cube'); app.addEventListener('mouseDown', e => ...);
```
- Export → Code gives the scene link. Download it and serve it yourself: faster and no CORS trouble. The free plan shows a Spline mark.
- Load only near the screen; put a picture of the scene in its place until then, and on slow phones keep the picture. React: `@splinetool/react-spline`, for Next `@splinetool/react-spline/next`.
- Under 150k triangles, few glass materials, "on demand" rendering where nothing moves.
