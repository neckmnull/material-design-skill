# Platform: Web (CSS / JS / React / Angular)

This file covers web library status as of Dec 2026, ready-to-paste CSS token sets for MD1, MD2 and M3/M3E, state-layer and focus CSS, transitions (View Transitions API, pop-ups, springs), dynamic color with material-color-utilities, Angular Material M3, MUI (MD2), and fonts and icons. Token values come from the other reference files. CSS variable *names* for M3 follow the `--md-sys-*` convention (names unverified; values verified).

## Contents
1. Library status: what to use
2. M3 / M3E token CSS (baseline)
3. MD2 token CSS
4. MD1 token CSS
5. State layer, focus, disabled
6. Motion recipes (pop-up, fade through, container transform, springs)
7. Dynamic color (material-color-utilities)
8. Angular Material (M3)
9. MUI (MD2-styled)
10. Fonts and icons

## 1. Library status (Dec 2026)
| Library | Version / status | Material version |
|---|---|---|
| `@material/web` (MWC, `md-*` web components) | **Maintenance mode** ("pending new maintainers"); no M3E | M3 (v0_192 tokens) |
| Angular Material | Most complete production M3: the `mat.theme()` mixin and `--mat-sys-*` variables | M3 |
| MUI (Material UI) | v9 (Apr 8, 2026; v8 was skipped). Still **MD2-styled**. MD3 is roadmap-only (Q2 2026 per a third-party mirror, unconfirmed). | MD2 |
| MDC-Web (`mdc-*`, `@material/theme` Sass) | Deprecated / archived (unverified) | MD2 |
| Material Design Lite, Materialize CSS | MDL archived (unverified status) | MD1 |
| Community | material-esm (M3E in progress), m3e (Lit), mdui / MDUI 2, Vuetify 3 `md3` blueprint, Beer CSS, m3-svelte (unchecked) | M3 / M3E |

There is **no official M3E web library**. For M3E, hand-roll it from tokens (below plus `m3-expressive.md`).

