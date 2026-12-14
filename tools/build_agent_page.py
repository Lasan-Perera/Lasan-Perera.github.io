#!/usr/bin/env python3
"""Build agent/index.html (the text-only page for AI agents) from llms.txt.

llms.txt is the single source for the text version of the portfolio. After
editing it, run from the repository root:

    python3 tools/build_agent_page.py

Only the small Markdown subset that llms.txt uses is supported: #, ## and ###
headings, "> " quotes, "- " bullet lists and plain paragraphs. Bare URLs and
email addresses become links. No third-party packages are needed.
"""

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "llms.txt"
TARGET = ROOT / "agent" / "index.html"

URL_RE = re.compile(r"https?://[^\s<>\"]+|[\w.+-]+@[\w-]+(?:\.[\w-]+)+")


def inline(text: str) -> str:
    """Escape text and turn bare URLs / email addresses into links."""
    out = []
    pos = 0
    for match in URL_RE.finditer(text):
        target = match.group(0)
        trailing = ""
        # Sentence punctuation right after a URL is not part of it.
        while target and target[-1] in ".,;:)":
            trailing = target[-1] + trailing
            target = target[:-1]
        href = target if target.startswith("http") else "mailto:" + target
        out.append(html.escape(text[pos:match.start()], quote=False))
        out.append(f'<a href="{html.escape(href)}">{html.escape(target, quote=False)}</a>')
        out.append(html.escape(trailing, quote=False))
        pos = match.end()
    out.append(html.escape(text[pos:], quote=False))
    return "".join(out)


def convert(markdown: str) -> tuple[str, str, str]:
    """Return (title, summary, body_html) for the given Markdown."""
    title, summary = "", ""
    body = []
    paragraph = []
    in_list = False

    def flush_paragraph():
        if paragraph:
            body.append(f"<p>{inline(' '.join(paragraph))}</p>")
            paragraph.clear()

    def close_list():
        nonlocal in_list
        if in_list:
            body.append("</ul>")
            in_list = False

    for raw in markdown.splitlines():
        line = raw.strip()
        heading = re.match(r"(#{1,3}) (.+)", line)

        if not line:
            flush_paragraph()
            close_list()
        elif heading:
            flush_paragraph()
            close_list()
            level = len(heading.group(1))
            text = heading.group(2)
            if level == 1 and not title:
                title = text
            body.append(f"<h{level}>{inline(text)}</h{level}>")
        elif line.startswith("> "):
            flush_paragraph()
            close_list()
            text = line[2:]
            if not summary:
                summary = text
            body.append(f"<blockquote><p>{inline(text)}</p></blockquote>")
        elif line.startswith("- "):
            flush_paragraph()
            if not in_list:
                body.append("<ul>")
                in_list = True
            body.append(f"<li>{inline(line[2:])}</li>")
        else:
            close_list()
            paragraph.append(line)

    flush_paragraph()
    close_list()
    return title, summary, "\n".join(body)


def main() -> None:
    title, summary, body = convert(SOURCE.read_text(encoding="utf-8"))
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | Text-only portfolio for AI agents</title>
<meta name="description" content="{html.escape(summary)}">
<link rel="alternate" type="text/markdown" href="../llms.txt">
<style>body{{max-width:48rem;margin:2rem auto;padding:0 1rem;font-family:system-ui,sans-serif;line-height:1.55}}</style>
</head>
<body>
<!-- GENERATED from llms.txt by tools/build_agent_page.py. Do not edit by hand:
     change llms.txt, then run: python3 tools/build_agent_page.py -->
<p>This is the text-only version of <a href="https://lasan-perera.github.io/">lasan-perera.github.io</a> for AI agents.
The same content as Markdown: <a href="../llms.txt">llms.txt</a>.
Human visitor? <a href="../index.html?view=human">View the full portfolio</a>.</p>
<hr>
<main>
{body}
</main>
</body>
</html>
"""
    TARGET.parent.mkdir(exist_ok=True)
    TARGET.write_text(page, encoding="utf-8")
    print(f"Wrote {TARGET.relative_to(ROOT)} ({len(page):,} bytes)")


if __name__ == "__main__":
    main()
