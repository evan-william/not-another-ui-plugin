"""Build the tracked catalog from complete local captures."""

import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "skills/ui-reference-library/references/catalog.jsonl"
NOTES = ROOT / "tools/field-notes.json"


def build(roots):
    notes = json.loads(NOTES.read_text(encoding="utf-8"))
    seen_urls = set()
    seen_ids = set()
    rows = []
    for cache in roots:
        for path in sorted(cache.glob("*/evidence.json")):
            evidence = json.loads(path.read_text(encoding="utf-8"))
            identifier = evidence["id"]
            if identifier in notes["excluded"] or identifier in seen_ids:
                continue
            if identifier != path.parent.name or not re.fullmatch(r"[a-z0-9-]+", identifier):
                continue
            media = [path.parent / name for name in ("desktop.jpg", "mobile.jpg", "scroll.webm")]
            if any(not (file.is_file() and file.stat().st_size > 1024) for file in media):
                continue
            url = evidence["resolvedUrl"]
            parsed = urlsplit(url)
            canonical = (parsed.netloc, parsed.path.rstrip("/"))
            if canonical in seen_urls or parsed.scheme != "https":
                continue
            seen_urls.add(canonical)
            seen_ids.add(identifier)
            views = evidence["metrics"]
            row = {
                "id": identifier,
                "brand": evidence["brand"],
                "title": views["desktop"]["title"],
                "category": evidence.get("category", "product"),
                "url": url,
                "observedAt": evidence["observedAt"],
                "metrics": {
                    name: {key: view[key] for key in (
                        "viewport", "heading", "navigation", "action", "scrollHeight",
                    )}
                    for name, view in views.items()
                },
            }
            if identifier in notes["reviewed"]:
                row["note"] = notes["reviewed"][identifier]
            rows.append(row)
    if not rows:
        raise SystemExit("No complete captures. The existing catalog was left in place.")
    rows.sort(key=lambda row: (row["brand"], row["id"]))
    CATALOG.parent.mkdir(parents=True, exist_ok=True)
    CATALOG.write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
        encoding="utf-8",
        newline="\n",
    )
    print(f"Wrote {len(rows)} entries and {sum('note' in row for row in rows)} reviewed notes.")


if __name__ == "__main__":
    build([Path(argument) for argument in sys.argv[1:]] or [ROOT / ".reference-cache"])
