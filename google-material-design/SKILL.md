---
name: google-material-design
description: Design and implement UI in Google's Material Design style, covering visuals, motion, interaction states, rules and accessibility, across every version. MD1 (2014-2017, paper and ink, Lollipop), MD2 and the GM2 Google-app look (2018-2021), Material 3 / Material You with dynamic color (2021+), and M3 Expressive (2025-2026, springs, shape morphing, big buttons). Use it when the user mentions Material Design, Material You, Material 3, M3, M3 Expressive, MD1, MD2, Material 2, "Google style", "like Google apps", "Android-style" or "Pixel-style" UI, Google-like animations, motion, transitions or ripples, dynamic color or tonal palettes, or Material theming in Jetpack Compose, Flutter, Material Web, MUI or Angular Material. Gives exact tokens (colors, type, shape, elevation, state layers), easing curves, durations, springs, choreography and ready-to-paste code for Web (CSS/JS/React), Compose and Flutter.
---

# Google Material Design (MD1 → M3 Expressive)

All numbers in this skill and its references come from research notes compiled in Dec 2026 from Google source code and archives: Compose material3 tokens, MDC-Android/Web, Flutter, material-color-utilities, m1.material.io and design.google. Values marked **(unverified)** were not confirmed in a primary source, and **(conflict)** marks sources that disagree. Keep those markers when passing values on, and never present a marked value as Google spec.

## 0. Before anything: read `LEARNINGS.md`

Read the **User preferences** and **Open gaps** sections of `LEARNINGS.md` (the log below them is history, so skim it only if your task touches the same area). Preferences override the defaults in §6. Open gaps tell you which values have no trusted source yet.

## 1. Pick the version first

The versions differ in curves, shadows, type and shape, so decide the version before writing any code. Use the first signal that applies:

| Signal in the request or codebase | Version |
|---|---|
| Explicit mention: "MD1", "Lollipop", "2014/2015 Android", "paper & ink", MDL, Materialize, Polymer paper-* | **MD1** → `references/md1.md` |
| "Material 2", "MDC", MUI (any version, MD2-styled), `mdc-*` classes, `androidx.compose.material` (not material3), Flutter `useMaterial3: false`, purple #6200EE baseline | **MD2** → `references/md2-gm2.md` |
| "Google apps 2018-2020", Gmail/Drive 2019 look, Google Sans + stark white + pill buttons | **GM2** → `references/md2-gm2.md` §GM2 |
| "Material You", "Material 3", "M3", dynamic color, `--md-sys-*`, `--mat-sys-*`, `md-*` web components, `androidx.compose.material3`, Flutter default theme, #6750A4 seed | **M3** → `references/m3.md` |
| "Expressive", "M3E", "Android 16/17 look", springs, shape morphing, button groups, FAB menu, loading indicator, `MotionScheme.expressive()`, `MaterialExpressiveTheme` | **M3 Expressive** → `references/m3.md` + `references/m3-expressive.md` |
| "Retro Android", "old Google", "classic Material" | MD1 (or MD2 if they cite 2018-2020) |
| "Modern Google", "current Android", "Pixel" | M3 Expressive-era tokens |
| Existing code already uses one system's tokens | **Match the codebase.** Don't silently upgrade or mix versions. |
| Nothing indicates a version | Use current **M3 Expressive-era tokens** (current Compose values, standard motion scheme, expressive only for hero moments) and **say so** in one line. |

Ask only when the signals genuinely conflict, for example "MD2 but with dynamic color". In that case, offer the two closest options.

## 2. Workflow

