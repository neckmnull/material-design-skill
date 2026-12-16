# Platform: Flutter

This file covers Flutter's Material status (the `material_ui` split, Dec 2026), the M3 theme with `ColorScheme.fromSeed` and dynamic color, the verified `Durations` / `Easing` constants, transitions from the `animations` package (MD2 choreography), predictive back, hand-built springs for M3E, the MD2 fallback, and reduced motion. API shapes marked (unverified) are long-standing but were not re-read this session.

## Contents
1. Status: material_ui split and M3E
2. M3 theme and dynamic color
3. Motion constants (verified)
4. Transitions (animations package)
5. Springs for an Expressive feel
6. MD2 look in Flutter
7. Accessibility hooks

## 1. Status (Dec 2026)
- Material and Cupertino were **decoupled** from the framework into `pkg:material_ui` and `pkg:cupertino_ui`.
  - Both are "exact replicas", released as 1.0.0 and associated with **Flutter 3.47**.
  - Framework contributions froze in Aug 2026, and the packages opened to contributors on Aug 13, 2026.
  - `dart fix` adds the dependencies and rewrites the imports as a drop-in change. The in-framework libraries will later be deprecated and removed.
  - The exact import path (likely `package:material_ui/material_ui.dart`) is (unverified). Check the migration guide at docs.flutter.dev under breaking changes, "material-ui-and-cupertino-ui".
- Official **M3 Expressive** is "underway" (Flutter blog, Sep 9, 2026) and **not shipped**. An older VGV post claiming no active work is superseded.
- Unofficial M3E packages: `material_3_expressive` (needs `material_ui ^1.12.0` and Flutter ≥3.47), `material_expressive_ui`, `m3e_buttons`. Label them unofficial if you use them.
- `useMaterial3` has defaulted to `true` since Flutter 3.16 (unverified this session).

## 2. M3 theme and dynamic color (unverified this session; long-standing API)
```dart
import 'package:flutter/material.dart'; // after migration: the material_ui package import

MaterialApp(
  theme: ThemeData(
    colorScheme: ColorScheme.fromSeed(
      seedColor: const Color(0xFF6750A4),
      dynamicSchemeVariant: DynamicSchemeVariant.tonalSpot, // default; also neutral, vibrant, expressive, fidelity, content, monochrome, rainbow, fruitSalad
    ),
  ),
  darkTheme: ThemeData(
    colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xFF6750A4), brightness: Brightness.dark),
  ),
  themeMode: ThemeMode.system,
);
```
- **Wallpaper dynamic color** (Android 12+) comes from the `dynamic_color` package (unverified):
```dart
DynamicColorBuilder(builder: (lightDynamic, darkDynamic) => MaterialApp(
  theme: ThemeData(colorScheme: lightDynamic ?? ColorScheme.fromSeed(seedColor: brand)),
  darkTheme: ThemeData(colorScheme: darkDynamic ?? ColorScheme.fromSeed(seedColor: brand, brightness: Brightness.dark)),
));
```
- The scheme variant list mirrors material-color-utilities (see `m3.md` §1). The enum names above are (unverified).
- Type: `ThemeData(textTheme: …)` uses the M3 roles `displayLarge` through `labelSmall`, with the same values as `m3.md` §3. For a Google look, set Google Sans Flex as the font for display, headline and titleLarge.
- Shapes: set corners per component theme (e.g. `CardTheme(shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)))`) using the M3 scale.

## 3. Motion constants (verified, `material/motion.dart`)
```dart
// Durations
Durations.short1  // 50ms   short2 100  short3 150  short4 200
Durations.medium1 // 250ms  medium2 300 medium3 350 medium4 400
Durations.long1   // 450ms  long2 500   long3 550   long4 600
Durations.extralong1 // 700ms extralong2 800 extralong3 900 extralong4 1000

// Easing
Easing.emphasizedDecelerate // Cubic(0.05, 0.7, 0.1, 1.0)
Easing.emphasizedAccelerate // Cubic(0.3, 0.0, 0.8, 0.15)
Easing.standard             // Cubic(0.2, 0.0, 0.0, 1.0)
Easing.standardDecelerate   // Cubic(0.0, 0.0, 0.0, 1.0)
Easing.standardAccelerate   // Cubic(0.3, 0.0, 1.0, 1.0)
Easing.legacy               // Cubic(0.4, 0.0, 0.2, 1.0)  (= M2 fastOutSlowIn)
Easing.legacyDecelerate     // Cubic(0.0, 0.0, 0.2, 1.0)
Easing.legacyAccelerate     // Cubic(0.4, 0.0, 1.0, 1.0)
Easing.linear
// Full emphasized path curve (not in Easing):
Curves.easeInOutCubicEmphasized // ThreePointCubic(Offset(0.05,0), Offset(0.133333,0.06), Offset(0.166666,0.4), Offset(0.208333,0.82), Offset(0.25,1))
```
Flutter has the **exact** emphasized curve, which CSS and Compose lack. Use it for hero transitions. M2 globals also remain: `accelerateEasing` (0.4,0,1,1) and `decelerateEasing` (0,0,0.2,1).

M3 Fade (enter 400ms emphasized-decelerate with scale .8→1, exit 150ms emphasized-accelerate):
```dart
AnimatedSwitcher(
  duration: Durations.medium4, reverseDuration: Durations.short3,
  switchInCurve: Easing.emphasizedDecelerate, switchOutCurve: Easing.emphasizedAccelerate,
  transitionBuilder: (child, anim) => FadeTransition(
    opacity: CurvedAnimation(parent: anim, curve: const Interval(0, 0.3)), // fade done by 30%
    child: ScaleTransition(scale: Tween(begin: 0.8, end: 1.0).animate(anim), child: child)),
  child: visible ? const MyCard(key: ValueKey(1)) : const SizedBox.shrink(key: ValueKey(0)),
);
```

