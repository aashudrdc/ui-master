# Improve an existing UI

1. **See it.** `node S/scripts/shoot.js <url or file> ui-before`. It makes phone and desktop pictures and lists faults. For a native app take emulator screenshots.
2. **Find what it already has**: brand colour, font, component library, theme file. Keep the brand colour. Work inside their system, not beside it.
3. **Choose one theme**: `ui.py make "<what it is>" --accent "<brand colour>" --no-shots --out ui-design`. Take tokens and recipes from there.
4. **Fix in this order.** Early ones change the most.
   1. What is this and what do I press? One clear title, one main button with a verb and an icon, near the thumb on a phone.
   2. Touchable things look touchable: raised buttons and icons, pressed-in fields, visible pressed, focus, disabled and loading states.
   3. Every icon gets a word.
   4. Text size and contrast.
   5. Spacing: 8px steps, related things close, equal side margins, no dead gaps, no cards inside cards.
   6. One accent for actions, solid colours for categories, two fonts at most.
   7. A real object or picture on the main screen.
   8. Empty, loading and error screens: say what happened and give the next button.
   9. Words: short and spoken. Cut slogans and repeats.
5. **Change shared parts first**: theme file, Button, Card, Input, Nav. Then screens. Do not rename routes, props, test ids or form names.
6. **Prove it.** Shoot again to `ui-after`, compare, run the project's own tests, click the main path. Show before and after side by side and say in two or three lines what changed.

No approval is needed for this. Stop to ask only if the change would remove a feature or change the brand itself.