1. **Version**: use §1 above.
2. **Platform**: Web (CSS/React/Angular/Material Web/MUI), Jetpack Compose, Flutter, or platform-agnostic spec. Detect it from the files present (`package.json`, `build.gradle(.kts)`, `pubspec.yaml`).
3. **Load references**: open the version file, then `references/motion.md` for any animation, then the platform file. Load `references/interaction-accessibility.md` for touch, focus, contrast, RTL or UX copy work. The file map in §7 lists each one.
4. **Apply visual tokens**: color roles or palette, type scale, shape scale, elevation, spacing and grid. Use token names, not raw hex scattered through the code.
5. **Apply motion**: choose the transition pattern, curve or spring, duration and choreography from `motion.md`, for the same version.
6. **Apply states**: hover, focus, pressed, dragged, selected and disabled, using that version's opacities, plus ripple or state layer.
7. **Accessibility pass**: 48dp targets, contrast, a visible focus ring, reduced motion, labels and semantics, RTL.
8. **Report**: give the version and token source used, and list any (unverified) values you relied on.
9. **Improve the skill**: run the §8 loop. This step is required, not optional.

## 3. Cross-version cheat sheet

### Easing (cubic-bezier)
| Role | MD1 / MD2 | M3 (2021+) |
|---|---|---|
| Standard / on-screen move | `0.4,0,0.2,1` (FastOutSlowIn) | standard `0.2,0,0,1` |
| Enter (decelerate) | `0,0,0.2,1` (LinearOutSlowIn) | emphasized-decelerate `0.05,0.7,0.1,1`; standard-decelerate `0,0,0,1` |
| Exit, permanent (accelerate) | `0.4,0,1,1` (FastOutLinearIn) | emphasized-accelerate `0.3,0,0.8,0.15`; standard-accelerate `0.3,0,1,1` |
| Exit, may return (sharp) | `0.4,0,0.6,1` | n/a |
| Emphasized (hero) | n/a | path `M0,0 C0.05,0 0.133333,0.06 0.166666,0.4 C0.208333,0.82 0.25,1 1,1`. Web and Compose stand-in: `0.2,0,0,1` |
| Legacy (M2 parity inside M3) | n/a | `0.4,0,0.2,1` / `0,0,0.2,1` / `0.4,0,1,1` |

(conflict) MDC-Android tokens.xml v34 lists emphasized-accelerate `0.3,0,0.8,0.2` and emphasized-decelerate `0.1,0.7,0.1,1`. Compose, Flutter, Web and MDC docs all use the values in the table above.

### Durations
| MD1/MD2 (mobile) | ms | M3 tokens | ms |
|---|---|---|---|
| Standard transition | 300 | short1-4 | 50 / 100 / 150 / 200 |
| Enter | 225 | medium1-4 | 250 / 300 / 350 / 400 |
| Exit | 195 | long1-4 | 450 / 500 / 550 / 600 |
| Large full-screen | 375 | extra-long1-4 | 700 / 800 / 900 / 1000 |
| Ceiling | 400 | | |

MD1 platform scaling: tablet +30%, wearable −30%, desktop 150–200ms.

### M3 Expressive springs (stiffness / damping ratio; Motion/Framer `damping` = 2ζ√k)
| Token | Standard scheme | Expressive scheme |
|---|---|---|
| fastSpatial | 1400 / 0.9 (damping ≈ 67.3) | 800 / 0.6 (damping ≈ 33.9) |
| defaultSpatial | 700 / 0.9 (≈ 47.6) | 380 / 0.8 (≈ 31.2) |
| slowSpatial | 300 / 0.9 (≈ 31.2) | 200 / 0.8 (≈ 22.6) |
| fast / default / slow Effects | 3800 / 1600 / 800, ζ 1.0 | same (never bounce) |

Use **spatial** springs for position, size, shape and scale. Use **effects** springs for color, opacity and elevation. Compose `MaterialTheme` defaults to `MotionScheme.standard()`.