## 2. M3 / M3E token CSS (baseline seed #6750A4)
```css
:root {
  /* color: light */
  --md-sys-color-primary:#6750A4; --md-sys-color-on-primary:#FFFFFF;
  --md-sys-color-primary-container:#EADDFF; --md-sys-color-on-primary-container:#21005D; /* static tone 10; dynamic uses tone 30 (#4F378B) */
  --md-sys-color-secondary:#625B71; --md-sys-color-on-secondary:#FFFFFF;
  --md-sys-color-secondary-container:#E8DEF8; --md-sys-color-on-secondary-container:#1D192B;
  --md-sys-color-tertiary:#7D5260; --md-sys-color-on-tertiary:#FFFFFF;
  --md-sys-color-tertiary-container:#FFD8E4; --md-sys-color-on-tertiary-container:#31111D;
  --md-sys-color-error:#B3261E; --md-sys-color-on-error:#FFFFFF;
  --md-sys-color-error-container:#F9DEDC; --md-sys-color-on-error-container:#410E0B;
  --md-sys-color-surface:#FEF7FF; --md-sys-color-on-surface:#1D1B20; --md-sys-color-on-surface-variant:#49454F;
  --md-sys-color-surface-container-lowest:#FFFFFF; --md-sys-color-surface-container-low:#F7F2FA;
  --md-sys-color-surface-container:#F3EDF7; --md-sys-color-surface-container-high:#ECE6F0;
  --md-sys-color-surface-container-highest:#E6E0E9;
  --md-sys-color-outline:#79747E; --md-sys-color-outline-variant:#CAC4D0;
  --md-sys-color-inverse-surface:#322F35; --md-sys-color-inverse-on-surface:#F5EFF7; --md-sys-color-inverse-primary:#D0BCFF;
  --md-sys-color-scrim:#000000;

  /* type (Brand: display/headline/titleLarge; Plain: the rest) */
  --md-ref-typeface-brand:'Roboto'; --md-ref-typeface-plain:'Roboto'; /* Google look: 'Google Sans Flex' for brand */
  --md-sys-typescale-body-large-size:1rem; --md-sys-typescale-body-large-line-height:1.5rem; --md-sys-typescale-body-large-weight:400;
  /* see m3.md §3 for all 15 roles: size/LH/tracking/weight */

  /* shape */
  --md-sys-shape-corner-none:0; --md-sys-shape-corner-extra-small:4px; --md-sys-shape-corner-small:8px;
  --md-sys-shape-corner-medium:12px; --md-sys-shape-corner-large:16px; --md-sys-shape-corner-large-increased:20px;
  --md-sys-shape-corner-extra-large:28px; --md-sys-shape-corner-extra-large-increased:32px;
  --md-sys-shape-corner-extra-extra-large:48px; --md-sys-shape-corner-full:9999px;

  /* state */
  --md-sys-state-hover:.08; --md-sys-state-focus:.10; --md-sys-state-pressed:.10; --md-sys-state-dragged:.16; /* classic M3: focus/pressed .12 */

  /* motion */
  --md-sys-motion-easing-emphasized:cubic-bezier(0.2,0,0,1); /* approximation of the path curve */
  --md-sys-motion-easing-emphasized-decelerate:cubic-bezier(0.05,0.7,0.1,1);
  --md-sys-motion-easing-emphasized-accelerate:cubic-bezier(0.3,0,0.8,0.15);
  --md-sys-motion-easing-standard:cubic-bezier(0.2,0,0,1);
  --md-sys-motion-easing-standard-decelerate:cubic-bezier(0,0,0,1);
  --md-sys-motion-easing-standard-accelerate:cubic-bezier(0.3,0,1,1);
  --md-sys-motion-easing-legacy:cubic-bezier(0.4,0,0.2,1);
  --md-sys-motion-duration-short1:50ms; --md-sys-motion-duration-short2:100ms; --md-sys-motion-duration-short3:150ms; --md-sys-motion-duration-short4:200ms;
  --md-sys-motion-duration-medium1:250ms; --md-sys-motion-duration-medium2:300ms; --md-sys-motion-duration-medium3:350ms; --md-sys-motion-duration-medium4:400ms;
  --md-sys-motion-duration-long1:450ms; --md-sys-motion-duration-long2:500ms; --md-sys-motion-duration-long3:550ms; --md-sys-motion-duration-long4:600ms;
  --md-sys-motion-duration-extra-long1:700ms; --md-sys-motion-duration-extra-long2:800ms; --md-sys-motion-duration-extra-long3:900ms; --md-sys-motion-duration-extra-long4:1000ms;
}
@media (prefers-color-scheme: dark) { :root {
  --md-sys-color-primary:#D0BCFF; --md-sys-color-on-primary:#381E72;
  --md-sys-color-primary-container:#4F378B; --md-sys-color-on-primary-container:#EADDFF;
  --md-sys-color-secondary:#CCC2DC; --md-sys-color-on-secondary:#332D41;
  --md-sys-color-secondary-container:#4A4458; --md-sys-color-on-secondary-container:#E8DEF8;
  --md-sys-color-tertiary:#EFB8C8; --md-sys-color-on-tertiary:#492532;
  --md-sys-color-tertiary-container:#633B48; --md-sys-color-on-tertiary-container:#FFD8E4;
  --md-sys-color-error:#F2B8B5; --md-sys-color-on-error:#601410;
  --md-sys-color-error-container:#8C1D18; --md-sys-color-on-error-container:#F9DEDC;
  --md-sys-color-surface:#141218; --md-sys-color-on-surface:#E6E0E9; --md-sys-color-on-surface-variant:#CAC4D0;
  --md-sys-color-surface-container-lowest:#0F0D13; --md-sys-color-surface-container-low:#1D1B20;
  --md-sys-color-surface-container:#211F26; --md-sys-color-surface-container-high:#2B2930;
  --md-sys-color-surface-container-highest:#36343B;
  --md-sys-color-outline:#938F99; --md-sys-color-outline-variant:#49454F;
  --md-sys-color-inverse-surface:#E6E0E9; --md-sys-color-inverse-on-surface:#322F35; --md-sys-color-inverse-primary:#6750A4;
}}
```
**Every role set in light must be overridden in dark.** A role you forget keeps its light value, which puts dark text on a dark container. The dark on-roles follow `m3.md` (onX = tone 20, onContainer = tone 90); the values above are the baseline M3 palette tones (dark on-secondary, on-tertiary and on-*-container added after a live test, from the baseline palette, not re-fetched).
For current dynamic-color parity in light mode, use tone 30 for on-*-container: #4F378B / #4A4458 / #633B48 / #8C1D18 (primary / secondary / tertiary / error).

