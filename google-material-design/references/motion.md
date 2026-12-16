# Motion: all Material versions

This file covers easing curves, durations, transition choreography (exact percentages and milliseconds), predictive back, M3 Expressive springs with Motion/Framer and CSS `linear()` conversion, and per-component animation timings, for MD1, MD2, M3 and M3E.
Sources: m1.material.io, MDC-Web v7 and MDC-Android (1.3.0 and master), Flutter `animations` and `motion.dart`, Compose material3 (androidx-main), and Android's predictive-back design page. Usage rules are inferred from shipping code unless a guideline is cited. The m3.material.io prose could not be fetched.

## Contents
1. Curves by version
2. Durations by version
3. MD1 choreography and ink ripple
4. MD2 transition patterns (exact choreography)
5. M3 transition patterns (exact choreography)
6. Predictive back
7. M3 Expressive springs: tokens, usage, conversion
8. Spring → Motion/Framer and CSS `linear()` (with generator)
9. Component animations (ripple, loading, progress, pop-ups, controls)
10. Choreography rules and reduced motion

## 1. Curves by version
| Version | Name | cubic-bezier | Android / Flutter name | Use |
|---|---|---|---|---|
| MD1/MD2 | Standard | 0.4, 0, 0.2, 1 | FastOutSlowIn | move, grow or shrink within the screen |
| MD1/MD2 | Deceleration | 0, 0, 0.2, 1 | LinearOutSlowIn | entering: arrive at speed, slow to rest |
| MD1/MD2 | Acceleration | 0.4, 0, 1, 1 | FastOutLinearIn | permanently leaving the screen |
| MD1/MD2 | Sharp | 0.4, 0, 0.6, 1 | none | temporary exit that may return (drawer) |
| M3 | emphasized | path `M0,0 C0.05,0 0.133333,0.06 0.166666,0.4 C0.208333,0.82 0.25,1 1,1` | Flutter `Curves.easeInOutCubicEmphasized`; MDC `motionEasingEmphasizedInterpolator` | hero transitions that begin and end on screen |
| M3 | emphasized (approximation) | 0.2, 0, 0, 1 | Compose `EasingEmphasizedCubicBezier`; Material Web | what Google ships when it can't use a path |
| M3 | emphasized-decelerate | 0.05, 0.7, 0.1, 1 | `Easing.emphasizedDecelerate` | entering |
| M3 | emphasized-accelerate | 0.3, 0, 0.8, 0.15 | `Easing.emphasizedAccelerate` | exiting permanently |
| M3 | standard | 0.2, 0, 0, 1 | `Easing.standard` | small utility changes on screen |
| M3 | standard-decelerate | 0, 0, 0, 1 | n/a | utility enter; predictive-back progress |
| M3 | standard-accelerate | 0.3, 0, 1, 1 | n/a | utility exit |
| M3 | legacy / legacy-decelerate / legacy-accelerate | 0.4,0,0.2,1 / 0,0,0.2,1 / 0.4,0,1,1 | n/a | M2 parity only |
| M3 | linear | 0, 0, 1, 1 | n/a | progress, rotation, color loops |

- After Effects velocities for the MD1/MD2 curves (out / in): standard 40% / 80%, decelerate 0% / 80%, accelerate 40% / 0%, sharp 40% / 40%.
- (conflict) MDC-Android's tokens.xml v34 lists emphasized-accelerate as `0.3,0,0.8,0.2` and emphasized-decelerate as `0.1,0.7,0.1,1`. Use the table values, which Compose, Flutter, Web and MDC docs all share.
- To reproduce the exact emphasized path on the web, sample the path into `linear()` (same method as §8), or use emphasized-decelerate for enter and emphasized-accelerate for exit.

## 2. Durations
**MD1 (2016 spec; MD2 carried it over)**
| Case | ms |
|---|---|
| Mobile baseline | 300 |
| Large, complex full-screen | 375 |
| Entering | 225 |
| Exiting | 195 |
| Too slow | > 400 |
| Small elements (MD1 elsewhere) | 150–200; large 300–400 |
| Tablet | +30% (300 → 390) |
| Wearable | −30% (300 → 210) |
| Desktop | 150–200 |

