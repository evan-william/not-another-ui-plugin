"""Search the game screen catalog by title, screen type, and theme."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="Words that must all match")
    parser.add_argument("--theme", help="Theme slug, such as voxel-sandbox or cozy-pixel")
    parser.add_argument("--limit", type=int, choices=range(1, 9), default=6)
    args = parser.parse_args()
    catalog = Path(__file__).resolve().parents[1] / "references" / "catalog.jsonl"
    words = [term.casefold() for term in args.terms]
    matches = []
    for line in catalog.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        terms = " ".join([row["game"], row["screen"], *row["tags"], *row["themes"]]).casefold()
        if (not args.theme or args.theme in row["themes"]) and all(word in terms for word in words):
            matches.append(row)
    matches.sort(key=lambda row: (
        -sum(term in row["screen"].casefold() for term in words),
        row["game"].casefold(),
        row["screen"].casefold(),
    ))
    for row in matches[:args.limit]:
        print(f'{row["game"]} | {row["screen"]} [{row["id"]}]')
        print(f'{", ".join(row["themes"])} | {row["url"]}')
        print(f'Media: ui-reference-library/scripts/media.py game {row["id"]}')
        print()
    if not matches:
        print("No matches. Try a broader screen type or remove the theme filter.")


if __name__ == "__main__":
    main()
