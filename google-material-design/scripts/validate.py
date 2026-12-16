"""Integrity check for the google-material-design skill. Run after every self-edit.

Usage: python scripts/validate.py            # check the skill
       python scripts/validate.py --self-test  # check the checker
Exit code 1 if any error.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATUSES = {"fixed", "open", "preference"}
EVIDENCE = ("verified-source", "verified-test", "user-preference", "inferred")
ENTRY = re.compile(r"^### (L-\d{3}) · (\d{4}-\d{2}-\d{2}) · (\w+)\s*$", re.M)


def check_skill_md(text, skill_dir_name):
    errors = []
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return ["SKILL.md: missing YAML frontmatter"]
    front = m.group(1)
    name = re.search(r"^name:\s*(.+)$", front, re.M)
    desc = re.search(r"^description:\s*(.+)$", front, re.M)
    if not name or name.group(1).strip() != skill_dir_name:
        errors.append(f"SKILL.md: frontmatter name must be '{skill_dir_name}'")
    if not desc:
        errors.append("SKILL.md: frontmatter description missing")
    elif len(desc.group(1)) > 1024:
        errors.append(f"SKILL.md: description is {len(desc.group(1))} chars (max 1024)")
    return errors


def check_links(text, root):
    errors = []
    linked = set(re.findall(r"`((?:references|examples|scripts)/[\w.\-/]+|LEARNINGS\.md)`", text))
    for rel in sorted(linked):
        if not (root / rel).exists():
            errors.append(f"SKILL.md links missing file: {rel}")
    for f in sorted((root / "references").glob("*.md")):
        if f"references/{f.name}" not in linked:
            errors.append(f"references/{f.name} is not in the SKILL.md file map")
    return errors


def check_learnings(text):
    errors = []
    ids = ENTRY.findall(text)
    seen = set()
    for eid, _date, status in ids:
        if eid in seen:
            errors.append(f"LEARNINGS: duplicate id {eid}")
        seen.add(eid)
        if status not in STATUSES:
            errors.append(f"LEARNINGS: {eid} has status '{status}', expected one of {sorted(STATUSES)}")
    blocks = ENTRY.split(text)[1:]  # [id, date, status, body, id, ...]
    for i in range(0, len(blocks), 4):
        eid, body = blocks[i], blocks[i + 3]
        for field in ("Context", "Problem", "Fix", "Evidence"):
            if f"- {field}:" not in body:
                errors.append(f"LEARNINGS: {eid} lacks '- {field}:' line")
        ev = re.search(r"- Evidence:\s*(\S+)", body)
        if ev and not ev.group(1).rstrip(".,;").startswith(EVIDENCE):
            errors.append(f"LEARNINGS: {eid} evidence must start with one of {EVIDENCE}")
    gaps = re.findall(r"^- (G-\d{3})\b", text, re.M)
    if len(gaps) != len(set(gaps)):
        errors.append("LEARNINGS: duplicate gap id")
    return errors


def main():
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    errors = check_skill_md(skill, ROOT.name) + check_links(skill, ROOT)
    learn = ROOT / "LEARNINGS.md"
    errors += check_learnings(learn.read_text(encoding="utf-8")) if learn.exists() else ["LEARNINGS.md missing"]
    refs = "".join(p.read_text(encoding="utf-8") for p in (ROOT / "references").glob("*.md"))
    print(f"(unverified) markers: {refs.count('(unverified)')}, (conflict) markers: {refs.count('(conflict)')}")
    for e in errors:
        print("ERROR:", e)
    print("OK" if not errors else f"{len(errors)} error(s)")
    return 1 if errors else 0


def self_test():
    good = "### L-001 · 2026-01-01 · fixed\n- Context: a\n- Problem: b\n- Fix: c\n- Evidence: verified-test.\n"
    assert check_learnings(good) == []
    bad = good + "### L-001 · 2026-01-02 · done\n- Context: a\n- Evidence: guess\n"
    errs = check_learnings(bad)
    assert any("duplicate id" in e for e in errs)
    assert any("status 'done'" in e for e in errs)
    assert any("lacks '- Problem:'" in e for e in errs)
    assert any("evidence must start" in e for e in errs)
    assert check_skill_md("---\nname: x\ndescription: y\n---\n", "x") == []
    assert check_skill_md("---\nname: z\ndescription: y\n---\n", "x")
    assert check_skill_md("no front", "x")
    print("self-test OK")
    return 0


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else main())
