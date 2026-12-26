# No 3D model yet?

| Way | Good for | Honest limits |
|---|---|---|
| Maker's or supplier's CAD file | machines, furniture, appliances | ask first, it is often free. Needs converting to `.glb` and usually far fewer triangles |
| Phone scan | shoes, toys, food, statues | poor with glass, chrome, plain white and thin parts. Needs even light and a slow walk around it |
| AI from one photo | quick mock-ups, simple solid things | the back is guessed. Text and logos come out wrong. Do not sell from it without checking against the real product |
| 3D designer | the main product, anything exact | costs money and days. Ask for: `.glb`, real size in metres, named parts, one material for each colour choice, under 1.5 MB |
| Made from code | boxes, bottles, simple appliances | clean and tiny, but simplified. Copy the way `chair` is made in `assets/product.js` |
| Free model sites | props, backgrounds | read each licence: some forbid shops, some need a credit. It is never your exact product |

A few good photos, or a short turning video, often sell better than a poor model. Say so when it is true.

When the file is here:

```bash
python3 S/scripts/motion.py model chair.glb
```

It says how heavy the file is, names its parts and animations, and prints the command that makes it smaller. Open the smaller file and look at it before using it.
