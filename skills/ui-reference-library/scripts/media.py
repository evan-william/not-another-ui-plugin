"""Resolve a reference ID to source credit and available local image or video paths."""

import argparse
import json
import os
from pathlib import Path
import re


SKILLS = Path(__file__).resolve().parents[2]
CONFIG = Path.home() / ".agents" / "not-another-ui-skill-media.json"


def cache_roots(kind):
    variable = f"NAUS_{kind.upper()}_CACHE"
    if os.environ.get(variable):
        yield Path(os.environ[variable]).expanduser()
        return
    if CONFIG.is_file():
        config = json.loads(CONFIG.read_text(encoding="utf-8"))
        if kind == "game" and config.get("navigation"):
            yield Path(config["navigation"]).expanduser() / "game"
        if config.get("supplement"):
            yield Path(config["supplement"]).expanduser() / kind
        configured = config.get(kind)
        if configured:
            yield Path(configured).expanduser()
            return
    local = SKILLS.parent / ".reference-cache"
    yield local / "game" if kind == "game" else local


def find_case(kind, identifier):
    skill = "game-ui" if kind == "game" else "ui-reference-library"
    catalog = SKILLS / skill / "references" / "catalog.jsonl"
    with catalog.open(encoding="utf-8") as entries:
        for line in entries:
            row = json.loads(line)
            if row["id"] == identifier:
                return row
    raise SystemExit(f"Unknown {kind} reference ID: {identifier}")


def media_files(kind, root, row):
    identifier = row["id"]
    if kind == "web":
        directory = root / identifier
        return {
            "desktop": directory / "desktop.jpg",
            "mobile": directory / "mobile.jpg",
            "scroll": directory / "scroll.webm",
        }
    gallery = root / "walkthroughs" / row["gameId"]
    return {
        "screen": root / "stills" / identifier / "screen.jpg",
        "galleryClip": gallery / "scroll.webm",
        "galleryStart": gallery / "desktop.jpg",
        "galleryMidpoint": gallery / "midpoint.jpg",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("web", "game"))
    parser.add_argument("id", help="Reference ID returned by search")
    parser.add_argument("--cache", type=Path, help="Override the cache for this lookup")
    parser.add_argument("--metrics", action="store_true", help="Include the full web capture measurements")
    args = parser.parse_args()
    if args.metrics and args.kind != "web":
        parser.error("Browser measurements are only available for web references.")
    if not re.fullmatch(r"[a-z0-9-]+", args.id):
        parser.error("Reference IDs contain lowercase letters, numbers, and hyphens")
    row = find_case(args.kind, args.id)
    roots = [args.cache] if args.cache else cache_roots(args.kind)
    files = {}
    for root in roots:
        for label, path in media_files(args.kind, root, row).items():
            if label not in files and path.is_file():
                files[label] = str(path.resolve())
    result = {"id": row["id"], "sourceUrl": row["url"], "captured": row["observedAt"], "files": files}
    if args.metrics:
        result["metrics"] = row["metrics"]
    if not files:
        result["status"] = "Local media unavailable. Open the source URL."
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
