# Brief for one agent

```
ROLE:        who you are
TASK:        one result, in one or two sentences
WHY:         how it fits the whole job
READ:        exact files to read first, always including company/CONTRACT.md
YOU OWN:     exact files you may change
DO NOT:      files and actions that are off limits. No push, publish, delete, spend or message.
FINISHED:    checks that must pass, with the exact commands
LIMIT:       stop after 3 tries at the same problem and report it
SUB-AGENTS:  allowed or not; if allowed, how many and for what
RETURN:      result / files changed / checks run with real output /
             what is not done or not sure   (15 lines or fewer)
```

A Team Lead gets the same brief plus the department's task list.

**Good:** "Write `src/cart.js`. Finished when `npm test cart` passes. You own only that file and `test/cart.test.js`."

**Weak:** "Work on the cart and make it better." No owner, no files, no way to know when it is done.
