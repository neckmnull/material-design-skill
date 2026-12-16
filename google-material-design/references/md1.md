# MD1: Material Design 1 (2014–2017)

This file has the exact values needed to reproduce an authentic MD1 / Lollipop-era UI: principles, elevation and shadow CSS, palette, type, keylines and grid, components, icons, and era markers. For motion, see `motion.md` §MD1.
Sources: the m1.material.io archive (the final 2016–2017 state), plus Google's MD1 code (Material Design Lite `mdl-1.x` and Polymer `paper-*`). The original 2014 spec pages could not be fetched.

## Contents
1. Principles
2. Elevation and shadows
3. Color
4. Typography
5. Layout, keylines, grid
6. Components
7. Icons
8. Era markers and evolution

## 1. Principles
- The UI is sheets of **1dp-thick paper** at different elevations, lit by a light source. **Shadows are the only cue** for separation. Higher elevation gives a softer, larger shadow.
- Material **cannot pass through other material**. A child's elevation is relative to its parent's. Responsive elements return to their resting elevation after input.
- Motion principles (2016 rewrite):
  - **Responsive**: react at the point of input.
  - **Natural**: weight, friction, gravity.
  - **Aware**: material can push, attract or join other material.
  - **Intentional**: guide focus.
- Transitions should be quick, clear and cohesive. **Movement follows arcs**, and easing mimics friction, so starts and stops are never instant.
- Material can transform, for example a FAB morphing into a toolbar or sheet. The morph must be reversible and must not pass through other sheets.
- The 2014 slogans "Material is the metaphor / Bold, graphic, intentional / Motion provides meaning" and the key light + ambient light shadow model are (unverified wording).

## 2. Elevation and shadows
| Component | Resting dp | Dynamic dp |
|---|---|---|
| Dialog, picker | 24 | n/a |
| Nav drawer, right drawer, modal bottom sheet | 16 | n/a |
| FAB | 6 | 12 pressed |
| Bottom navigation | 8 | n/a |
| Menu | 8 | sub-menu 9, +1 per level |
| Card | 2 | 8 raised / picked up |
| Raised button | 2 (desktop 0) | 8 pressed (desktop 2) |
| Snackbar | 6 | n/a |
| App bar | 4 | n/a |
| Refresh indicator | 3 | n/a |
| Quick entry / search bar | 2 | 3 scrolled |
| Switch | 1 | n/a |

On desktop, resting elevation is 2dp below the listed values unless noted. A flat button sits at 0dp, and a disabled raised button drops to 0dp.

**MDL shadow CSS.** Opacities: penumbra .14, umbra .20, ambient .12.
```css
/* 2dp  */ box-shadow: 0 2px 2px 0 rgba(0,0,0,.14), 0 3px 1px -2px rgba(0,0,0,.2), 0 1px 5px 0 rgba(0,0,0,.12);
/* 3dp  */ box-shadow: 0 3px 4px 0 rgba(0,0,0,.14), 0 3px 3px -2px rgba(0,0,0,.2), 0 1px 8px 0 rgba(0,0,0,.12);
/* 4dp  */ box-shadow: 0 4px 5px 0 rgba(0,0,0,.14), 0 1px 10px 0 rgba(0,0,0,.12), 0 2px 4px -1px rgba(0,0,0,.2);
/* 6dp  */ box-shadow: 0 6px 10px 0 rgba(0,0,0,.14), 0 1px 18px 0 rgba(0,0,0,.12), 0 3px 5px -1px rgba(0,0,0,.2);
/* 8dp  */ box-shadow: 0 8px 10px 1px rgba(0,0,0,.14), 0 3px 14px 2px rgba(0,0,0,.12), 0 5px 5px -3px rgba(0,0,0,.2);
/* 16dp */ box-shadow: 0 16px 24px 2px rgba(0,0,0,.14), 0 6px 30px 5px rgba(0,0,0,.12), 0 8px 10px -5px rgba(0,0,0,.2);
/* 24dp */ box-shadow: 0 9px 46px 8px rgba(0,0,0,.14), 0 11px 15px -7px rgba(0,0,0,.12), 0 24px 38px 3px rgba(0,0,0,.2);
/* focus */ box-shadow: 0 0 8px rgba(0,0,0,.18), 0 8px 16px rgba(0,0,0,.36);
```
(conflict) The layer-to-opacity labels for the 24dp shadow were jumbled in the source. The MD2 table (`md2-gm2.md`) gives 24dp as umbra `0 11 15 -7` .2, penumbra `0 24 38 3` .14, ambient `0 9 46 8` .12, which is the likely correct pairing.

Elevation changes such as card 2→8 and button 2→8 animate the shadow with `cubic-bezier(0.4,0,0.2,1)`. That is MDL's default curve; the pairing is inferred.

