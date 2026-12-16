# M3 Expressive (M3E, 2025–2026)

This file covers what Expressive adds on top of M3: component sizes, shapes and MaterialShapes, emphasized type, color, the deprecations, the research rationale, when *not* to be expressive, and library status as of Dec 2026. Read it together with `m3.md`; M3E keeps the M3 token names. Spring values are in `motion.md` §M3E.
Numbers come from the androidx Compose material3 token files (androidx-main, Dec 2026). The m3.material.io prose pages could not be fetched, so official dos and don'ts are paraphrased from design.google and press coverage.

## Contents
1. What and when
2. Research rationale
3. How to be expressive, and when not to
4. Shape and MaterialShapes
5. Emphasized typography
6. Color
7. Component sizes and specs
8. Deprecations and replacements
9. Wear OS and system UI
10. Library status (Dec 2026)
11. Reception and criticism

## 1. What and when
- M3E is an evolution of M3, **not "M4"**: same tokens and APIs, plus new variants, sizes and bolder defaults. Some press coverage calls it "Material 3.5".
- Timeline:
  - Announced May 13, 2025 (The Android Show: I/O Edition).
  - Wear OS 6: Aug 2025.
  - Pixel with Android 16 QPR1: Sep 2025 (date not cross-checked).
  - Android 17 (June 16, 2026) brought it to more OEMs and added system-wide blur tinted by dynamic color. That blur is not a Material component spec.
- Scope at launch: 15 new or updated components. Also new: a motion-physics system (springs), emphasized type, 35 decorative shapes with morphing, and an expanded color range.
  - New components: button groups, FAB menu, loading indicator, split button, toolbars.
  - Updated components: app bars, carousel, buttons, extended FAB, FAB, icon buttons, nav bar, nav rail, progress.

## 2. Research rationale (design.google)
- The scale of the research: 46 studies, more than 18,000 participants, about 3 years of work. Google calls it the "most researched update".
- Users spotted key elements **up to 4× faster** in eye-tracking tests of 10 apps. In an email case study, a large Send button was found 4× faster. These are best cases, not averages.
- Users aged 45+ were as fast as younger users, erasing the usual age gap. Preference was high in every age group, peaking at 87% for ages 18–24.
- Desirability rose: modernity +34%, subculture +32%, rebelliousness +30%.
- Google's definition: "Expressive design makes you feel something."
- Caveats from the same research:
  - Expressive design is **not one-size-fits-all**.
  - An unstructured playlist redesign looked modern but was less usable.
  - **Removing labels from email actions hurt usability**.
  - Unfamiliar designs scored lower.
  - A **"strong minority" preferred calmer designs**.

## 3. How to be expressive, and when not to
- There are five tactics: **color, shape, size, motion, containment**. Use them to evoke emotion *and* to communicate function: draw attention to the key action and group related items.
- Recipe (inferred):
  - Give the screen one primary action and make it big: a medium or large FAB, or an L/XL button.
  - Group secondary actions in a button group or a floating toolbar.
  - Put list content in rounded tonal containers. Hero cards get larger corners, grouped rows smaller ones. Connected groups have small inner corners and large outer ones.
  - Use an emphasized headline for the hero or page title.
  - Use one or two decorative MaterialShapes, as avatar or image masks or as the loading indicator.
  - Use primary or tertiary containers on the hero.
  - **Keep labels.**
- Placement rules:
  - Don't put a toolbar and a navigation bar on the same page. The nav bar goes on primary pages; toolbars go on subsequent pages that have actions.
  - Use expressive treatment only in a few **hero moments** built on familiar patterns.
- **When NOT to use it** (inferred): dense, data-heavy or task-critical screens such as forms, settings details and tables, and anywhere familiarity matters more than delight. Critics called over-containerized lists "cluttered and dense" and said XL buttons looked out of proportion.

## 4. Shape and MaterialShapes
- New corner tokens: **largeIncreased 20, extraLargeIncreased 32, extraExtraLarge 48**. The rest of the scale is in `m3.md` §4.
- `MaterialShapes` has 35 `RoundedPolygon`s:
  - Circle, Square, Slanted, Arch, Fan, Arrow, SemiCircle, Oval, Pill, Triangle, Diamond, ClamShell
  - Pentagon, Gem, VerySunny, Sunny, Cookie4Sided, Cookie6Sided, Cookie7Sided, Cookie9Sided, Cookie12Sided
  - Ghostish, Clover4Leaf, Clover8Leaf, Burst, SoftBurst, Boom, SoftBoom, Flower, Puffy, PuffyDiamond
  - PixelCircle, PixelTriangle, Bun, Heart

  They are exposed via `toShape()` / `toPath()` and morph with `Morph(start, end)` from androidx.graphics.shapes. They are still **experimental** in Compose 1.5.0.
