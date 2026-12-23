# Improving animation that is already there

1. Run the site and film it as it is: `film.js URL film-before`. Look for the libraries: `package.json`, script tags, `ScrollTrigger`, `motion.`, `data-aos`, `wow`, `@keyframes`.
2. Judge the sheets. The usual faults:
   - everything fades up in the same way
   - the visitor waits for a loader or for text
   - moving things sit behind text
   - 3D or video eats the phone
   - elements jump while loading or when a section is held
   - buttons do not answer
   - nothing works with reduced motion, or text stays hidden when a script fails
3. Remove first. Half of the old effects usually go. Then add the big moment and feedback on controls.
4. Keep the library already in use if it can do the job. Replace AOS, WOW, ScrollMagic and jQuery animation when you touch those parts.
5. Do not change words, prices, links, forms, tracking or page structure that search engines read.
6. Film again and compare. Show both sheets and say what changed in three lines.

## When it is slow
- Chrome Performance on a phone, or 4x slowdown. Long yellow: scripts. Long purple: layout, someone animates size or reads sizes in a loop. Long green: paint, usually blur, large shadows or `background-position`.
- 3D: lower pixel ratio, fewer lights with shadow, merge meshes, stop when off screen.
- `will-change` only while something moves. Twenty promoted layers are slower than none.
- Pictures: fixed `width` and `height`, webp or avif, `loading="lazy"` below the first screen.

## When it breaks
| Seen | Cause |
|---|---|
| triggers fire at the wrong place | content or fonts loaded later: `ScrollTrigger.refresh()` |
| sticky does nothing | a parent has `overflow: hidden`: use `clip` |
| text invisible | `from()` ran twice, or script failed after CSS hid it |
| element jumps back | two animations on one property |
| 3D is black | no environment light, or picture blocked by CORS |
| "Too many active WebGL contexts" | scenes are not disposed |
| pictures missing in 3D only inside a preview or iframe | sandbox without an origin: put those pictures in as `data:` links |
| works once in React, then doubles | missing cleanup in StrictMode |