## 4. Transitions: the `animations` package (verified values from source; package version unverified)
These widgets encode **MD2 choreography**. To get M3 timing, pass M3 durations and curves where the API allows.
| Widget | Defaults |
|---|---|
| `OpenContainer` (container transform) | 300ms, `Curves.fastOutSlowIn` (flipped on reverse). Elevation closed 1 → open 4, closed radius 4. Scrim black54, fading in over the first 1/5. Fade mode: open content fades in over 20–40%. Fade-through mode: out over 0–20%, in over 20–100% through the canvas color. |
| `SharedAxisTransition` (`horizontal` / `vertical` / `scaled`) | Slide 30 (in from +30, out to −30; flipped on reverse). Z scale: enter 0.80→1.0, exit 1.0→1.10. Fade out on `Interval(0, 0.3)` accelerate; fade in on `Interval(0.3, 1)` decelerate. Curve `Easing.legacy`. |
| `FadeThroughTransition` | Outgoing fades 1→0 over the first 30% (accelerate). Incoming goes opacity 0→1 and scale 0.92→1 over 30–100% (decelerate). Fill is the canvas color. |
| `FadeScaleTransition` (Fade) | Enter 150ms, scale 0.80→1.0 decelerate, fade over `Interval(0, 0.3)`. Exit 75ms, plain fade. Barrier black54. |
| `PageTransitionSwitcher` | Hosts the above for page swaps |

```dart
OpenContainer(
  transitionDuration: Durations.long2, // 500ms for M3 (MD2 default 300)
  closedShape: const RoundedRectangleBorder(borderRadius: BorderRadius.all(Radius.circular(12))), // M3 card
  closedBuilder: (context, open) => CardTile(onTap: open),
  openBuilder: (context, close) => DetailPage(),
);
```
- The M3 fade-through ratio is a 35% handoff over 450ms, while the package hardcodes 30%. Hand-build an M3 version with two `Interval`s (0–0.35 out, 0.35–1 in) if exactness matters.
- Page transitions (unverified):

  ```dart
  ThemeData(pageTransitionsTheme: const PageTransitionsTheme(builders: {
    TargetPlatform.android: PredictiveBackPageTransitionsBuilder(), // Android 14+ predictive back
  }))
  ```

  `ZoomPageTransitionsBuilder` is the Android default. `FadeForwardsPageTransitionsBuilder` is newer. Predictive-back geometry (90% scale, 35% handoff, 8dp edge gap) is in `motion.md` §6.

## 5. Springs for an Expressive feel
Flutter has no `MotionScheme`. Build springs by hand with the Compose token values (the API is unverified this session):
```dart
import 'package:flutter/physics.dart';

final expressiveDefaultSpatial = SpringDescription.withDampingRatio(mass: 1, stiffness: 380, ratio: 0.8);
final expressiveFastSpatial    = SpringDescription.withDampingRatio(mass: 1, stiffness: 800, ratio: 0.6);
final standardDefaultSpatial   = SpringDescription.withDampingRatio(mass: 1, stiffness: 700, ratio: 0.9);
final defaultEffects           = SpringDescription.withDampingRatio(mass: 1, stiffness: 1600, ratio: 1.0);

controller.animateWith(SpringSimulation(expressiveDefaultSpatial, controller.value, 1.0, velocity));
```
- Use spatial springs for size, position, scale and shape, and effects springs (ratio 1) for opacity and color.
- Settle times (derived): expressive fast ≈272ms with 9.5% overshoot; default ≈296ms; standard default ≈194ms. Full table in `motion.md` §7.
- M3E visuals by hand:
  - Button sizes XS–XL and the round→square press morph: `AnimatedContainer` on `borderRadius`, effects timing, no bounce.
  - FAB 80/96 sizes and emphasized weights: see `m3-expressive.md`.
  - MaterialShapes: no official Flutter port. Author the paths yourself, or use an unofficial package.

## 6. MD2 look in Flutter
- `ThemeData(useMaterial3: false, colorScheme: ColorScheme.light(primary: Color(0xFF6200EE), secondary: Color(0xFF03DAC6), error: Color(0xFFB00020)))`. The M2 path is deprecated and kept only for legacy apps (unverified).
- Durations 300 standard / 225 enter / 195 exit, curves `Curves.fastOutSlowIn` / `decelerateEasing` / `accelerateEasing`, and MD2 transitions from the `animations` package defaults (§4).
- Dark theme: surface #121212 with a white elevation overlay (`ThemeData.applyElevationOverlayColor`, unverified).

## 7. Accessibility hooks (unverified accessor names)
- Reduced motion: when `MediaQuery.disableAnimationsOf(context)` is true, use `Duration.zero` or a short fade only. `MediaQuery.of(context).accessibleNavigation` is also available.
- Targets: `MaterialTapTargetSize.padded` gives 48dp.
- Semantics: `Semantics(label: …, button: true)`. Icon buttons need a `tooltip` or semantic label.
- Haptics: `HapticFeedback.selectionClick()` / `lightImpact()`, used sparingly and paired with a state change.
- Icons: built-in `Icons.*`, or the `material_symbols_icons` package for Material Symbols. Use the auto-mirrored variants for RTL arrows.