**Button example (M3, S size; M3E press morph):**
```css
.md-filled-button {
  height:40px; padding-inline:16px; border:0; border-radius:var(--md-sys-shape-corner-full);
  background:var(--md-sys-color-primary); color:var(--md-sys-color-on-primary);
  font:500 14px/20px var(--md-ref-typeface-plain); letter-spacing:.1px; /* labelLarge, sentence case */
  position:relative; overflow:hidden;
  transition:border-radius 166ms cubic-bezier(0,0,0,1); /* ≈ defaultEffects settle, no bounce */
}
.md-filled-button:active { border-radius:var(--md-sys-shape-corner-small); } /* M3E pressed shape for XS/S = 8px */
```
The 166ms comes from the derived defaultEffects settle time (motion.md §7); it isn't a Google CSS value.

## 3. MD2 token CSS
```css
:root {
  --mdc-theme-primary:#6200EE; --mdc-theme-secondary:#03DAC6; /* MDC-Web v7 default: #018786 (conflict) */
  --mdc-theme-background:#FFF; --mdc-theme-surface:#FFF; --mdc-theme-error:#B00020;
  --mdc-theme-on-primary:#FFF; --mdc-theme-on-secondary:#000; --mdc-theme-on-surface:#000;
  --mdc-shape-small:4px; --mdc-shape-medium:4px; --mdc-shape-large:0;
  --md2-standard:cubic-bezier(0.4,0,0.2,1); --md2-decelerate:cubic-bezier(0,0,0.2,1);
  --md2-accelerate:cubic-bezier(0.4,0,1,1); --md2-sharp:cubic-bezier(0.4,0,0.6,1);
  --md2-elevation-2:0 3px 1px -2px rgba(0,0,0,.2),0 2px 2px 0 rgba(0,0,0,.14),0 1px 5px 0 rgba(0,0,0,.12);
  --md2-elevation-8:0 5px 5px -3px rgba(0,0,0,.2),0 8px 10px 1px rgba(0,0,0,.14),0 3px 14px 2px rgba(0,0,0,.12);
}
.md2-button { height:36px; padding:0 16px; border-radius:var(--mdc-shape-small);
  font:500 14px/36px Roboto,sans-serif; letter-spacing:1.25px; text-transform:uppercase;
  box-shadow:var(--md2-elevation-2); transition:box-shadow 280ms var(--md2-standard); }
.md2-button:active { box-shadow:var(--md2-elevation-8); }
/* dark theme: surface #121212 + white overlay per elevation (md2-gm2.md §2) */
```

## 4. MD1 token CSS
```css
:root {
  --md1-primary:#3F51B5; /* Indigo 500 */ /* --md1-primary-dark: Indigo 700 for the status bar; hex not in notes, take from MDL */
  --md1-accent:#FF4081; /* Pink A200 */
  --md1-text-primary:rgba(0,0,0,.87); --md1-text-secondary:rgba(0,0,0,.54); --md1-text-hint:rgba(0,0,0,.38); --md1-divider:rgba(0,0,0,.12);
  --md1-standard:cubic-bezier(0.4,0,0.2,1); --md1-decelerate:cubic-bezier(0,0,0.2,1);
  --md1-accelerate:cubic-bezier(0.4,0,1,1); --md1-sharp:cubic-bezier(0.4,0,0.6,1);
}
.md1-raised-button { min-width:88px; height:36px; padding:0 16px; border-radius:2px;
  font:500 14px Roboto,Noto,sans-serif; text-transform:uppercase;
  box-shadow:0 2px 2px 0 rgba(0,0,0,.14),0 3px 1px -2px rgba(0,0,0,.2),0 1px 5px 0 rgba(0,0,0,.12);
  transition:box-shadow 300ms var(--md1-standard); }
.md1-snackbar { background:#323232; color:#fff; min-height:48px; border-radius:2px; } /* show/hide 250ms, timeout 2750ms (MDL) */
```
Copy the full shadow set from `md1.md` §2. The 700 shades (status bar) aren't in the notes; take them from MDL `_color-definitions.scss`.

