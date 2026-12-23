# UI Master 2: design and animation

Just say what you need: "Make an app for Sharma Grocery" or "Add next-level animation to my website". The agent works out the rest, builds it, then looks at its own work and improves it.

It picks the theme, colours, buttons, icons and layout, shows you a finished picture, and builds it after you say yes. New in version 2: **Motion Master**, which animates a whole website with 3D, scroll, text, character and slider effects.

![A design made by UI Master](docs/sample.jpg)

## How to use

### Claude Code
```
/plugin marketplace add aashudrdc/ui-master
/plugin install ui-master@ui-master
```
Already have an older version? Run `/plugin marketplace update ui-master`, then update the plugin.

### Claude app (claude.ai)
Download both files, then upload them under Skills in Claude's settings:
- [ui-master.skill](https://github.com/aashudrdc/ui-master/raw/main/download/ui-master.skill) (design)
- [motion-master.skill](https://github.com/aashudrdc/ui-master/raw/main/download/motion-master.skill) (animation)

### ChatGPT, Gemini, Cursor or any other AI
Copy all of [UI-MASTER-for-any-AI.md](UI-MASTER-for-any-AI.md) (design) or [MOTION-MASTER-for-any-AI.md](MOTION-MASTER-for-any-AI.md) (animation) and paste it at the start of a chat. You can also save it in your project as `AGENTS.md`, `.cursorrules` or `GEMINI.md`.

### For pictures and films (once)
```
npm i -g playwright && npx playwright install chromium
```

## What is inside

**Design**
- `skills/ui-master`: the rules, 40 themes and the design engine
- `agents/ui-master`: the main agent, for new designs and for improving an existing UI
- `agents/ui-critic`: looks for faults through a customer's eyes
- `agents/ui-builder`: turns the approved design into real code

**Animation**
- `skills/motion-master`: over 7,000 animation combinations with a page to pick from (3D, scroll, 34 kinds of sliders, mouse, text, liquid, characters, buttons, page transitions), a complete website template, a gallery, and a recorder that shows an animation frame by frame
- `agents/motion-master`: first asks what you want (simple, premium or master; the feel; where; anything special), then animates the whole website together
- `agents/motion-builder`: builds one page or one big scene
- `agents/motion-critic`: watches the film and reports what is weak

The sample shops, demo pages and theme names are Indian, and their sample text is in Hinglish. The agents are told to write your design in your own language.

## License

The project's own code is MIT, by [Aashish Kumar](https://github.com/aashudrdc). Fonts, icons, emoji and animation libraries keep their own licenses. GSAP is not MIT: it has [its own free license](https://gsap.com/standard-license). Full list: [LICENCES.md](skills/motion-master/assets/LICENCES.md).
