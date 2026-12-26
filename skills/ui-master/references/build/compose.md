# Jetpack Compose

> **Not run** here, and not compared with this month's docs. Check version-sensitive lines in the official docs, build it and look before you call it done.

```kotlin
@Immutable data class UiColors(val light: Color, val accent: Color, val deep: Color, val on: Color, val surface: Color, val sunk: Color, val text: Color)
val LocalUi = staticCompositionLocalOf<UiColors> { error("No UiColors") }

@Composable
fun UiButton(text: String, modifier: Modifier = Modifier, enabled: Boolean = true, onClick: () -> Unit) {
    val u = LocalUi.current
    val touch = remember { MutableInteractionSource() }
    val down by touch.collectIsPressedAsState()
    val y by animateDpAsState(if (down) 4.dp else 0.dp, label = "press")
    val shape = RoundedCornerShape(18.dp)
    Box(modifier.alpha(if (enabled) 1f else .5f).fillMaxWidth().background(u.deep, shape).padding(bottom = 4.dp)
        .clickable(touch, indication = null, enabled = enabled, role = Role.Button, onClick = onClick)) {
        Box(Modifier.offset { IntOffset(0, y.roundToPx()) }.fillMaxWidth().heightIn(min = 60.dp).background(Brush.verticalGradient(0f to u.light, .6f to u.accent), shape), contentAlignment = Alignment.Center) {
            Text(text, color = u.on, fontSize = 19.sp, fontWeight = FontWeight.ExtraBold)
        }
    }
}

@Composable
fun UiCard(content: @Composable ColumnScope.() -> Unit) = Card(shape = RoundedCornerShape(22.dp), colors = CardDefaults.cardColors(LocalUi.current.surface), elevation = CardDefaults.cardElevation(8.dp)) { Column(Modifier.padding(16.dp), content = content) }

@Composable
fun UiField(value: String, onChange: (String) -> Unit, label: String, error: String? = null) = TextField(value, onChange, Modifier.fillMaxWidth(), label = { Text(label) }, isError = error != null, supportingText = error?.let { { Text(it) } }, shape = RoundedCornerShape(18.dp),
    colors = TextFieldDefaults.colors(focusedContainerColor = LocalUi.current.sunk, unfocusedContainerColor = LocalUi.current.sunk, focusedIndicatorColor = Color.Transparent, unfocusedIndicatorColor = Color.Transparent))
```

Nav: `NavigationBar { NavigationBarItem(selected, onClick, icon, label = { Text("Home") }) }`. Dialog: `AlertDialog(onDismissRequest, confirmButton, dismissButton, title, text)`.

**Modes.** `CompositionLocalProvider(LocalUi provides if (isSystemInDarkTheme()) dark else light) { MaterialTheme { ... } }`.

## Three common mistakes

1. `indication = null` also removes the focus mark for keyboards and TV. Draw your own with `collectIsFocusedAsState`.
2. Reading an animated value in composition redraws everything: use the lambda form of `offset`, as above.
3. Fixed heights cut text when the phone uses large letters: use `heightIn(min = ...)`.
