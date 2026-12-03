# Small static generator: shared header/footer around each page body.
import pathlib
NAV = [("index.html","Home"),("research.html","Research"),("writing.html","Writing"),("talks.html","Talks"),("experience.html","Experience")]
LINKS = [
 ("https://github.com/mathcrypto","GitHub"),
 ("https://www.linkedin.com/in/amira-bouguera-282025a6","LinkedIn"),
 ("https://x.com/amirabouguera","X"),
 ("https://substack.com/@amirabouguera","Substack"),
 ("https://huggingface.co/AmiraBou","Hugging Face"),
 ("mailto:bougueraamira4@gmail.com","Email"),
]
def page(fname, title, desc, body):
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==fname else ""}>{t}</a>' for h,t in NAV)
    links = " ".join(f'<a href="{u}">{t}</a>' for u,t in LINKS) + ' <span class="handle" title="Discord username">Discord: wonderwomann</span>'
    full_title = "Amira Bouguera" if fname=="index.html" else f"{title} · Amira Bouguera"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&family=Inter:wght@400;500&family=JetBrains+Mono&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=5">
</head>
<body>
<header class="top">
  <div class="wrap top-inner">
    <a class="brand" href="index.html">Amira Bouguera</a>
    <nav class="nav">{nav}</nav>
  </div>
</header>
<main class="wrap">
{body}
</main>
<footer class="wrap foot">
  <div class="foot-links">{links}</div>
  <p>© 2026 Amira Bouguera · Paris</p>
</footer>
<script src="site.js?v=5"></script>
</body>
</html>
'''
for f in sorted(pathlib.Path("pages").glob("*.html")):
    lines = f.read_text().split("\n")
    title = lines[0].removeprefix("<!--title:").removesuffix("-->").strip()
    desc = lines[1].removeprefix("<!--desc:").removesuffix("-->").strip()
    body = "\n".join(lines[2:])
    pathlib.Path("out", f.name).write_text(page(f.name, title, desc, body))
    print("built", f.name)
