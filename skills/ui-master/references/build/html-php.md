# HTML and PHP

> This is the markup the engine itself writes and tests.

**Load it.** Copy `ui-design/ui/` to the public folder.

```html
<html lang="en">
<head><link rel="stylesheet" href="/ui/style.css"></head>
<body class="web"> ... <script src="/ui/ui.js"></script></body>
```

`body` takes `app`, `web` or `dash`, plus the `data-ic`, `data-cor`, `data-den`, `data-nav` settings from the approved page.

```html
<!-- Button -->
<button class="bt"><i class="bk"><!-- svg.i --></i><span>Order now</span></button>
<button class="bt two">Second choice</button>
<button class="bt" aria-busy="true"><i class="spin"></i><span>Sending</span></button>
<!-- Card -->
<div class="card row"><span class="ic gr" style="--sz:56px"><!-- svg.i --></span><span class="g"><b class="t">Tomatoes</b><small>1 kilo</small></span><span class="pr">₹28</span></div>
<!-- Field -->
<label class="lb" for="ph">Phone number</label>
<span class="fld"><input id="ph" inputmode="numeric" aria-invalid="true" aria-describedby="ph-e"></span>
<p class="hint bad" id="ph-e">Enter all 10 digits</p>
<!-- Nav -->
<nav class="nav"><a class="on" aria-current="page" href="/"><span><!-- svg.i --></span>Home</a><a href="/orders"><span><!-- svg.i --></span>Orders</a></nav>
<!-- Dialog -->
<button class="bt two" data-open="sure">Cancel order</button>
<dialog class="pop" id="sure" aria-labelledby="sure-t"><h2 id="sure-t">Cancel this order?</h2><div class="row2"><button class="bt bad" data-close>Cancel order</button><button class="bt two" data-close>Keep it</button></div></dialog>
```

**PHP.** Put each part in its own file and escape every value:

```php
<?php function e($v) { return htmlspecialchars((string) $v, ENT_QUOTES, 'UTF-8'); } ?>
<b class="t"><?= e($item['name']) ?></b>
```

**Modes.** Set `"mode": "auto"` in `spec.json`. The page needs the small script the engine puts in `<head>`; copy it with the page. Any button with `data-toggle-mode` switches.

## Three common mistakes

1. Leaving out `ui.js`: dialogs, tabs and switches then do nothing.
2. Copying `home.html` for each page. Make parts once and include them.
3. Printing user text without escaping it.
