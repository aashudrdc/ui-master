---
name: motion-master
description: Asks what kind of animation is wanted (simple, premium or master, which feel, where), then plans, builds, repairs and checks it across the whole website at once, with over 7,000 ready combinations - 3D heroes, scroll stories, mouse and touch reactions, kinetic text, characters, liquid and WebGL, particles, page transitions, animated buttons, 34 kinds of sliders and carousels - with a tested engine (GSAP, Three.js, WebGL, Swiper, Lottie, CSS) plus Rive, Spline and Motion (Framer Motion) for React. Films it frame by frame to judge it. Use whenever someone wants a site or app to move, feel alive, premium, 3D, interactive or cinematic, mentions GSAP, ScrollTrigger, Three.js, Spline, Lottie, Rive, Framer Motion, parallax, hover, slider, carousel, Swiper, before/after, particles or loader, or says "animation lagao", "animation dalo", "3D website banao", "next level banao", "website me jaan dalo", "slider lagao", "product 3D mein dikhao", "360 ghumana hai", even without the word animation. Not for games.
---

# Motion Master

The person chooses the *feel*, in plain words, once. You choose everything technical. Over 7,000 ready combinations plus 87 hand-made effects, scenes and sliders are here, and anything missing you write.

`S` is this skill's folder. If the `ui-master` skill is available, it owns colours, buttons, fonts and layout; this one owns movement.

## 1. Ask, once, before touching anything

Look at the site first (two minutes: what it sells, which pages, which framework), so the questions fit it. Then ask all four **in one go** with the question tool (`AskUserQuestion`), or as a short numbered list if there is none. Use the person's language and words from their site.

1. **How much animation?** Simple (light, quick, clean) / Premium (every section alive, one special scene) / Master (3D, scroll story, everything, larger files) / You choose
2. **What feel?** Professional / Playful / Royal / Tech or Desi, whichever suits the business better
3. **Where?** The whole website / Only the first screen / Cards and buttons / One particular place
4. **Anything special?** (several allowed) A 3D object / A story told by scrolling / A walking character / Water, colour, particles. Name each with an example from *their* business: "a tea glass that fills as you scroll", not "scroll animation".

**Only a slider was asked for?** Ask three things instead: which section (hero, services, work, products, customer quotes); what kind (calm, 3D, cinematic, dragged by hand), naming two or three fitting kinds from `references/sliders.md`; and whether they have pictures or want you to make them.

Put your recommendation first and mark it. They want to see before choosing: `motion.py catalog FOLDER` (all combinations, filter and tap to pick) `motion.py gallery FOLDER` (the big ones) and `motion.py sliders FOLDER` (34 sliders); publish them if an artifact tool is available. Names they paste from there, such as `text:fan/chars/center/spring` or `slider:coverflow`, are orders: use exactly those.

Skip a question they have already answered. Skip all of them if they said not to ask, or nobody can answer (you were started by another agent and no answers were passed): take Premium, the mood that suits the business, the whole website, and say so. After the answers, ask nothing more. Say in two or three lines what you will make and start.

| | Simple | Premium | Master |
|---|---|---|---|
| Text, cards, pictures | one calm entrance | varied, matched to the mood | varied, letters, scroll-tied |
| Sliders, where there are several things of one kind | `fade`, `blog` | `coverflow`, `portfolio`, `testimonial` | a different kind for each section, one made for this business |
| Buttons | press | press, hover | press, hover, magnet |
| Big moment | none | one | one a page, made for this business |
| Supporting scenes | none | one light one | two or three: 3D, shader, character, Lottie |
| Size | under 150 KB | up to about 1 MB | no limit on quality; loads piece by piece |

## 2. Cover the whole website at once

```bash
node S/scripts/plan.js PROJECT --level master --mood desi index.html about.html shop.html
python3 S/scripts/motion.py wire PROJECT index.html about.html shop.html
```
`plan.js` looks at all pages together, finds headings, cards, pictures, buttons and true numbers, gives each something fitting without repeating neighbours, and writes `motion/plan.js`. The HTML text stays as it is. `wire` adds the tags; both can be run again. Levels are `simple premium master`, moods `professional playful royal tech desi`. For WordPress, Shopify, PHP and the like give `plan.js` the http addresses and put the tags in the shared footer. For React and Next read `references/react.md`; a plan by selectors only suits parts React does not redraw.

Read the plan as a director: change dull or loud lines, put in what they picked. The plan is the floor, not the result.

## 3. Make the big moments

For Premium and Master the plan prints `STILL BY HAND`. This is where the quality is. Write three key pictures first (`references/direction.md`), then build with the engine or a scene of your own (`STAGE.add`, a Lottie icon, an SVG story).

**Sliders:** read `references/sliders.md` before placing or repairing any. It says which kind suits which section and what makes one feel expensive. Check with `slider-check.js`.

Several pages or scenes, and you can start other agents: give each page or scene to its own `motion-builder` at the same time, with the answers, the colours, the exact files it owns and the idea. Nobody but you touches `motion/plan.js` and shared files. Alone: do them one after another, hero first.

