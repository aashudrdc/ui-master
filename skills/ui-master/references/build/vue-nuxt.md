# Vue and Nuxt

> The code below was compiled and rendered in the tests of this repo (Vue 3, server rendering of the Button, Card and Field; the rest not run).

**Load it.** Vue: `import './ui/style.css'` in `main.js`. Nuxt: `css: ['~/assets/ui/style.css']` in `nuxt.config`.

```vue
<!-- UiButton.vue -->
<script setup>defineProps({ second: Boolean, danger: Boolean, busy: Boolean })</script>
<template><button type="button" :class="['bt', { two: second, bad: danger }]" :aria-busy="busy || undefined"><i v-if="busy" class="spin" /><span><slot /></span></button></template>
```
```vue
<!-- UiCard.vue -->
<template><div class="card"><slot /></div></template>
```
```vue
<!-- UiField.vue -->
<script setup>
import { useId } from 'vue'
defineProps({ label: String, error: String })
defineOptions({ inheritAttrs: false })
const value = defineModel({ default: '' }), id = useId()
</script>
<template><div><label class="lb" :for="id">{{ label }}</label><span class="fld"><input :id="id" v-model="value" v-bind="$attrs" :aria-invalid="error ? true : undefined" :aria-describedby="error ? id + 'e' : undefined"></span><p v-if="error" class="hint bad" :id="id + 'e'">{{ error }}</p></div></template>
```
```vue
<!-- UiNav.vue: RouterLink sets aria-current by itself. In Nuxt use NuxtLink. -->
<script setup>defineProps({ links: Array })</script>
<template><nav class="nav"><RouterLink v-for="l in links" :key="l.to" :to="l.to" exact-active-class="on"><span><component :is="l.icon" /></span>{{ l.text }}</RouterLink></nav></template>
```
```vue
<!-- UiDialog.vue -->
<script setup>
import { ref, watch } from 'vue'
defineProps({ title: String }); const open = defineModel('open'), box = ref(null)
watch(open, v => v ? box.value.showModal() : box.value.close())
</script>
<template><dialog ref="box" class="pop" :aria-label="title" @close="open = false"><h2>{{ title }}</h2><slot /></dialog></template>
```

**Modes.** Early script in `index.html`, or in Nuxt `app.head.script` with `innerHTML` and `tagPosition: 'head'`.

## Three common mistakes

1. `scoped` styles that redefine `.card`. Leave the look to `style.css`.
2. `useId` needs Vue 3.5 or newer.
3. Opening a dialog with `v-if` alone: call `showModal()`.
