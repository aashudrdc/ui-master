# Which chart

| Block | Use it for | Not for |
|---|---|---|
| `bars` | comparing up to 8 things or days | long names: use `list` |
| `line` | change over time, 5 points or more | things that have no order |
| `area` | one amount over time where size matters | several lines on top of each other |
| `stacked` | parts of a total, over time | more than 4 parts |
| `donut` | 2 to 5 parts of one whole | exact comparison: use `bars` |
| `spark` | the trend beside one number | reading values |
| `ring` | one share of a goal | several goals: use `meters` |
| `funnel` | people lost at each step | anything not in steps |
| `heat` | busy hours by day | fewer than 20 cells |
| `dial` | one live amount with a clear end | a plain count |

One number does not need a chart. Show the number.

Data: `line`, `area` and `spark` take `data` of `{t, v}`. `stacked` takes `parts` (names) and `data` of `{t, v:[...]}`. `donut` and `funnel` take `{t, v}`. `ring` takes `v` 0 to 100, `t`, `s`. `heat` takes `cols` and `data` of `{t, v:[...]}`. All take `h`, and `unit` such as `"₹"`.

Each chart writes its values as text for screen readers, so the numbers must be true. Part names stand next to their colour, never colour alone.
