# spec.json

`ui.py make` writes it, you edit it, `ui.py build DIR` turns it into pages and pictures.

| Key | Meaning |
|---|---|
| `name`, `what` | Name, and what it is in under 30 letters |
| `lang` | `en` (the default), `hi`, `hi-Latn` and so on. Hindi script has its own font built in |
| `theme` | Number or id |
| `accent` | `own`, a name from `ui.py accents`, or a hex colour |
| `mode` | nothing (the theme's own), `light`, `dark`, or `auto`, which follows the device. `toggle: true` adds a switch to `auto` |
| `font` | `own` or a family from `assets/fonts/fonts.json` |
| `shape` `corner` `density` `nav` | icon shape `own squircle round soft leaf drop`; `own sharp soft round`; `own tight airy`; `float dock flat mini` |
| `as` | `app`, `web`, `dash` |
| `tabs` | 3 or 4 of `{i, t}` |
| `kit` | Icons and button shown large at the bottom of the picture |
| `screens` | `{file, title, sub, tab, nonav, blocks}`. First file is `home.html`, second `detail.html`. Add as many as needed |

`i` is an icon name (`ui.py icons`) or `@` and a 3D object (`ui.py objects`). `obj` is a 3D object without `@`. `c` is a colour: `r o y gr te bl vi pi nv ac`.

## Blocks

Start with one of these:

- `banner`, `split`, `object`, `stat`, `dial`: `title sub big obj`. `dial` also takes `v` from 0 to 1 and `big` must be a real amount. `banner` takes `cta` on websites.
- `ask`: `title sub q`, a search box as the main thing

Then:

- `cats` (4 or 8), `six` (6), `quick` (4): `data` of `{c, i, t}`. Labels of one word, 9 letters or fewer
- `items`, `list`, `gallery`, `table`: `h`, `data` of `{obj, t, s, p}`
- `rows`: `data` of `{c, i, t, s, r}`. `r` of `on` or `off` makes a switch
- `stats`: `data` of `{v, t, i, c}`
- `bars`: `h big`, `data` of `{t, v}`. `meters`: `data` of `{t, c, v}` in percent
- `steps`: `h`, `data` of three short texts. Only for a real order of steps
- `days`, `slots`, `plans`: `h`, `on` (which is chosen), `data` of `{t, s}`
- `offer`: `obj t s p`. `player`: `obj t s`. `place`: `t s`. `search`: `q`
- `form`: `data` of `{t, s}`. `summary`: `data` of `{t, p}`, last one is the total. `keypad`
- `cta`: `text icon`

**Something is not in the object list** (paneer, a tractor part, the shop's own products): put `paneer.png` or `.webp` or `.svg`, see-through background, in `DIR/art/` and write `"obj": "paneer"` or `"i": "@paneer"`. Real product photos first; otherwise draw a soft 3D-looking one in the same light.

Parts: `fields` (`data` of `{t, s, kind, hint, error, auto, mode}`, kind `text area select date password`), `checks`, `radios`, `stepper`, `upload`, `otp`, `date`, `combo`, `menu`, `tabs`, `accordion`, `pager`, `crumbs`, `grid` (sortable table: `head`, `num`, `data` rows), `person`, `badges`, `toast`, `dialog` (`open t s yes no`, `sheet: true` for a bottom sheet, `blocks` inside), `track`, `skeleton`, `state` (`kind` of `empty error success offline`), `offline`, `mode`, `two`. Charts: `charts.md`.

Any block takes `width`: `half`, `wide` or `third` on desktop.

A phone screen holds a top block and two or three more. If the check says content goes under the bar, that is only a problem when the main action is what got hidden.

Never leave sample content in: names, prices, ratings, addresses and phone numbers must be real or plainly marked as examples.
