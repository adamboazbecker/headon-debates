# HeadOn Debates

Invitation page for HeadOn Debates: long-form debate on Israel and Palestine. Live at https://debates.headon.ai/

Static, no build step: open `index.html`. Pushing to `main` deploys to GitHub Pages (`.github/workflows/pages.yml`).
The custom domain is set in the repo's Settings → Pages; DNS for `debates.headon.ai` is a CNAME to `adamboazbecker.github.io` in Cloudflare (DNS only, not proxied).

## Editing

- `guests.js`: every past guest (name, photo in `img/guests/`, episode link). Order = order on the page; the first 18 with a photo fill the portrait grid. Regenerate with `python3 build-guests.py <sulha-guest-photos dir> .`, which also decides which photos are kept off the hero backdrop.
- In `index.html`, near the bottom: `CONTACT` (the address every button writes to), `CONVERSATIONS` (featured debates), `TOPICS` (upcoming questions, photo and filter tags) and `TOPIC_CREDITS` (Wikimedia Commons attribution for `img/topics/`).
- Studio photos: `img/studios/`.
