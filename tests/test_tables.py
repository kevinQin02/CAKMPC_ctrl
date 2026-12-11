"""Completeness of the exported tables and documents."""

import csv
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from cakmpc_supp import tables as TB  # noqa: E402

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))


def test_all_supplementary_and_article_tables_exported():
    for k in range(1, 23):
        assert os.path.exists(TB.path(f"S{k}")), k
        assert len(TB.rows(f"S{k}")) >= 2, k
    for k in ("I", "II", "III", "IV"):
        assert os.path.exists(TB.path(k)), k


def test_captions_list_every_table_once():
    with open(os.path.join(ROOT, "tables", "captions.csv"), newline="", encoding="utf8") as fh:
        files = [r["file"] for r in csv.DictReader(fh)]
    assert len(files) == len(set(files)) == 26


def test_every_table_appears_in_exactly_one_document():
    docs = os.path.join(ROOT, "docs")
    seen = {}
    for name in os.listdir(docs):
        text = open(os.path.join(docs, name), encoding="utf8").read()
        for k in re.findall(r"^\*\*Table (S\d+)\.", text, flags=re.M):
            seen.setdefault(k, []).append(name)
    assert sorted(seen, key=lambda s: int(s[1:])) == [f"S{k}" for k in range(1, 23)]
    assert all(len(v) == 1 for v in seen.values())


def test_no_latex_left_in_the_documents():
    docs = os.path.join(ROOT, "docs")
    for name in os.listdir(docs):
        text = open(os.path.join(docs, name), encoding="utf8").read()
        for macro in (r"\qty", r"\unit{", r"\Rx", r"\Bx", r"\ref{", r"\textit", r"\begin{tab"):
            assert macro not in text, (name, macro)