## 3. Color
- There are **19 hues**: Red, Pink, Purple, Deep Purple, Indigo, Blue, Light Blue, Cyan, Teal, Green, Light Green, Lime, Yellow, Amber, Orange, Deep Orange, Brown, Grey, Blue Grey.
- Each hue has shades 50–900 plus accents A100/A200/A400/A700. Brown, Grey and Blue Grey have **no** accents.
- **Primary = 500. Status bar = 700** (Android `colorPrimaryDark`). The canonical rule is toolbar = 500, but the source phrasing for this is (unverified).
- The accent (later called "secondary") must contrast with its surroundings and must not be just a lighter or darker shade of the primary.
- Sample hexes: Red 500 #F44336, Indigo 500 #3F51B5, Pink A200 #FF4081, Blue 500 #2196F3, Teal 500 #009688.
- The classic pairing is Indigo 500 + Pink A200 (inferred). The full 254-swatch table is not in the notes; copy it from m1 Color or MDL `_color-definitions.scss`.
- The snackbar background is **#323232**.

| Element | Black on light | White on dark |
|---|---|---|
| Primary text | 87% | 100% |
| Secondary text | 54% | 70% |
| Disabled / hint | 38% (2014: 26%, unverified on the color page) | 50% |
| Dividers | 12% | 12% |
| Active icon | 54% | 100% |
| Inactive icon | 38% | 50% |

System icons: active and focused 87% / 100%, active and unfocused 54% / 70%, inactive 38% / 50% (light / dark).

## 4. Typography
- Typefaces: Roboto, with Noto for other scripts. Stack: `Roboto, Noto, sans-serif`.
- Basic English scale: 12, 14, 16, 20, 34.

| Style | Size | Weight | Line height | Tracking | Opacity |
|---|---|---|---|---|---|
| Display 4 | 112px | 300 | 1 | −0.04em | .54 |
| Display 3 | 56px | 400 | 1.35 | −0.02em | .54 |
| Display 2 | 45px | 400 | 48px | n/a | .54 |
| Display 1 | 34px | 400 | 40px | n/a | .54 |
| Headline | 24px | 400 | 32px | n/a | .87 |
| Title | 20px | 500 | 1 | 0.02em | .87 |
| Subhead | 16px | 400 | 24px (Subhead-2: 28px) | 0.04em | .87 |
| Body 2 | 14px | 500 | 24px | 0 | .87 |
| Body 1 | 14px | 400 | 24px | 0 | .87 |
| Caption | 12px | 400 | 1 | 0 | .54 |
| Menu | 14px | 500 | 1 | 0 | .87 |
| Button | 14px **UPPERCASE** | 500 | 1 | 0 | .87 |

- The app bar title is 20sp Medium.
- Desktop sizes: Subhead 15sp and Body 1 13sp.
- Dense and tall scripts: Title through Caption are 1px larger, with line height +0.1em. Buttons are 15sp.
- Contrast must be at least 4.5:1, and 7:1 is preferred. Aim for about 60 characters per line.
- Android sp line heights such as Title 20/28 are (unverified); use the MDL values above.

## 5. Layout, keylines, grid
- Use an **8dp grid**, with a 4dp grid for type and toolbar icons.
- **Mobile**:
  - Edge margin 16dp, content keyline **72dp** (after an icon or avatar).
  - Status bar 24dp, toolbar **56dp**, subtitle row 48dp, list item 72dp.
  - Spacing between content areas 8dp. FAB 56dp. Drawer items 48dp. Drawer width = screen − 56dp.
- **Tablet**: edge margin 24dp, keyline 80dp, toolbar **64dp**, card content left padding 104dp.
- **Increments**: 1 increment = 56dp. An extended app bar is 2 increments; the right panel is 5 increments.
- **Touch target ≥ 48×48dp**, with ≥8dp between targets. Avatar 40dp, icon 24dp, button 36dp tall inside a 48dp target.
- **Ratio keylines**: 16:9, 3:2, 4:3, 1:1, 3:4, 2:3.
- The **responsive grid** (2015) is below. Gutters are 16dp when the smallest width is under 600dp. Desktop breakpoints sit 16dp below the listed values. Margins and gutters may be 8, 16, 24 or 40dp.

| Breakpoints (dp) | Columns | Gutter | Class |
|---|---|---|---|
| 0, 360, 400, 480 | 4 | 16 | xsmall |
| 600, 720 | 8 | 16 or 24 | small |
| 840, 960 | 12 | 24 | small / medium |
| 1024, 1280, 1440, 1600, 1920 | 12 | 24 | medium, large, xlarge |

- Responsive patterns: Reveal, Transform, Divide, Reflow, Expand, Position.
- Surface behaviors: permanent, persistent, temporary.
- Widths: fixed, fluid, sticky, squeeze, push, overlay.
- **MDL web values**:
  - Breakpoints at 480px and 840px. Gutters 16px.
  - Header 56px (mobile) / 64px (desktop). Title keyline 72 / 80px.
  - Drawer 240px. Tab bar 48px with a 2px indicator.
- Landscape toolbar 48dp and drawer max width 280dp (2014) / 320dp are (unverified).

