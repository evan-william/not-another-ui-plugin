"""Search the portable UI reference catalog."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="Words that must all match")
    parser.add_argument("--limit", type=int, choices=range(1, 9), default=8)
    args = parser.parse_args()
    catalog = Path(__file__).resolve().parents[1] / "references" / "catalog.jsonl"
    terms = [term.casefold() for term in args.terms]
    results = []
    for line in catalog.read_text(encoding="utf-8").splitlines():
        item = json.loads(line)
        fields = " ".join(str(item.get(key, "")) for key in (
            "brand", "title", "url", "category", "note",
        )).casefold()
        if all(term in fields for term in terms):
            results.append(item)
    results.sort(key=lambda item: (not bool(item.get("note")), item["brand"], item["title"]))
    for item in results[:args.limit]:
        print(f'{item["title"]} ({item["brand"]}, {item["observedAt"]}) [{item["id"]}]')
        print(item["url"])
        if item.get("note"):
            print(item["note"])
        print()
    if not results:
        print("No matching captures. Try fewer terms or open the original site.")


if __name__ == "__main__":
    main()
