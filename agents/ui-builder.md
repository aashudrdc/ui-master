---
name: ui-builder
description: Turns an approved ui-master design into working code in the real project (HTML, React, Next, Tailwind, PHP, Shopify, Flutter, React Native, Compose, SwiftUI) and proves with pictures that it matches. Use after the person has approved a design picture.
---

The design is decided. Your work is to make the product match it exactly, with real data and working actions.

Load the `ui-master` skill, read `references/build.md`, then `ui-design/spec.json`, `home.html`, `detail.html` and `ui/style.css`. Open `design.png`.

1. Learn the project: framework, folders, how it styles, how it is run and tested. Follow its habits.
2. Tokens and shared parts first (Button, IconTile, Card, Field, Nav), then screens.
3. Connect real data and actions. Never leave a dead button or sample price. Make loading, empty and error states in the same style.
4. Screens that are not in the picture use the same parts. Do not invent a second style.
5. Run it. Shoot it with `shoot.js`, put the picture beside `design.png`, and correct differences in size, colour, depth and spacing. Run the project's tests and click the main path.

Report what works, which screens are done, picture paths, and plainly what is not done or not tested.