- **Button shape morph**: the default shape is round (full). Press goes to the `pressedShape`, and selected toggles swap between round and square. For example, a Medium button's square shape is 16 and its pressed shape is 12. The morph uses the **defaultEffects** spring so it never bounces.
- Web and CSS imitation: pill buttons that become a 12–16px rounded square on press, and 28–48px radii on hero cards and sheets. The MaterialShapes need hand-authored SVG or `clip-path` (inferred).
- On Wear OS, shape morphing is the "foundational pillar", for example the play↔pause button changing shape and size.

## 5. Emphasized typography
- Each of the 15 roles gets an *Emphasized* twin with the same size, line height and tracking but a heavier weight:
  - Display, Headline, Title L and Body: 400 → 500.
  - Title M/S and Label: 500 → 700.
- Compose exposes them as `displayLargeEmphasized` and so on.
- Bigger buttons use bigger text: XS and S use labelLarge, M uses titleMedium, L uses headlineSmall, XL uses headlineLarge.
- **Google Sans Flex** went open source on Nov 18, 2025 (OFL), rebuilt by David Berlow. Its axes are weight, width, optical size, slant, grade and **ROND** roundness 0–100 (conflict: some sources say 5 axes). It is the base of the "Rounded" look. For a playful Android 16 feel, use ROND ≈ 100 (inferred).

## 6. Color
- M3E keeps the same roles. It adds an "expanded color range" and leans on **tertiary and container colors** for emphasis, using tonal surfaces in place of elevation.
- Compose ships `expressiveLightColorScheme()`, stable in 1.5.0. (conflict/unverified) The theme composable is probably `MaterialExpressiveTheme`; the release notes text says "materialExpressTheme".
- New DynamicScheme variants or 2025 color-spec tone changes: (unverified).

## 7. Component sizes (Compose tokens)
**Buttons** (all sizes default to fully round)
| Size | Height | Icon | Gap | Side padding | Label | Square | Pressed | Outline |
|---|---|---|---|---|---|---|---|---|
| XS | 32 | 20 | 4 | 12 | labelLarge | 12 | 8 | 1dp |
| S (default) | 40 | 20 | 8 | 16 | labelLarge | 12 | 8 | 1dp |
| M | 56 | 24 | 8 | 24 | titleMedium | 16 | 12 | 1dp |
| L | 96 | 32 | 12 | 48 | headlineSmall | 28 | 16 | 2dp |
| XL | 136 | 40 | 16 | 64 | headlineLarge | 28 | 16 | 3dp |

**Icon buttons**: heights XS 32, S 40, M 56, L 96, XL 136. Icons 20 / 24 / 24 / 32 / 40. Horizontal padding by width variant:
| Size | Narrow | Default | Wide |
|---|---|---|---|
| XS | 4 | 6 | 10 |
| S | 4 | 8 | 14 |
| M | 12 | 16 | 24 |
| L | 16 | 32 | 48 |
| XL | 32 | 48 | 72 |

**Toggle buttons**: `ToggleButton`, `ElevatedToggleButton`, `FilledTonalToggleButton` and `OutlinedToggleButton`. The selected state swaps round↔square.

**FABs**
| Kind | Size | Corner | Icon | Label |
|---|---|---|---|---|
| Small FAB | 40 | 12 | 24 | n/a |
| FAB | 56 | 16 | 24 | n/a |
| **Medium FAB (new)** | 80 | 20 | 28 | n/a |
| Large FAB | 96 | 28 | 36 | n/a |
| Extended S | 56 | 16 | 24 | labelLarge |
| Extended M | 80 | 20 | 28 | titleLarge |
| Extended L | 96 | 28 | 36 | headlineSmall (padding 28) |

**New components**
- **Loading indicator**:
  - 48×48 container, fully round, with a 38dp active shape. Uncontained: primary. Contained: primaryContainer with onPrimaryContainer.
  - Morphs through MaterialShapes and replaces the indeterminate spinner for short waits. Also used for pull-to-refresh.
  - Experimental. The morph timings are in `motion.md`.
- **Wavy progress**:
  - Linear: amplitude 3dp, wavelength 40dp (indeterminate 20). Circular: amplitude 1.6dp, wavelength 15dp.
  - The wave flattens when progress is ≤10% or ≥95%.
