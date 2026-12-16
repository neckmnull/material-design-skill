# LEARNINGS: what real use taught this skill

The skill reads this file at the start of every task (§0 of SKILL.md) and appends to it at the end (§8). Keep the two top sections short; the log below may grow.

## User preferences (apply unless the current request says otherwise)
- Platforms: Web (CSS/JS/React), Jetpack Compose, Flutter and platform-agnostic rules are all in scope.
- Versions: cover every Material version; pick it from the request, don't force one default.
- Skill text in English; talk to the user in their language.

## Open gaps (no trusted value yet: mark it (unverified) if you must use it, and close it when you can fetch a primary source)
- G-001 M3E list groups: corner radii of grouped/segmented list rows (outer vs inner) not in the notes. The demo used 20 outer / 4 inner with a 2dp gap (inferred).
- G-002 M3E FAB menu: per-item stagger interval. Compose staggers on the slowEffects spring; the demo used 40ms CSS delays (inferred).
- G-003 M3 web shadow geometry per elevation level (Level1–5) not fetched; the demo used a soft 2-layer shadow for Level3 (inferred).
- G-004 Official M3 reduced-motion guidance not found; the rules in motion.md §10 are inferred.

## Log
Entry format: `### L-NNN · YYYY-MM-DD · status`, where status is `fixed` (promoted into the references), `open` (also listed under Open gaps) or `preference`. Then Context / Problem / Fix / Evidence lines.

### L-001 · 2026-12-16 · fixed
- Context: web demo screen, M3 Expressive, dark theme.
- Problem: the dark token block in platform-web.md §2 didn't override on-secondary, on-tertiary or the on-*-container roles, so they kept their light values (dark text on dark containers).
- Fix: added the missing dark roles to platform-web.md §2, plus a rule that every role set in light must be overridden in dark, and the tone-30 light on-container hexes.
- Evidence: verified-test. Contrast was measured in the browser after the fix: ≥7:1 on all checked pairs.

### L-002 · 2026-12-16 · fixed
- Context: web demo opened in a preview with no network.
- Problem: Material Symbols failed to load, so the ligature names ("menu", "delete") rendered as wide text and broke the app bar, list rows and nav bar.
- Fix: platform-web.md §10 now adds `&display=block` to the icon-font URL, a 1em overflow-hidden box, and inline SVG icons for offline output.
- Evidence: verified-test (screenshots before and after).

### L-003 · 2026-12-16 · fixed
- Context: web demo, snackbar plus FAB at the bottom of the screen.
- Problem: the snackbar covered the FAB. The rule "FAB moves up with the snackbar" lived only in the MD1 sections.
- Fix: added it to the SKILL.md §4 universal motion rules.
- Evidence: verified-test (the measured overlap went away after the fix); source rule from md1.md.

### L-004 · 2026-12-16 · fixed
- Context: springToLinear() run in a real browser.
- Problem: none. The generated durations (272 / 296 / 408 / 108 / 166 / 235 ms) match the motion.md §7 table within 3ms.
- Fix: none needed. The demo is kept as a regression fixture: examples/m3e-web-demo.html.
- Evidence: verified-test.
