"""Search the portable UI reference catalog."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="Words that must all match")
    parser.add_argument("--limit", type=int, choices=range(1, 9), default=8)
    parser.add_argument("--compare", action="store_true", help="Return one match per brand")
    parser.add_argument("--metrics", action="store_true", help="Show measured desktop and mobile typography and spacing")
    args = parser.parse_args()
    catalog = Path(__file__).resolve().parents[1] / "references" / "catalog.jsonl"
    terms = [term.casefold() for term in args.terms]
    tasks = json.loads(catalog.with_name("tasks.json").read_text(encoding="utf-8"))
    # Prefer a complete phrase such as "empty state" over the shorter "empty".
    phrases = {alias: name for name, task in tasks.items() for alias in [name, *task["aliases"]]}
    query = " ".join(terms)
    phrase = next((key for key in sorted(phrases, key=len, reverse=True)
                   if f" {key} " in f" {query} "), None)
    task = tasks[phrases[phrase]] if phrase else None
    filters = f" {query} ".replace(f" {phrase} ", " ", 1).split() if task else []
    if task:
        print(f'Workflow: references/software-workflows.md / {task["guide"]}')
    related = {}
    results = []
    for line in catalog.read_text(encoding="utf-8").splitlines():
        item = json.loads(line)
        fields = " ".join(str(item.get(key, "")) for key in (
            "id", "brand", "title", "url", "category", "note",
        )).casefold()
        if all(term in fields for term in terms):
            results.append(item)
        elif task and item["id"] in task["examples"] and all(term in fields for term in filters):
            related[item["id"]] = task["examples"][item["id"]]
            results.append(item)
    results.sort(key=lambda item: (
        item["id"] in related,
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
        if item["id"] in related:
            print("Related example:", related[item["id"]])
        if args.metrics:
            for view, snapshot in item["metrics"].items():
                print(view, *snapshot["viewport"])
                for role in ("heading", "navigation", "action"):
                    style = snapshot.get(role)
                    if style:
                        print(" ", role, "|", style.get("font"), style.get("size"),
                              "line", style.get("lineHeight"), "weight", style.get("weight"),
                              "padding", style.get("padding"), "gap", style.get("gap"))
        if item.get("note"):
            print(item["note"])
        print()
    if not results:
        print("No matching captures. Try fewer terms or open the original site.")


if __name__ == "__main__":
    main()
