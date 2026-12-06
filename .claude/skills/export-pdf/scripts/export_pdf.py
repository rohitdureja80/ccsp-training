#!/usr/bin/env python3
"""Export every CCSP domain under domains/ into one PDF in exports/.

Stdlib only. Converts the Markdown subset used by the notes (headings, bold,
italic, inline code, links, flat ordered/unordered lists, pipe tables with
alignment, fenced code blocks, blockquotes) to a single HTML document, then
prints it to PDF with headless Google Chrome.

Usage: python3 -I export_pdf.py [--out PATH] [--keep-html] [--chrome PATH]
"""
import argparse
import datetime as dt
import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
DOMAINS = REPO / "domains"
DEFAULT_OUT = REPO / "exports" / "ccsp-study-guide.pdf"
CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "google-chrome", "chromium", "chromium-browser", "chrome",
]

# ---------------------------------------------------------------- markdown --

def inline(text: str) -> str:
    codes = []

    def stash(m):
        codes.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", stash, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", r'<img alt="\1" src="\2">', text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"__(.+?)__", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], text)


def split_row(line: str):
    cells = line.strip()
    if cells.startswith("|"):
        cells = cells[1:]
    if cells.endswith("|"):
        cells = cells[:-1]
    return [c.strip() for c in cells.split("|")]


SEP_RE = re.compile(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$")
UL_RE = re.compile(r"^\s*[-*+]\s+(.*)$")
OL_RE = re.compile(r"^\s*\d+[.)]\s+(.*)$")
H_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")


def md_to_html(md: str, shift: int = 0, first_id: str = "", keep_first: int = 0) -> str:
    """keep_first: wrap the first N blocks in an unbreakable box (keeps a title with its opening lines)."""
    lines = md.splitlines()
    out, para = [], []
    i = 0
    used_first_id = False

    def flush_para():
        if para:
            parts = []
            for j, ln in enumerate(para):
                br = ln.endswith("  ") and j < len(para) - 1
                parts.append(inline(ln.strip()) + ("<br>" if br else ""))
            out.append("<p>" + "\n".join(parts) + "</p>")
            para.clear()

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```"):
            flush_para()
            lang = stripped[3:].strip()
            body = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                body.append(lines[i])
                i += 1
            i += 1  # closing fence
            cls = f' class="lang-{html.escape(lang)}"' if lang else ""
            out.append(f"<pre{cls}><code>{html.escape(chr(10).join(body))}</code></pre>")
            continue

        m = H_RE.match(line)
        if m:
            flush_para()
            level = min(6, len(m.group(1)) + shift)
            attr = ""
            if first_id and not used_first_id:
                attr = f' id="{first_id}"'
                used_first_id = True
            out.append(f"<h{level}{attr}>{inline(m.group(2))}</h{level}>")
            i += 1
            continue

        if stripped.startswith("|") and i + 1 < len(lines) and SEP_RE.match(lines[i + 1]):
            flush_para()
            head = split_row(line)
            aligns = []
            for c in split_row(lines[i + 1]):
                if c.startswith(":") and c.endswith(":"):
                    aligns.append("center")
                elif c.endswith(":"):
                    aligns.append("right")
                else:
                    aligns.append("")
            def cell(tag, txt, k):
                a = aligns[k] if k < len(aligns) and aligns[k] else ""
                st = f' style="text-align:{a}"' if a else ""
                return f"<{tag}{st}>{inline(txt)}</{tag}>"
            rows = ["<tr>" + "".join(cell("th", c, k) for k, c in enumerate(head)) + "</tr>"]
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append("<tr>" + "".join(cell("td", c, k) for k, c in enumerate(split_row(lines[i]))) + "</tr>")
                i += 1
            out.append("<table><thead>" + rows[0] + "</thead><tbody>" + "".join(rows[1:]) + "</tbody></table>")
            continue

        if stripped.startswith(">"):
            flush_para()
            quoted = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quoted.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append("<blockquote>" + md_to_html("\n".join(quoted)) + "</blockquote>")
            continue

        lm = UL_RE.match(line) or OL_RE.match(line)
        if lm:
            flush_para()
            ordered = bool(OL_RE.match(line)) and not UL_RE.match(line)
            rx = OL_RE if ordered else UL_RE
            items = []
            while i < len(lines):
                mm = rx.match(lines[i])
                if mm:
                    items.append([mm.group(1)])
                elif lines[i].strip() and not lines[i].strip().startswith(("|", ">", "#", "```")) \
                        and not (UL_RE.match(lines[i]) or OL_RE.match(lines[i])) and items:
                    items[-1].append(lines[i].strip())  # lazy continuation
                else:
                    break
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(' '.join(it))}</li>" for it in items) + f"</{tag}>")
            continue

        if not stripped:
            flush_para()
        elif re.match(r"^(-{3,}|\*{3,}|_{3,})$", stripped):
            flush_para()
            out.append("<hr>")
        else:
            para.append(line)
        i += 1

    flush_para()
    if keep_first and len(out) > 1:
        out[:keep_first] = ['<div class="keep">' + "\n".join(out[:keep_first]) + "</div>"]
    return "\n".join(out)

