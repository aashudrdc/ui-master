# Where the upgrade stands

Three plans were given: the version 3 plan, a 3D plan and the agent company. This says what is in and what is not, so that a new session can carry on.

## Version 3 plan

| Phase | State |
|---|---|
| 1 Know the business | done |
| 2 Parts in every state, ready screens | done |
| 3 Light and dark | done. The partner of each theme is made by one rule with a few repairs, not tuned one by one |
| 4 Checks that measure | done |
| 5 One-word requests | done as written guides. Whether an AI follows them has not been measured |
| 6 Compare page, charts, screenshot guide, tokens | done |
| 7 Framework guides | written. React, Vue and Svelte code was run (their Nav and Dialog in Vue and Svelte only compiled). WordPress PHP passed a syntax check. The other nine were not run and not compared with the official docs |
| 8 Motion | dialogs, sheets, menus, accordions and tabs move. **Not done:** before-and-after film, a check of GSAP use against GreenSock's own skills, skeleton to content |
| 9 Tests, CI, docs, examples | done. The GitHub workflow has never run on GitHub |

## 3D plan

| Phase | State |
|---|---|
| 1 Product viewer | done. "See in your room" is not tested on a phone. The WooCommerce and Shopify snippets were not run in a shop |
| 2 Models | done, except KTX2 textures |
| 3 Exploded view of any product | **next**. Labels in HTML with leader lines, order and distance for each part, X-ray, one part alone |
| 4 Kinds of light and finishes | finishes work inside the product viewer. The `data-3d-look` light sets are not made |
| 5 New scenes: turntable, room, shopfront, pack, screen, text, flow, route, flight | not started |
| 6 Scroll film | not started |
| 7 Speed | data saver, no drawing while still, clean up after leaving: done for the viewer. Three quality levels and instancing: not started |
| 8 `film.js` checks for 3D | `tests/test_3d.js` covers the viewer. `film.js` itself is unchanged |
| 9 React versions | not started |

## Agent company

The skill `ai-company` is in, with a board checker. It has not been used on a real job with several agents.

## Next step

3D phase 3, in a file of its own beside `assets/product.js`, loaded the same way through `FAR` in `stage.js`. Start with the purifier in `product.js`: its parts already have names.