### State overlays (opacity of the content/"on" color)
| State | MD2 dark ink (on light) | MD2 light ink (on dark/primary) | M3 2021-23 (MW v0_192) | M3 current (Compose) |
|---|---|---|---|---|
| Hover | 4% | 8% | 8% | 8% |
| Focus | 12% | 24% | 12% | 10% |
| Pressed | 12% | 24% | 12% | 10% |
| Selected / activated | 8% / 12% | 16% / 24% | n/a | n/a |
| Dragged | 8% (unverified) | 16% (unverified) | 16% | 16% |
| Disabled content / container | 38% / 12% | n/a | 38% / 12% | 38% / 10% (buttons) |

MD1 uses its own button press fills instead. See `md1.md`.

### Elevation
- **MD1**: dialog 24, drawer 16, FAB 6→12, bottom nav and menu 8, card and raised button 2→8, app bar 4, snackbar 6, refresh 3, switch 1 (dp). Shadows have 3 layers: umbra .20, penumbra .14, ambient .12.
- **MD2**: the same shadow model. Card 1, app bar 4, FAB 6, nav drawer 16, dialog 24. Dark theme adds a white overlay of 0/5/7/8/9/11/12/14/15/16% at 0/1/2/3/4/6/8/12/16/24dp on #121212.
- **M3**: levels 0 / 1 / 3 / 6 / 8 / 12 dp. Show elevation mostly with **surface-container color roles**. Reserve shadows for floating elements: FAB, elevated card and button, menu, dialog.

### Type scale names
- **MD1**: Display 4/3/2/1 (112/56/45/34), Headline 24, Title 20 Medium, Subhead 16, Body 2/1 14, Caption 12, Button 14 Medium ALL CAPS.
- **MD2**: H1–H6 (96/60/48/34/24/20), Subtitle1/2, Body1/2, Caption, BUTTON, OVERLINE (13 styles).
- **M3**: display / headline / title / body / label × large / medium / small (15 styles), 57 → 11sp.
- **M3E**: 15 more *Emphasized* twins that keep size and line height and use a heavier weight.

### Shape
- **MD1**: 2dp corners on buttons, cards and snackbar; FABs are circles.
- **MD2**: small = medium = 4px, large = 0. Rounded or cut corner families.
- **M3**: none 0, extraSmall 4, small 8, medium 12, large 16, extraLarge 28, full.
- **M3E**: adds largeIncreased 20, extraLargeIncreased 32, extraExtraLarge 48, the 35 MaterialShapes, and round↔square press morphs.

### Breakpoints
- **MD1**: 4 columns <600, 8 columns 600–839, 12 columns ≥840. Gutters 16dp (<600) or 24dp. More steps at 360/400/480/720/960/1024/1280/1440/1600/1920.
- **MD2**: 4/8/12 columns, 16 or 24dp margins and gutters. Exact table: see md2-gm2.md (unverified).
- **M3 window classes**: compact <600, medium 600–839, expanded 840–1199, large 1200–1599, extra-large ≥1600 dp. Height classes: <480 / 480–899 / ≥900. Margins 16dp compact, 24dp wider.

## 4. Universal motion rules (all versions)

- **Enter decelerates, exit accelerates**, and on-screen moves use the standard curve. Elements arrive at speed and settle; leaving elements speed up off-screen.
- **Exit is faster than enter**:
  - MD1: 225 vs 195ms.
  - MD2 fade: 150 vs 75ms.
  - M3 fade: 400 vs 150ms.
  - M3 container transform: 500 vs 400ms.
  - Springs are symmetric because physics settles them.