- Duration scales with travel distance, velocity and surface change. Elements leaving the screen may be faster.
- (unverified) MD2 "speed" page: small 100ms, medium ≈250ms, large ≈300ms.

**MD2 code constants**: ripple 75 / 150 / 225; snackbar 150 enter / 75 exit; elevation 280; container transform 300 (return 250); fade 150 / 75. MUI uses standard 300 and complex 375. (unverified) MUI also uses shortest 150, shorter 200, short 250, enteringScreen 225, leavingScreen 195.

**M3 tokens** (identical in Compose, Flutter, Web and MDC)
| Token | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| short | 50 | 100 | 150 | 200 |
| medium | 250 | 300 | 350 | 400 |
| long | 450 | 500 | 550 | 600 |
| extra-long | 700 | 800 | 900 | 1000 |

Mapping (inferred):

| Tier | Use |
|---|---|
| short | selection controls, icons, small state changes |
| medium | component enter and exit (menus, fades, sheets) |
| long | full-screen and container transitions |
| extra-long | ambient or decorative motion |

Make exits one or two tiers shorter than enters, decelerate on enter and accelerate on exit. "Duration should increase as an animation's area or traversal increases" (MDC docs).

## 3. MD1 choreography and ink ripple
- **Stagger**: start each item **no more than 20ms** after the previous one, without waiting for it to finish. Stagger in one direction (grids go left→right, then top→bottom). Never make every list item appear at once, and don't stagger-and-slow many elements.
- **Origin**: new surfaces expand radially or rectangularly from the touch point. Surfaces with no origin use fade + position + scale. Radial reactions near the touch point happen first (no ms value given).
- **Continuity**:
  - Keep one focal point and few shared elements, and don't let shared elements cross paths.
  - With no shared element, crossfade content anchored to the surface's vertical motion.
  - Reserve space for late-loading content.
  - Movement follows arcs.
- **FAB with tabs**: the FAB never exits in the same direction as the content.
- **Snackbar**: rises from the bottom over 250ms (MDL). When replaced, the old one contracts before the new one rises. The FAB shifts up with it.
- **Ink ripple** (Polymer `paper-ripple`):
  - Starts at the pointer, or at the center when `center` is set. `recenters` makes it drift toward the center.
  - Initial opacity **0.25**. After release it decays at 0.8 per second, and the background fill grows at 0.3 × elapsed seconds.
  - Radius `min(diagonal, 300)·1.1 + 5`. Growth `r·(1 − 80^(−t/d))`, where `d = 1.1 − 0.2·(r/300)` s, giving an exponential ease-out of about 0.9–1.1s.
  - Ripple sizes (MDL): radio 42, checkbox 36, switch 48, icon toggle 36px. Icon toggles may ripple unbounded.
  - Android RippleDrawable timings are (unverified).
- **Spinner**: arc cycle 1333ms, rotation 1568ms, color cycle 5332ms, curve `0.4,0,0.2,1`. MDL menu: expand 0.3s, fade 0.2s.

## 4. MD2 transition patterns (2020)
**Container transform** (card → detail, FAB → sheet, search expand)
- MDC-Android: 300ms, FastOutSlowIn, linear path, scrim **#52000000 (black 32%)**, fade mode IN.
- Return: 250ms in the docs example.
- Progress windows (fractions of the duration):

| Phase | Fade | Scale | Scale mask | Shape (corner) mask |
|---|---|---|---|---|
| Enter | 0–0.25 | 0–1 | 0–1 | 0–0.75 |
| Return | 0.60–0.90 | 0–1 | 0–0.90 | 0.30–0.90 |
| Enter with arc | 0.10–0.40 | 0.10–1 | 0.10–1 | 0.10–0.90 |
| Return with arc | 0.60–0.90 | 0–0.90 | 0–0.90 | 0.20–0.90 |

