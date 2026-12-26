# Tailwind

> **Not run** here, and not compared with this month's docs. Check version-sensitive lines in the official docs, build it and look before you call it done.

Make the tokens first: `ui.py tokens ui-design`. It writes `tokens/tailwind.css` for Tailwind 4.

```css
@import "tailwindcss";
@import "./ui/style.css" layer(components);
@import "./tokens/tailwind.css";
```

Our classes make the look, Tailwind does the layout:

```html
<button class="bt w-full md:w-auto"><span>Order now</span></button>
<div class="card flex gap-3"><b class="t">Tomatoes</b><span class="pr ml-auto">₹28</span></div>
<label class="lb" for="n">Name</label><span class="fld"><input id="n"></span>
<nav class="nav"> ... </nav>
<dialog class="pop"> ... </dialog>
<p class="text-text-soft bg-surface rounded-card p-4">The colours are there as utilities too.</p>
```

**Modes.** To make `dark:` follow our switch: `@custom-variant dark (&:where([data-mode=dark], [data-mode=dark] *));`

**Tailwind 3.** Use the values of `tokens.css` in `theme.extend.colors`, and load `style.css` before the utilities.

## Three common mistakes

1. Rewriting the long shadows as utilities: they get out of step with each other.
2. Loading `style.css` after the utilities without a layer: then `p-4` on a card does nothing.
3. Tailwind already has `.row-*` and `.grid`, but not `.card` or `.bt`. A plugin such as daisyUI does have `.card`: prefix one of them.
