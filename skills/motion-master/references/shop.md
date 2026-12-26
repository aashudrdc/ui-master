# Product viewer in a shop

```html
<link rel="stylesheet" href="motion/motion.css">
<div id="chair" data-3d="product" data-3d-src="chair.glb" data-3d-name="Oak chair" data-3d-about="Four legs, cotton seat"
     data-3d-poster="chair.webp" data-3d-ar style="position:relative;height:440px">
  <button data-spot-part="Seat" data-spot-view="-25 30 1.8">Seat<span>Cotton. The cover can be washed.</span></button>
</div>
<div data-variants-for="chair">
  <button data-variant="oak" aria-pressed="true" data-set="Legs:wood">Oak</button>
  <button data-variant="black" aria-pressed="false" data-set="Legs:matte/#222222;Seat:#c9302c">Black, red seat</button>
</div>
<script src="motion/stage.js"></script>
```

`motion.py add PROJECT product` copies what is needed. `motion.py products FOLDER` makes a page with three working products.

| Setting | Meaning |
|---|---|
| `data-3d-src` | your `.glb`. Run `motion.py model FILE.glb` first |
| `data-3d-model` | `chair`, `shoe` or `purifier`: samples made from code, for a mock-up |
| `data-3d-view` | start view: turn, tilt, zoom, such as `-28 10 1` |
| `data-3d-poster` | picture shown before the 3D and when 3D is not possible |
| `data-3d-stay` | no slow turning at the start |
| `data-3d-play` | name of an animation in the file, tied to scroll; `data-3d-play-by="loop"` repeats it |
| `data-spot-part` | part name to point at; `data-spot="x y z"` moves the point, in the model's own units. Without a part it is a place in the model |
| `data-spot-view` | where the camera goes when the point is tapped |
| `data-set` | `Part:value;Part:value`. Value: a colour, a finish, finish/colour, `hide` or `show` |

Finishes: `steel chrome gold wood walnut fabric leather ceramic matte glossy glass`. A part is found by its name or its material's name.

Other languages: set `window.PRODUCT_WORDS = {room: "...", load: "...", fail: "...", again: "..."}` before `stage.js`. The keys are at the top of `product.js`.

## Choice in the shop and choice in the viewer

Viewer to shop: the box sends `3d:variant` with `detail.id`. Shop to viewer: send it `3d:set`.

**WooCommerce.** Upload the `motion` folder to the child theme. Put the markup in the product page template or a Custom HTML block. Give each `data-variant` the same value as the attribute option:

```js
const box = document.getElementById('chair'), form = jQuery('form.variations_form'), field = form.find('[name=attribute_pa_colour]');
box.addEventListener('3d:variant', e => { if (field.val() !== e.detail.id) field.val(e.detail.id).trigger('change') });
field.on('change', () => box.dispatchEvent(new CustomEvent('3d:set', {detail: {id: field.val()}})));
```

`attribute_pa_colour` is an example: use the real `name` of the select. WordPress refuses `.glb` uploads by default. Put the file in the theme folder, or allow the type with the `upload_mimes` filter.

**Shopify.** Put the files in `assets/` and load them with `asset_url`. Shopify keeps `assets` flat and `stage.js` finds the others beside itself, so set `STAGE.three` to the full address of `three.min.js` and keep the `.glb` unpacked, or host the whole `motion` folder elsewhere. Themes differ in how a variant is changed; most listen to a `change` event on the option input:

```js
box.addEventListener('3d:variant', e => { const i = document.querySelector(`input[type=radio][value="${CSS.escape(e.detail.id)}"]`); if (i && !i.checked) { i.checked = true; i.dispatchEvent(new Event('change', {bubbles: true})) } });
document.addEventListener('change', e => { if (e.target.matches('variant-selects input, variant-radios input')) box.dispatchEvent(new CustomEvent('3d:set', {detail: {id: e.target.value}})) });
```

These two snippets were written from the usual markup and not run in a live shop. Try them on a copy first.

## See in your room

`data-3d-ar` adds a button on Android, and on iPhone and iPad where Quick Look works. It is not shown elsewhere. It needs a real `.glb` on an `https` address.

- The button loads Google's `model-viewer` 4.4.0 (Apache 2.0, about 1 MB) from jsDelivr, only when tapped. To host it yourself: `STAGE.modelViewer = "/js/model-viewer.min.js"` after `stage.js`.
- Android opens Scene Viewer. iPhone needs a USDZ file: `model-viewer` makes one from the `.glb` on the phone. If it looks wrong, make a `.usdz` yourself and give it in `data-3d-usdz`. Animations are not kept.
- The room view shows the `.glb` as saved, not the colour chosen on the page.
- The model must have real size: 1 unit is 1 metre. Otherwise a chair is as large as a house.

This cannot be tested without a phone. Try it on one Android and one iPhone before launch.

## Try on a real phone

Swipe up and down over the product: does the page scroll? Sideways: does it turn? Two fingers: does it zoom? Tap every point. Change every colour. Does it become hot or slow after a minute? Open it on mobile data: is the picture there at once?
