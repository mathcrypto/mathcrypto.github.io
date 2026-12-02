# mathcrypto.github.io

Personal site of Amira Bouguera, built with [al-folio](https://github.com/alshedivat/al-folio) (MIT licence) and hosted on GitHub Pages.

Every push to `main` rebuilds and redeploys the site through GitHub Actions (`.github/workflows/deploy.yml`).

## How to add things

| To add | Edit | Example |
|---|---|---|
| A news line (hackathon, new project, talk) | new file in `_news/` | copy `_news/2026-11-middle-powers.md`, change the date and the sentence |
| A project | new file in `_projects/` | copy any file there; `category` must be one of the three in `_pages/projects.md`; `importance` sets the order |
| A paper, post or whitepaper | new entry in `_bibliography/papers.bib` | `html = {link}` adds a link button, `selected = {true}` shows it on the home page |
| A job, certificate or talk | `_data/cv.yml` | same format as the entries already there |
| Your photo | save it as `assets/img/prof_pic.jpg`, then uncomment `image:` in `_pages/about.md` | |
| Your CV PDF | save it as `assets/pdf/cv.pdf`, then uncomment `cv_pdf` in `_data/socials.yml` and `_pages/cv.md` | |

Edits can be made directly on github.com (pencil icon on a file); the site updates a couple of minutes after you commit.
