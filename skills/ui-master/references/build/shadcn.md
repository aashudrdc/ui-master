# shadcn/ui

> **Not run** here, and not compared with this month's docs. Check version-sensitive lines in the official docs, build it and look before you call it done.

Keep their behaviour, bring our look. Use `ui.py tokens ui-design` and map the values in `globals.css`:

```css
:root{
  --background: <page>; --foreground: <text>; --card: <surface>; --card-foreground: <text>;
  --popover: <surface>; --popover-foreground: <text>;
  --primary: <accent>; --primary-foreground: <on-accent>; --secondary: <sunk>; --secondary-foreground: <text>;
  --muted: <sunk>; --muted-foreground: <text-soft>; --destructive: <danger>;
  --border: <sunk>; --input: <sunk>; --ring: <accent-deep>; --radius: 1rem;
}
```

Replace each `<name>` with the value from `tokens/tokens.css`. Then add the raised look in `components/ui/button.tsx`, in the `default` variant:

```tsx
default: "bg-primary text-primary-foreground shadow-[var(--raise)] active:translate-y-[3px] active:shadow-[var(--press)]",
```
```css
:root{--raise:0 0 0 1px var(--deep),0 4px 0 1px var(--deep),0 12px 18px color-mix(in srgb,var(--primary) 35%,transparent),inset 0 1.5px 0 rgb(255 255 255/.45);--press:0 0 0 1px var(--deep),inset 0 5px 9px var(--deep);--deep:<accent-deep>}
```

Card: a `shadow` of `0 12px 22px` in the page's own hue at 15%, no border. Input: `min-h-14`, `--input` as background, inner shadow. Nav: `NavigationMenu` or plain links. Dialog: theirs, it already keeps and returns focus.

**Modes.** They use the `.dark` class. Put the partner values there.

## Three common mistakes

1. Adding `style.css` as well: two designs then fight. Choose one of them.
2. Older projects keep colours as `H S% L%` numbers inside `hsl()`. Look before pasting hex.
3. `h-9` buttons are too low for thumbs. Use 48px or more on phones.
