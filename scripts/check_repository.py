"""Check local Markdown links and original-source checksums; no dependencies."""
from pathlib import Path
import hashlib
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
for path in ROOT.rglob("*.md"):
    text = path.read_text(encoding="utf-8")
    for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text):
        target = target.split("#", 1)[0]
        if not target or re.match(r"[a-zA-Z]+:", target):
            continue
        if not (path.parent / target).resolve().exists():
            errors.append(f"{path.relative_to(ROOT)}: missing link {target}")
checksums = ROOT / "references" / "SHA256SUMS.txt"
for line in checksums.read_text(encoding="utf-8").splitlines():
    digest, filename = line.split("  ", 1)
    source = checksums.parent / filename
    if not source.exists() or hashlib.sha256(source.read_bytes()).hexdigest() != digest:
        errors.append(f"Source checksum failed: {filename}")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print("All local Markdown file links and reference SHA-256 checksums passed.")
