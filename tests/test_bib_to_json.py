"""Unit tests for the author-name normalizer (AMEND-4)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import bib_to_json as b  # noqa: E402


def test_norm_key_ignores_middle_names_and_order():
    # middle initial, plain, and "Last, First" all collapse to first+last
    assert b.norm_key("Makrand A. Khanwale") == "makrand khanwale"
    assert b.norm_key("Makrand Khanwale") == "makrand khanwale"
    assert b.norm_key("Khanwale, Makrand") == "makrand khanwale"


def test_norm_key_keeps_initial_forms_distinct():
    # an initial-only first name is a different key (avoids homonym over-matching)
    assert b.norm_key("B. Ganapathysubramanian") == "b ganapathysubramanian"


def test_norm_key_strips_accents_and_punctuation():
    assert b.norm_key("José Peña") == "jose pena"


def test_status_published_doi_outranks_arxiv_pointer():
    assert b.classify_status({"doi": "10.1016/j.cma.2026.118931", "eprint": "2512.04434"}) == "published"


def test_status_preprints_stay_preprints():
    assert b.classify_status({"doi": "10.48550/arxiv.2612.13988", "eprint": "2612.13988"}) == "preprint"
    assert b.classify_status({"doi": "10.26434/chemrxiv.10001690/v1"}) == "preprint"
    assert b.classify_status({"doi": "10.1002/essoar.10508841.1"}) == "preprint"
    assert b.classify_status({"eprint": "2607.05421"}) == "preprint"
    assert b.classify_status({}) == "other"
