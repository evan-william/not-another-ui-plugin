"""Index public game UI gallery cards and optionally cache their still images."""

import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from io import BytesIO
import json
from pathlib import Path
import re
import subprocess
import threading
import time
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser

from bs4 import BeautifulSoup
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
GALLERY = "https://interfaceingame.com"
CATALOG = ROOT / "skills/game-ui/references/catalog.jsonl"
GET_LOCK = threading.Lock()
NEXT_REQUEST = 0.0


def fetch(url):
    if not url.startswith(GALLERY + "/"):
        raise ValueError("Expected an Interface In Game URL")
    global NEXT_REQUEST
    with GET_LOCK:
        time.sleep(max(0.0, NEXT_REQUEST - time.monotonic()))
        NEXT_REQUEST = time.monotonic() + 0.17
    return subprocess.run(
        ["curl", "--fail", "--silent", "--show-error", "--max-time", "22", url],
        check=True, capture_output=True,
    ).stdout


def allowed(url, robots):
    return url.startswith(GALLERY + "/") and robots.can_fetch("*", url)


def game_cards(job, robots, limit):
    game_id, themes = job
    page = f"{GALLERY}/games/{game_id}/"
    if not allowed(page, robots):
        return []
    try:
        soup = BeautifulSoup(fetch(page), "html.parser")
    except subprocess.CalledProcessError as error:
        print(f"Skipped {game_id}: curl {error.returncode}", flush=True)
        return []
    heading = soup.select_one("h1")
    if not heading:
        return []
    candidates = []
    for card in soup.select("article.item--image.item--screenshots"):
        link = card.select_one("a.item__title-link")
        image = card.select_one("img[data-src]")
        if not link or not image:
            continue
        url = link.get("href", "")
        slug = urlsplit(url).path.strip("/").removeprefix("screenshots/")
        if not url.startswith(f"{GALLERY}/screenshots/") or not re.fullmatch(r"[a-z0-9-]+", slug):
            continue
        title = link.get_text(" ", strip=True)
        tags = list(dict.fromkeys(
            tag.get_text(" ", strip=True).lower() for tag in card.select(".tags__link-text") if tag.get_text(strip=True)
        ))
        if title.lower() == "logo" or not tags:
            continue
        candidates.append(({
            "id": slug, "game": heading.get_text(" ", strip=True), "gameId": game_id, "screen": title,
            "tags": tags, "themes": themes, "url": url, "source": "Interface In Game",
            "observedAt": date.today().isoformat(),
        }, image["data-src"]))
    selected = []
    labels = set()
    covered_tags = set()
    while candidates and len(selected) < limit:
        candidates.sort(key=lambda pair: -len(set(pair[0]["tags"]) - covered_tags))
        item, asset = candidates.pop(0)
        label = item["screen"].casefold()
        if label not in labels:
            labels.add(label)
            covered_tags.update(item["tags"])
            selected.append((item, asset))
    return selected


def image_stem(url):
    return re.sub(r"-\d+x\d+(?=\.[a-z]+$)", "", urlsplit(url).path, flags=re.I)


def still_image(record, robots, output):
    row, thumbnail = record
    folder = output / row["id"]
    target = folder / "screen.jpg"
    if target.is_file() and (folder / "source.json").is_file():
        return True
    assets = []
    if allowed(row["url"], robots):
        try:
            detail = BeautifulSoup(fetch(row["url"]), "html.parser")
            assets = [image["data-src"] for image in detail.select("img[data-src]")
                      if image_stem(image["data-src"]) == image_stem(thumbnail)]
        except subprocess.CalledProcessError:
            pass
    for asset in dict.fromkeys([*assets, thumbnail]):
        if not allowed(asset, robots) or not re.search(r"\.(jpe?g|png|webp)$", urlsplit(asset).path, re.I):
            continue
        try:
            with Image.open(BytesIO(fetch(asset))) as image:
                if image.width < 450 or image.height < 245:
                    continue
                width, height = image.size
                image = image.convert("RGB")
                image.thumbnail((1600, 1000))
                folder.mkdir(parents=True, exist_ok=True)
                temporary = folder / "screen.tmp"
                image.save(temporary, format="JPEG", quality=88, optimize=True)
                temporary.replace(target)
            details = {**row, "sourceImage": asset, "originalDimensions": [width, height]}
            (folder / "source.json").write_text(json.dumps(details, ensure_ascii=False) + "\n", encoding="utf-8")
            return True
        except (OSError, subprocess.CalledProcessError):
            continue
    return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--media", type=Path, help="Directory for private cached stills")
    parser.add_argument("--catalog", type=Path, default=CATALOG)
    parser.add_argument("--per-game", type=int, choices=range(1, 13), default=6)
    args = parser.parse_args()
    robots = RobotFileParser(f"{GALLERY}/robots.txt")
    robots.parse(fetch(f"{GALLERY}/robots.txt").decode().splitlines())
    themes = json.loads((ROOT / "tools/game-sources.json").read_text(encoding="utf-8"))
    jobs = defaultdict(list)
    for theme, slugs in themes.items():
        for slug in slugs:
            jobs[slug].append(theme)
    with ThreadPoolExecutor(max_workers=5) as pool:
        sets = pool.map(lambda job: game_cards(job, robots, args.per_game), jobs.items())
        records = {row["id"]: (row, asset) for group in sets for row, asset in group}
    if len(records) < 200:
        raise SystemExit(f"Only {len(records)} sources found. Existing catalog left in place.")
    ordered = sorted(records.values(), key=lambda pair: (pair[0]["game"].casefold(), pair[0]["screen"].casefold()))
    rows = "".join(json.dumps(row, ensure_ascii=False) + "\n" for row, _ in ordered)
    args.catalog.write_text(rows, encoding="utf-8", newline="\n")
    print(f"Cataloged {len(ordered)} screens from {len({row['game'] for row, _ in ordered})} games.", flush=True)
    if args.media:
        with ThreadPoolExecutor(max_workers=6) as pool:
            count = 0
            for index, available in enumerate(pool.map(lambda pair: still_image(pair, robots, args.media), ordered), 1):
                count += available
                if index % 30 == 0:
                    print(f"Verified {count}/{index} game stills so far.", flush=True)
        print(f"Cached {count}/{len(ordered)} game stills.", flush=True)


if __name__ == "__main__":
    main()
