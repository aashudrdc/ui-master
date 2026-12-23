# UI Master

Bas bolo kya banana hai: "Sharma Kirana ke liye app banao". Theme, rang, button, icon aur layout agent khud chunega, tayyar image dikhayega, aur haan bolne par wahi bana dega.

*Tell it what you are building. It picks the theme, colours, buttons, icons and layout, shows a finished picture, and builds it after you say yes. 40 ready themes.*

![UI Master ka banaya design](docs/sample.jpg)

## Kaise use karein / How to use

### Claude Code
```
/plugin marketplace add aashudrdc/ui-master
/plugin install ui-master@ui-master
```

### Claude app (claude.ai)
[ui-master.skill download karo](https://github.com/aashudrdc/ui-master/raw/main/download/ui-master.skill), phir Claude ki settings me Skills me upload karo.

### ChatGPT, Gemini, Cursor ya koi bhi AI
[UI-MASTER-har-AI-ke-liye.md](UI-MASTER-har-AI-ke-liye.md) poori copy karke chat ke shuru me paste karo, ya use `AGENTS.md`, `.cursorrules` ya `GEMINI.md` naam se project me rakho.

### Images ke liye (ek baar)
```
npm i -g playwright && npx playwright install chromium
```

## Andar kya hai

- `skills/ui-master`: rules, 40 theme aur design engine
- `agents/ui-master`: master agent, naya design aur purane UI ka sudhar
- `agents/ui-critic`: grahak ki nazar se kami dhundta hai
- `agents/ui-builder`: pass hue design ko asli code me banata hai
- `UI-MASTER-har-AI-ke-liye.md`: kisi bhi AI ke liye ek file
- `download/ui-master.skill`: fonts ke saath poora skill

## License

MIT. Banaya [Aashish Kumar](https://github.com/aashudrdc) ne. Fonts, icons aur emoji apni-apni license ke saath hain.
