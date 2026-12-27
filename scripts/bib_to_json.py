#!/usr/bin/env python3
"""Emit assets/json/papers.json from the bibliography (PLAN.md Section 6.4).

papers.json is the substrate for the publications filter UI and for cross-queries
on product, person, and theme pages. Run as a build step and via `make json`.
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPERS_BIB = ROOT / "_bibliography" / "papers.bib"
AUTHORS_YML = ROOT / "_data" / "authors.yml"
OUT = ROOT / "assets" / "json" / "papers.json"


def _fold(tok):
    nfkd = unicodedata.normalize("NFKD", tok or "")
    stripped = "".join(c for c in nfkd if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", stripped.lower())


def norm_key(name):
    """Normalize an author name to 'firstname lastname' (ascii, no middle names/
    initials, order-insensitive). Matches 'Makrand A. Khanwale' to 'Makrand
    Khanwale' and handles 'Last, First'."""
    name = (name or "").strip()
    if "," in name:  # "Last, First"
        last, first = name.split(",", 1)
        toks = (first + " " + last).split()
    else:
        toks = name.split()
    toks = [t for t in (_fold(x) for x in toks) if t]
    if len(toks) >= 2:
        return toks[0] + " " + toks[-1]
    return " ".join(toks)


def load_author_map():
    """Return {norm_key: (canonical, person_slug_or_None)}, keyed on first+last."""
    import yaml
    mapping = {}
    if AUTHORS_YML.exists():
        for row in yaml.safe_load(AUTHORS_YML.read_text()) or []:
            canonical = row.get("canonical", "")
            person = row.get("person")
            for variant in [canonical, *row.get("variants", [])]:
                key = norm_key(variant)
                if key:
                    mapping[key] = (canonical, person)
    return mapping


def split_authors(field):
    return [a.strip() for a in re.split(r"\s+and\s+", field or "") if a.strip()]


def canonicalize(authors, author_map):
    canon, members = [], []
    for name in authors:
        canonical, person = author_map.get(norm_key(name), (name, None))
        canon.append(canonical)
        if person:
            members.append(person)
    return canon, members


def split_themes(field):
    return [t.strip() for t in re.split(r"[,\s]+", field or "") if t.strip()]


# Non-arXiv preprint-server DOI prefixes (mirrors scripts/flag_unverified.py).
PREPRINT_DOI = {"10.1101", "10.21203", "10.2139", "10.22541", "10.26434",
                "10.31219", "10.31234", "10.36227", "10.20944"}


def classify_status(entry):
    """published | preprint | other, for the publications status facet.

    A journal or conference DOI means published, even when the entry also
    carries an arXiv `eprint` pointer. An `eprint` alone means preprint.
    """
    doi = (entry.get("doi") or "").lower()
    if "preprint" in (entry.get("note") or "").lower():
        return "preprint"
    if doi:
        is_preprint_doi = (doi.split("/")[0] in PREPRINT_DOI
                           or doi.startswith(("10.48550/arxiv", "10.1002/essoar")))
        return "preprint" if is_preprint_doi else "published"
    return "preprint" if entry.get("eprint") else "other"


def build():
    import bibtexparser
    author_map = load_author_map()
    with open(PAPERS_BIB) as fh:
        db = bibtexparser.load(fh)

    papers = []
    for e in db.entries:
        authors = split_authors(e.get("author", ""))
        canon, members = canonicalize(authors, author_map)
        papers.append({
            "bibkey": e.get("ID", ""),
            "title": e.get("title", "").strip("{} "),
            "authors": canon,
            "members": sorted(set(members)),
            "year": int(e["year"]) if e.get("year", "").isdigit() else None,
            "venue": e.get("journal") or e.get("booktitle") or "",
            "doi": e.get("doi", ""),
            "url": e.get("url", ""),
            "themes": split_themes(e.get("themes", "")),
            "summary": e.get("summary", "").strip(),
            "selected": e.get("selected", "").strip().lower() == "true",
            "preview": e.get("preview", "").strip(),
            "status": classify_status(e),
        })
    papers.sort(key=lambda p: (-(p["year"] or 0), p["bibkey"]))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(papers, indent=2, ensure_ascii=False) + "\n")

    # Theme counts for the homepage research grid (only enriched papers count).
    counts = {}
    for p in papers:
        for t in p["themes"]:
            counts[t] = counts.get(t, 0) + 1
    tc = ROOT / "_data" / "theme_counts.yml"
    tc.write_text("".join(f"{k}: {v}\n" for k, v in sorted(counts.items())))
    print(f"wrote {OUT.relative_to(ROOT)} with {len(papers)} entries; "
          f"theme_counts for {len(counts)} themes")


if __name__ == "__main__":
    build()