- **Duration scales with distance and area.** Small toggles use short tokens, component enter/exit uses medium, full-screen uses long. Never go over about 400ms in MD1/MD2; M3 hero transitions reach 450–600ms.
- **Stagger**: MD1 starts each item ≤20ms after the previous one, without waiting for it to finish, in one direction (left→right, then top→bottom). The M3 FAB menu staggers on the slowEffects spring. Don't stagger-and-slow long lists.
- **Hierarchy**: keep one focal point, use few shared elements, and don't let shared elements cross paths. The container moves first and its content follows (M3 search: content delayed 100ms).
- **Sequence, don't overlap, unrelated motion.** Fade-through hands off at 30% (MD2) or 35% (M3): the outgoing view is gone before the incoming one appears.
- **Origin**: new surfaces expand from the touch point or their anchor. Menus scale from the anchor-derived transform origin.
- **Nothing covers the FAB**: when a snackbar appears, the FAB moves up with it (MD1 rule, kept in every version) on a spatial spring or the standard curve, and returns when it hides.
- **Overshoot belongs only to spatial springs in the expressive scheme.** Never bounce opacity or color. The button corner morph deliberately uses defaultEffects to avoid bounce.
- **Reduced motion**: replace slide, scale and overshoot with a short crossfade (effects-only). Keep feedback; don't just delete it. Per-platform APIs are in `interaction-accessibility.md`.

## 5. Common anti-patterns (check every output)

1. **Mixing versions**: M3 color roles with MD2 3-layer shadows, MD1 ALL CAPS with M3 pill buttons, MD2 purple #6200EE in an "M3" theme.
2. **Wrong curve for the era**: `0.4,0,0.2,1` everywhere in an M3 design (it is only the *legacy* token there), or M3 `0.2,0,0,1` in an MD1 replica.
3. **MD2 drop shadows on M3 cards and app bars.** M3 uses tonal surface containers. App bars sit at Level0 and change only color on scroll.
4. **ALL CAPS button labels in M3, or in GM2 (unverified for GM2).** M3 uses labelLarge in sentence case. Caps belong to MD1/MD2 only.
5. **Old primary-tint elevation overlay in current M3.** Use the surfaceContainer* roles. The tint remains only as a token.
6. **Pairing roles wrongly**: put `onX` only on `X` and `onXContainer` only on `XContainer`. Use inverse* roles only together (snackbar, plain tooltip).
7. **Bouncing effects**: overshoot on opacity, color or elevation. Expressive springs used on dense utility UI where the standard scheme belongs.
8. **Expressive everywhere**: XL buttons, heavy containerization and decorative shapes on dense forms, settings and tables. Keep expressive for 1–2 hero moments and keep labels.
9. **Deprecated M3E patterns** in a "2025+" design: tall 80dp nav bar, navigation drawer (use the expanded rail), bottom app bar (use the docked toolbar), speed dial (use the FAB menu), a toolbar and a nav bar on the same page.
10. **Simultaneous unrelated motion**, items crossing paths, all list items appearing at once, durations over 400ms in MD1/MD2.
11. **Touch targets under 48dp**, no visible focus ring, removing animations without a crossfade fallback.
12. **Inventing numbers.** If a value isn't in the references, say so and mark it (unverified).

## 6. Defaults when the user gives nothing

M3 Expressive-era (current Compose tokens):
- **Color**: TonalSpot scheme, contrast 0, baseline seed #6750A4 or the user's brand color as seed.
- **Type**: Roboto (Roboto Flex). Google Sans Flex (OFL since Nov 2025) for a "Google" feel. Emphasized styles only for hero text.
- **Size and shape**: pill buttons (40dp, small size, 16dp padding), cards 12dp, dialogs 28dp.
- **States**: 8 / 10 / 10 / 16%.
- **Motion**: standard motion scheme springs for UI and the expressive scheme for hero moments. On the web without springs, use M3 easing and duration tokens.

## 7. File map: load on demand

