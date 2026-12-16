# Material Design skill — from paper to springs

A [Claude Code](https://claude.com/claude-code) skill that knows **every Material Design version**: MD1 (2014), MD2 and the GM2 Google-app look (2018), Material 3 / Material You (2021) and M3 Expressive (2025–2026). It covers how things move as well as how they look: tokens, easing curves, springs, durations, delays and choreography, state layers, and the rules behind them. It produces code for **Web, Jetpack Compose and Flutter**.

**Live showcase:** https://neckmnull.github.io/material-design-skill/

## What's inside

```
google-material-design/
├── SKILL.md              version picker, workflow, cross-version cheat sheet, motion rules, anti-patterns
├── LEARNINGS.md          user preferences, open gaps, log of fixes from real use
├── references/
│   ├── md1.md            2014–2017: palette, paper shadows, keylines, ink ripple
│   ├── md2-gm2.md        Material Theming, dark theme overlay, transition patterns, GM2
│   ├── m3.md             HCT dynamic color, role→tone tables, type, shape, components
│   ├── m3-expressive.md  sizes XS–XL, MaterialShapes, emphasized type, deprecations
│   ├── motion.md         every curve/duration/spring, choreography %, predictive back, spring → CSS linear()
│   ├── interaction-accessibility.md
│   └── platform-web.md · platform-compose.md · platform-flutter.md
├── examples/m3e-web-demo.html   known-good M3 Expressive screen
└── scripts/validate.py          integrity check
```

A few of the numbers it carries:

| | MD1/MD2 | M3 | M3 Expressive |
|---|---|---|---|
| Main curve | `0.4, 0, 0.2, 1` | emphasized-decelerate `0.05, 0.7, 0.1, 1` | springs: fastSpatial 800 / 0.6, defaultSpatial 380 / 0.8 |
| Fade through | 300ms, handoff at 30% | 450ms, handoff at 35% | n/a |
| States | hover 4 · focus 12 · press 12% | 8 · 10 · 10 · drag 16% | same as M3 |
| Corners | 2dp / 4px | 4 · 8 · 12 · 16 · 28 · full | adds 20 · 32 · 48 and 35 shapes |

## Install

```bash
git clone https://github.com/neckmnull/material-design-skill
cp -r material-design-skill/google-material-design ~/.claude/skills/
```

On Windows (PowerShell):

```powershell
git clone https://github.com/neckmnull/material-design-skill
Copy-Item -Recurse material-design-skill\google-material-design "$env:USERPROFILE\.claude\skills\"
```

The skill triggers when you ask for Material Design, Material You, M3 or M3 Expressive, "Google style" or Android/Pixel-style UI, Google-like motion, or Material theming in Compose, Flutter, MUI or Angular Material.

## It improves itself, but only from evidence

Every task ends with a review step (§8 of `SKILL.md`). If the user corrected something, a snippet broke, a contrast check failed, or a value had to be guessed, the skill:

1. patches the smallest piece of the reference file that was wrong,
2. logs an `L-NNN` entry in `LEARNINGS.md` with its evidence level,
3. runs `python scripts/validate.py`.

Only a **`verified-source`** (Google doc or source code, with a URL) or a **`verified-test`** (measured in a browser, compiled) may change a number in the references. User preferences change defaults only. Inferences become "open gaps", never spec.

## Examples

- [`docs/index.html`](docs/index.html): the showcase page, built with the skill itself. It has a seed-color re-tone, the same screen in four eras with each era's own motion, a plot of every curve and spring, and morphing shapes.
- [`docs/examples/tasks-m3-expressive.html`](docs/examples/tasks-m3-expressive.html): a tasks app in M3 Expressive. It has springs via CSS `linear()`, a button group, a FAB menu, a snackbar, a dialog, fade through and a loading-indicator morph.

## Sources and honesty

The values come from Google's open-source code (Compose material3 tokens, MDC-Android/Web, Flutter, material-color-utilities, Material Web) and archived specs (m1.material.io, design.google), compiled in December 2026. Anything that could not be confirmed is marked **(unverified)**, and anything where sources disagree is marked **(conflict)**. On the showcase page, colors are an OKLCH approximation of tonal palettes and shapes are polar approximations; the skill documents the real HCT and polygon systems.

Not affiliated with Google. Material Design is a trademark of Google LLC.

---

**По-русски:** скилл для Claude Code, который знает все версии Material Design, от MD1 до M3 Expressive. Он покрывает не только внешний вид, но и анимации, задержки, пружины, порядок анимаций и правила, а код пишет для Web, Compose и Flutter. Скилл улучшает себя после каждой задачи, но меняет значения только при наличии доказательства: источника Google или измерения.
