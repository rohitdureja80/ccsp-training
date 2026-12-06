---
name: export-pdf
description: Export all CCSP domain notes (domains/domain-1 … domain-6) into one combined PDF at exports/ccsp-study-guide.pdf. Use when the user asks to export, print, compile or regenerate the study guide as a PDF, or after notes change and they want a fresh PDF.
---

# Export the study guide to PDF

Run from the repo root:

```bash
python3 -I .claude/skills/export-pdf/scripts/export_pdf.py
```

This writes `exports/ccsp-study-guide.pdf`. That file is a generated artifact and is git-ignored (`exports/*.pdf`), so do not commit it.

Options:
- `--out PATH`: write somewhere else, e.g. a dated copy `exports/ccsp-study-guide-2027-01-10.pdf`.
- `--keep-html`: also write the intermediate HTML next to the PDF, to debug rendering.
- `--chrome PATH`: use a specific Chrome/Chromium/Edge binary. By default it uses `/Applications/Google Chrome.app`.

## What the PDF contains

- A cover page showing the export date and git commit.
- A contents page whose entries link to each section.
- One chapter per domain, each starting on a new page. Within a domain, files come in this order:
  1. `README.md`
  2. the topic files, alphabetically
  3. `high-yield-review.md`
  4. `domain-N-exam-traps.md`

  Topic headings are shifted down one level, so each topic file's `#` title sits under the domain title. Each section ends with its source path.
- Page numbers ("n / total") on every page after the cover.

## How it works and its limits

- **No dependencies:** it uses only the Python standard library, plus headless Chrome to print the PDF. Chrome renders the 🔴🟡🟢 and ⭐ markers in colour.
- **Built-in Markdown converter:** it handles only the syntax the notes use: headings, bold, italic, inline code, links, flat ordered and unordered lists, pipe tables with `:` alignment, fenced code blocks and blockquotes.
  - Nested lists, footnotes and raw HTML are not supported. If notes start using them, extend `md_to_html` in `scripts/export_pdf.py`.
  - Images would need paths that resolve from a temp directory. If images are added to `images/`, change the script to write the HTML into the repo, or to rewrite image paths to absolute `file://` URIs.
- **Checking the result:** after running, report the path and size the script prints. To check the rendering, open the PDF or use `--keep-html`.
