# Flutter

> **Not run** here, and not compared with this month's docs. Check version-sensitive lines in the official docs, build it and look before you call it done.

```dart
import 'package:flutter/material.dart';

class Ui extends ThemeExtension<Ui> {
  const Ui({required this.light, required this.accent, required this.deep, required this.on, required this.surface, required this.sunk});
  final Color light, accent, deep, on, surface, sunk;
  @override
  Ui copyWith() => this;
  @override
  Ui lerp(Ui? o, double t) => o == null ? this : Ui(light: Color.lerp(light, o.light, t)!, accent: Color.lerp(accent, o.accent, t)!, deep: Color.lerp(deep, o.deep, t)!, on: Color.lerp(on, o.on, t)!, surface: Color.lerp(surface, o.surface, t)!, sunk: Color.lerp(sunk, o.sunk, t)!);
}

class UiButton extends StatefulWidget {
  const UiButton(this.text, {super.key, this.onTap});
  final String text;
  final VoidCallback? onTap;
  @override
  State<UiButton> createState() => _UiButtonState();
}

class _UiButtonState extends State<UiButton> {
  bool down = false;
  void press(bool v) => setState(() => down = v);
  @override
  Widget build(BuildContext context) {
    final u = Theme.of(context).extension<Ui>()!;
    return Semantics(button: true, enabled: widget.onTap != null, child: Opacity(opacity: widget.onTap == null ? .5 : 1, child: GestureDetector(
      onTapDown: (_) => press(true), onTapUp: (_) => press(false), onTapCancel: () => press(false), onTap: widget.onTap,
      child: AnimatedContainer(
        duration: const Duration(milliseconds: 90), height: 62, alignment: Alignment.center,
        transform: Matrix4.translationValues(0, down ? 4 : 0, 0),
        decoration: BoxDecoration(borderRadius: BorderRadius.circular(18), gradient: LinearGradient(begin: Alignment.topCenter, end: Alignment.bottomCenter, stops: const [0, .6], colors: [u.light, u.accent]), boxShadow: [BoxShadow(color: u.deep, offset: Offset(0, down ? 0 : 4)), BoxShadow(color: u.accent.withValues(alpha: .35), blurRadius: 18, offset: Offset(0, down ? 4 : 12))]),
        child: Text(widget.text, style: TextStyle(color: u.on, fontSize: 19, fontWeight: FontWeight.w800)),
      ))));
  }
}
```

Theme, with Card, Field and Nav:

```dart
ThemeData ui(Brightness b, Ui u, Color text, Color page) => ThemeData(
  brightness: b, scaffoldBackgroundColor: page, extensions: [u],
  colorScheme: ColorScheme.fromSeed(seedColor: u.accent, brightness: b).copyWith(primary: u.accent, onPrimary: u.on, surface: u.surface, onSurface: text),
  cardTheme: CardThemeData(color: u.surface, elevation: 6, shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(22))),
  inputDecorationTheme: InputDecorationTheme(filled: true, fillColor: u.sunk, contentPadding: const EdgeInsets.all(18), border: OutlineInputBorder(borderRadius: BorderRadius.circular(18), borderSide: BorderSide.none)),
  navigationBarTheme: NavigationBarThemeData(backgroundColor: u.surface, height: 84),
);
```

Field: `TextFormField(decoration: const InputDecoration(labelText: 'Phone number'), validator: ...)`. Dialog: `showDialog(context: context, builder: (_) => AlertDialog(...))`.

**Modes.** `MaterialApp(theme: ui(Brightness.light, ...), darkTheme: ui(Brightness.dark, ...), themeMode: ThemeMode.system)`.

## Three common mistakes

1. `withValues` needs Flutter 3.27 or newer; before that `withOpacity`.
2. `CardThemeData` was named `CardTheme` in older versions.
3. `BackdropFilter` over a long list makes cheap phones stutter.
