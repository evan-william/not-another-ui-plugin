# Reference library

Use this library to answer a design question such as where a comparison belongs or how much context to keep beside a purchase action. The capture program accepts first-party URLs on the domains listed in [capture.mjs](../tools/capture.mjs). A product tour can show hierarchy and responsive layout. Check authenticated workflows on the real product before making claims about editing, permissions or recovery.

Read the [capture studies](../skills/ui-reference-library/references/capture-studies.md) for examples of decisions grounded in images. For an editor, queue, document or other working surface, start with [software workflows](../skills/ui-reference-library/references/software-workflows.md).

```sh
python skills/ui-reference-library/scripts/search.py pricing google
python skills/ui-reference-library/scripts/search.py product apple --limit 4
```

Results match every term across brand, title, category, URL, and any field note. Open the live source for a current look. The measured values reflect the capture environment and can vary by region and consent state.

## Evidence

Each catalog entry comes from a desktop screenshot at 1440 × 900, a mobile screenshot at 390 × 844, and a silent desktop scroll clip. The capture folders in `.reference-cache/` use the IDs in the catalog.

Hand-reviewed entries carry a field note. Other entries carry browser measurements and a source URL for further review.

To run the capture program yourself, install Chromium and the Playwright video dependency. The program also uses curl to check robots directives.

```sh
npm install --no-save playwright
npx playwright install chromium ffmpeg
node tools/capture.mjs tools/targets.json .reference-cache
python tools/build-catalog.py
```

The runner logs routes it skips. Only complete captures enter the catalog.

## Three patterns worth comparing

### Recompose the hero around the subject

On iPhone Air the product turns vertical at narrow widths. Pixel 10 Pro moves its render above the purchase details. Meta Quest keeps its subject and actions in one viewport with a different crop. For a product story, start the mobile composition around the subject and place the essential action where it can still be read at a glance.

[Apple iPhone Air](https://www.apple.com/iphone-air/) · [Google Pixel 10 Pro](https://store.google.com/us/product/pixel_10_pro) · [Meta Quest](https://www.meta.com/quest/)

AirPods Pro adds a useful constraint. The media owns the center of the opening frame, while the headline, price, and buy action hold their positions at the bottom. A pause control sits on the media itself. If the demonstration moves, keep both the action and control stable.

[Apple AirPods Pro](https://www.apple.com/airpods-pro/)

### Align decisions that people need to compare

Apple's iPad selector keeps model choices at the same level. Google Workspace aligns plan details and puts one billing control over the comparison. Google Store gives finish choices a common product preview. Keep the deciding attribute in a consistent location and leave selected state visible after the layout changes.

[Apple iPad comparison](https://www.apple.com/ipad/compare/) · [Google Workspace plans](https://workspace.google.com/pricing.html) · [Google Pixel 10 Pro](https://store.google.com/us/product/pixel_10_pro)

### Give the lead content enough space

Amazon News gives its lead story a broad column and stacks a denser list beside it. Netflix's first screen uses a single centered statement. Spotify for Artists pairs its lead story with explicit routes to different artist tasks. Choose the weight of the lead based on the number of decisions a visitor needs to make before scrolling.

[Amazon News](https://www.aboutamazon.com/) · [About Netflix](https://about.netflix.com/en) · [Spotify for Artists](https://artists.spotify.com/en/home)

## Find examples by job

```sh
python skills/ui-reference-library/scripts/search.py empty state --compare
python skills/ui-reference-library/scripts/search.py dashboard --metrics
python skills/ui-reference-library/scripts/media.py web github-com-pricing --metrics
python skills/game-ui/scripts/search.py inventory --reviewed --compare
```

Direct matches come first. A result marked **Related example** proposes something to inspect and explains its limits. Brand filters still apply. The [workflow guide](../skills/ui-reference-library/references/software-workflows.md) covers behavior that a first-party marketing page cannot demonstrate. A missing measurement means the capture did not identify an element in that role.
