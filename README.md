<div align="center">

<a href="https://neckmnull.github.io/material-design-skill/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./artwork/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./artwork/hero-light.svg" />
    <img src="./artwork/hero-light.svg" width="100%" alt="Material, from paper to springs — Claude Code skill covering MD1, MD2/GM2, Material 3, and M3 Expressive for Web, Compose, and Flutter" />
  </picture>
</a>

<br />

<a href="https://github.com/neckmnull/material-design-skill/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/neckmnull/material-design-skill/validate.yml?branch=main&amp;style=flat-square&amp;label=validate&amp;labelColor=1D1B20&amp;color=6750A4" alt="Validate skill CI" /></a>
<img src="https://img.shields.io/badge/versions-MD1%20%E2%86%92%20M3%20Expressive-6750A4?style=flat-square&amp;labelColor=1D1B20" alt="Versions: MD1 to M3 Expressive" />
<img src="https://img.shields.io/badge/targets-Web%20%C2%B7%20Compose%20%C2%B7%20Flutter-4F378B?style=flat-square&amp;labelColor=1D1B20" alt="Targets: Web, Compose, Flutter" />
<a href="./google-material-design/references"><img src="https://img.shields.io/badge/references-9%20specs%20%C2%B7%201%2C757%20lines-633B48?style=flat-square&amp;labelColor=1D1B20" alt="9 reference specs, 1,757 lines" /></a>

<br /><br />

