# Contributing

Open an issue if you can point to a recurring mistake a skill could prevent. Mention the task, what happened, and the outcome you expected. A short example from a real route helps.

For a new skill or a rewrite, include when to use it, which decisions it helps make, and a way to check the result. Try the guidance on a realistic brief before sending a PR. Keep the skill usable when copied out of the repo.

For reference entries, start with an official page. Record what you saw and which design question it answers. Keep screenshots and video in the local cache.

Run `python tools/check-pack.py` before you submit. In the PR, state what changed and which examples or checks you ran.

To update the banner, edit `tools/banner.mjs` and run it with Node and Playwright from the repo root. Then run `python tools/encode-banner.py` with Pillow installed. Commit the PNG and GIF from `assets/`.