## 6. Components
**Buttons**
- 36dp tall (dense 32), min width 88dp, **2dp radius**, 16dp side padding, 14sp Medium **ALL CAPS**, 48dp target.
- MDL deviates with a 64px min width.
- **Flat**: 0dp. Pressed fill is 40% #999999 on light or 25% #CCCCCC on dark. Disabled text is 26% black or 30% white. Focus is 12%.
- **Raised**: 2dp→8dp. On dark themes the fill is 500 normal and 700 pressed. Disabled fill is 12% black with 26% black text. Focus is a 12% black shade.
- **Dialog buttons**: 52dp container, 8dp padding, right-aligned. Persistent footer buttons are 48dp.

**FAB**
- 56dp, mini 40dp (use mini at screen width ≤460dp), 24dp icon. Edge margin ≥16dp on mobile, ≥24dp on tablet and desktop. Elevation 6→12dp.
- One FAB per screen, with no badges.
- Speed dial holds 3–6 actions (counting the FAB), with no overflow.
- It can transform into a toolbar, speed dial, sheet, or full screen.
- In lateral (tab) navigation: if the action changes, the FAB briefly hides and reappears. If the action stays the same, the FAB translates. It must never exit in the same direction as the content.

**Snackbar**
- Background #323232. Text 14sp Regular. Action 14sp Medium caps, max 1 action, never "Dismiss" or "Cancel". No icons. One snackbar at a time.
- **Mobile**: 48dp single-line, 80dp multi-line.
- **Tablet / desktop**:
  - 48dp tall, 288–568dp wide, 2dp radius.
  - Padding 24dp sides and 14dp top/bottom, with 48dp before the action.
  - Placed 24dp from the left and bottom edges, or centered.
- **Motion**: rises from the bottom. When replaced, the old one contracts down before the new one rises. The FAB moves up by the snackbar height.
- **MDL timings**: timeout **2750ms**, show/hide **250ms**. Android LENGTH_SHORT 1500 / LONG 2750 are (unverified).

**Progress**
- Linear and circular, each determinate or indeterminate; linear also has buffer and query variants.
- Linear bars sit on the edge of a header or sheet, never go backwards, and use one indicator per operation. The MDL bar is 4px.
- **Spinner** (`paper-spinner`):
  - 28px diameter, 3px stroke, 270° arc.
  - Expand/contract cycle **1333ms**, container rotation **1568ms**.
  - Full 4-color cycle **5332ms** (blue→red→yellow→green), easing `0.4,0,0.2,1`.
- Swipe-to-refresh uses an indeterminate circular indicator at 3dp with a radial ink reaction.
- Loading is one-phase or two-phase (container first, then content). First-time loads show all content at once.

**Other components (MDL web values)**
- **Card**: 16px padding, title 24px, subtitle 14px, default 330×200, elevation 2 (8 raised).
- **Tabs**: 48px bar, 14px labels, 2px indicator, padding 12px (mobile) / 24px (desktop).
- **Text field**: 16px input, 12px floating label, 20px vertical spacing.
- **Switch**: 36×14 track, 20px thumb.
- **Ripple sizes**: radio 42, checkbox 36, switch 48, icon toggle 36px.
- (unverified, not fetched):
  - Bottom nav 56dp, 3–5 items, labels 14/12sp, max item width 168dp.
  - Tabs min 72 (mobile) / 160dp (tablet), max 264dp.
  - Chips 32dp tall, 16dp radius.
  - Dialog 2dp radius, 24dp padding, 280dp min width.
  - List rows 48/56/72/88dp.

## 7. Icons
- **Product icons**:
  - 48dp grid, artboard 192dp. Keylines: square 152, circle 176, portrait 128×176, landscape 176×128.
  - 1dp material with a 20% white top edge and a 20% bottom shade.
  - Contact shadow 20%, y-offset 4, blur 4. 45° radial finish, white 10%→0%.
- **System icons**:
  - 24dp (dense desktop 20dp), 20dp live area (2dp padding per side).
  - Keylines: square 18, circle 20, rectangles 20×16.
  - 2dp stroke (1.5dp for optical correction). Exterior corners 2dp, interior corners square. 48dp target (dense 40).
- On the web, use the `Material Icons` font at 24px.

## 8. Era markers and evolution
- **2014–2015 (Lollipop)**: nav drawer under a transparent status bar, FAB, flexible-space toolbar, no bottom nav. Overlapping-content scrolling arrived in Apr 2015.
- **May 2015**: adaptive grid and breakpoints, empty states, navigation section. "Elevation and shadows" replaced "Objects in 3D space".
- **Aug–Oct 2015**: persistent and modal bottom sheets, permissions, toggle buttons, steppers, chips.
- **Mar 2016**: bottom navigation, split screen.
- **May 2016**: the Motion section added the numbers 195/225/375ms, ±30% and the 20ms stagger. It also added expansion panels. The 2014 animation subsections are (unverified).
- **Apr 2017**: text field boxes, color tool.
- **Sep 2017**: offline states, Android O icons.
- For a "2014 look", use FastOutSlowIn at about 300ms, ink ripples and hero transitions. The precise numbers date from 2016.
