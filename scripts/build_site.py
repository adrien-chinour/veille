#!/usr/bin/env python3
"""Build the static site: one page per veille plus an index, into _site/ (or the directory given)."""
import html
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "_site"
FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link href="https://fonts.googleapis.com/css2?family=Spectral:wght@400;500&family=Inter:wght@400;500;600'
    '&display=swap" rel="stylesheet">'
)
HEAD = (
    '<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
)
BACK = (
    '<nav style="font:14px Inter,system-ui,sans-serif;padding:16px max(5vw,16px) 0">'
    '<a href="../" style="color:inherit;opacity:.7">← Toutes les veilles</a></nav>\n'
)


def front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        raise SystemExit(f"{path}: missing YAML header")
    return dict(line.split(": ", 1) for line in match.group(1).splitlines() if ": " in line)


def title_of(article: str) -> str:
    match = re.search(r"<h1>(.*?)</h1>", article, re.S)
    return re.sub(r"<[^>]+>", "", match.group(1)).strip() if match else ""


def build_article(src: Path, dest: Path) -> str:
    article = (src / "article.html").read_text(encoding="utf-8")
    # Artifact pages are fragments: <title>, <meta>, <link>, <style>, then markup. Everything up to the last
    # </style> goes in <head>; the skeleton only adds what the artifact host normally provides.
    cut = article.rfind("</style>")
    if cut < 0:
        raise SystemExit(f"{src}: article.html has no <style>")
    cut += len("</style>")
    head, body = article[:cut], article[cut:]
    page = HEAD + head + "\n</head>\n<body style=\"margin:0\">\n" + BACK + body + "\n</body>\n</html>\n"
    dest.mkdir(parents=True)
    (dest / "index.html").write_text(page, encoding="utf-8")
    return title_of(article)


def build_index(entries: list) -> str:
    rows = "\n".join(
        f'<li><a href="{html.escape(e["dir"])}/"><span class="d">{html.escape(e["date"])}</span>'
        f'<span class="s">{html.escape(e["sujet"])}</span><span class="t">{html.escape(e["title"])}</span>'
        f'<span class="p">{html.escape(e["periode"])}</span></a></li>'
        for e in entries
    )
    return HEAD + f"""<title>Veille</title>
{FONTS}
<style>
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#0d0e18);--ink:light-dark(#14110f,#e8e7ef);--mute:light-dark(#5b5d68,#9c9eb0);--rule:light-dark(#e3e3ea,#262838);--acc:light-dark(#1d2bd8,#8a93ff)}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Spectral,Georgia,serif}}
main{{max-width:1080px;margin:0 auto;padding:clamp(28px,5vw,64px) max(5vw,16px)}}
h1{{font-weight:500;font-size:clamp(36px,5vw,52px);line-height:1.05;letter-spacing:-.02em;margin:0 0 10px}}
.lede{{font-size:19px;max-width:38em;margin:0 0 32px}}
ul{{list-style:none;padding:0;margin:0;border-top:1px solid var(--ink)}}
li a{{display:grid;grid-template-columns:7.5em minmax(0,1fr);gap:4px 24px;padding:18px 0;border-bottom:1px solid var(--rule);color:inherit;text-decoration:none}}
li a:hover .t{{color:var(--acc)}}
.d,.s,.p{{font:14px/1.4 Inter,system-ui,sans-serif;color:var(--mute)}}
.d{{grid-row:span 3;white-space:nowrap;font-variant-numeric:tabular-nums;padding-top:3px}}
.s{{color:var(--acc);font-weight:600}}
.t{{font-size:clamp(20px,2.4vw,26px);line-height:1.2;font-weight:500}}
@media(max-width:600px){{li a{{grid-template-columns:minmax(0,1fr)}}.d{{grid-row:auto}}}}
</style>
</head>
<body>
<main>
<h1>Veille</h1>
<p class="lede">Ce qui a changé dans les outils que j'utilise, sources primaires à l'appui. Une page par veille, la plus récente en premier.</p>
<ul>
{rows}
</ul>
</main>
</body>
</html>
"""


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    entries = []
    for src in sorted((ROOT / "veilles").iterdir(), reverse=True):
        if not src.is_dir():
            continue
        meta = front_matter(src / "sources.md")
        title = build_article(src, OUT / src.name)
        entries.append({"dir": src.name, "title": title, **{k: meta.get(k, "") for k in ("date", "sujet", "periode")}})
    (OUT / "index.html").write_text(build_index(entries), encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    print(f"{len(entries)} veille(s) -> {OUT}")


if __name__ == "__main__":
    main()