# ------------------------------------------------------------------ build --

def title_of(md: str, fallback: str) -> str:
    for ln in md.splitlines():
        m = H_RE.match(ln)
        if m and len(m.group(1)) == 1:
            return re.sub(r"[*`]", "", m.group(2))
    return fallback


def domain_files(d: Path):
    """README first, topic files alphabetically, then high-yield review, then exam traps."""
    files = sorted(p for p in d.glob("*.md"))
    readme = [p for p in files if p.name.lower() == "readme.md"]
    hy = [p for p in files if p.name == "high-yield-review.md"]
    traps = [p for p in files if p.name.endswith("-exam-traps.md")]
    topics = [p for p in files if p not in readme + hy + traps]
    return readme + topics + hy + traps


CSS = """
@page { size: A4; margin: 18mm 16mm 20mm 16mm;
  @bottom-center { content: counter(page) " / " counter(pages); font: 9pt -apple-system, sans-serif; color: #666; } }
@page :first { @bottom-center { content: none; } }
html { font: 10.5pt/1.45 -apple-system, "Helvetica Neue", Arial, "Apple Color Emoji", sans-serif; color: #1a1a1a; }
h1, h2, h3, h4 { line-height: 1.25; break-after: avoid; }
.keep { break-inside: avoid; }  /* topic title + Priority line + first block stay together */
h1 { font-size: 22pt; border-bottom: 2px solid #1a1a1a; padding-bottom: 4pt; }
h2 { font-size: 15pt; margin-top: 22pt; border-bottom: 1px solid #ccc; padding-bottom: 2pt; }
h3 { font-size: 12pt; margin-top: 14pt; }
h4 { font-size: 10.5pt; margin-top: 10pt; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 9.5pt; break-inside: avoid; }
th, td { border: 1px solid #bbb; padding: 3pt 6pt; vertical-align: top; text-align: left; }
th { background: #f0f0f0; }
pre { background: #f6f6f6; border: 1px solid #ddd; padding: 6pt 8pt; font-size: 9pt; line-height: 1.3;
  white-space: pre-wrap; break-inside: avoid; }
code { font-family: Menlo, Consolas, monospace; }
blockquote { margin: 6pt 0; padding: 2pt 10pt; border-left: 3px solid #888; background: #fafafa; }
blockquote p { margin: 4pt 0; }
.cover { height: 250mm; display: flex; flex-direction: column; justify-content: center; text-align: center; }
.cover h1 { border: none; font-size: 30pt; margin: 0 0 8pt; }
.cover p { color: #555; margin: 2pt; }
.toc { break-before: page; }
.toc ol { padding-left: 16pt; } .toc > ol > li { margin-top: 6pt; font-weight: 600; }
.toc li li { font-weight: normal; }
.toc a { color: inherit; text-decoration: none; }
.domain { break-before: page; }
.topic { margin-top: 18pt; }
.source { color: #888; font-size: 8pt; margin: -4pt 0 6pt; font-family: Menlo, monospace; }
"""