| File | Read when |
|---|---|
| `references/md1.md` | MD1 / 2014–2017 / Lollipop replicas: palette, shadows CSS, type, keylines, components, ripple, spinner |
| `references/md2-gm2.md` | MD2 theming, dark theme overlay, state opacities, type scale, shadows table, components; GM2 Google-app look |
| `references/m3.md` | M3 / Material You: HCT and scheme variants, role→tone table, baseline hexes, type, shape, elevation, states, layout, component tokens, Material Symbols |
| `references/m3-expressive.md` | M3E: component sizes (XS–XL), FABs, button groups, toolbars, MaterialShapes, emphasized type, deprecations, research rationale, when NOT to be expressive, library status |
| `references/motion.md` | **Any animation**: curves, durations, transition choreography (%), predictive back, springs → Motion/Framer/CSS `linear()`, ripple, loading/wavy/progress, tooltip/snackbar/menu timings |
| `references/interaction-accessibility.md` | Touch timings (400ms long press etc.), targets, focus ring, contrast, reduced motion per platform, haptics, RTL, UX writing |
| `references/platform-web.md` | CSS tokens, Material Web, MUI, Angular Material, material-color-utilities, View Transitions, Motion springs, state-layer CSS, fonts |
| `references/platform-compose.md` | Compose theme, dynamic color, MotionScheme, expressive APIs, adaptive layouts, M2 vs M3 packages |
| `references/platform-flutter.md` | ThemeData / ColorScheme.fromSeed, `Durations` / `Easing`, `animations` package, springs, material_ui split, M3E status |
| `LEARNINGS.md` | **Every task**: preferences, open gaps, and the log of fixes from real use (§0, §8) |
| `examples/m3e-web-demo.html` | Known-good M3E web screen: tokens, springs via `linear()`, ripple, state layers, button group, switch, FAB menu, snackbar, dialog, fade through, loading-indicator morph, reduced motion. Reuse its patterns and re-test it after changing web tokens. |
| `scripts/validate.py` | Integrity check. Run it after every edit to the skill (§8). |

## 8. Self-improvement loop (run at the end of every task)

The skill gets better only from evidence, never from guesses. Look back over the task and ask whether any of these happened:

| Trigger | What to do |
|---|---|
| The user corrected the output: a value, the style, a rule, a taste | If it contradicts a Google value, re-check the source before changing anything. If it is taste, add it to **User preferences**. |
| A value or snippet from the references proved wrong: failed contrast, a broken snippet, a rendering bug, an API that doesn't exist | Fix the reference file in place with the smallest edit, and log it as `fixed`. |
| You needed a value the references don't have and had to infer one | Mark it (unverified) in your output, then add or update a gap under **Open gaps** and log it as `open`. |
| An open gap matters to this task and you have web or source access | Try to close it from a primary source (m3.material.io, androidx or MDC source, Flutter source). If you succeed, write the value into the reference, remove the gap, and log it as `fixed` with the URL. |
| You found newer facts in passing: a library release, a deprecation, an API rename | Update the library-status lines and log it. |

**Evidence levels** (the `Evidence:` line must start with one of these):
- `verified-source`: you read it in an official doc or Google source code during this task. Give the URL.
- `verified-test`: you measured it (contrast, timing, layout) in a browser, or a compiler or runtime confirmed it.
- `user-preference`: the user said so. It changes defaults, never Google spec values.
- `inferred`: your own reasoning. It may only become an Open gap or an (unverified) note, never a plain number in the references.

**How to write a change**
1. Edit the reference file. Keep the existing (unverified) and (conflict) markers unless you now have `verified-source` evidence for that exact value.
2. Append a log entry to `LEARNINGS.md` with the next `L-NNN` id:
   `### L-NNN · YYYY-MM-DD · fixed|open|preference`, then `- Context:`, `- Problem:`, `- Fix:` and `- Evidence:` lines.
3. Run `python scripts/validate.py` from the skill folder (`--self-test` checks the checker) and fix any error.
4. Tell the user in one line: "Skill updated: L-NNN (what changed)."

**Hygiene**
- Don't log trivia, or anything that is already true in the references.
- Merge duplicate entries.
- Once there are more than about 60 `fixed` entries, compress them into one summary line each. The facts already live in the references.
- Never rename the skill.
- Keep the frontmatter description under 1024 characters.
- Don't delete a reference section without `verified-source` evidence that it's wrong.
