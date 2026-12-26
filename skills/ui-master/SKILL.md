---
name: ui-master
description: Designs and refines the look of any app, website, online shop, admin panel or dashboard in the owner's approved style - raised, touchable buttons and icons, 3D objects, instantly clear labels - with 40 ready themes (fun, desi, glass, One UI and professional). Picks theme, colours, fonts and layout by itself and shows a finished picture before building. Use whenever someone asks to make, design, build or improve an app, website, page, screen, store, dashboard, button, icon, theme or UI, or says "UI banao", "design do", "website banao", "app banao", "iska UI sudharo", "acha nahi lag raha", even if they never mention design. Not for games.
---

# UI Master

The person should not have to think about UI. You decide the design, show it finished, and build it. They have already approved the style, so do not offer a menu of styles and do not ask about colours, fonts, layout or mood.

`S` below is this skill's folder. Every command is `python3 S/scripts/ui.py ...`.

## New app, website, shop or dashboard

1. **Read the project.** Take the real name, products, prices, language and brand colour from the request, the repo and any files. Ask only if you cannot tell what the business is.
2. **Make the design.**
   ```bash
   python3 S/scripts/ui.py make "kirana delivery app" --name "Sharma Store" --out ui-design
   ```
   It picks the kind of business, theme, blocks, phone and desktop layouts, writes real HTML and CSS, checks it and makes `ui-design/design.png`. Add `--pro` for office, bank, legal, medical, government or B2B work. Add `--accent "#0a7d5a"` if there is a brand colour. Add `--as web` or `app` or `dash` if the words did not make it clear.
3. **Put in the real content.** The engine fills in sample words, prices and people. Edit `ui-design/spec.json` so every word belongs to this project, then run `ui.py build ui-design`. If the output said `NOT SURE`, look at its guesses and choose with `--kind`. If it said `NOT RECOGNISED`, rewrite all of it. See `references/spec.md`, also for using their own product pictures. More screens: `ui.py add ui-design login otp cart checkout track` (also `signup results filters profile settings 404`). Every single part in every state: `ui.py parts --theme N`. Charts: `references/charts.md`. Light and dark: `--look auto --toggle`.
4. **Look at `design.png` yourself.** Judge it as a stranger: is it clear in two seconds what this is and what to press? Fix what is weak and build again. The checks must end with `All checks passed`. Before you hand it over run `node S/scripts/audit.js ui-design --final`: it measures widths, keyboard, states, both modes and sample words left in.
5. **Show the picture and ask one thing**: "Is this design okay? Say yes and I will build it exactly like this." (in the person's language) Say in one line what it is. This is the only question. Skip it if they said to build directly.
6. **Build from the approved files.** `ui-design/ui/style.css`, the fonts and the pictures are production files: use them as they are. For the project's own framework read `references/build.md`. Colours for other tools: `ui.py tokens ui-design`. Then shoot the running app and compare it with the approved picture:
   ```bash
   node S/scripts/shoot.js http://localhost:3000 ui-shots
   ```

They asked for choices, or did not like the first one: `ui.py ideas "same words" -n 6 --out ui-ideas` puts six different finished designs in one picture. It also writes `compare.html`, which they can open to see each design live, in light and dark. Add `--wild` for bolder mixes. Their pick is a number; copy that `idea-N` folder to `ui-design` and carry on.

## Existing UI: improve it

Read `references/refine.md` and do it without asking. Take before pictures, fix, take after pictures, show both. Keep features, words, links and data working; change only how it looks and reads.

They sent a picture and want the same feeling: `references/screenshot.md`.

## One-word requests

Each has a file in `references/commands/` that says what may and may not change. Read it, then do it. They also come as ordinary sentences.

| Word | Also said as |
|---|---|
| `polish` | "polish karo", "make it cleaner" |
| `simple` | "thoda simple karo", "too busy" |
| `bold` | "aur dumdaar banao", "make it pop" |
| `calm` | "shaant look", "less loud" |
| `mobile` | "mobile pe theek karo" |
| `dark` | "dark mode lagao" |
| `words` | "text samajh nahi aata" |
| `states` | "loading nahi dikhta", "error aaye to?" |
| `check` | "sirf batao kya galat hai": report only, change nothing |
| `match` | "sab page ek jaise karo" |

## Movement

For a website, or when they want it alive, 3D or premium, load the `motion-master` skill after the design is settled. It brings tested animation in the same clay look. Without it: a springy press on every button and nothing else.

## Every later screen

Keep `ui-design/spec.json` in the project. It is the memory: same theme, accent, font and button on every new screen. Never start a second style in one project.

## What makes this style

These come from what the owner approved and rejected.

- **Raised, not flat.** Every button and icon has a light top edge, a darker lower edge and a soft shadow below in its own colour, and sinks when pressed. Fields and picture trays are pressed in. That contrast shows what can be touched.
- **Clear at a glance.** Every icon has a word under it. The main button is one per screen, with an icon and a verb: "Order now", "Book a time". The header says the name and, in a few words, what it is.
- **Real things, large.** One 3D object or picture carries the screen. Icons in different solid colours, one meaning each.
- **Human words.** Short, spoken, in the person's language. No slogans, no made-up reviews, awards or customer numbers, no small capital labels above headings, no 01/02/03 decoration.
- **Full but calm.** The first screen is a finished product, not a slogan and empty space. One accent colour for actions.
- **Readable.** Body text 16px or more, small text 14px or more, contrast 4.5 or more, touch areas 44px or more, nothing cut or scrolling sideways at 320px.
- **No photo-website look.** Big stock photos with thin text over them were rejected as "AI feel".

## Themes

`ui.py themes` lists all 40. The engine chooses well by itself; override with `--theme` only for a reason.

- 01 to 20 and 61 to 70 are the approved originals: clay, glass, One UI, water drops, ticket, truck art, denim, chalk, comic, wedding, chrome, keycaps and more.
- 71 to 80 are professional: Office Saaf, Bahi Khata, Graphite, Clinic, Vakeel, Studio White, Janseva, Control Room, Khet, Sheesha Office.

`ui.py kinds` lists the businesses it knows. Other lists: `ui.py accents | icons | objects | blocks | count`.

## If something is missing

- No Playwright: the design is still written. Open `home.html` in any browser tool and look there; `shoot.js` prints the install command.
- No Python: copy `assets/base.css` and one file from `assets/themes/`, and follow `references/recipe.md`.
- Subagents available: `ui-critic` gives a fresh pair of eyes before you show the picture.
