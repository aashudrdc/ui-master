# UI Master 3: design, animation and 3D

Say what you need in one line: "Make an app for Sharma Grocery". You get a finished design as real HTML and CSS, checked by measuring, with one question: is this design okay?

![Eight designs, each made from one line](docs/examples.jpg)

Each picture came from one line. The lines are in [examples](examples/README.md).

## Install

**Claude Code**
```
/plugin marketplace add aashudrdc/ui-master
/plugin install ui-master@ui-master
```
Already have an older version? Run `/plugin marketplace update ui-master`, then update the plugin.

**Claude app (claude.ai).** Download, then upload under Skills in Claude's settings: [ui-master.skill](https://github.com/aashudrdc/ui-master/raw/main/download/ui-master.skill) (design), [motion-master.skill](https://github.com/aashudrdc/ui-master/raw/main/download/motion-master.skill) (animation and 3D), [ai-company.skill](https://github.com/aashudrdc/ui-master/raw/main/download/ai-company.skill) (many agents on one job).

**ChatGPT, Gemini, Cursor or any other AI.** Paste [UI-MASTER-for-any-AI.md](UI-MASTER-for-any-AI.md) or [MOTION-MASTER-for-any-AI.md](MOTION-MASTER-for-any-AI.md) at the start of a chat, or save it as `AGENTS.md`, `.cursorrules` or `GEMINI.md`.

**For pictures and checks, once:** `npm i -g playwright && npx playwright install chromium`

## What it does

**Design: `ui-master`**
- Knows <!--n:kinds-->114<!--/n--> kinds of business, in English, Hinglish and Hindi, each with its own words, prices and pictures. When it is not sure it says so and shows its guesses
- <!--n:themes-->40<!--/n--> themes, each in light and dark
- <!--n:parts-->32<!--/n--> ready parts and charts in every state, and <!--n:screens-->11<!--/n--> ready screens such as login, cart and order tracking
- An audit that opens the page and measures it: seven screen widths, keyboard, text at double size, every button state in both modes, long names, reduced motion, sample words left in
- Guides for <!--n:guides-->14<!--/n--> frameworks, from WordPress to Flutter. Each says whether its code was run

![Six themes in light and dark](docs/modes.jpg)

**Animation and 3D: `motion-master`**
- Over 7,000 animation combinations, 34 kinds of sliders, 3D and scroll scenes
- A product viewer for shops: turn, zoom, tap a point, change colour, and on phones see it in the room

![Three products to turn, made from code](docs/product-3d.jpg)

**Many agents: `ai-company`**
- Plans a large job, splits it among agents, checks the results. Works alone too, and says so

## Say one word

| Word | What happens |
|---|---|
| `polish` | same design, finer |
| `simple` | less to look at, no feature lost |
| `bold` / `calm` | stronger / quieter |
| `mobile` | phone layout only |
| `dark` | adds the other mode |
| `words` | clearer text |
| `states` | adds loading, empty and error |
| `check` | report only, changes nothing |
| `match` | all pages in one style |

Ordinary sentences work too: "thoda simple karo", "mobile pe theek karo", "sirf batao kya galat hai".

## Without an AI

```bash
python3 skills/ui-master/scripts/ui.py make "salon app" --out ui-design
python3 skills/ui-master/scripts/ui.py ideas "salon app" -n 6 --out ui-ideas    # then open ui-ideas/compare.html
node skills/ui-master/scripts/audit.js ui-design
python3 skills/motion-master/scripts/motion.py products demo                    # 3D product page
```

## Honest limits

- The words and prices in a new design are samples. Replace them. `audit.js --final` fails while any are left.
- On <!--n:briefs-->386<!--/n--> test briefs the right business is found in at least 95%. On wording it had never met, the first try was 86%.
- The audit cannot tell whether a design is beautiful or a sentence is true. Look at it.
- 3D was tested in a computer's browser, not on real phones. "See in your room" needs your own `.glb` file and a test on your phone.
- The dark and light partners are made by rule from each theme's own colours, not drawn one by one.

## Help and changes

[What changed](CHANGELOG.md) · [What comes next](UPGRADE-STATUS.md) · [How to help](CONTRIBUTING.md) · [Safety](SECURITY.md)

## License

The project's own code is MIT, by [Aashish Kumar](https://github.com/aashudrdc). Fonts, icons, emoji and libraries keep their own licenses. GSAP is not MIT: it has [its own free license](https://gsap.com/standard-license). Full list: [LICENCES.md](skills/motion-master/assets/LICENCES.md).
