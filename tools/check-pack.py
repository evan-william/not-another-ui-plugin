"""Check skill metadata, local Markdown links, and catalog structure."""

import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
assert len(skills) == 32, f"Expected 32 skills, found {len(skills)}"
for path in skills:
    text = path.read_text(encoding="utf-8")
    assert text.startswith(f"---\nname: {path.parent.name}\ndescription: "), path
    assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", path.parent.name), path
    assert "\n---\n" in text[4:] and len(text.splitlines()) >= 8, path
for path in [*ROOT.glob("skills/**/*.md"), *ROOT.glob("*.md"), *(ROOT / "docs").glob("*.md")]:
    for link in re.findall(r"\]\((<[^>]+>|[^\s)]+)\)", path.read_text(encoding="utf-8")):
        parsed = urlsplit(link.strip("<>"))
        if not parsed.scheme and parsed.path:
            assert (path.parent / unquote(parsed.path)).exists(), (path, link)
catalog = ROOT / "skills/ui-reference-library/references/catalog.jsonl"
rows = [json.loads(line) for line in catalog.read_text(encoding="utf-8").splitlines()]
assert rows and len(rows) == len({row["id"] for row in rows})
assert len(rows) == len({row["url"].rstrip("/") for row in rows})
for row in rows:
    assert re.fullmatch(r"[a-z0-9-]+", row["id"]), row["id"]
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
# Only interpret inline slugs in the two reference studies as capture IDs.
for skill, guide_name, entries in (
    ("game-ui", "composition.md", game_rows),
    ("ui-reference-library", "capture-studies.md", rows),
):
    ids = {entry["id"] for entry in entries}
    guide = ROOT / "skills" / skill / "references" / guide_name
    for token in re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+){2,})`", guide.read_text(encoding="utf-8")):
        assert token in ids, (guide, token)
web_refs = catalog.parent
tasks = json.loads((web_refs / "tasks.json").read_text(encoding="utf-8"))
guide = (web_refs / "software-workflows.md").read_text(encoding="utf-8")
for name, task in tasks.items():
    assert "## " + task["guide"] in guide, name
    assert task["examples"] and set(task["examples"]) <= {row["id"] for row in rows}, name
notes = json.loads((game_catalog.parent / "screen-notes.json").read_text(encoding="utf-8"))
assert notes.keys() <= {row["id"] for row in game_rows}
assert all(role and note for role, note in notes.values())
navigation = ROOT / "skills/game-navigation/references"
studies = json.loads((navigation / "studies.json").read_text(encoding="utf-8"))
sources = json.loads((navigation / "sources.json").read_text(encoding="utf-8"))
screens = {row["id"] for row in game_rows}
for topic, (lesson, article, first, second) in studies.items():
    assert first != second and {first, second} <= screens, topic
    assert sources[article]["url"].startswith("https://"), topic
    assert lesson in {"tower-defense", "squad-flank", "closure", "race", "memory"}, topic
readme = (ROOT / "README.md").read_text(encoding="utf-8")
for asset in re.findall(r'\b(?:src|srcset)="(assets/icons/[^"]+)"', readme):
    assert (ROOT / asset).is_file(), asset
print(f"Checked {len(skills)} skills, {len(rows)} web references, and {len(game_rows)} game references.")
