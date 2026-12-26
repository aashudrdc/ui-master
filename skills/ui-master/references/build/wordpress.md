# WordPress and WooCommerce

> **Not run** here, and not compared with this month's docs. Check version-sensitive lines in the official docs, build it and look before you call it done.

**Load it.** In a child theme, with `ui/` inside the theme folder:

```php
add_action('wp_enqueue_scripts', function () {
    $d = get_stylesheet_directory_uri() . '/ui/';
    $p = get_stylesheet_directory() . '/ui/';
    wp_enqueue_style('ui', $d . 'style.css', [], filemtime($p . 'style.css'));
    wp_enqueue_script('ui', $d . 'ui.js', [], filemtime($p . 'ui.js'), ['in_footer' => true]);
});
add_filter('body_class', fn($c) => [...$c, 'web']);
```

**Button, Card, Nav.** Use the markup in `html-php.md` inside template parts. A product card, in `woocommerce/content-product.php`:

```php
<?php defined('ABSPATH') || exit; global $product; if (!$product || !$product->is_visible()) return; ?>
<li <?php wc_product_class('card', $product); ?>>
  <a class="well" href="<?php the_permalink(); ?>"><?php echo $product->get_image(); ?></a>
  <b class="t"><?php the_title(); ?></b>
  <span class="pr"><?php echo $product->get_price_html(); ?></span>
  <?php woocommerce_template_loop_add_to_cart(['class' => 'bt fit button add_to_cart_button ajax_add_to_cart']); ?>
</li>
```

Menu: `wp_nav_menu` with a small `Walker_Nav_Menu` that prints `<a><span>icon</span>Label</a>`, or write the four links by hand.

**Field.** WooCommerce forms have their own markup. Style them instead of replacing the template:

```css
.woocommerce form .input-text,.woocommerce form select{min-height:58px;padding:0 18px;border-radius:calc(var(--cr)*.9);background:var(--fld);box-shadow:var(--fsh);color:var(--ink)}
```

**Dialog.** The `<dialog class="pop">` markup in a Custom HTML block or template part.

**Modes.** Print the engine's early script on `wp_head` with priority 1.

## Three common mistakes

1. Editing the parent theme: the next update removes it.
2. Class names `card`, `row`, `nav` also exist in many themes and builders. Wrap the design: in the CSS, `@scope (.ui) { ... }`, or prefix the names.
3. A cache plugin that serves old CSS. Clear it, and look while logged out.
