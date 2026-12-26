# Svelte

> The code below was compiled and rendered in the tests of this repo (Svelte 5, server rendering of the Button, Card and Field; the rest not run).

**Load it.** `import '../ui/style.css'` in `+layout.svelte`.

```svelte
<!-- Button.svelte -->
<script>let { children, second = false, danger = false, busy = false, ...rest } = $props();</script>
<button type="button" class={['bt', second && 'two', danger && 'bad']} aria-busy={busy || undefined} {...rest}>{#if busy}<i class="spin"></i>{/if}<span>{@render children()}</span></button>
```
```svelte
<!-- Card.svelte -->
<script>let { children } = $props();</script>
<div class="card">{@render children()}</div>
```
```svelte
<!-- Field.svelte -->
<script>let { label, error = '', value = $bindable(''), ...rest } = $props(); const id = $props.id();</script>
<div><label class="lb" for={id}>{label}</label><span class="fld"><input {id} bind:value aria-invalid={error ? 'true' : undefined} aria-describedby={error ? id + 'e' : undefined} {...rest}></span>{#if error}<p class="hint bad" id={id + 'e'}>{error}</p>{/if}</div>
```
```svelte
<!-- Nav.svelte -->
<script>import { page } from '$app/state'; let { links } = $props();</script>
<nav class="nav">{#each links as l}<a href={l.href} class={page.url.pathname === l.href ? 'on' : ''} aria-current={page.url.pathname === l.href ? 'page' : undefined}>{l.text}</a>{/each}</nav>
```
```svelte
<!-- Dialog.svelte -->
<script>let { open = $bindable(false), title, children } = $props(); let box; $effect(() => { if (open) box.showModal(); else if (box.open) box.close(); });</script>
<dialog bind:this={box} class="pop" aria-label={title} onclose={() => (open = false)}><h2>{title}</h2>{@render children()}</dialog>
```

**Modes.** Early script in `app.html`, inside `<head>`.

## Three common mistakes

1. Svelte 4 habits: `export let` and `<slot>` do not mix with runes in one file.
2. `{@html}` with user text.
3. `$app/state` needs SvelteKit 2.12 or newer; before that it is `$app/stores`.