- At 300ms: the content crossfade finishes at **75ms**, bounds run the full 300ms, the corner morph ends at **225ms**, and the return fade runs 180–270ms.
- Flutter `OpenContainer`:
  - 300ms `fastOutSlowIn` (flipped on reverse). Elevation 1→4, radius 4.
  - Scrim black54, fading in over the first 1/5.
  - Fade mode: open content fades in over 20–40%.
  - Fade-through mode: closed content fades out over 0–20%, then open content fades in over 20–100% through the canvas color.

**Shared axis** (X: onboarding / lateral; Y: stepper; Z: parent–child)
- X/Y slide **30dp**: in from +30, out to −30, flipped on reverse. Curve standard `0.4,0,0.2,1`. Forward = left (X) or up (Y).
- Z scale: enter 0.80→1.00, exit 1.00→1.10; on reverse, enter 1.10→1.00 and exit 1.00→0.80.
- Fade: out over **0–30%** (accelerate), in over **30–100%** (decelerate).
- At 300ms: out 0–90ms, in 90–300ms, slide across the whole 300ms.

**Fade through** (bottom-nav destinations, refresh, account switch)
- Outgoing: opacity 1→0 over **0–30%**, accelerate `0.4,0,1,1`.
- Incoming: holds at opacity 0 and scale 0.92, then goes 0→1 and **scale 0.92→1** over **30–100%**, decelerate `0,0,0.2,1`. Only incoming elements scale. Fill color is the canvas.
- At 300ms: out 0–90ms, in 90–300ms.

**Fade** (dialog, menu, snackbar, FAB show and hide)
- Enter **150ms**: scale 0.80→1.00 (decelerate), opacity fully in by **30%**.
- Exit **75ms**: plain fade. Barrier black54 in Flutter.
- The MDC FAB example uses 150ms show and 84ms hide.

## 5. M3 transition patterns (MDC-Android master)
| Pattern | Enter | Exit / return | Easing | Choreography |
|---|---|---|---|---|
| Container transform | long2 **500ms** | medium4 **400ms** | emphasized | Same windows as MD2 (enter fade 0–25%, shape 0–75%; return fade 60–90%). Scrim 32%. Fade modes IN / OUT / CROSS / THROUGH. Elevation shadow on by default (API 28+). |
| Fade through | long1 **450ms** | n/a | emphasized | Threshold **35%**: outgoing 1→0 over 0–35% (≈0–158ms), incoming 0→1 over 35–100% (≈158–450ms), scaling **0.92→1** |
| Shared axis X/Y/Z | long1 **450ms** | n/a | emphasized | Slide **30dp** (X/Y) or scale from **0.8** (Z), plus fade through at 35% |
| Fade (enter/exit) | medium4 **400ms**, emphasized-decelerate, scale **0.8→1**, fade done by **30%** | short3 **150ms**, emphasized-accelerate | n/a | Dialogs, menus, FAB show and hide |

- At 500ms, the container-transform content crossfade ends at 125ms.
- MDC's Motion.md table still quotes stale MD2 numbers (300/250, 150/75). Trust the Java sources.
- **Web**: the View Transitions API shares an element via `view-transition-name`. Use keyframes with opacity offsets at 0 / 0.35 / 1 for fade through; full recipe in `platform-web.md`.
- **Skeleton and shimmer timings**: not found in any source.

## 6. Predictive back (Android 14+ gesture; design page plus MDC helpers)
**Full-screen in-app surface**
- The outgoing surface scales 100%→**90%** and the incoming one **110%→100%**.
- The outgoing surface has faded to 0 by **35%** progress, and the incoming one starts fading in at 35%. At the 35% mark, neither screen is visible.
- Interpolator **(0.1, 0.1, 0, 1)**, matching SystemUI. On commit, content swaps with a fade through. On cancel, it swiftly returns.

**Shared-element or custom surface**
- Scale down to **90%** minimum, with margins of 5% of the width per side.
- Max X shift = `(width/20) − 8` dp (e.g. 1280 → 56dp). Max Y shift = `(height/20) − 8` dp. Always keep an **8dp** gap to the screen edge. If the surface goes offscreen, scale it by no more than 50%.
- Feed gesture progress through **standard-decelerate (0,0,0,1)** so the gesture is most visible at the start. The Y shift uses a decelerate curve.
- A fling animates toward the maximum preview before commit. Add a subtle overshoot to absorb spring tension.
- Avoid 90% screen scaling together with FragmentManager or Navigation Compose shared elements.

