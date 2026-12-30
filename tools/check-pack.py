"""Check skill metadata, local Markdown links, and catalog structure."""

import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
assert len(skills) == 31, f"Expected 31 skills, found {len(skills)}"
for path in skills:
    text = path.read_text(encoding="utf-8")
    assert text.startswith(f"---\nname: {path.parent.name}\ndescription: "), path
    assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", path.parent.name), path
    assert "\n---\n" in text[4:] and len(text.splitlines()) >= 8, path
for path in [*skills, *ROOT.glob("*.md"), *(ROOT / "docs").glob("*.md")]:
    for link in re.findall(r"\]\((<[^>]+>|[^\s)]+)\)", path.read_text(encoding="utf-8")):
        parsed = urlsplit(link.strip("<>"))
        if not parsed.scheme and parsed.path:
            assert (path.parent / unquote(parsed.path)).exists(), (path, link)
catalog = ROOT / "skills/ui-reference-library/references/catalog.jsonl"
rows = [json.loads(line) for line in catalog.read_text(encoding="utf-8").splitlines()]
assert rows and len(rows) == len({row["id"] for row in rows})
for row in rows:
    assert urlsplit(row["url"]).scheme == "https", row["id"]
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", row["observedAt"]), row["id"]
    assert set(row["metrics"]) == {"desktop", "mobile"}, row["id"]
game_catalog = ROOT / "skills/game-ui/references/catalog.jsonl"
game_rows = [json.loads(line) for line in game_catalog.read_text(encoding="utf-8").splitlines()]
assert len(game_rows) >= 200 and len(game_rows) == len({row["id"] for row in game_rows})
for row in game_rows:
    assert re.fullmatch(r"[a-z0-9-]+", row["id"]), row
    assert re.fullmatch(r"[a-z0-9-]+", row["gameId"]), row
    assert urlsplit(row["url"]).scheme == "https" and row["tags"] and row["themes"], row["id"]
readme = (ROOT / "README.md").read_text(encoding="utf-8")
for asset in re.findall(r'\b(?:src|srcset)="(assets/icons/[^"]+)"', readme):
    assert (ROOT / asset).is_file(), asset
print(f"Checked {len(skills)} skills, {len(rows)} web references, and {len(game_rows)} game references.")
