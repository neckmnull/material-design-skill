# Platform: Jetpack Compose (Android)

This file covers Compose Material3 status (Dec 2026), theme setup with dynamic color, the Expressive theme, MotionScheme springs, duration-based easing, transitions and predictive back, adaptive layouts, the M2 vs M3 packages, and Views/MDC notes. API shapes marked (unverified) come from long-standing APIs that were not re-read this session.

## Contents
1. Status and dependencies
2. M3 theme with dynamic color
3. Type and shapes
4. M3 Expressive theme and MotionScheme
5. Animating with tokens
6. Transitions, shared elements, predictive back
7. Adaptive layouts
8. MD2 in Compose / Views (MDC-Android)
9. Gotchas

## 1. Status
- `androidx.compose.material3:material3` **1.5.0 stable** (Nov 18, 2026), with **1.6.0-alpha02** released Dec 2, 2026. 1.4.0 was released Sep 24, 2025.
- 1.5.0 graduated most expressive APIs: `ButtonGroup`, `SplitButton`, toggle buttons, `FloatingToolbar` / `HorizontalFloatingToolbar`, flexible app bars (`MediumFlexibleTopAppBar`, `LargeFlexibleTopAppBar`, `TwoRowsTopAppBar`, `FlexibleBottomAppBar`), wavy progress, expressive `ListItem`, `expressiveLightColorScheme`, and the expressive theme.
- Still `@ExperimentalMaterial3ExpressiveApi` / experimental in 1.5.0: `LoadingIndicator` and `ContainedLoadingIndicator`, `MaterialShapes` with `toShape` and `toPath`, `AppBarWithSearch`, `Modifier.carouselParallaxScrollEffect`, the static `BottomSheet`. Other experimental APIs need `@OptIn(ExperimentalMaterial3Api::class)`.
- `LocalMotionScheme` was deprecated in favor of `MaterialTheme.motionScheme`, then removed in alpha27. The Slider moved to stateful APIs, which breaks source compatibility.
- `TonalToggleButton` was renamed `FilledTonalToggleButton`, and `SplitButtonLayout` was replaced by `SplitButton`.
```kotlin
implementation("androidx.compose.material3:material3:1.5.0")
```

## 2. M3 theme with dynamic color (verified snippet)
```kotlin
@Composable
fun AppTheme(darkTheme: Boolean = isSystemInDarkTheme(), content: @Composable () -> Unit) {
    val dynamicColor = Build.VERSION.SDK_INT >= Build.VERSION_CODES.S // Android 12+
    val colors = when {
        dynamicColor && darkTheme -> dynamicDarkColorScheme(LocalContext.current)
        dynamicColor && !darkTheme -> dynamicLightColorScheme(LocalContext.current)
        darkTheme -> DarkColorScheme   // darkColorScheme(primary = Color(0xFFD0BCFF), ...)
        else -> LightColorScheme       // lightColorScheme(primary = Color(0xFF6750A4), ...)
    }
    MaterialTheme(colorScheme = colors, typography = AppTypography, shapes = AppShapes, content = content)
}
```
- Pair `containerColor = X` with `contentColor = onX`.
- Disabled states may use an on-color with alpha (38% content, 10–12% container).
- Elevation: `Surface(tonalElevation = …, shadowElevation = …)`. Current M3 prefers the surfaceContainer roles over a tonal tint.
- The ripple is the platform RippleDrawable (sparkle on Android 12+). Stretch overscroll is the default from Foundation 1.1.

## 3. Type and shapes
```kotlin
val AppTypography = Typography() // defaults = M3 scale (57/64 … 11/16), Roboto; no defaultFontFamily in M3
// Google look: override Brand roles (display/headline/titleLarge) with a Google Sans Flex FontFamily.
val AppShapes = Shapes(
    extraSmall = RoundedCornerShape(4.dp), small = RoundedCornerShape(8.dp),
    medium = RoundedCornerShape(12.dp), large = RoundedCornerShape(16.dp),
    extraLarge = RoundedCornerShape(28.dp) // spec default 28; the official docs sample overrides it to 24
)
```
- The emphasized styles are `MaterialTheme.typography.displayLargeEmphasized`, `titleMediumEmphasized`, and so on (15 in total).
- The expressive shape tokens (largeIncreased 20, extraLargeIncreased 32, extraExtraLarge 48) exist in `ShapeTokens`. Whether `Shapes()` exposes them as parameters is (unverified).

