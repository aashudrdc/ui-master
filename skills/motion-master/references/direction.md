# Deciding what moves

## Pick the big moment

Ask: what does this business *do*, as a verb? Build that verb.

| Business | Verb | Moment |
|---|---|---|
| Agency, software | puts together | `assemble` with scroll |
| Product, gadget | is made well inside | `explode`, or their `.glb` with `data-3d="model" data-3d-scrub` |
| Delivery, travel, transport | gets there | `ride` tied to scroll, or `town` |
| Local shop, city service | is near you | `town` |
| Portfolio, fashion, gallery | shows | `ring`, `dissolve`, `grow` |
| Story, NGO, school | step by step | `track` with `walker`, `layers`, `fill` |
| Brand launch, music, perfume | feels | `holo`, `metal`, `fluid`, `dots` spelling the name |
| Clinic, bank, law, government | calm and sure | `lines`, `draw`, `count`, `rise`; no 3D hero |

Nothing fits: design one. Write the three key pictures (start, middle, end), then the movement between them.

The best ones are written for one business. Two that were made with this skill: a tea stall where milk boils, spices fall in and a glass fills while scrolling; a transport company whose truck drives from Indore to Mumbai through dusk and night, with each city's landmark.

## Section by section

| Place | Default | Upgrade |
|---|---|---|
| Hero | `lines` + `rise` | 3D scene inside `scene` |
| Services | `group` + `tilt` + Lottie on hover | |
| About, how it works | `scene` with steps | `explode`, `track` |
| Work, products | `group` | `ring`, `sort`, `grow` |
| Numbers | `count` | |
| Between sections | nothing, or one `marquee` | `layers` |
| Form, order | `send`, `press` | `burst` once, on real success |
| Page to page | `@view-transition` (in motion.css) | `reveal-circle` |
| Footer | still | `dots` or `fluid` |

Do not give every section the same entrance. If three in a row rise, leave the third still.

## Timing

| What | Time | Ease |
|---|---|---|
| press, hover | 0.07 to 0.25 s | out |
| menu, tab, card change | 0.25 to 0.45 s | `power3.out` |
| entrance | 0.7 to 1.1 s | `power4.out`, objects `back.out(1.6)` |
| big transition | 0.6 to 0.8 s | `power3.inOut` |
| between neighbours | 0.03 to 0.1 s | total under 0.6 s |
| leaving | two thirds of entering | in |

Scroll-tied: `scrub` 0.5 to 1 feels solid; `true` feels stiff. A held scene needs 2.5 to 4 screens of height, about 0.8 screen for each idea.

## Phone

There is no hover: `tilt`, `foil`, `field`, 3D follow the finger and drift gently when idle. `magnet` and `cursor` switch off. Sideways `track` becomes a normal swipe. Move 3D objects below the text, not behind it.