def build_html() -> tuple[str, int, int]:
    domain_dirs = sorted(p for p in DOMAINS.iterdir() if p.is_dir() and p.name.startswith("domain-"))
    if not domain_dirs:
        sys.exit(f"No domain folders found in {DOMAINS}")
    toc, body, nfiles = [], [], 0
    for d in domain_dirs:
        files = domain_files(d)
        if not files:
            continue
        readme = files[0] if files[0].name.lower() == "readme.md" else None
        dtitle = title_of(readme.read_text(encoding="utf-8"), d.name) if readme else d.name
        did = d.name
        sub_toc, sections = [], []
        for f in files:
            md = f.read_text(encoding="utf-8")
            nfiles += 1
            rel = f.relative_to(REPO).as_posix()
            if f is readme:
                sections.append(md_to_html(md, shift=0, first_id=did)
                                + f'<p class="source">{html.escape(rel)}</p>')
            else:
                fid = f"{did}--{f.stem}"
                t = title_of(md, f.stem)
                sub_toc.append(f'<li><a href="#{fid}">{inline(t)}</a></li>')
                sections.append(f'<section class="topic">{md_to_html(md, shift=1, first_id=fid, keep_first=3)}'
                                f'<p class="source">{html.escape(rel)}</p></section>')
        if readme is None:
            sections.insert(0, f'<h1 id="{did}">{html.escape(dtitle)}</h1>')
        toc.append(f'<li><a href="#{did}">{inline(dtitle)}</a><ol>{"".join(sub_toc)}</ol></li>')
        body.append(f'<section class="domain">{"".join(sections)}</section>')

    readme_root = REPO / "README.md"
    title = title_of(readme_root.read_text(encoding="utf-8"), "CCSP Study Guide") if readme_root.exists() else "CCSP Study Guide"
    try:
        rev = subprocess.run(["git", "-C", str(REPO), "rev-parse", "--short", "HEAD"],
                             capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        rev = "unknown"
    today = dt.date.today().isoformat()
    cover = (f'<div class="cover"><h1>{html.escape(title)}</h1>'
             f'<p>All six domains · {nfiles} files</p><p>Exported {today} · commit {html.escape(rev)}</p></div>')
    doc = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
           f'<style>{CSS}</style></head><body>{cover}'
           f'<nav class="toc"><h1>Contents</h1><ol>{"".join(toc)}</ol></nav>{"".join(body)}</body></html>')
    return doc, len(domain_dirs), nfiles


def find_chrome(explicit):
    for c in ([explicit] if explicit else []) + CHROME_CANDIDATES:
        p = shutil.which(c) or (c if Path(c).is_file() else None)
        if p:
            return p
    sys.exit("No Chrome/Chromium/Edge found. Pass --chrome /path/to/browser.")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--keep-html", action="store_true", help="also write the intermediate HTML next to the PDF")
    ap.add_argument("--chrome", help="path to a Chrome/Chromium/Edge binary")
    args = ap.parse_args()

    doc, ndomains, nfiles = build_html()
    out = args.out.resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    chrome = find_chrome(args.chrome)

    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "guide.html"
        src.write_text(doc, encoding="utf-8")
        if args.keep_html:
            out.with_suffix(".html").write_text(doc, encoding="utf-8")
        cmd = [chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer",
               f"--user-data-dir={Path(tmp) / 'profile'}", "--no-first-run",
               f"--print-to-pdf={out}", src.as_uri()]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        if r.returncode != 0 or not out.exists() or out.stat().st_size == 0:
            sys.exit(f"Chrome failed ({r.returncode}):\n{r.stderr[-2000:]}")
    print(f"Wrote {out} ({out.stat().st_size // 1024} KB) from {ndomains} domains, {nfiles} files")


if __name__ == "__main__":
    main()
