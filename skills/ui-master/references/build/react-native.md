# React Native

> **Not run** here, and not compared with this month's docs. Check version-sensitive lines in the official docs, build it and look before you call it done.

Colours and radii from `tokens/tokens.json`. Fonts: the same families as `.ttf`, through `expo-font`.

```tsx
import { useState } from 'react';
import { Modal, Pressable, StyleSheet, Text, TextInput, View } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';
export const c = { text: '#0e1a2f', soft: '#4b5870', page: '#f8fafd', surface: '#ffffff', sunk: '#eef2f9', light: '#5b8cff', accent: '#1f55e0', deep: '#0e2f8c', on: '#ffffff', danger: '#8a0f08' };

export function Button({ children, onPress, disabled }: { children: string; onPress?: () => void; disabled?: boolean }) {
  return <Pressable accessibilityRole="button" accessibilityState={{ disabled }} disabled={disabled} onPress={onPress} style={{ opacity: disabled ? 0.5 : 1 }}>
    {({ pressed }) => <View style={s.base}><LinearGradient colors={[c.light, c.accent]} locations={[0, 0.6]} style={[s.face, { transform: [{ translateY: pressed ? 4 : 0 }] }]}><Text style={s.label}>{children}</Text></LinearGradient></View>}
  </Pressable>;
}
export const Card = (p: React.PropsWithChildren) => <View style={s.card}>{p.children}</View>;
export function Field({ label, error, ...p }: { label: string; error?: string } & React.ComponentProps<typeof TextInput>) {
  return <View><Text style={s.lb}>{label}</Text><TextInput accessibilityLabel={label} placeholderTextColor={c.soft} style={[s.field, error && { borderColor: c.danger, borderWidth: 2 }]} {...p} />{error ? <Text accessibilityRole="alert" style={{ color: c.danger, marginTop: 6 }}>{error}</Text> : null}</View>;
}
export function Sure({ open, onClose, title, children }: React.PropsWithChildren<{ open: boolean; onClose: () => void; title: string }>) {
  return <Modal transparent visible={open} animationType="fade" onRequestClose={onClose}><View style={s.veil}><View accessibilityViewIsModal style={s.card}><Text style={s.title}>{title}</Text>{children}</View></View></Modal>;
}
const s = StyleSheet.create({
  base: { backgroundColor: c.deep, borderRadius: 18, paddingBottom: 4 }, face: { minHeight: 60, borderRadius: 18, alignItems: 'center', justifyContent: 'center', borderTopWidth: 1.5, borderTopColor: '#ffffff88' }, label: { color: c.on, fontSize: 19, fontWeight: '800' },
  card: { backgroundColor: c.surface, borderRadius: 20, padding: 16, boxShadow: '0 12px 22px rgba(20,40,80,0.15)' }, lb: { fontSize: 16, fontWeight: '700', marginBottom: 7, color: c.text }, field: { minHeight: 56, borderRadius: 16, paddingHorizontal: 18, backgroundColor: c.sunk, fontSize: 17, color: c.text },
  veil: { flex: 1, justifyContent: 'center', padding: 20, backgroundColor: '#080a1699' }, title: { fontSize: 22, fontWeight: '800', marginBottom: 12, color: c.text },
});
```

**Nav.** `Tabs` from Expo Router or React Navigation with `tabBarStyle: { height: 84, borderRadius: 28, position: 'absolute', left: 14, right: 14, bottom: 15 }`.

**Modes.** `useColorScheme()` picks one of two colour objects. Take the second from a design built with the other mode.

## Three common mistakes

1. `boxShadow` needs React Native 0.76 or newer with the new architecture. Before that use `elevation` and `shadow*`.
2. The tab bar covers the end of lists: add bottom padding.
3. Text inside `View` without `Text` crashes.
