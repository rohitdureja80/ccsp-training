# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A personal CCSP (ISC2 Certified Cloud Security Professional) study guide, kept as Markdown under Git ("documentation-as-code"). There is no code, build, lint or test tooling. Markdown files are the source of truth; PDF/DOCX files in `exports/` are generated artifacts and are git-ignored (`exports/*.pdf`, `exports/*.docx`). To regenerate the combined PDF of all six domains (`exports/ccsp-study-guide.pdf`), run `python3 -I .claude/skills/export-pdf/scripts/export_pdf.py`. The script uses only the Python standard library plus headless Google Chrome, and is documented in the `export-pdf` skill.

Note: `README.md` still says "Target Exam Date: August 14, 2026"; the owner's current exam date is January 25, 2027. Confirm with the owner before changing it.

## Layout

- `domains/domain-N-<slug>/` — one folder per official CCSP domain (1–6). This is where all content lives. Each domain folder has the same three fixed files plus topic files:
  - `README.md` — domain overview, topic list, a "High-Yield Concepts" table (Concept | Priority | Exam Frequency), and related domains.
  - `high-yield-review.md` — condensed review of the domain's must-know concepts.
  - `domain-N-exam-traps.md` — numbered "Trap N:" sections showing common wrong-answer patterns.
  - One kebab-case `.md` file per topic (e.g. `shared-responsibility-model.md`).
- `high-yield/`, `quick-reference/`, `resources/`, `images/`, `exports/` — currently empty (`.gitkeep` only). They are meant for cross-domain material.

## Content conventions (from CONTRIBUTING.md and CHANGELOG.md)

When adding or editing CCSP content:

- Map every topic to a domain. Put it in that domain's folder and add it to the domain `README.md` topic list.
- Tag each topic with a priority and an exam frequency, using exactly these markers:
  - Priority: 🔴 Critical (frequently tested / personal weak area), 🟡 Important, 🟢 Review
  - Exam Frequency: ⭐⭐⭐⭐⭐ Very High … ⭐ Reference
- Update the domain's high-yield material: the `README.md` High-Yield table and/or `high-yield-review.md`. Add exam traps to `domain-N-exam-traps.md`.
- Update `CHANGELOG.md`: add entries under `## [Unreleased]`, Keep-a-Changelog style.
- The intended topic template is: definition, architecture explanation, real-world cloud examples (Azure, AWS, Google Cloud), CCSP exam tips, common exam traps, related concepts, further reading. Many existing files are shorter than this (overview, a table, "CCSP Exam Tip"). Follow the template for new content, and don't strip existing files to match.
- Topic file headers come in two styles. Match the style already used in the domain you are editing:
  - Plain: `Priority: 🟡 Important  ` / `Exam Frequency: ⭐⭐⭐⭐` (two trailing spaces for line breaks), used by older Domain 1 files.
  - Bold: `**Domain:** N - Name  ` / `**Priority:** …  ` / `**Exam Frequency:** …`, used by most other files.

## Working on this repo

- Content is exam-prep material. Keep terminology aligned with ISC2 CCSP wording (e.g. CSP, CSC, cloud broker/carrier/auditor; IaaS/PaaS/SaaS; RTO/RPO). Flag anything you believe is inaccurate rather than silently "correcting" it.
- Commits are one per domain or logical content batch, with messages like `Add Domain 5 cloud security operations notes`.
