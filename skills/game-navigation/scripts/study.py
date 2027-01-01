"""Resolve a navigation study to a technical source, a replay and two game stills."""

import argparse
import json
from pathlib import Path
import runpy


ROOT = Path(__file__).resolve().parents[1]
STUDIES = json.loads((ROOT / "references/studies.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("topic", choices=sorted(STUDIES))
    parser.add_argument("--require-media", action="store_true", help="Fail on missing local evidence")
    args = parser.parse_args()
    lesson, article, *screens = STUDIES[args.topic]
    sources = json.loads((ROOT / "references/sources.json").read_text(encoding="utf-8"))
    print("Read", sources[article]["url"], "captured", sources[article]["captured"])
    print("Replay", lesson, "from the route studies. Inspect the before, decision and outcome frames.")
    media = ROOT.parent / "ui-reference-library/scripts/media.py"
    if not media.exists():
        raise SystemExit("Install ui-reference-library and game-ui beside this skill.")
    resolver = runpy.run_path(str(media))
    roots = list(resolver["cache_roots"]("game"))
    missing = []

    def show(label, choices):
        path = next((p for p in choices if p.is_file() and p.stat().st_size), None)
        if path:
            print(label, path.resolve())
        else:
            missing.append(label)

    for screen in screens:
        row = resolver["find_case"]("game", screen)
        print("Game screen", row["url"], "observed", row["observedAt"])
        show(screen, (r / "stills" / screen / "screen.jpg" for r in roots))
    for folder, key, files in (
        ("lessons", lesson, ("start.jpg", "middle.jpg", "end.jpg", "replay.webm")),
        ("tech", article, ("desktop.jpg", "mobile.jpg", "scroll.webm")),
    ):
        for file in files:
            show(key + "/" + file, (root.parent / folder / key / file for root in roots))
    if missing:
        print("Missing local media:", ", ".join(missing))
        print("Open source pages and generate the replay with examples/replay.py.")
        if args.require_media:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
