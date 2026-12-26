# Dark: add the other mode

**People say:** "dark mode lagao", "raat wala mode"

**May change:** surfaces, rims, shadows and text colours in the new mode; an optional switch.

**Must not change:** the mode that exists now.

**How:** Set `"mode": "auto"` and, for a switch, `"toggle": true` in `spec.json`, then `ui.py build`. In a project without a spec, make the partner surfaces from its own hue; never invert colours or pictures.

**Prove it:** pictures before and after, and `audit.js` with no new `FIX` line. Say in two lines what changed.
