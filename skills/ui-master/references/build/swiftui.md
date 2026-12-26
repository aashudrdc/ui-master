# SwiftUI

> **Not run** here, and not compared with this month's docs. Check version-sensitive lines in the official docs, build it and look before you call it done.

```swift
import SwiftUI

struct UiColors { let light, accent, deep, on, surface, sunk, text: Color }
private struct UiKey: EnvironmentKey { static let defaultValue = UiColors(light: .blue, accent: .blue, deep: .indigo, on: .white, surface: .white, sunk: Color(white: 0.94), text: .black) }
extension EnvironmentValues { var ui: UiColors { get { self[UiKey.self] } set { self[UiKey.self] = newValue } } }

struct RaisedButton: ButtonStyle {
    @Environment(\.ui) private var ui
    @Environment(\.isEnabled) private var on
    func makeBody(configuration c: Configuration) -> some View {
        let shape = RoundedRectangle(cornerRadius: 18, style: .continuous)
        c.label.font(.system(size: 19, weight: .heavy)).foregroundStyle(ui.on)
            .frame(maxWidth: .infinity, minHeight: 60)
            .background(shape.fill(LinearGradient(stops: [.init(color: ui.light, location: 0), .init(color: ui.accent, location: 0.6)], startPoint: .top, endPoint: .bottom).shadow(.inner(color: .white.opacity(0.6), radius: 1, y: 2))))
            .offset(y: c.isPressed ? 4 : 0)
            .background(shape.fill(ui.deep).offset(y: 4))
            .opacity(on ? 1 : 0.5)
            .animation(.easeOut(duration: 0.09), value: c.isPressed)
    }
}
struct UiCard<Content: View>: View {
    @Environment(\.ui) private var ui
    @ViewBuilder var content: Content
    var body: some View { content.padding(16).background(ui.surface, in: .rect(cornerRadius: 22)).shadow(color: .black.opacity(0.14), radius: 14, y: 9) }
}
struct UiField: View {
    @Environment(\.ui) private var ui
    let label: String
    @Binding var text: String
    var error: String?
    var body: some View {
        VStack(alignment: .leading, spacing: 7) {
            Text(label).font(.headline)
            TextField(label, text: $text).padding(.horizontal, 18).frame(minHeight: 56).background(ui.sunk, in: .rect(cornerRadius: 18))
            if let error { Text(error).foregroundStyle(.red) }
        }
    }
}
```

Button: `Button("Order now") { }.buttonStyle(RaisedButton())`. Nav: `TabView` with `Tab("Home", systemImage: "house") { }`. Dialog: `.confirmationDialog` or `.sheet`.

**Modes.** Put colours with a light and a dark value in the asset catalogue, or choose by `@Environment(\.colorScheme)`.

## Three common mistakes

1. `Tab(...)` inside `TabView` needs iOS 18; before that `.tabItem`.
2. A fixed `height` cuts text with large Dynamic Type: use `minHeight`.
3. A custom tab bar loses what the system one does for VoiceOver.
