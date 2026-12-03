# mathcrypto.github.io

Personal site of Amira Bouguera: one static page, `index.html` + `style.css`. No build tools.

Every push to `main` publishes the site (GitHub Actions copies the files to the `gh-pages` branch).

## How to add things

All content is in `index.html`. Copy an existing line in the right section and edit it:

- **Research** item: copy one `<article class="item">` block.
- **Writing**, **Projects**, **Experience**: copy one `<li>` line. The first `<span>` is the year.
- **Talks**: add to the line, separated by ` · `.

You can edit directly on github.com (pencil icon); the site updates about a minute after you commit.
