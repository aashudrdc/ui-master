# States: loading, empty, error

**People say:** "loading nahi dikhta", "khaali page", "error aaye to?"

**May change:** adds loading, empty, error, success, offline and disabled where they are missing.

**Must not change:** the normal state.

**How:** For each screen that loads data list the five moments, then use `skeleton`, `state` and `offline` blocks or the same markup from `ui.py parts`. Try each one by forcing it.

**Prove it:** pictures before and after, and `audit.js` with no new `FIX` line. Say in two lines what changed.