**MDC component helpers**
| Helper | Values |
|---|---|
| Timing | Progress interpolator (0.1, 0.1, 0, 1). Hide 150–300ms (short3–medium2). Cancel **100ms**. |
| Main container (search view) | Min scale 0.9, edge gap 8dp, max translationY 24dp |
| Bottom sheet | Scale-x distance 48dp, scale-y 24dp. Finish and cancel use FastOutSlowIn. |
| Side sheet / drawer | Scale-x shrink 24dp, grow 12dp, scale-y 48dp |

- Built-in system animations: back-to-home, cross-activity, cross-task. System corner radius during back: (unverified, device-dependent).

## 7. M3 Expressive springs
Values are stiffness k / damping ratio ζ, with mass 1. The source is Compose `StandardMotionTokens` / `ExpressiveMotionTokens` v41.1.19, which match MDC tokens.xml.

| Spring | Standard scheme | Expressive scheme | Overshoot (std / expr)* | Settle ≈ (std / expr)* |
|---|---|---|---|---|
| fastSpatial | 1400 / 0.9 | 800 / 0.6 | 0.15% / **9.5%** | 135 / 270 ms |
| defaultSpatial | 700 / 0.9 | 380 / 0.8 | 0.15% / 1.5% | 195 / 295 ms |
| slowSpatial | 300 / 0.9 | 200 / 0.8 | 0.15% / 1.5% | 295 / 405 ms |
| fastEffects | 3800 / 1.0 | same | none | 110 ms |
| defaultEffects | 1600 / 1.0 | same | none | 165 ms |
| slowEffects | 800 / 1.0 | same | none | 235 ms |

\*These are derived values, not Google-published. Overshoot = exp(−πζ/√(1−ζ²)). Settle is measured to a 1% envelope.

- **Which scheme**:
  - `MotionScheme.standard()` is "for utilitarian UI elements and recurring interactions", and it is Compose's default.
  - `MotionScheme.expressive()` is "for prominent UI elements and hero interactions".
- **Spatial vs effects**:
  - Spatial springs drive position, size, shape, scale and rotation. They may overshoot.
  - Effects springs drive color, opacity and elevation. They never bounce.
- **Speed**: fast for small components (switch, checkbox, menu, tooltip), default for medium surfaces, slow for full-screen or large ones (inferred).
- Springs have no separate exit token; they settle by physics, so exit reverses the motion.
- Platform support:
  - Compose: `MaterialTheme.motionScheme.fastSpatialSpec()` and siblings.
  - Material Web: no spring tokens.
  - Flutter: no `MotionScheme`. Build springs by hand with `SpringDescription.withDampingRatio` (unverified API).

## 8. Spring → Motion/Framer and CSS `linear()`
**Motion (Framer Motion)**: `damping = 2·ζ·√(k·m)` with m = 1.
| Spring | Motion config |
|---|---|
| Expr fastSpatial | `{ type: "spring", stiffness: 800, damping: 33.9, mass: 1 }` |
| Expr defaultSpatial | `{ type: "spring", stiffness: 380, damping: 31.2 }` |
| Expr slowSpatial | `{ type: "spring", stiffness: 200, damping: 22.6 }` |
| Std fastSpatial | `{ type: "spring", stiffness: 1400, damping: 67.3 }` |
| Std defaultSpatial | `{ type: "spring", stiffness: 700, damping: 47.6 }` |
| Std slowSpatial | `{ type: "spring", stiffness: 300, damping: 31.2 }` |
| fast / default / slow Effects | stiffness 3800 / 1600 / 800, damping 123.3 / 80 / 56.6 |

```jsx
<motion.div animate={{ scale: open ? 1 : 0.8, opacity: open ? 1 : 0 }}
  transition={{ scale: { type: "spring", stiffness: 800, damping: 33.9 },      // expressive fastSpatial
                opacity: { type: "spring", stiffness: 3800, damping: 123.3 } }} /> // fastEffects
```

