# How to help

1. Make a branch. Change only what the change needs.
2. Run `python3 tests/run.py`. It must pass.
3. If you changed a skill, run `python3 tools/build.py`. It makes the any-AI guide, the numbers in the README and the `.skill` files again.
4. For anything you can see, add a picture from before and after to the pull request.

**A new kind of business:** add it to `skills/ui-master/assets/kinds.txt` with its own words and believable prices, and add briefs to `tests/briefs.txt` first. Do not use a test sentence as a keyword. No invented customer numbers, reviews or awards.

**A new check:** add one good page and one page broken only in that way to `tests/make_pages.py`.

**Rules:** `ui.py` uses only Python's standard library, 3.9 or newer. Everything in the repo is in English; Hinglish search words stay. Do not paste in other people's files. If something must be reused, name its licence in the pull request.
