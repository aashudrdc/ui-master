# Safety

**What the scripts do**

| Script | Reads | Writes | Network |
|---|---|---|---|
| `ui.py` | its own `assets`, your `spec.json` and `art/` | only the folder you give with `--out` | none |
| `shoot.js`, `audit.js`, `film.js` | the page you name | pictures, in the folder you name | opens only the page you name, and what that page loads |
| `motion.py` | its own `assets`, the `.glb` or pages you name | your project's `motion/` folder; `wire` also edits the pages you list | none |
| `board.py` | `company/` | `company/` | none |

`ui.py build` deletes and makes again the `ui/` folder inside the design folder. Keep your own files somewhere else.

**What a finished page loads.** Nothing from other sites, with one exception: "See in your room" loads Google's `model-viewer` from jsDelivr when a visitor taps it. You can host it yourself, see `references/shop.md`. The light and dark switch keeps one word in the browser's `localStorage`. There is no tracking.

**Found a problem?** Use "Report a vulnerability" under the Security tab if it is there. Otherwise open an issue that says only that you found a safety problem, without the details.