## 5. State layer, focus, disabled (M3; for MD2, swap in its opacities)
```css
.stateful { position:relative; isolation:isolate; }
.stateful::before { content:""; position:absolute; inset:0; border-radius:inherit;
  background:currentColor; opacity:0; pointer-events:none;
  transition:opacity 150ms linear; } /* fade-out 150ms */
.stateful:hover::before { opacity:var(--md-sys-state-hover); }
.stateful:focus-visible::before { opacity:var(--md-sys-state-focus); }
.stateful:active::before { opacity:var(--md-sys-state-pressed); transition-duration:75ms; } /* fade-in 75ms */
.stateful:focus-visible { outline:3px solid var(--md-sys-color-secondary); outline-offset:2px; }
.stateful:disabled { color:color-mix(in srgb, var(--md-sys-color-on-surface) 38%, transparent);
  background:color-mix(in srgb, var(--md-sys-color-on-surface) 10%, transparent); } /* classic M3: 12% */
```
For a ripple, grow a radial pseudo-element from the pointer position: scale from 0.3 × max(w, h) to cover the element over 225ms `cubic-bezier(0.4,0,0.2,1)`, fade in over 75ms, fade out over 150ms on release.

## 6. Motion recipes
**Pop-up (menu, tooltip, snackbar), M3 springs approximated:**
```css
.menu { transform-origin:var(--anchor-origin, top left); }
.menu[data-open] { animation:md-pop 272ms var(--md-spring-expressive-fast-spatial) both,
                         md-fade 108ms cubic-bezier(0,0,0,1) both; } /* fastSpatial + fastEffects */
@keyframes md-pop { from { transform:scale(.8); } to { transform:scale(1); } }
@keyframes md-fade { from { opacity:0; } to { opacity:1; } }
```
- `--md-spring-expressive-fast-spatial` is defined in `motion.md` §8.
- For the standard scheme, use about 137ms with `--md-sys-motion-easing-standard`; there's no visible overshoot.

**M3 Fade (dialog) without springs:**
- Enter: 400ms emphasized-decelerate, scale .8→1, opacity done by 30%.
- Exit: 150ms emphasized-accelerate.
```css
@keyframes md-fade-in { 0% { opacity:0; transform:scale(.8); } 30% { opacity:1; } 100% { opacity:1; transform:scale(1); } }
.dialog[open] { animation:md-fade-in 400ms var(--md-sys-motion-easing-emphasized-decelerate) both; }
.dialog.closing { animation:md-fade-out 150ms var(--md-sys-motion-easing-emphasized-accelerate) both; }
@keyframes md-fade-out { to { opacity:0; } }
```

**Fade through via the View Transitions API** (M3: 450ms with handoff at 35%; MD2: 300ms with handoff at 30%):
```css
::view-transition-old(root) { animation:450ms var(--md-sys-motion-easing-emphasized) both md-ft-out; }
::view-transition-new(root) { animation:450ms var(--md-sys-motion-easing-emphasized) both md-ft-in; }
@keyframes md-ft-out { 0% { opacity:1; } 35%,100% { opacity:0; } }
@keyframes md-ft-in  { 0%,35% { opacity:0; transform:scale(.92); } 100% { opacity:1; transform:scale(1); } }
```
```js
document.startViewTransition?.(() => render(nextRoute)) ?? render(nextRoute);
```

**Container transform** (card → detail):
- Give both elements the same `view-transition-name`.
- Style `::view-transition-group(card)` with `animation-duration:500ms` (return 400ms) and `animation-timing-function:var(--md-sys-motion-easing-emphasized)`.
- Finish the content crossfade in the first 25%, with a 32% black scrim behind.
- The View Transitions details weren't re-read on web.dev (unverified).