**CSS `linear()` generator.** This samples the analytic damped spring
x(t) = 1 − e^(−ζωt)(cos ω_d t + (ζω/ω_d) sin ω_d t), with ω = √(k/m) and ω_d = ω√(1−ζ²).
It was self-tested: the settle times match the §7 table within 3ms, and expressive fastSpatial peaks at 1.0948.
```js
function springToLinear(stiffness, dampingRatio, { mass = 1, points = 40, settle = 0.01 } = {}) {
  const w0 = Math.sqrt(stiffness / mass), z = dampingRatio;
  const x = (t) => {
    if (z < 1) {
      const wd = w0 * Math.sqrt(1 - z * z);
      return 1 - Math.exp(-z * w0 * t) * (Math.cos(wd * t) + (z * w0 / wd) * Math.sin(wd * t));
    }
    return 1 - Math.exp(-w0 * t) * (1 + w0 * t); // critically damped (z = 1)
  };
  // settle time: underdamped = decay envelope e^(-z*w0*t) reaches `settle`; critically damped = curve within `settle` of 1
  let end = z < 1 ? -Math.log(settle) / (z * w0) : 0;
  if (z >= 1) for (let t = 0; t < 5; t += 0.001) if (1 - x(t) > settle) end = t;
  const ms = Math.ceil(end * 1000);
  const stops = [];
  for (let i = 0; i <= points; i++) {
    const v = i === points ? 1 : +x((end * i) / points).toFixed(4);
    stops.push(i === 0 || i === points ? `${v}` : `${v} ${((100 * i) / points).toFixed(1)}%`);
  }
  return { duration: `${ms}ms`, easing: `linear(${stops.join(', ')})` };
}
// springToLinear(800, 0.6) -> { duration: '272ms', easing: 'linear(0, ...)' }
```
Pre-computed expressive fastSpatial (800 / 0.6), 20 stops, duration **272ms**:
```css
--md-spring-expressive-fast-spatial: linear(0, 0.0628 5%, 0.2116 10%, 0.3975 15%, 0.585 20%, 0.7517 25%, 0.8858 30%, 0.9837 35%, 1.0474 40%, 1.0821 45%, 1.0944 50%, 1.0911 55%, 1.0785 60%, 1.0613 65%, 1.0434 70%, 1.027 75%, 1.0135 80%, 1.0034 85%, 0.9966 90%, 0.9928 95%, 1);
```
- Apply spatial `linear()` springs **only** to `transform` (and other spatial properties). For opacity and color, use an effects spring or a plain decelerate curve over the same short duration, so they never overshoot.
- Google publishes no official CSS `linear()` strings; these are derived.

## 9. Component animations
**Ripple and state layer by version**
| Version | Values |
|---|---|
| MD1 | Polymer ink: opacity 0.25, ≈1s exponential growth (see §3) |
| MD2 (MDC-Web) | Fade-in **75ms**, fade-out **150ms**, translate **225ms**, state wash 15ms |
| M3 (Compose ripple) | Fade-in **75ms** linear. Radius grows over **225ms** FastOutSlowIn from a start radius of 0.3 × max(w, h). Fade-out **150ms** linear. |

Android 12+ uses the platform sparkle ripple (RippleDrawable); its timings are (unverified).