## 4. M3 Expressive theme and MotionScheme
```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class) // may be unnecessary after 1.5.0 graduation
@Composable
fun ExpressiveTheme(content: @Composable () -> Unit) {
    MaterialExpressiveTheme(                // exact name/signature (unverified); release notes garbled it as "materialExpressTheme"
        colorScheme = expressiveLightColorScheme(),
        motionScheme = MotionScheme.expressive(),
        content = content
    )
}
// Safe alternative if MaterialExpressiveTheme is unavailable:
// MaterialTheme(colorScheme = …, motionScheme = MotionScheme.expressive()) { … }
```
- `MaterialTheme` defaults to `motionScheme = MotionScheme.standard()`.
- `MotionScheme` has `fastSpatialSpec()`, `defaultSpatialSpec()`, `slowSpatialSpec()`, `fastEffectsSpec()`, `defaultEffectsSpec()` and `slowEffectsSpec()`. Each returns a `FiniteAnimationSpec<T>` built as `spring(dampingRatio, stiffness)`.
- Choose `standard()` for utilitarian UI and recurring interactions. Choose `expressive()` for prominent UI and hero interactions. You can scope it: wrap a single hero subtree in a `MaterialTheme(motionScheme = MotionScheme.expressive())`.

| Spec | standard() ζ / k | expressive() ζ / k |
|---|---|---|
| fastSpatial | 0.9 / 1400 | 0.6 / 800 |
| defaultSpatial | 0.9 / 700 | 0.8 / 380 |
| slowSpatial | 0.9 / 300 | 0.8 / 200 |
| fast / default / slow Effects | 1.0 / 3800, 1600, 800 | same |

## 5. Animating with tokens
```kotlin
val motion = MaterialTheme.motionScheme
val width by animateDpAsState(if (expanded) 240.dp else 56.dp, animationSpec = motion.defaultSpatialSpec())
val tint by animateColorAsState(if (selected) MaterialTheme.colorScheme.secondaryContainer
                                else Color.Transparent, animationSpec = motion.defaultEffectsSpec())
val alpha by animateFloatAsState(if (visible) 1f else 0f, animationSpec = motion.fastEffectsSpec())
// raw equivalent of expressive defaultSpatial: spring(dampingRatio = 0.8f, stiffness = 380f)
```
- Use spatial specs for position, size, shape and scale, and effects specs for color and alpha (never let those bounce).
- Pop-up pattern (the menu, tooltip and snackbar internals): scale 0.8→1 on `fastSpatialSpec`, alpha on `fastEffectsSpec`, with the transform origin taken from the anchor.

**Duration-based tweens.** These are public Compose easings (unverified). The `MotionTokens` easing values are internal, so define your own constants:
```kotlin
val Emphasized = CubicBezierEasing(0.2f, 0f, 0f, 1f)           // Google's own stand-in for the path curve
val EmphasizedDecelerate = CubicBezierEasing(0.05f, 0.7f, 0.1f, 1f)
val EmphasizedAccelerate = CubicBezierEasing(0.3f, 0f, 0.8f, 0.15f)
val StandardDecelerate = CubicBezierEasing(0f, 0f, 0f, 1f)
// MD2/legacy: FastOutSlowInEasing (0.4,0,0.2,1), LinearOutSlowInEasing (0,0,0.2,1), FastOutLinearInEasing (0.4,0,1,1)
AnimatedVisibility(visible,
    enter = fadeIn(tween(400, easing = EmphasizedDecelerate)) + scaleIn(tween(400, easing = EmphasizedDecelerate), initialScale = 0.8f),
    exit = fadeOut(tween(150, easing = EmphasizedAccelerate)))   // M3 Fade: 400 in / 150 out
```
- M3 Fade fades fully in by 30% of the enter duration. To match it exactly, use `fadeIn(tween(120, …))` alongside the 400ms scale.
- Fade through (450ms, handoff at 35%), using `AnimatedContent`:
```kotlin
AnimatedContent(targetState = tab, transitionSpec = {
    (fadeIn(tween(292, delayMillis = 158, easing = EmphasizedDecelerate)) +
     scaleIn(tween(292, delayMillis = 158, easing = EmphasizedDecelerate), initialScale = 0.92f))
        .togetherWith(fadeOut(tween(158, easing = EmphasizedAccelerate)))
}) { Screen(it) }
```
- The fade-through easings here are an approximation: MDC applies "emphasized" to the whole transition. The 158/292 split is derived from the 35% threshold (motion.md §5).

