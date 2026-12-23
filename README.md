# UI Master 2: design aur animation

Bas bolo kya chahiye. "Sharma Kirana ke liye app banao" ya "meri website me next level animation lagao". Baaki agent khud sochega, banayega aur khud dekhkar sudharega.

*Tell it what you are building. It picks the theme, colours, buttons, icons and layout, shows a finished picture, and builds it after you say yes. New in version 2: Motion Master, which animates a whole website with 3D, scroll, text, character and slider effects.*

![UI Master ka banaya design](docs/sample.jpg)

## Kaise use karein / How to use

### Claude Code
```
/plugin marketplace add aashudrdc/ui-master
/plugin install ui-master@ui-master
```
Purana version laga hai? `/plugin marketplace update ui-master` chalao, phir plugin update karo.

### Claude app (claude.ai)
Dono download karo, phir Claude ki settings me Skills me upload karo:
- [ui-master.skill](https://github.com/aashudrdc/ui-master/raw/main/download/ui-master.skill) (design)
- [motion-master.skill](https://github.com/aashudrdc/ui-master/raw/main/download/motion-master.skill) (animation)

### ChatGPT, Gemini, Cursor ya koi bhi AI
[UI-MASTER-har-AI-ke-liye.md](UI-MASTER-har-AI-ke-liye.md) (design) ya [MOTION-MASTER-har-AI-ke-liye.md](MOTION-MASTER-har-AI-ke-liye.md) (animation) poori copy karke chat ke shuru me paste karo, ya use `AGENTS.md`, `.cursorrules` ya `GEMINI.md` naam se project me rakho.

### Tasveer aur film ke liye (ek baar)
```
npm i -g playwright && npx playwright install chromium
```

## Andar kya hai

**Design**
- `skills/ui-master`: rules, 40 theme aur design engine
- `agents/ui-master`, `ui-critic`, `ui-builder`

**Animation**
- `skills/motion-master`: 7,000 se zyada animation combinations, chunne ke page ke saath (3D, scroll, 34 tarah ke slider, mouse, text, liquid, character, button, page transition), poori website ka template, gallery, aur recorder jo animation ko frame karke dikhata hai
- `agents/motion-master`: pehle poochta hai (simple, premium ya master; kaisa andaaz; kahan; kya khaas), phir poori website par ek saath lagata hai
- `agents/motion-builder`: ek page ya ek bada scene banata hai
- `agents/motion-critic`: film dekhkar kami batata hai

## License

Apna code MIT. Banaya [Aashish Kumar](https://github.com/aashudrdc) ne. Fonts, icons, emoji aur animation libraries apni-apni license ke saath hain. GSAP MIT nahi hai: uski [apni free license](https://gsap.com/standard-license) hai. Poori list: [LICENCES.md](skills/motion-master/assets/LICENCES.md).
