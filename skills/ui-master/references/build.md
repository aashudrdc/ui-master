# Build it in the real project

The approved picture came from working HTML and CSS. Carry the numbers over, do not redraw from memory.

**HTML, PHP, Laravel, WordPress, Shopify, Vue, Svelte, Next, React.** Copy `ui-design/ui/` into the public folder and load `style.css` once. Copy the markup of each block from `home.html` and `detail.html` into components: Button, IconTile, Card, Field, Nav, ProductCard. Keep the class names. Put `web`, `app` or `dash` and the `data-` settings on `body` as in the file. The class names are short, so if the project has its own `.card` or `.b`, wrap the UI and the CSS in one parent class.

**Tailwind.** Load `style.css` in the `components` layer and use its classes for button, icon, card and field, with Tailwind for layout. Long shadows written as utilities get out of step.

**React Native.** Colours and radii as in the CSS. `expo-linear-gradient` for the fill, `boxShadow` with `inset` on the new architecture, otherwise a deep-coloured View 4px lower behind the button. Move it 3px down in `Pressable` when pressed. `expo-blur` for glass. Load the woff2 fonts as ttf from the same family.

**Flutter.** One `RaisedTile` widget: `DecoratedBox` with `LinearGradient([l, m])` and two `BoxShadow`s (own colour, blur 20, y 12; `d`, blur 0, y 3), a white 60% top border line, `AnimatedContainer` for the press. Inner shadows need a `CustomPainter` or a second gradient. `BackdropFilter` for glass. Put colours in a `ThemeExtension`.

**Android Compose.** `Modifier.drawBehind` for the deep edge, `Brush.verticalGradient(l, m)`, `Modifier.shadow(ambientColor, spotColor)` and an offset animated with `interactionSource`. **SwiftUI.** `LinearGradient` with `.shadow(.inner(...))` in a `ButtonStyle`; use the system's glass effect where the target allows it.

Icons are Material Symbols (Apache 2.0), objects are Fluent Emoji (MIT), fonts are open licences. The licence files are in `ui/`; keep them. Use the shop's own product photos where they exist, on the pressed-in tray.

Before saying it is done: real data in, long names tested, loading, empty and error states made, keyboard focus visible, `prefers-reduced-motion` respected, and new pictures compared with the approved one.