## 6. Transitions, shared elements, predictive back (stable since Compose 1.7; unverified this session)
- `SharedTransitionLayout { … Modifier.sharedElement(rememberSharedContentState(key), animatedVisibilityScope) }` gives a container-transform-like effect. Target 500ms enter / 400ms return, with emphasized easing or `slowSpatialSpec`.
- `PredictiveBackHandler { progress: Flow<BackEventCompat> -> … }` and `BackHandler`. Map progress through `CubicBezierEasing(0f, 0f, 0f, 1f)` (standard-decelerate), scale to a minimum of 0.9, and keep an 8dp edge gap. Values are in motion.md §6.
- Avoid 90% screen scaling together with Navigation Compose shared elements.
- Compose doesn't ship MDC's fade-through thresholds as tokens, so build them yourself as shown above.
- Other APIs: `Modifier.animateContentSize()`, `AnimatedVisibility`, `animateItem()` in lazy lists.

## 7. Adaptive (unverified API details; breakpoints verified)
- `currentWindowAdaptiveInfo().windowSizeClass`. Width classes: compact <600, medium 600–839, expanded 840–1199, large 1200–1599, extra-large ≥1600 dp. Large and extra-large arrived with WindowManager 1.5.0 / Material3 Adaptive 1.2.0 (Oct 2025).
- `NavigationSuiteScaffold` (`material3-adaptive-navigation-suite`) switches automatically between bar, rail and drawer. In M3E, prefer the expanded rail over the drawer.
- `ListDetailPaneScaffold` and `SupportingPaneScaffold` (`material3-adaptive`) implement the canonical layouts.

## 8. MD2 in Compose and in Views
- MD2 package: `androidx.compose.material` with `MaterialTheme(colors = lightColors(primary = Color(0xFF6200EE), …), typography = Typography(h1 = …), shapes = Shapes(small = RoundedCornerShape(4.dp), …))` and `ContentAlpha` (high .87, medium .6, disabled .38). Details are (unverified).
- **Never mix** `material` and `material3` themes in one tree.
- Views (MDC-Android):
  - MD2 transitions: `MaterialContainerTransform` (300ms in MDC 1.3.0, scrim `#52000000`), `MaterialSharedAxis` (30dp), `MaterialFadeThrough` (scale 0.92), `MaterialFade` (scale 0.8).
  - Current MDC master uses M3 theme attributes: container transform 500 / 400, fade through and shared axis 450, fade 400 / 150, all on `motionEasingEmphasizedInterpolator`.
  - Theme attrs: `motionDurationShort1…ExtraLong4`, `motionEasing*Interpolator`, `motionSpring*` (standard-scheme values).
  - MDC 1.13+ expressive Views components: (unverified).
- MD2 dark overlay in Views: `ElevationOverlayProvider` computes alpha = (4.5·ln(1+dp)+2)/100.

## 9. Gotchas
- `MaterialTheme` uses the **standard** motion scheme by default. Opt into expressive deliberately, and only where it adds value.
- Don't give the button press morph a spatial spring. Google uses `defaultEffects` there to avoid bounce.
- `material-icons-core/extended` is no longer updated. Use Material Symbols vector drawables from fonts.google.com/icons, with `Icons.AutoMirrored.*` for RTL arrows.
- Snackbar durations are `SnackbarDuration.Short` 4000ms, `Long` 10000ms and `Indefinite`. Without an action the default is Short; with an action it is Indefinite.
- Honor touch targets with `Modifier.minimumInteractiveComponentSize()`, set semantics roles, and add `contentDescription` to icon buttons.
