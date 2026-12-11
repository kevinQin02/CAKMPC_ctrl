"""Computational content of the CA-KMPC supplementary material.

The tables of the supplement (S1-S22) and of the article (I-IV) are exported
from their LaTeX sources to ``tables/*.csv`` by ``scripts/tex_to_docs.py``;
this package reads them and provides the routines behind the reported numbers.

Modules
-------
conformal   Split-conformal quantile (Lemma 1), block calibration of the residual
            set (Lemma 2), composite score (18)-(19) and Lemma 4, union bound of
            Lemma 2-ii), Clopper-Pearson intervals, Holm correction.
bounds      Closed-form relations of Lemma 2-ii), Theorems 1 and 2, and Section S-II.
tables      Read access to the exported tables.
"""

__all__ = ["conformal", "bounds", "tables"]
