# Interaction and accessibility (all versions)

This file covers touch and gesture timings, touch targets, focus, contrast, reduced motion per platform, haptics, semantics, RTL and UX writing. The AOSP `ViewConfiguration` timings are verified from source; most API names below are (unverified), from standard knowledge.

## Contents
1. Touch and gesture timings
2. Touch targets and spacing
3. Focus indicators
4. Contrast
5. Reduced motion per platform
6. Haptics
7. Semantics and labels
8. RTL
9. UX writing
10. Feedback timing summary

## 1. Touch and gesture timings (AOSP `ViewConfiguration`, verified)
| Constant | Value |
|---|---|
| Long press (`DEFAULT_LONG_PRESS_TIMEOUT`) | **400ms**. The older 500ms value is outdated. Read `ViewConfiguration.getLongPressTimeout()` at runtime because users can change it. |
| Tap timeout | 100ms |
| Double-tap timeout | 300ms (min 40ms between taps) |
| Multi-press timeout | 300ms |
| Pressed-state duration | 64ms |
| Touch slop | 8dp |
| Double-tap slop | 100dp |
| Fling velocity min / max | 50 / 8000 |
| Scrollbar fade | 250ms |
| Hover → tooltip show | 500ms |
| Long-press tooltip hide | 1500ms (Compose tooltip visible duration is also 1500ms) |
| Hover tooltip hide | 15000ms |
| Key repeat delay | 50ms |
| Zoom controls timeout | 3000ms |

On the web, use these values too: a 400ms long-press timer, cancel the press if the pointer moves more than 8px, and show hover tooltips after 500ms.

## 2. Touch targets
| Version | Rule |
|---|---|
| MD1 | ≥ **48×48dp** (≈9mm), ≥8dp between targets. Buttons are 36dp tall inside a 48dp target. Dense icon targets are 40dp. |
| MD2 | 48dp targets (density reduces the visual size only; unverified) |
| M3 | ≥ **48×48dp**. Icon buttons, checkboxes, radios and switches draw a 40dp state layer inside a 48dp target. The search-bar avatar target is 48. |

- Platform helpers:
  - Compose: `Modifier.minimumInteractiveComponentSize()`.
  - Flutter: `MaterialTapTargetSize.padded`.
  - Web: pad the element or extend the hit area with `::after` to at least 48px.
- WCAG 2.2 AA (2.5.8) requires only 24×24 CSS px; Material asks for 48.

## 3. Focus
| Version | Focus indicator |
|---|---|
| MD1 | 12% focus overlay. MDL focus shadow `0 0 8px rgba(0,0,0,.18), 0 8px 16px rgba(0,0,0,.36)`. |
| MD2 | Focus state layer 12% (dark ink) or 24% (light ink) |
| M3 | Focus ring **3dp**, offset **2dp** outward, color **secondary**. It animates from 8dp to 3dp on focus. The state layer is 10% (12% before 2024). |

Web M3:
```css
:focus-visible { outline: 3px solid var(--md-sys-color-secondary); outline-offset: 2px; }
```
Never remove a focus indicator without replacing it.

## 4. Contrast
- **MD1**: text ≥ 4.5:1, with 7:1 preferred.
- **MD2 dark theme**: body text ≥ 4.5:1 on the 24dp (16% overlay) surface.
- **M3**: contrast is built into the role curves. At the default level: on-roles 4.5:1, primary vs surface 3:1, onSurfaceVariant 3:1, outline 1.5:1. Medium and high contrast (contrastLevel 0.5 / 1) raise targets to 7:1 and 11:1. "Dynamic color is designed to meet accessibility standards for color contrast."
- **WCAG**: 4.5:1 for text, 3:1 for large text and UI components.
- Always put **onX on X**. Don't put secondary text colors (onSurfaceVariant) on container-highest surfaces without checking contrast.

