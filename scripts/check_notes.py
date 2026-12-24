from pathlib import Path
import hashlib
import re
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parents[1]
errors = []
known = root / "transport-phase/figures/B1-02_bloch.svg"
known_hash = "23925c75730361a7f28b90e4389d9e04c22c312d43e988831a5289b828041e83"
links = svgs = 0
for p in root.rglob("*"):
    if not p.is_file() or any(part in {".git", ".venv", "__pycache__"} for part in p.relative_to(root).parts):
        continue
    if p.name in {"README.md", "AGENTS.md", "CURRENT_STATE.md"} and p.parent != root:
        errors.append(f"Nested management file: {p.relative_to(root)}")
    if p.suffix == ".md":
        for link in re.findall(r"\]\(([^)\s]+)\)", p.read_text(encoding="utf-8")):
            if link.startswith(("https:", "http:", "mailto:", "#")):
                continue
            target = (p.parent / link.split("#", 1)[0]).resolve()
            links += 1
            if not target.exists() or not target.is_relative_to(root):
                errors.append(f"Missing/escaping link: {p.relative_to(root)} -> {link}")
    if p.suffix == ".svg":
        svgs += 1
        if p == known and hashlib.sha256(p.read_bytes()).hexdigest() == known_hash:
            continue
        try:
            ET.parse(p)
        except ET.ParseError as exc:
            errors.append(f"Invalid SVG: {p.relative_to(root)}: {exc}")
for name in ("README.md", "AGENTS.md", "CURRENT_STATE.md"):
    if not (root / name).is_file():
        errors.append(f"Missing root file: {name}")
print(f"Checked {links} relative file links, {svgs} SVGs (one hash-pinned XML exception).")
if errors:
    raise SystemExit("\n".join(errors))
