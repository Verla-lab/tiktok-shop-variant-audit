"""Check all six guides without requesting external sites."""

import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
guides = {root / "README.md"} | {
    root / "docs" / lang / "README.md" for lang in ("zh-CN", "es", "pt-BR", "ja", "ko")
}
for guide in guides:
    found = set()
    for link in re.findall(r"\]\(([^)]+)\)", guide.read_text(encoding="utf-8")):
        if link.startswith("https://"):
            continue
        target = (guide.parent / link).resolve()
        if root not in target.parents or not target.is_file():
            raise SystemExit(f"Invalid link in {guide.name}: {link}")
        found.add(target)
    if not guides <= found:
        raise SystemExit(f"Incomplete navigation: {guide}")
print("6 guides: OK")
