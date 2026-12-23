# The raised look, by hand

Three tones of one colour make the depth: `l` light, `m` main, `d` deep.

```css
/* Button: light rim, deep base, own-colour shadow. Sinks when pressed. */
.bt{min-height:64px;border-radius:22px;border:0;color:#fff;font:700 19px/1 inherit;display:flex;gap:12px;align-items:center;justify-content:center;
 background:linear-gradient(var(--l),var(--m) 55%);
 box-shadow:0 12px 20px color-mix(in srgb,var(--m) 35%,transparent),0 3px 0 var(--d),inset 0 2px 2px rgb(255 255 255/.6),inset 0 -5px 8px color-mix(in srgb,var(--d) 45%,transparent)}
.bt:active{transform:translateY(3px);box-shadow:0 2px 5px color-mix(in srgb,var(--m) 35%,transparent),inset 0 4px 8px var(--d)}
.bt:focus-visible{outline:3px solid var(--m);outline-offset:3px}
/* Icon: same light, white rim, white symbol at about 54% of the tile, word below. */
.ic{width:70px;height:70px;border-radius:32%;display:grid;place-items:center;color:#fff;background:linear-gradient(145deg,var(--l),var(--m) 60%);
 box-shadow:0 10px 16px color-mix(in srgb,var(--m) 32%,transparent),0 0 0 4px #fff,inset 0 3px 3px rgb(255 255 255/.55),inset 0 -6px 9px color-mix(in srgb,var(--d) 50%,transparent)}
/* Card is raised a little, field is pressed in. */
.card{border-radius:28px;background:#fff;box-shadow:0 12px 24px rgb(40 60 110/.13),inset 0 2px 1px #fff}
.fld{border-radius:20px;background:#dfe6f6;box-shadow:inset 0 4px 8px rgb(40 60 110/.2),inset 0 -2px 2px #fff}
```

Light always comes from the top. Shadows take the colour of the thing or the page, never plain black on a light page. On dark pages the light edge does the work and the shadow does little.

If white text on `m` is under 4.5 contrast, darken `m` or use very dark text.

Colours, main tone: red `#e8392f`, orange `#f58020`, yellow `#f2ad0c`, green `#22a552`, teal `#12a08f`, blue `#2b7ff0`, violet `#7b4ff0`, pink `#e6408c`.

| Theme feeling | How the same button is made |
|---|---|
| Clay | soft gradient, wide own-colour shadow |
| Water or iPhone glass | half-clear fill, `backdrop-filter: blur(18px) saturate(1.5)`, bright rim, small light spot top left |
| One UI | flat calm fill, big radius, white cards on grey, large title, controls low |
| Metal | conic gradient ring around a coloured centre |
| Keycap | 8px solid deep edge below, sinks 5px |
| Professional | small radius, 3px deep edge, quiet shadow |