A [Claude Code](https://claude.com/claude-code) skill that knows **every Material Design version** — from MD1 paper shadows (2014) to M3 Expressive springs and shape morphing (2025–2026).<br />
It covers how interfaces **move** as well as how they **look**: exact tokens, easing curves, springs, choreography, state layers, and accessibility rules for **Web, Jetpack Compose, and Flutter**.

<br />

<a href="https://neckmnull.github.io/material-design-skill/"><img src="https://img.shields.io/badge/Live_Showcase-Explore_Interactive_Page-6750A4?style=for-the-badge&amp;labelColor=1D1B20" alt="Open Live Showcase" /></a>
<a href="https://neckmnull.github.io/material-design-skill/examples/tasks-m3-expressive.html"><img src="https://img.shields.io/badge/Live_Demo-M3_Expressive_Tasks_App-4F378B?style=for-the-badge&amp;labelColor=1D1B20" alt="Open M3 Expressive Tasks Demo" /></a>

<br />

<sub>
  <a href="#four-eras">Four Eras</a> ·
  <a href="#motion--springs">Motion &amp; Springs</a> ·
  <a href="#live-output">Live Output</a> ·
  <a href="#install">Install</a> ·
  <a href="#whats-inside">References</a> ·
  <a href="#self-improving-from-evidence">Self-Improving</a> ·
  <a href="./README.ru.md">По-русски</a>
</sub>

</div>

---

## Four eras, zero mixing

<p align="center">
  <a href="https://neckmnull.github.io/material-design-skill/#eras">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./artwork/eras-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./artwork/eras-light.svg" />
      <img src="./artwork/eras-light.svg" width="100%" alt="One screen rendered across four Material Design eras: MD1 (2014), MD2/GM2 (2018), Material 3 (2021), and M3 Expressive (2025)" />
    </picture>
  </a>
</p>

Before writing any code, the skill identifies the target era from your prompt or existing codebase (`androidx.compose.material` vs `material3`, Flutter `useMaterial3: false`, MUI vs `--md-sys-*`, or explicit mention) and refuses to mix tokens across eras.

| | MD1 (2014–2017) | MD2 / GM2 (2018–2021) | M3 · Material You (2021+) | M3 Expressive (2025–2026) |
|---|---|---|---|---|
| **Main motion** | `0.4, 0, 0.2, 1` · 300ms | `0.4, 0, 0.2, 1` · 300ms | emphasized-decel `0.05, 0.7, 0.1, 1` | springs: `fastSpatial` 800/0.6, `defaultSpatial` 380/0.8 |
| **Fade through** | n/a | 300ms, handoff at 30% | 450ms, handoff at 35% | n/a (spring &amp; shared-element driven) |
| **Elevation** | 3-layer paper shadows (`0.20 / 0.14 / 0.12`) | 3-layer shadows + dark `#121212` white overlay | tonal `surfaceContainer*` roles; shadows for floating only | tonal containment + larger hero surfaces |
| **Corners &amp; shapes** | 2dp cards/buttons, circle FAB | 4px small &amp; medium (rounded or cut) | 4 · 8 · 12 · 16 · 28 · full | adds 20 · 32 · 48, 35 `MaterialShapes`, press morphs |
| **State layers** | button press fills, ink ripple `0.25` | hover 4 · focus 12 · press 12% | hover 8 · focus 10 · press 10 · drag 16% | same as M3 (current Compose tokens) |
| **Buttons &amp; type** | 36dp, ALL CAPS, Roboto | 36dp, ALL CAPS (`1.25` tracking) | 40dp pill, sentence case, 15 type roles | XS–XL sizes (32–136dp), pill→square press, +15 *Emphasized* styles |

---

## Motion & springs

<p align="center">
  <a href="https://neckmnull.github.io/material-design-skill/#motion">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./artwork/motion-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./artwork/motion-light.svg" />
      <img src="./artwork/motion-light.svg" width="100%" alt="Mathematical progress-over-time plot comparing MD1/MD2, M3, and M3 Expressive springs alongside core motion rules" />
    </picture>
  </a>
</p>

Most UI prompts treat Material Design as rounded rectangles and a purple accent. This skill carries the full motion specification in [`references/motion.md`](./google-material-design/references/motion.md):

- **Spatial vs. effects springs**: spatial springs (`800/0.6`, `380/0.8`, `200/0.8`) drive position, size, shape, and scale with controlled overshoot; effects springs (`3800 / 1600 / 800`, `ζ = 1.0`) drive color, opacity, and elevation and **never bounce**.
- **Web CSS `linear()` spring generator**: converts stiffness and damping ratio directly into CSS `linear()` stops, verified in a real browser to match Compose settle durations (`272 / 296 / 408 / 108 / 166 / 235 ms`) within 3ms.
- **Choreography &amp; anti-patterns**: enter decelerates, exit accelerates and runs faster (`225/195`, `150/75`, `400/150ms`), unrelated transitions sequence instead of overlapping, snackbars lift the FAB instead of covering it, and `prefers-reduced-motion` falls back to short crossfades rather than deleting feedback.

Try the interactive curve plotter and spring race in the [Live Motion Lab](https://neckmnull.github.io/material-design-skill/#motion).

---

## Live output

Built directly from the skill's references in a single HTML file ([`examples/m3e-web-demo.html`](./google-material-design/examples/m3e-web-demo.html)) and verified in a browser in both light and dark themes:

<p align="center">
  <a href="https://neckmnull.github.io/material-design-skill/examples/tasks-m3-expressive.html">
    <img src="./artwork/screenshots/tasks-light.png" width="320" alt="M3 Expressive Tasks demo in light theme" />
  </a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://neckmnull.github.io/material-design-skill/examples/tasks-m3-expressive.html">
    <img src="./artwork/screenshots/tasks-dark.png" width="320" alt="M3 Expressive Tasks demo in dark theme" />
  </a>
</p>

<p align="center">
  <sub>
    <b>M3 Expressive Tasks app</b> — CSS <code>linear()</code> springs, 15%-widening connected button group, pill→square press morphs, staggered FAB menu, snackbar lifting the FAB, View Transitions fade-through (450ms @ 35%), and 7-shape loading morph.
    <a href="https://neckmnull.github.io/material-design-skill/examples/tasks-m3-expressive.html">Open live demo ↗</a>
  </sub>
</p>

<details>
<summary><b>More screenshots — Interactive Showcase (Seed re-toning · Era Switcher · Motion Lab)</b></summary>
<br />
<p align="center">
  <a href="https://neckmnull.github.io/material-design-skill/">
    <img src="./artwork/screenshots/showcase-hero.png" width="94%" alt="Interactive Showcase hero with live OKLCH seed color switcher and morphing MaterialShapes" />
  </a>
</p>
<p align="center">
  <a href="https://neckmnull.github.io/material-design-skill/#eras">
    <img src="./artwork/screenshots/showcase-eras.png" width="46%" alt="Interactive four-era switcher stage" />
  </a>
  &nbsp;
  <a href="https://neckmnull.github.io/material-design-skill/#motion">
    <img src="./artwork/screenshots/showcase-motion.png" width="46%" alt="Interactive dark-mode Motion Lab with curve plotter and spring race" />
  </a>
</p>
</details>

---

## Install

### Claude Code — macOS / Linux

```bash
git clone https://github.com/neckmnull/material-design-skill
cp -r material-design-skill/google-material-design ~/.claude/skills/
```

### Claude Code — Windows (PowerShell)

```powershell
git clone https://github.com/neckmnull/material-design-skill
Copy-Item -Recurse material-design-skill\google-material-design "$env:USERPROFILE\.claude\skills\"
```

### Project-local or other `SKILL.md` agents

Copy `google-material-design/` into `.claude/skills/` inside any repository to share it with a team. Because it follows the standard `SKILL.md` + `references/` layout, it also works with other agent harnesses that load `SKILL.md` skills (such as Codex, Antigravity, or Cursor).

Verify the installation at any time:

```bash
python ~/.claude/skills/google-material-design/scripts/validate.py
```

### How it triggers

The skill activates automatically when you ask for Material Design, Material You, M3 or M3 Expressive, MD1/MD2, "Google style" or Pixel/Android-style UI, Google-like motion or ripples, or Material theming in Compose, Flutter, MUI, or Angular Material.

| Example prompt | What the skill loads and applies |
|---|---|
| *"Build an M3 Expressive settings screen in Jetpack Compose"* | `m3.md` + `m3-expressive.md` + `motion.md` + `platform-compose.md` → tonal surfaces, `MotionScheme.standard()` for dense settings, expressive hero moments only |
| *"Recreate a 2015 Android Lollipop inbox card in HTML/CSS"* | `md1.md` + `motion.md` + `platform-web.md` → `#3F51B5`/`#FF4081`, 2dp corners, 3-layer paper shadows, `0.4, 0, 0.2, 1`, ALL CAPS 36dp buttons |
| *"Add authentic M3 fade-through tab transitions and spring press morphs to my React app"* | `motion.md` + `m3-expressive.md` + `platform-web.md` → 450ms @ 35% handoff, `springToLinear()` CSS `linear()` stops, `defaultEffects` corner morph (no bounce) |
| *"Fix contrast and focus rings in our Flutter Material 3 theme"* | `m3.md` + `interaction-accessibility.md` + `platform-flutter.md` → `onX` / `onXContainer` pairing audit, 48dp targets, visible focus ring, reduced-motion fallback |

---

## What's inside

Everything loads **on demand** from [`google-material-design/SKILL.md`](./google-material-design/SKILL.md) so only the references needed for your task enter context.

| File | Scope | Size |
|---|---|---:|
| [`SKILL.md`](./google-material-design/SKILL.md) | Version picker, 9-step workflow, cross-version cheat sheet, universal motion rules, 12 anti-patterns, self-improvement protocol | 203 lines |
| [`LEARNINGS.md`](./google-material-design/LEARNINGS.md) | User preferences, tracked open gaps (`G-001`–`G-004`), and evidence-backed fix log (`L-001`–`L-004`) | 41 lines |
| [`references/md1.md`](./google-material-design/references/md1.md) | **MD1 (2014–2017)**: palette, 3-layer paper shadows CSS, type, keylines, components, ink ripple, spinner | 201 lines |
| [`references/md2-gm2.md`](./google-material-design/references/md2-gm2.md) | **MD2 &amp; GM2 (2018–2021)**: Material Theming, dark `#121212` elevation overlays, state opacities, 13-style type scale, GM2 Google-app look | 161 lines |
| [`references/m3.md`](./google-material-design/references/m3.md) | **M3 / Material You (2021+)**: HCT dynamic color, role→tone tables, baseline `#6750A4`, 15 type roles, shape, tonal elevation, Material Symbols | 232 lines |
| [`references/m3-expressive.md`](./google-material-design/references/m3-expressive.md) | **M3 Expressive (2025–2026)**: XS–XL sizes, button groups, FAB menu, 35 `MaterialShapes`, emphasized type, deprecations, when *not* to be expressive | 195 lines |
| [`references/motion.md`](./google-material-design/references/motion.md) | **All motion**: curves, durations, choreography %, predictive back, standard/expressive springs, `springToLinear()` → CSS `linear()`, component timings | 302 lines |
| [`references/interaction-accessibility.md`](./google-material-design/references/interaction-accessibility.md) | Touch/gesture timings (AOSP), 48dp targets, focus rings, contrast, reduced motion, haptics, semantics, RTL, UX copy | 118 lines |
| [`references/platform-web.md`](./google-material-design/references/platform-web.md) | CSS token blocks (MD1 / MD2 / M3 / M3E), Material Web, MUI, Angular Material, `material-color-utilities`, View Transitions, state-layer CSS | 259 lines |
| [`references/platform-compose.md`](./google-material-design/references/platform-compose.md) | Jetpack Compose dynamic color, `MotionScheme`, expressive APIs, adaptive window classes, M2 vs. M3 packages | 144 lines |
| [`references/platform-flutter.md`](./google-material-design/references/platform-flutter.md) | `ThemeData` / `ColorScheme.fromSeed`, `Durations` / `Easing`, `animations` package, springs, M3E status | 145 lines |
| [`examples/m3e-web-demo.html`](./google-material-design/examples/m3e-web-demo.html) | Known-good single-file M3 Expressive web regression fixture used to verify tokens and spring timing | 410 lines |
| [`scripts/validate.py`](./google-material-design/scripts/validate.py) | Zero-dependency integrity checker (frontmatter, link map, `LEARNINGS.md` schema, `(unverified)`/`(conflict)` counts, `--self-test`) | 101 lines |

<details>
<summary><b>Repository layout</b></summary>

```text
material-design-skill/
├── google-material-design/          # Installable Claude Code skill
│   ├── SKILL.md
│   ├── LEARNINGS.md
│   ├── references/                  # 9 specs (1,757 lines total)
│   ├── examples/m3e-web-demo.html
│   └── scripts/validate.py
├── docs/                            # GitHub Pages interactive showcase
│   ├── index.html
│   └── examples/tasks-m3-expressive.html
├── artwork/                         # Light/Dark README SVGs, screenshots & social preview
├── .github/                         # CI validation workflow & spec issue template
├── CONTRIBUTING.md
├── README.md
└── README.ru.md
```

</details>

---

## Self-improving from evidence

<p align="center">
  <a href="https://neckmnull.github.io/material-design-skill/#loop">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./artwork/loop-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./artwork/loop-light.svg" />
      <img src="./artwork/loop-light.svg" width="100%" alt="Four-step evidence-only self-improvement loop: Read, Notice, Prove, Patch and Log with validate.py" />
    </picture>
  </a>
</p>

Every task ends with a mandatory review step (§8 of [`SKILL.md`](./google-material-design/SKILL.md)). Only a **`verified-source`** (official Google documentation or open-source code with a URL) or a **`verified-test`** (measured in a browser or confirmed by a compiler/runtime) may change a number in the references. User preferences change defaults only; guesses become **Open gaps**, never spec.

<details>
<summary><b>Real lessons already caught (L-001 – L-004) &amp; current open gaps (G-001 – G-004)</b></summary>
<br />

**Fixed from real use ([`LEARNINGS.md`](./google-material-design/LEARNINGS.md)):**
- **`L-001` (`verified-test`)** — Dark token block in `platform-web.md` missed `on-secondary`, `on-tertiary`, and `on-*-container` overrides, leaving dark text on dark containers. Patched and verified at ≥7:1 contrast.
- **`L-002` (`verified-test`)** — Offline Material Symbols fallback rendered wide ligature text (`"menu"`, `"delete"`), breaking bars and rows. Added `&display=block`, `1em` `overflow:hidden` guard, and inline SVG fallback guidance.
- **`L-003` (`verified-test`)** — Snackbar covered the FAB in M3E demo because the "FAB lifts with snackbar" rule lived only in MD1 notes. Promoted to universal motion rules in `SKILL.md` §4.
- **`L-004` (`verified-test`)** — Verified `springToLinear()` in a real browser: generated settle durations (`272 / 296 / 408 / 108 / 166 / 235 ms`) match Compose tokens within 3ms.

**Open gaps (PRs with primary Google sources welcome — see [`CONTRIBUTING.md`](./CONTRIBUTING.md)):**
- **`G-001`** — M3E grouped/segmented list row radii (outer vs. inner corner tokens).
- **`G-002`** — M3E FAB menu exact per-item stagger interval on web/non-Compose platforms.
- **`G-003`** — M3 web shadow geometry per elevation level (`Level1`–`Level5`).
- **`G-004`** — Official M3 reduced-motion specification URL.

</details>

---

## Sources, honesty & contributing

All specification numbers were compiled in December 2026 from Google's open-source repositories (Compose `material3` tokens, MDC-Android/Web, Flutter, `material-color-utilities`, Material Web) and archived official documentation (`m1.material.io`, `design.google`). Anything unconfirmed in a primary source is explicitly tagged **`(unverified)`**, and disagreements between Google's own sources are tagged **`(conflict)`** — [`validate.py`](./google-material-design/scripts/validate.py) counts and reports both on every check (`59 (unverified)`, `5 (conflict)`).

On the [live showcase page](https://neckmnull.github.io/material-design-skill/), seed re-toning uses an OKLCH approximation of tonal palettes and shapes use polar approximations; the skill itself documents the real HCT and polygon systems.

Spotted a stale token or have a primary source that closes `G-001`–`G-004`? Read [`CONTRIBUTING.md`](./CONTRIBUTING.md) or open a [Spec correction issue](https://github.com/neckmnull/material-design-skill/issues/new?template=spec-correction.yml).

---

<div align="center">
<sub>
  Not affiliated with Google. Material Design is a trademark of Google LLC.<br />
  <a href="https://neckmnull.github.io/material-design-skill/">Live Showcase</a> ·
  <a href="https://neckmnull.github.io/material-design-skill/examples/tasks-m3-expressive.html">Live Tasks Demo</a> ·
  <a href="./CONTRIBUTING.md">Contributing</a> ·
  <a href="https://github.com/neckmnull">@neckmnull</a>
</sub>
</div>