**Shared axis X**: slide 30px plus the fade-through keyframes. Forward goes in from +30px and out to −30px; flip in RTL.

**Reduced motion:**
```css
@media (prefers-reduced-motion: reduce) {
  .menu[data-open], .dialog[open] { animation:md-fade 150ms linear both; } /* effects-only */
  ::view-transition-old(root), ::view-transition-new(root) { animation-duration:150ms; }
  @keyframes md-ft-in { from { opacity:0; } to { opacity:1; } }
}
```

**React with Motion (Framer)**: see the spring table in `motion.md` §8. Example: `transition={{ type:"spring", stiffness:380, damping:31.2 }}` = expressive defaultSpatial. Use effects springs for opacity.

**MD2 on the web**: fade through 300ms (out 0–90ms on `0.4,0,1,1`; in 90–300ms with scale .92→1 on `0,0,0.2,1`), and fade 150 / 75ms.

## 7. Dynamic color (`@material/material-color-utilities`)
```js
import { argbFromHex, themeFromSourceColor, applyTheme } from "@material/material-color-utilities";
const theme = themeFromSourceColor(argbFromHex("#f82506"));
const dark = matchMedia("(prefers-color-scheme: dark)").matches;
applyTheme(theme, { target: document.body, dark });
```
- Scheme-variant API (unverified): `new SchemeTonalSpot(Hct.fromInt(argb), isDark, contrastLevel)`, then `MaterialDynamicColors.primary.getArgb(scheme)`, then `hexFromArgb`.
- The repo does not accept external contributions.

## 8. Angular Material (M3)
```scss
@use '@angular/material' as mat;
html {
  color-scheme: light dark;
  @include mat.theme((color: mat.$violet-palette, typography: Roboto, density: 0));
}
body.dark-mode { color-scheme: dark; }
html { @include mat.card-overrides((elevated-container-color: red, elevated-container-shape: 32px, title-text-size: 2rem)); }
.panel { background: var(--mat-sys-surface); color: var(--mat-sys-on-surface); font: var(--mat-sys-body-large); }
```
- Palettes: red, green, blue, yellow, cyan, magenta, orange, chartreuse, spring-green, azure, violet, rose.
- Custom palettes: `ng generate @angular/material:theme-color`.

## 9. MUI (MD2-styled; v9)
- `theme.transitions` defaults:
  - easing: `easeInOut: cubic-bezier(0.4,0,0.2,1)`; (unverified) `easeOut (0,0,0.2,1)`, `easeIn (0.4,0,1,1)`, `sharp (0.4,0,0.6,1)`.
  - duration: `standard 300`, `complex 375`.
- Auto-height duration: `min(round((4 + 15·c^0.25 + c/5)·10), 3000)` ms, where `c = height/36`.
- v9 extends CSS variables using `color-mix()` and plans independence from Emotion.
- For an M3 look in MUI, override palette, shape and typography by hand. There is no official MD3 theme.

## 10. Fonts and icons
```html
<link href="https://fonts.googleapis.com/css2?family=Roboto+Flex:opsz,wght@8..144,100..1000&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200&display=block" rel="stylesheet">
<span class="material-symbols-outlined" style="font-variation-settings:'FILL' 0,'wght' 400,'GRAD' 0,'opsz' 24">home</span>
```
- The GRAD range in the URL above (−50..200) comes from the implementation notes; the M3 notes give −25..200. Both are (unverified).
- **Guard ligature icons** (found in a live test): if the font is blocked, offline, or still loading, the ligature *names* ("menu", "delete") render as wide text and break the layout. Always add `&display=block` to the icon-font URL and clamp the box:
  ```css
  .material-symbols-outlined{display:inline-block;width:1em;height:1em;overflow:hidden;white-space:nowrap;flex:none}
  ```
  For offline or sandboxed output (artifacts, previews without network), use inline SVG icons instead of the font.
- **Google Sans Flex** is on Google Fonts under OFL (Nov 2025). Older Google Sans was not generally licensed for third-party apps, so check the terms before using it.
- Legacy icon fonts: MD1/MD2 used the `Material Icons` font with Filled, Outlined, Round, Two-Tone and Sharp themes.
