# Shopify

> **Not run** here, and not compared with this month's docs. Check version-sensitive lines in the official docs, build it and look before you call it done.

**Load it.** Shopify's `assets` folder is flat. Upload the files from `ui/`, then in `layout/theme.liquid`:

```liquid
{{ 'style.css' | asset_url | stylesheet_tag }}
<script src="{{ 'ui.js' | asset_url }}" defer></script>
```

Fonts and pictures named in `style.css` load from the same place because their paths are relative.

**Card**, `snippets/ui-product.liquid`:

```liquid
<div class="card">
  <a class="well" href="{{ product.url }}">{{ product.featured_image | image_url: width: 500 | image_tag: loading: 'lazy', alt: product.featured_image.alt }}</a>
  <b class="t">{{ product.title | escape }}</b>
  <span class="pr">{{ product.price | money }}</span>
</div>
```

Use it with `{% render 'ui-product', product: product %}`.

**Button and Field**, in a product form:

```liquid
{% form 'product', product %}
  <input type="hidden" name="id" value="{{ product.selected_or_first_available_variant.id }}">
  <label class="lb" for="qty">Quantity</label>
  <span class="fld"><input id="qty" name="quantity" type="number" min="1" value="1"></span>
  <button class="bt" type="submit" {% unless product.available %}disabled{% endunless %}><span>{% if product.available %}Add to bag{% else %}Sold out{% endif %}</span></button>
{% endform %}
```

**Nav.**

```liquid
<nav class="nav">{% for link in linklists.main-menu.links limit: 4 %}<a href="{{ link.url }}"{% if link.active %} class="on" aria-current="page"{% endif %}>{{ link.title | escape }}</a>{% endfor %}</nav>
```

**Dialog.** The markup in `html-php.md`, inside a section.

**Modes.** Put the early script in `<head>`, above `content_for_header`.

## Three common mistakes

1. Working in the live theme. Duplicate it first.
2. Folders inside `assets`: they are not allowed.
3. Prices written as text. Always use the `money` filter.