**Size and quality.** For Master do not make things poorer to save bytes. Use full detail and `<html data-motion-quality="max">` (plan.js sets it). Keep it quick by *when* things load: heavy files only near the screen, a picture in their place until then. The stage lowers its sharpness by itself on a phone that cannot keep up.

## 4. Watch it

A still picture proves nothing about motion.
```bash
node S/scripts/film.js page.html film                       # scroll on desktop and phone + checks; run pages side by side
node S/scripts/film.js page.html film --at ".card" --hover  # 12 frames of one part; also --click --drag --phone
```
It also takes `http://localhost:3000`. Open every sheet it names. Fix what is weak and film again until it says `PASS` and you would sign it.

## 5. Report

In the person's language: what moves on each page and why, how to open it, how to change one thing ("say: change the heading animation"), what is not tested.

3D: `references/3d.md` says which scene, and when none. A product to turn, recolour or see in the room: `references/shop.md`. No model yet: `references/get-a-model.md`. An existing site: also read `references/improve.md`. Something the engine lacks: `references/libraries.md`. A new site from nothing: `motion.py new EMPTY_FOLDER` gives a complete animated one to rework. Everything available: `motion.py list`, `motion.py count`.

## Using the engine

```html
<link rel="stylesheet" href="motion/motion.css">
<h1 data-mo="lines">Your work, from one team</h1>
<a class="card" data-mo="tilt"><img data-lift src="..." alt=""> ...</a>
<b data-mo="count">1,250</b>
<div data-3d="town" data-3d-colors="#1f4fff,#ffb51f,#ff5b7f,#1fb573,#8a5bff" style="position:relative;height:420px"></div>
<div data-gl="fluid" data-gl-colors="#1f4fff,#74b6ff,#ffffff,#ffb51f" style="position:absolute;inset:0"></div>
```

- Thousands by name: `data-mo="text:rise/chars/center/spring"`. Families `in text group scroll hover loop`; after the move come cut (`chars words lines`), order (`start end center edges random`), feel (`soft quick slow firm back spring bounce frames`). `loop` can join any entrance.
- A slider: `<section data-slider="coverflow" data-autoplay="5">` with one child per slide, plus `slider.css` and `slider.js`.
- Several effects on one element: `data-mo="tilt foil"`. Options: `data-mo-delay=".2"`, `data-mo-duration`, `data-mo-start="top 70%"`.
- Two effects must not move the same property of one element: put `group` on the list and `tilt` on the card inside each item.
- `data-3d` and `data-gl` boxes need a size and `position`. An `<img>` inside is the fallback without WebGL. Give 3D the site's own colours.
- Content added later: `MO.start(box)`, `STAGE.start(box)`, `GLFX.start(box)`. Again: `MO.play(el)`. Before removing: `MO.stop(el)`.
- Events: `mo:progress` (track, 0 to 1), `mo:step` (scene), `mo:face` (ring). A new scene: `STAGE.add('name', S => ({size(){}, tick(t, dt, still){}}))`; copy the shape of an existing one in `assets/stage.js`. `S.box S.ball S.tube S.puff S.clay` make soft clay parts.
- Buttons that wait for a server: `await button.moSend(fetch(...))` shows a spinner, then a tick, or a shake if it failed.
- Working examples of all of it: `templates/all2all/index.html`, `templates/gallery/index.html`.
- `python3 S/scripts/lottie.py` shows how to write new Lottie icons in code; the six included are web, app, shop, ai, video, ads.

## What makes it next level

- **The movement says something about this business.** Loose parts become a finished website for an agency; a phone opens to show what is inside; a truck drives the delivery route. If the same animation could sit on any site, look for the one that could not.
- **One big moment.** Everything moving means nothing is noticed. Beside a strong hero, other sections enter simply.
- **Weight.** Things speed up, overshoot slightly and settle. Large objects slower than small. Nothing important at constant speed except bands and spinners.
- **It answers the hand.** Press, drag, hover and touch get a reply within 100 ms.
- **Text stays readable the whole time.** Objects go around words, never behind small text. Headings finish within about a second.
- **Soft, solid objects in the site's colours**, with real light and shadow. Not purple glow on black, not random floating glass balls.

## Hard limits

- The page works and reads without JavaScript and with reduced motion. The engine does this; keep it true in your own code.
- Animate `transform`, `opacity`, `clip-path`. Never `width`, `height`, `top`, `left` or large `filter: blur` in a loop.
- One heavy 3D scene in view at a time. WebGL only where CSS or Lottie cannot do it.
- Never take over scrolling speed, never make people wait for an intro, never autoplay sound.
- Nothing flashes more than three times a second.
- Numbers that count up must be true. Not known: use something countable on the page, or leave it out.
- Honest words about tools: Spline scenes and `.riv` files are drawn in their own editors by a person. You can place, control and speed them up, not draw them. Offer a Three.js or SVG version that you can make now.