- **Button group**: buttons in a group interact. The pressed item widens by **15%** and its neighbors compress. The group can overflow into a menu. The connected variant has small inner and full outer corners and succeeds the segmented button (successor claim unverified).
- **Split button**: a primary action plus a connected menu trigger (`SplitButton`).
- **FAB menu**: opens from a FAB to show related actions and replaces the speed dial. Drive uses 6 items, which reviewers called unwieldy.
- **Toolbars**:
  - **Docked**: full width, global actions, replaces the bottom app bar.
  - **Floating**: contextual actions, can pair with a FAB, handles overflow.
  - Toolbar heights are (unverified).
- **Flexible nav bar**: short. Compose ContainerHeight is 64, versus the old tall 80.
- **Nav rail**: collapsed 96 (narrow 80), expanded 220–360dp. The expanded rail replaces the drawer.
- **Search app bar** (`AppBarWithSearch`, experimental): a taller pill, with the nav icon and avatar outside it. Seen in Gmail, Docs, Keep and Drive.
- Flexible top app bars (`MediumFlexibleTopAppBar`, `LargeFlexibleTopAppBar`).
- **Other**:
  - Expressive text fields: label position Inside or Cutout.
  - Menus with selectable and checkable items, with groups that morph.
  - `VibrantTimePickerDialog`.
  - Expressive `ListItem`; the old `ListItem` and `SegmentedListItem` are deprecated.
  - `HorizontalCenteredHeroCarousel`, `VerticalDragHandle`.
- **Slider** (2024 redesign): a 16dp track and a 4×44 bar handle. See `m3.md`. Android 16 Quick Settings sliders are blockier, with inset icons and vertical variants (token values unverified).

## 8. Deprecations and replacements (secondary sources; official notice text not read)
| Old | Use instead |
|---|---|
| Navigation drawer | Expanded navigation rail |
| Bottom app bar | Docked toolbar |
| Tall (80dp) nav bar | Flexible (short) nav bar |
| FAB speed dial | FAB menu |
| Segmented button | Connected button group (unverified) |
| Indeterminate circular spinner, for short waits | Loading indicator |
| `ListItem` / `SegmentedListItem` (non-expressive) | Expressive ListItem |
| `LocalMotionScheme` | `MaterialTheme.motionScheme` (removed in alpha27) |

## 9. Wear OS and system UI
- **Wear OS 6**:
  - EdgeButton: flat top, curved bottom, hugs the screen edge.
  - `TransformingLazyColumn`: items narrow near the top and bottom of the screen.
  - Automatic `ScrollIndicator`.
  - Dynamic color from the 2 main hues of the watch face.
  - Variable fonts on the weight and width axes.
  - Distinct shapes for cancel and confirm.
  - A wavy progress ring around play/pause.
- **Android 16**:
  - Quick Settings tiles change from pill to rounded rectangle when active.
  - Pill buttons in notifications.
  - Background blur in Quick Settings, notifications and Recents.
  - "Natural, springy" motion: dismissing a notification gives a haptic rumble, and neighboring notifications react to the drag.

## 10. Library status (Dec 2026)
- **Compose material3**:
  - 1.4.0 stable on Sep 24, 2025.
  - **1.5.0 stable on Nov 18, 2026**. Most expressive APIs graduated: ButtonGroup, SplitButton, toggle buttons, FloatingToolbar, flexible app bars, wavy progress, expressive lists, the expressive theme and color scheme.
  - Still experimental in 1.5.0: LoadingIndicator, MaterialShapes, AppBarWithSearch, carousel parallax, the static BottomSheet.
  - Slider moved to stateful APIs, which breaks source.
  - 1.6.0-alpha02 released Dec 2, 2026.
  - The 2026 dates came from a summarizer; spot-check them.
- **Material Web**: in maintenance mode, with **no M3E**. Community options: material-esm, m3e (Lit), mdui.
- **Flutter**:
  - Material moved out of the framework into `material_ui` (1.0 with Flutter 3.47, open to contributors Aug 13, 2026).
  - Official M3E is "underway" but not shipped.
  - Unofficial packages: `material_3_expressive`, `material_expressive_ui`, `m3e_buttons`.
- **MDC-Android 1.13+** expressive Views components: (unverified).
- No "Material 4" or successor to M3E exists as of Dec 2026.

## 11. Reception
- About 63% of Android Authority readers said they loved it.
- Criticisms:
  - Cramped notifications in the betas.
  - Over-containerization.
  - Oversized XL buttons in Meet and Stopwatch.
  - Short bars and floating toolbars that add little.
  - Inconsistent adoption across Google's own apps.
  - Android 17's blur compared to iOS Liquid Glass.
- Design lesson: use restraint, and make sure expressive elements still do a job.
