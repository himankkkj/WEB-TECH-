"""Builds the site: wraps each content/<page>.html in the shared header and footer.
Run:  python build.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).parent
PAGES = [
    ("index.html", "About me"),
    ("web-technology.html", "Web Technology"),
    ("software-engineering.html", "Software Engineering"),
    ("learning.html", "Learning"),
    ("skills.html", "Skills"),
    ("project.html", "Project"),
    ("assignment.html", "Assignment"),
    ("contact.html", "Contact"),
]
V = "5"  # bump to refresh cached CSS/JS

SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | Himank Joshi, Web Technologies</title>
<meta name="description" content="Himank Joshi, Web Technologies portfolio, KLE Technological University.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,600;12..96,700&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css?v={v}">
</head>
<body>
<header class="topbar" id="topbar">
  <div class="wrap topbar-in">
    <a href="index.html" class="brand">Himank Joshi <span>Web Technologies</span></a>
    <button class="nav-toggle" id="navToggle" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>
    <nav class="navl" aria-label="Pages">
{nav}
    </nav>
  </div>
</header>
{body}
<footer class="foot">
  <div class="wrap">Himank Joshi, 01FE25BCS385. Web Technologies, KLE Technological University, Hubballi.</div>
</footer>
<script src="script.js?v={v}"></script>
</body>
</html>
"""


def build():
    for fname, label in PAGES:
        body = (ROOT / "content" / fname).read_text(encoding="utf-8").strip()
        cur = ' class="active" aria-current="page"'
        nav = "\n".join(
            f'      <a href="{f}"{cur if f == fname else ""}>{l}</a>' for f, l in PAGES
        )
        html = SHELL.format(title=label, nav=nav, body=body, v=V)
        (ROOT / fname).write_text(html, encoding="utf-8")

    # check: every local link and image points to a file that exists
    bad = []
    for fname, _ in PAGES:
        for ref in re.findall(r'(?:href|src)="([^"#?]+)', (ROOT / fname).read_text(encoding="utf-8")):
            if not ref.startswith(("http", "mailto:")) and not (ROOT / ref).exists():
                bad.append(f"{fname}: {ref}")
    assert not bad, "broken links:\n" + "\n".join(bad)
    print(f"built {len(PAGES)} pages, all local links OK")


if __name__ == "__main__":
    build()