**M3 / M3E component motion (Compose, androidx-main)**
| Component | Motion |
|---|---|
| Tooltip | Scale 0.8→1 on fastSpatial, alpha on fastEffects. Stays visible **1500ms**. Show delay: platform hover 500ms (see `interaction-accessibility.md`); M3 component delay (unverified). |
| Snackbar | Alpha on fastEffects, scale 0.8↔1 on fastSpatial. Short **4000ms**, Long **10000ms**, Indefinite. Defaults to Short without an action, Indefinite with one. Live region polite. |
| Dropdown menu | Scale 0.8→1 from the anchor-derived transform origin on fastSpatial, alpha on fastEffects. Expressive menu groups: expand and shrink on fastSpatial; fade and color on fastEffects. Item shape morph on fastSpatial. |
| Switch | Thumb position and thumb size (16→24→28 pressed) on fastSpatial |
| Checkbox | Check drawing on defaultSpatial (snaps when turning off). Colors on fast or default effects. |
| Nav bar | Item color and indicator alpha on defaultEffects. Indicator pill width/scale on fastSpatial. |
| Chips | Leading icon: fade in on slowEffects, fade out on fastEffects, expand on fastSpatial, shrink on defaultEffects |
| Bottom sheet | `tween(300, FastOutSlowIn)` (legacy spec). Scrim alpha on defaultEffects. Sheets respect motionScheme. |
| Search bar | New API: expand on slowSpatial, collapse on defaultSpatial (variants exist). Content fades on fastEffects. Legacy: enter **600ms + 100ms delay**, emphasized-decelerate; exit **350ms**, cubic(0, 1, 0, 1). |
| Top app bar | Container color fraction via FastOutLinearIn while scrolling. Title alpha easing (.8, 0, .8, .15). Snap on defaultEffects. |
| FAB menu (M3E) | Items stagger on the **slowEffects** spring (visibilityThreshold 1, so the last item isn't late). Width on fastSpatial, alpha on fastEffects. |
| Button (M3E) | Press shape morph on **defaultEffects**, deliberately bounce-free |
| Button group (M3E) | The pressed item widens by **15%** on fastSpatial (bounces in the expressive scheme) and neighbors compress |
| Pull-to-refresh | Indicator on defaultEffects; max progress arc 0.8 |
| Carousel | Snap on `spring(stiffness = StiffnessMediumLow ≈ 400)`, damping 1 |
| Elevation | MD2: shadow transition over 280ms on the standard curve |
| Dialog | No Compose motion tokens; the platform window likely animates it (unverified) |

**Loading indicator (M3E)**
- Indeterminate shape sequence: SoftBurst → Cookie9Sided → Pentagon → Pill → Sunny → Cookie4Sided → Oval. Determinate starts at Circle (rotated 360/20) and goes to SoftBurst.
- Each morph uses `spring(ζ 0.6, k 200, visibilityThreshold 0.1)`. A new morph starts every **650ms**, and each completed morph adds **+90°**.
- Global rotation is linear, **4666ms** per 360°. Determinate rotation is −progress × 180°.
- Respects `InfiniteAnimationPolicy`, so the infinite animation can be skipped.

**Wavy progress (M3E)**
- Linear: amplitude 3dp, wavelength 40dp (indeterminate 20dp). Circular: amplitude 1.6dp, wavelength 15dp.
- Wave speed is 1 wavelength per second. Amplitude is 0 when progress is ≤10% or ≥95%, and its change animates over **500ms** on the standard curve.

**Classic M3 progress (non-wavy)**
- Linear indeterminate: cycle **1750ms**. Line 1 head and tail run 1000ms each, with delays 0 / 250. Line 2 head and tail run 850ms each, with delays 650 / 900.
- Circular indeterminate: 6000ms progress cycle. The arc runs from 0.1 to 0.87. An extra 360° rotation over 300ms follows a 1500ms delay. Global rotation is 1080°.

## 10. Choreography rules and reduced motion
- **Container first, content second**: M3 search delays its content by **100ms** (short2) after the container starts.
- **Hand off; don't overlap**: fade through switches at 30% (MD2) or 35% (M3 and predictive back). Outgoing content is gone before incoming content appears.
- **Stagger**:
  - MD1: ≤20ms between item starts, in one direction.
  - M3E FAB menu: slowEffects spring per item.
  - Official M3 stagger intervals: (unverified).
- **Hierarchy**: animate the most important element first and leave persistent elements still. This M3 prose was (unverified).
- **No unrelated simultaneous motion.** Items shouldn't cross paths or move in different directions.
- **Reduced motion** (official M3 guidance not found, so this is inferred):
  - Replace slide, scale, overshoot and shape morphs with an effects-only crossfade (fast or default effects, about 100–170ms), and keep the state feedback.
  - Stop infinite loops such as the loading-indicator morph and wavy progress, or show a static or determinate form.
  - Per-platform APIs are in `interaction-accessibility.md`.
