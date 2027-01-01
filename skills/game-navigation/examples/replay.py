from pathlib import Path
from routes import scenario
import json
import sys


def main():
    source = Path(__file__).with_name("replay.html.in")
    names = ("tower-defense", "squad-flank", "closure")
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 17
    data = {"seed": seed, "scenarios": [scenario(name, seed) for name in names]}
    output = Path("route-studies.html")
    with output.open("x", encoding="utf-8") as page:
        page.write(source.read_text(encoding="utf-8-sig").replace("ROUTE_DATA", json.dumps(data)))
    print(output.resolve())


if __name__ == "__main__":
    main()
