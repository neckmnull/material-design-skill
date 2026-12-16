# Contributing

This skill follows one hard rule: **numbers come from evidence, never from guesses.**

If you spot a wrong token, a stale Compose/Flutter/Web API, a broken snippet, or want to close one of the open gaps in [`LEARNINGS.md`](google-material-design/LEARNINGS.md), pull requests and issues are welcome.

## Evidence policy

Every change to a reference file must include a matching `L-NNN` entry in [`google-material-design/LEARNINGS.md`](google-material-design/LEARNINGS.md) with an `Evidence:` line starting with one of:

| Prefix | When to use it | May change spec numbers? |
|---|---|---|
| `verified-source` | Confirmed in official Google docs or open-source code (Compose `material3`, MDC-Android/Web, Flutter, `material-color-utilities`, Material Web, `m1.material.io`, `design.google`). **Include the URL.** | Yes |
| `verified-test` | Measured directly in a browser (contrast, timing, layout) or verified by compiling/running the snippet. | Yes |
| `user-preference` | Workflow or stylistic default. | Defaults only |
| `inferred` | Educated guess with no primary source yet. | No — add to **Open gaps** or mark `(unverified)` |

Keep existing `(unverified)` and `(conflict)` markers intact unless your PR supplies `verified-source` evidence for that specific value.

## High-value contributions

- **Close an open gap** (`G-001`–`G-004` in [`LEARNINGS.md`](google-material-design/LEARNINGS.md)) with a primary Google source or measured test.
- **Verify `(unverified)` values** or resolve `(conflict)` notes in [`google-material-design/references/`](google-material-design/references/).
- **Update library status** when Compose `material3`, Flutter, Material Web, or Angular Material ships new M3 Expressive APIs or deprecations.
- **Fix rendering or accessibility bugs** in the examples or platform snippets.

## Before opening a PR

1. Make the smallest accurate edit to the target file under `google-material-design/references/` (or `SKILL.md`).
2. Append the next `L-NNN` entry to `google-material-design/LEARNINGS.md`:
   ```markdown
   ### L-NNN · YYYY-MM-DD · fixed
   - Context: ...
   - Problem: ...
   - Fix: ...
   - Evidence: verified-source — https://...
   ```
3. Run the integrity checks locally and make sure both pass:
   ```bash
   python google-material-design/scripts/validate.py
   python google-material-design/scripts/validate.py --self-test
   ```
4. Keep the `SKILL.md` YAML frontmatter `description` under 1024 characters and never rename the skill directory (`google-material-design`).
