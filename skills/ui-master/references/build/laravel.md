# Laravel Blade

> **Not run** here, and not compared with this month's docs. Check version-sensitive lines in the official docs, build it and look before you call it done.

**Load it.** Copy `ui/` to `public/ui`. In the layout: `<link rel="stylesheet" href="{{ asset('ui/style.css') }}">`.

`resources/views/components/ui/button.blade.php`

```blade
@props(['type' => 'button', 'second' => false, 'busy' => false])
<button type="{{ $type }}" {{ $attributes->class(['bt', 'two' => $second]) }} @if($busy) aria-busy="true" @endif>
  @if($busy)<i class="spin"></i>@endif<span>{{ $slot }}</span>
</button>
```

`card.blade.php`

```blade
<div {{ $attributes->class('card') }}>{{ $slot }}</div>
```

`field.blade.php`

```blade
@props(['name', 'label', 'type' => 'text'])
<div>
  <label class="lb" for="{{ $name }}">{{ $label }}</label>
  <span class="fld"><input id="{{ $name }}" name="{{ $name }}" type="{{ $type }}" value="{{ $type === 'password' ? '' : old($name) }}" @error($name) aria-invalid="true" aria-describedby="{{ $name }}-e" @enderror {{ $attributes }}></span>
  @error($name)<p class="hint bad" id="{{ $name }}-e">{{ $message }}</p>@enderror
</div>
```

`nav.blade.php`

```blade
@props(['links'])
<nav class="nav">@foreach($links as $l)<a href="{{ route($l['route']) }}" @class(['on' => request()->routeIs($l['route'])]) @if(request()->routeIs($l['route'])) aria-current="page" @endif>{{ $l['text'] }}</a>@endforeach</nav>
```

`dialog.blade.php`

```blade
@props(['id', 'title'])
<dialog class="pop" id="{{ $id }}" aria-labelledby="{{ $id }}-t"><h2 id="{{ $id }}-t">{{ $title }}</h2>{{ $slot }}</dialog>
```

Use: `<x-ui.button data-open="sure" second>Cancel order</x-ui.button>`.

**Modes.** Put the early script in the layout's `<head>`.

## Three common mistakes

1. `{!! !!}` with user text. Use `{{ }}`.
2. Icons as an Icon component that prints unescaped input. Keep a fixed list of names.
3. Forgetting `@csrf` in forms that were copied from the design.
