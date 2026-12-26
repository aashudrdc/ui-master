# Build it in the real project

The approved picture came from working HTML and CSS. Carry it over, do not redraw it from memory. Read the one file for the project's framework.

| Project | Read | Code here |
|---|---|---|
| HTML and PHP | [build/html-php.md](build/html-php.md) | tested |
| WordPress and WooCommerce | [build/wordpress.md](build/wordpress.md) | not run |
| Shopify | [build/shopify.md](build/shopify.md) | not run |
| Laravel Blade | [build/laravel.md](build/laravel.md) | not run |
| React | [build/react.md](build/react.md) | tested |
| Next.js | [build/next.md](build/next.md) | not run |
| Vue and Nuxt | [build/vue-nuxt.md](build/vue-nuxt.md) | tested |
| Svelte | [build/svelte.md](build/svelte.md) | tested |
| Tailwind | [build/tailwind.md](build/tailwind.md) | not run |
| shadcn/ui | [build/shadcn.md](build/shadcn.md) | not run |
| React Native | [build/react-native.md](build/react-native.md) | not run |
| Flutter | [build/flutter.md](build/flutter.md) | not run |
| Jetpack Compose | [build/compose.md](build/compose.md) | not run |
| SwiftUI | [build/swiftui.md](build/swiftui.md) | not run |

**Anything that makes HTML:** `ui-design/ui/` is ready for production. Load `style.css` once, copy the markup of each block into components, keep the class names. The names are short, so if the project has its own `.card` or `.row`, wrap both in one parent class.

**Native apps:** `ui.py tokens ui-design` writes the colours, radii and fonts. Draw the raised button from three tones: light top, main, deep edge 4px lower. It moves down by that edge when pressed.

Icons are Material Symbols (Apache 2.0), objects are Fluent Emoji (MIT), fonts have open licences. The licence files are in `ui/`; keep them. Use the shop's own product photos where they exist, on the pressed-in tray.

Before you say it is done: real words and data, long names, loading, empty and error states, visible keyboard focus, reduced motion. Then `node S/scripts/audit.js http://localhost:3000 --final` and a new picture beside the approved one.
