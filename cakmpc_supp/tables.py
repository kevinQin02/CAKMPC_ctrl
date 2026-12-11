"""Read access to tables/*.csv, which scripts/tex_to_docs.py exports from the
LaTeX source of the supplement (Tables S1-S22) and of the article (Tables I-IV).
"""

import csv
import os
import re

TABLE_DIR = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "tables"))


def path(key):
    """'S5' -> tables/tableS05.csv, 'II' -> tables/article_tableII.csv."""
    if key.startswith("S"):
        return os.path.join(TABLE_DIR, f"tableS{int(key[1:]):02d}.csv")
    return os.path.join(TABLE_DIR, f"article_table{key}.csv")


def rows(key):
    with open(path(key), newline="", encoding="utf8") as fh:
        return list(csv.reader(fh))


def _norm(text):
    text = text.replace(" ", " ").replace(" ", " ").replace(" ", " ")
    return re.sub(r"\s+", " ", text)


def notes(key):
    """Notes printed under the table (tables/captions.csv)."""
    with open(os.path.join(TABLE_DIR, "captions.csv"), newline="", encoding="utf8") as fh:
        for r in csv.DictReader(fh):
            if os.path.join(TABLE_DIR, r["file"]) == path(key):
                return r["notes"]
    return ""


def text(key):
    """All cells and the notes of a table."""
    return _norm(" | ".join(" | ".join(r) for r in rows(key)) + " | " + notes(key))


def contains(key, fragment):
    """True if the fragment occurs in some cell of the table (whitespace-normalized)."""
    return _norm(fragment) in text(key)


def row(key, first_cell_startswith):
    """First row whose first cell starts with the given text."""
    for r in rows(key):
        if r and _norm(r[0]).startswith(_norm(first_cell_startswith)):
            return r
    raise KeyError(f"{first_cell_startswith!r} not in table {key}")


def numbers(cell):
    """All numbers of a cell, e.g. '204 / 227 / 235 us' -> [204.0, 227.0, 235.0]."""
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", _norm(cell))]
