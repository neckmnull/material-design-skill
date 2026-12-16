# MD2 (2018–2021) and GM2, the Google Material Theme

This file covers MD2 theming: color, dark theme, states, type, shape, elevation, layout and components. It also covers GM2, the 2018–2020 Google-app look. For MD2 motion patterns (container transform, shared axis, fade through, fade), see `motion.md` §MD2.
Sources: the 2020–21 reference implementations (MDC-Web v7 Sass, MDC-Android 1.3.0, Flutter `animations`). m2.material.io itself could not be fetched, so many component sizes are (unverified).

## Contents
1. Color and theming
2. Dark theme
3. States and ripple
4. Typography
5. Shape
6. Elevation and shadows
7. Layout and density
8. Components
9. GM2: Google Material Theme

## 1. Color and theming
| Role | Light baseline |
|---|---|
| primary | #6200EE |
| primary-variant | #3700B3 (unverified) |
| secondary | #03DAC6 per spec. MDC-Web v7 defaults to #018786 (conflict). |
| secondary-variant | #018786 (unverified) |
| background / surface | #FFFFFF |
| error | #B00020 |
| on-primary / on-secondary / on-surface / on-error | auto black or white by contrast. Baseline: #FFF / #000 / #000 / #FFF |

- Text emphasis is set by opacity: **high 87%, medium 60%, disabled 38%**.
- The legacy MD1 map is still present: on light, text .87 / .54 with hint and disabled at .38. On dark, text is 1.0 / .70 with hint and disabled at .5.
- The three theming subsystems are color, typography and shape. They map to `mdc-theme`, `mdc-typography` and `mdc-shape`, set through CSS variables `--mdc-theme-primary` and `--mdc-shape-small`.
- Material Theme Editor was a 2018 Sketch plugin (unverified). Material Theme Builder is its M3-era successor.

## 2. Dark theme (2019)
- The surface is **#121212**. Body text must reach at least 4.5:1 contrast on the 24dp surface.
- Elevation is shown as a **white overlay**. MDC-Android computes it as `alpha = (4.5·ln(1+dp) + 2)/100`.

| dp | 0 | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 16 | 24 |
|---|---|---|---|---|---|---|---|---|---|---|
| overlay | 0% | 5% | 7% | 8% | 9% | 11% | 12% | 14% | 15% | 16% |

- Dark-theme text is white at 87 / 60 / 38%. Dark primary is **#BB86FC**, which is also the MDC snackbar action default.
- (unverified) secondary #03DAC6, error #CF6679, on-primary #000. Use desaturated 200–50 tones because saturated colors "vibrate" on dark. White on #121212 gives 15.8:1.

## 3. States and ripple
| State | Dark ink (on light surfaces) | Light ink (on dark or primary) |
|---|---|---|
| Hover | 4% | 8% |
| Focus | 12% | 24% |
| Press | 12% | 24% |
| Selected | 8% | 16% |
| Activated | 12% | 24% |
| Dragged | 8% (unverified) | 16% (unverified) |

- Legacy pressed values: dark ink 16%, light ink 32%.
- Disabled content is on-surface at 38%. Disabled containers and outlines are on-surface at 12%.
- Ripple timings: **fade-in 75ms, fade-out 150ms, translate 225ms, states wash 15ms**.

## 4. Typography (MDC-Web v7; Roboto)
| Style | Size / LH (px) | Weight | Tracking | Transform |
|---|---|---|---|---|
| headline1 | 96/96 | 300 | −1.5 | n/a |
| headline2 | 60/60 | 300 | −0.5 | n/a |
| headline3 | 48/50 | 400 | normal | n/a |
| headline4 | 34/40 | 400 | 0.25 | n/a |
| headline5 | 24/32 | 400 | normal | n/a |
| headline6 | 20/32 | 500 | 0.25 | n/a |
| subtitle1 | 16/28 | 400 | 0.15 | n/a |
| subtitle2 | 14/22 | 500 | 0.1 | n/a |
| body1 | 16/24 | 400 | 0.5 | n/a |
| body2 | 14/20 | 400 | 0.25 | n/a |
| caption | 12/20 | 400 | 0.4 | n/a |
| button | 14/36 | 500 | 1.25 | UPPERCASE |
| overline | 12/32 | 500 | 2 | UPPERCASE |

- (conflict) Other sources list Overline as 10sp with 1.5 tracking, and H6 tracking as 0.15. Tracking in em is probably tracking ÷ size, e.g. H1 = −0.0156em (inferred).

## 5. Shape
- Categories: **small 4px, medium 4px, large 0** (CSS variables `--mdc-shape-small`, `--mdc-shape-medium`, `--mdc-shape-large`). Buttons and snackbar use small. The Flutter OpenContainer default radius is 4.
- (unverified) Membership: small = buttons, chips, text fields, snackbar, tooltip; medium = cards, dialogs, menus; large = sheets, nav drawer.
- (unverified) Corner families are rounded and **cut**; cut corners appear in the Shrine and Crane studies.

## 6. Elevation and shadows
Opacities are umbra .20, penumbra .14, ambient .12 (black). Offsets are `x y blur spread`:

| dp | Umbra | Penumbra | Ambient |
|---|---|---|---|
| 1 | 0 2 1 -1 | 0 1 1 0 | 0 1 3 0 |
| 2 | 0 3 1 -2 | 0 2 2 0 | 0 1 5 0 |
| 3 | 0 3 3 -2 | 0 3 4 0 | 0 1 8 0 |
| 4 | 0 2 4 -1 | 0 4 5 0 | 0 1 10 0 |
| 6 | 0 3 5 -1 | 0 6 10 0 | 0 1 18 0 |
| 8 | 0 5 5 -3 | 0 8 10 1 | 0 3 14 2 |
| 12 | 0 7 8 -4 | 0 12 17 2 | 0 5 22 4 |
| 16 | 0 8 10 -5 | 0 16 24 2 | 0 6 30 5 |
| 24 | 0 11 15 -7 | 0 24 38 3 | 0 9 46 8 |

Example at 2dp:
```css
box-shadow: 0 3px 1px -2px rgba(0,0,0,.2), 0 2px 2px 0 rgba(0,0,0,.14), 0 1px 5px 0 rgba(0,0,0,.12);
transition: box-shadow 280ms cubic-bezier(0.4,0,0.2,1); /* MDC elevation transition */
```
- Resting elevations: nav drawer 16, app bar 4, card 1 (up to 8), FAB 6, button 2 (up to 8), dialog 24, snackbar 6. The OpenContainer goes from 1 to 4.
- (unverified) menu 8, bottom nav 8, bottom app bar 8, FAB pressed 12, modal sheet 16, standard sheet 1, chip 0, banner 0–1, switch thumb 1, search bar 3.

## 7. Layout and density
- 4-, 8- and 12-column grids on an 8dp basis (4dp for small elements). Margins and gutters are 16 or 24dp.
- (unverified) MD2 breakpoints:

  | Width (dp) | Layout |
  |---|---|
  | 0–599 | 4 columns, 16 margins |
  | 600–904 | 8 columns, 32 margins |
  | 905–1239 | 12 columns, 840 fixed body |
  | 1240–1439 | 200 margins |
  | 1440+ | 1040 body |

  The 2018 table used 360/400/480/600/720/840/960/1024/1280/1440/1600/1920.
- Density: buttons go from 36px to 24px in −4px steps: 36 / 32 / 28 / 24 (step size inferred).

## 8. Components
- **Button**: 36px tall. Horizontal padding 8px (text) or 16px (contained and outlined). Outline 1px at 12% on-surface. Small (4px) radius. Label 14 Medium UPPERCASE with 1.25 tracking. Dense minimum height 24px.
  - (unverified) min width 64dp, icon 18dp with an 8dp gap.
- **Snackbar**:
  - Fill is on-surface mixed 80% into surface (≈#333 on white). Label is surface at 87%. Action is #BB86FC.
  - 344–672px wide, elevation 6, 8px padding, small radius.
  - **Enter 150ms, exit 75ms**.
  - (unverified) timeout 4–10s (MDC-Web default 5000).
- (unverified, training knowledge):
  - **FAB and app bars**: FAB 56/40dp, icon 24. Extended FAB 48dp, pill-shaped. Bottom app bar 56dp with a FAB cradle (margin 5dp, corner 8dp). App bar 56dp (mobile) / 64dp (desktop).
  - **Navigation**: bottom nav 56dp with 3–5 destinations and 12/14sp labels. Navigation rail (2020) 72dp. Tabs 48dp, or 72dp with icon and label, with a 2dp indicator.
  - **Inputs**: text field 56dp (dense 40–48). The filled variant has a 4dp top radius. The outlined variant has a 1dp border, 2dp when focused. Chips 32dp, fully round.
  - **Overlays**: dialog min 280dp, radius 4, elevation 24, scrim 32%. Menu item 48dp, min width 112, elevation 8. Tooltip 24dp (32 on mobile), 10/14sp, grey at 90%.
  - **Other**: linear progress 4dp. Banner 1–2 lines. Backdrop component. List rows 48/56/72/88dp.

## 9. GM2: Google Material Theme (I/O 2018; Gmail, Drive and others in 2018–2019)
- **Signature**: stark white backgrounds, **Google Sans** (a size-optimized Product Sans), the four Google colors, rounded and pill shapes, bold or outlined icons. Google's stated goal was "familiarity and trust".
- **Drive web**: a pill-shaped "New" button with a four-color plus, and a background changed from light grey to white.
- **Material Icons**: five themes, Filled (baseline), Outlined, Rounded, Two-Tone and Sharp (2018 launch date unverified).
- (unverified) **GM2 palette**:

  | Token | Hex |
  |---|---|
  | Blue 600 (accent) | #1A73E8 |
  | Blue 700 | #1967D2 |
  | Red 600 | #D93025 |
  | Yellow 600 | #F9AB00 |
  | Green 700 | #1E8E3E |
  | Grey 900 (text) | #202124 |
  | Grey 700 (secondary text, icons) | #5F6368 |
  | Grey 300 (dividers, outlines) | #DADCE0 |
  | Grey 100 (search fill) | #F1F3F4 |
  | Active nav fill | #E8F0FE, with blue text |

- (unverified) **GM2 shape and type**:
  - Pill-shaped buttons and chips.
  - Nav drawer active item rounded on the right only (`0 24px 24px 0`).
  - Search bar 8dp radius or pill.
  - Google Sans for headings and buttons, Roboto for body.
  - **Sentence-case buttons, not ALL CAPS.**
  - Outlined icons in #5F6368.
- Sound and haptics sections existed in MD2, but none of their content was retrieved.
