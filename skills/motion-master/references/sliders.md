# Sliders

A slider is for looking through things of the same kind: works, products, quotes, places. It is wrong for the one message everybody must read (most people never see slide two) and for text to compare side by side. Then use a still hero, a grid or tabs, and say why.

## Use the engine
```html
<link rel="stylesheet" href="motion/slider.css">
<section data-slider="coverflow" data-autoplay="5" aria-label="Hamari services">
  <article><img src="web.webp" alt="Phone par khuli website" width="1600" height="900"><h3>Website</h3><p>Ek line.</p><a class="btn" href="/web">Dekhein</a></article>
  ...
</section>
<script src="motion/vendor/gsap.min.js"></script><script src="motion/slider.js"></script>
```
`motion.py add PROJECT slider:coverflow slider:logos` copies only what is needed. `wire` adds the tags by itself on pages with `data-slider`. The first picture or video of a slide becomes the picture, everything else the text. Swiper (about 45 KB zipped) is fetched only when a slider that needs it comes near.

Options: `data-autoplay="5"`, `data-speed="1.3"`, `data-ui="none|dots|arrows"`, `data-loop="off"`, `data-start="2"`, `data-dir="right"` (logos). Look, as inline style on the slider: `--sl-a --sl-a2` accent, `--sl-h` height, `--sl-w` slide width, `--sl-r` corner, `--sl-gap`; `--slide` on a slide is the colour of the text half in `split`. Words of the buttons: `window.SLIDER_WORDS={next:'Next',prev:'Back'}` before the script; use the language of the page.
Control: `el.slider.next() prev() to(i) play() pause() speed(x) index destroy()`, event `slide:change`. Content added later: `SLIDER.start(box)`.

Already inside, do not build again: swipe, mouse drag, arrow keys, screen reader names, a pause button, autoplay that waits for the reader and stops under the mouse, off screen and with reduced motion, videos that play only in front, sizes by the slider's own width (works in a narrow column too), a plain swipe row when JavaScript fails.

## Which one where
| Section | First choice | Else |
|---|---|---|
| Hero, calm or professional | `parallax` with 3 cut layers, `kenburns` | `fade`, `split` |
| Hero, dramatic | `liquid`, `text` | `shutter`, `video` |
| Services (4 to 7) | `coverflow` | `accordion`, `cards` on phones |
| Industries | `blog` | `ring` |
| Portfolio | `portfolio`, `creative` | `mouse`, `zoom` |
| Project pictures | `thumbs` | `fullscreen`, `drag` |
| Product in a shop | `product` | `cube` for four sides |
| Quotes | `testimonial` | |
| Clients | `logos`, two bands in opposite directions | |
| Case study, process | `scroll` | `vertical` |
| Redesign, cleaning, repair, beauty | `compare` | |
| Rooms, places, showrooms | `panorama` | `loop` |
| Wedding, beauty, festival | `morph` | `wave` |
| Tech, AI | `glitch`, once only | `tiles` |

Agency home page such as ALL2ALL: parallax hero, coverflow services, blog industries, creative portfolio, thumbs projects, testimonial, logos, scroll case study, and `data-gl="fluid"` behind the contact call. Not all nine on one page: pick four or five, never two of the same kind, never two moving by themselves in one screen, one WebGL or 3D slider in view.

## Detailing, the part people feel
- **Pictures decide it.** Same light, same crop, same distance. Subject right or in the middle, the lower left quiet for text. 1600 px wide webp, under 200 KB, `width` and `height` set. Different photos: give them one treatment. Phone crops at about 4:5, so check that the subject survives; else `object-position` or a `<picture>` with a tall version.
- **No good photos?** Do not use grey boxes. Render scenes (`stage.js`), or draw SVG. `motion.py sliders` has eight sample scenes; they are samples, replace them.
- **Parallax** needs real cut layers: far without holes, middle and near as transparent webp, each wider than the frame.
- **Text:** heading up to five words, one line below, one button. A real name of the thing, not "Slide 1" or "Welcome".
- **Weight:** big slides 0.9 to 1.3 s, small cards 0.5 to 0.7 s. Autoplay 5 s or more, never on `product`, `compare`, `scroll`.
- **The edge tells.** On rows let the next card show by a fifth, so people know there is more.
- **Join it to the page:** buttons, corners and colours from the site, not the library's blue arrows.
- **Quotes and client logos must be real.** Without them leave clearly marked places and ask for them.
- **Shops:** price and buy button stay outside the slider, always visible.

## Something of its own
For Master, change one slider so that only this business could have it: a cube whose faces are four sides of the product, a `scroll` story of how it is made, a `ring` of thalis. A new change between two pictures is a few lines: copy an entry of `SWAP` (pieces, GSAP) or `FS` (a shader, `k` runs 0 to 1, `A(u)` old picture, `B(u)` new) in `assets/slider.js`. A new movement that follows the finger is one entry in `S` with `draw(slide, p, box)`: `p` is 0 in front, 1 gone, -1 waiting.

Made with this skill for a thali restaurant: five thalis on a turning rangoli wheel, scroll or swipe brings the next one, then vegetables fall into a basket, spice is pounded, dal boils on a fire. All drawn in code, no photo. That is the level for Master. If you build such a scene yourself, give it the same arrows, dots, keys, swipe and still pictures as the ready sliders.

## Another library is there already
Keep it if it works: Swiper, Splide, Embla, Keen are all fine. Replace Slick, Owl and Bootstrap carousel only when you rebuild that section. React: `swiper/react` for ready effects, Embla for own design; wrap this engine in `useEffect` with `SLIDER.now(ref)` and `SLIDER.stop(ref)` only if React does not redraw the slides. Very light page with plain cards: CSS scroll snap alone. WebGL sliders need pictures from the same domain (or CORS); otherwise they fall back to a wipe.

Faults to look for in old sliders: no pause button, arrows under 44 px, dots nobody can hit, autoplay while reading, page jumps while pictures load, all slides loaded at once, hidden slides reachable with Tab, vertical scroll stuck on phones.

## Check
```bash
node S/scripts/slider-check.js page.html film     # arrows, swipe, keys, full round, cut text, clicks, phone, reduced motion
```
Open the sheets: one row of moments for each slider. Many sliders: run `--desktop` and `--phone` side by side, or `--only coverflow`.
