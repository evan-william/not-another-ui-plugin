"""Search the portable UI reference catalog."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="Words that must all match")
    parser.add_argument("--limit", type=int, choices=range(1, 9), default=8)
    parser.add_argument("--compare", action="store_true", help="Return one match per brand")
    args = parser.parse_args()
    catalog = Path(__file__).resolve().parents[1] / "references" / "catalog.jsonl"
    terms = [term.casefold() for term in args.terms]
    results = []
    for line in catalog.read_text(encoding="utf-8").splitlines():
        item = json.loads(line)
        fields = " ".join(str(item.get(key, "")) for key in (
            "id", "brand", "title", "url", "category", "note",
        )).casefold()
        if all(term in fields for term in terms):
            results.append(item)
    results.sort(key=lambda item: (
        item["id"] not in terms,
        -sum(term in item["title"].casefold() for term in terms),
        not bool(item.get("note")),
        item["brand"],
        item["title"],
    ))
    if args.compare:
        by_source = {}
        for match in results:
            by_source.setdefault(match["brand"], match)
        results = list(by_source.values())
    for item in results[:args.limit]:
        print(f'{item["title"]} ({item["brand"]}, {item["observedAt"]}) [{item["id"]}]')
        print(item["url"])
        print(f'Media: ui-reference-library/scripts/media.py web {item["id"]}')
        if item.get("note"):
            print(item["note"])
        print()
    if not results:
        print("No matching captures. Try fewer terms or open the original site.")


if __name__ == "__main__":
    main()