## 5. Reduced motion (API names unverified)
| Platform | Detect | Notes |
|---|---|---|
| Web | `@media (prefers-reduced-motion: reduce)` or `matchMedia('(prefers-reduced-motion: reduce)').matches` | Swap spatial transitions for a short opacity crossfade. Avoid the global `*{transition-duration:.01ms!important}` hammer except as a last resort, because it also removes feedback. |
| Android Views | `Settings.Global.getFloat(cr, Settings.Global.ANIMATOR_DURATION_SCALE, 1f) == 0f` | Animators scale automatically |
| Compose | Animations honor the duration scale. `MotionDurationScale`; `LocalReducedMotion` (unverified) | The LoadingIndicator checks `InfiniteAnimationPolicy` (verified) |
| Flutter | `MediaQuery.disableAnimationsOf(context)`; `MediaQuery.of(context).accessibleNavigation` | Use a duration-zero or fade-only path |

Rule: replace slide, scale, overshoot and morph with a crossfade, stop infinite loops, and keep state-change feedback such as color, the state layer and text. Official M3 reduced-motion guidance was not found.

## 6. Haptics (API names unverified)
- Android `View.performHapticFeedback(HapticFeedbackConstants.X)`:
  - CONFIRM and REJECT (API 30)
  - CLOCK_TICK, CONTEXT_CLICK, LONG_PRESS, KEYBOARD_TAP, VIRTUAL_KEY
  - GESTURE_START and GESTURE_END (API 30)
  - TOGGLE_ON and TOGGLE_OFF, SEGMENT_TICK, SEGMENT_FREQUENT_TICK
  - DRAG_START (API 34)
- Compose: `LocalHapticFeedback.current.performHapticFeedback(HapticFeedbackType.LongPress | Confirm | Reject | ToggleOn …)`. Newer types arrived in Compose UI 1.8.
- Flutter: `HapticFeedback.lightImpact()` and `selectionClick()`.
- The web has no reliable equivalent. `navigator.vibrate` is Android-only and should be used sparingly.
- Android 16 M3E pairs springy motion with haptics, for example a "satisfying haptic rumble" when dismissing a notification.
- Use haptics sparingly, tied to a meaningful state change, never as the only feedback. Material's haptics guidance page was not retrieved.

## 7. Semantics
- Compose: `Modifier.semantics { contentDescription = …; role = Role.Button }`, `clearAndSetSemantics`.
- Flutter: `Semantics(label:, button: true)`.
- Web: use a native `<button>`, add `aria-label` to icon-only buttons, and use `role="status"` / `aria-live="polite"` for snackbars. The Compose snackbar uses a polite live region.
- **Keep text labels on actions.** M3E research found that removing labels from email actions hurt usability.

## 8. RTL
- **Mirror** directional icons: back and forward arrows, send, list bullets, progress direction.
- **Do not mirror** media and clock icons, checkmarks or logos.
- Compose: `Icons.AutoMirrored.Filled.ArrowBack`. Web: logical properties (`margin-inline-start`, `inset-inline-end`) and `:dir(rtl)`.
- Shared-axis X and slide directions flip in RTL. Forward = slide toward the inline start.

## 9. UX writing (Material guidance; unverified this session)
- **Sentence case** for all UI text in M3 and GM2. MD1 and MD2 buttons were ALL CAPS, so keep caps only in MD1/MD2 replicas.
- Button labels are short verbs naming the action ("Save", "Delete draft"). Avoid "OK" or "Yes" when a specific verb fits.
- Dialog actions: dismissive on the left, confirming on the right, all text buttons in M3.
- Snackbars have at most one action, never "Dismiss" or "Cancel" (MD1 rule), and no icons (MD1).
- No ending punctuation in labels. Use "you/your", not "my".

## 10. Feedback timing summary
| Feedback | Timing |
|---|---|
| Press visual | Ripple or state-layer fade-in 75ms (MD2 and M3); the 64ms pressed-state minimum |
| Hover state | Instant overlay (8% M3, 4% / 8% MD2) |
| Tooltip | Show after 500ms hover or a 400ms long press. Visible 1500ms after a long press, up to 15s on hover. |
| Snackbar | MD1 MDL 2750ms. MD2 MDC-Web 5000ms default, 4–10s (unverified). M3 Compose 4000 / 10000ms. MDC-Android LENGTH_SHORT ≈1500 / LONG ≈2750 (unverified). |
