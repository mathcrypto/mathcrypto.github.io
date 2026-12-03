# mathcrypto.github.io

Personal site of Amira Bouguera. Plain HTML and CSS, no framework.

- `pages/*.html` — the content of each page (Home, Research, Writing, Talks, Experience)
- `build.py` — wraps each page with the shared header, navigation and footer (social links are set at the top of this file)
- `style.css`, `site.js` — design, and click-to-play YouTube videos

Every push to `main` rebuilds and publishes the site (GitHub Actions → `gh-pages` branch).

## How to add things

- **A talk with video**: in `pages/talks.html`, copy one `<div class="talk">` block and change the YouTube ID in `data-yt="..."` (the part after `watch?v=`).
- **A paper**: in `pages/writing.html`, copy one `<li>` in "Papers and specifications".
- **An article**: copy one `<li>` in "Articles".
- **A research project**: in `pages/research.html`, copy one `<article class="entry">` block.
- **A job**: in `pages/experience.html`, copy one `<div class="job">` block.
- **A social link (e.g. Discord)**: edit the `LINKS` list at the top of `build.py`.

You can edit directly on github.com (pencil icon); the site updates about a minute after you commit.
