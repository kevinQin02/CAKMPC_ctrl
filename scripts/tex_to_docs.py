"""Generate docs/*.md and tables/*.csv from the LaTeX source of the supplement.

    python scripts/tex_to_docs.py                      # supplement only
    python scripts/tex_to_docs.py --article main.tex   # also export Tables I-IV

The supplement source tex/CA-KMPC_TSMC_supplement.tex is the single source of
the documents and tables of this repository: every table becomes one CSV file
and one Markdown table, every section one Markdown document. Prose and
equations are converted by pandoc (>= 3.0); tables, figures, and the algorithm
are converted here. Requires pandoc on the PATH.
"""

import argparse
import csv
import os
import re
import subprocess
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))

# Section -> document, and the floats placed at the end of each document.
LAYOUT = [
    ("S0_nomenclature_and_positioning.md", None, ["S1"], [], False),
    ("S-I_joint_parameters.md", "S-I", ["S2", "S6"], [], False),
    ("S-II_lifting_scheduling_calibration.md", "S-II", ["S3", "S7", "S8", "S16"], ["S1", "S2"], False),
    ("S-III_baselines_and_protocol.md", "S-III", ["S4", "S9", "S14", "S15"], ["S3"], False),
    ("S-IV_certificate.md", "S-IV", ["S5", "S12", "S19"], ["S4"], True),
    ("S-V_closed_loop_audit.md", "S-V", ["S10"], [], False),
    ("S-VI_computation_and_timing.md", "S-VI", ["S11", "S18"], ["S5"], False),
    ("S-VII_supervisor_statistics.md", "S-VII", ["S17", "S13"], [], False),
    ("S-VIII_additional_results.md", "S-VIII", ["S20", "S21", "S22"], ["S6"], False),
    ("S-IX_proofs.md", "S-IX", [], [], False),
]

MACROS = r"""
\newcommand{\Mx}[1]{\ensuremath{M_{#1}}}
\newcommand{\Rx}[1]{\ensuremath{R_{#1}}}
\newcommand{\Bx}[1]{\ensuremath{B_{#1}}}
\newcommand{\Ax}[1]{\ensuremath{A_{#1}}}
\newcommand{\cmark}{✓}
\newcommand{\tmark}{△}
\newcommand{\xmark}{×}
\newcommand{\tnote}[1]{\textsuperscript{#1}}
\newcommand{\tbd}[1]{[#1]}
\DeclareMathOperator{\sign}{sign}
\DeclareMathOperator{\co}{co}
"""

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]


# --------------------------------------------------------------------------- helpers
def strip_comments(s):
    return re.sub(r"(?<!\\)%.*", "", s)


def group(s, i):
    """Return (content, end) of the balanced {...} group starting at s[i] == '{'."""
    assert s[i] == "{", s[i:i + 30]
    depth, k = 0, i
    while True:
        c = s[k]
        if c == "\\":
            k += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:k], k + 1
        k += 1


def split_top(s, sep):
    """Split s at top-level occurrences of sep (outside braces)."""
    parts, depth, cur, k = [], 0, [], 0
    while k < len(s):
        if s[k] == "\\" and not s.startswith(sep, k):
            cur.append(s[k:k + 2])
            k += 2
            continue
        if s[k] == "{":
            depth += 1
        elif s[k] == "}":
            depth -= 1
        if depth == 0 and s.startswith(sep, k):
            parts.append("".join(cur))
            cur = []
            k += len(sep)
            continue
        cur.append(s[k])
        k += 1
    parts.append("".join(cur))
    return parts


def env_spans(s, names):
    pat = re.compile(r"\\begin\{(" + "|".join(re.escape(n) for n in names) + r")\}")
    out, pos = [], 0
    while True:
        m = pat.search(s, pos)
        if not m:
            return out
        end_tag = "\\end{" + m.group(1) + "}"
        e = s.index(end_tag, m.end())
        out.append((m.start(), e + len(end_tag), m.group(1), s[m.end():e]))
        pos = e + len(end_tag)


class Pandoc:
    """Batch LaTeX -> GFM conversion of many snippets in one pandoc call."""

    def __init__(self):
        self.items = []

    def add(self, latex):
        self.items.append(latex)
        return len(self.items) - 1

    def run(self):
        marks = [f"ZZMARK{i:05d}ZZ" for i in range(len(self.items))]
        doc = MACROS + "\n\n".join(f"{m}\n\n{t}" for m, t in zip(marks, self.items)) + "\n"
        out = subprocess.run(["pandoc", "-f", "latex", "-t", "gfm", "--wrap=none"],
                             input=doc, capture_output=True, text=True, check=True).stdout
        pieces = re.split(r"ZZMARK(\d{5})ZZ", out)
        res = [""] * len(self.items)
        for j in range(1, len(pieces), 2):
            res[int(pieces[j])] = tidy(pieces[j + 1])
        self.results = res


def tidy(md):
    md = md.strip()
    md = re.sub(r"\s*\$\$(.+?)\$\$\s*", lambda m: "\n\n$$" + m.group(1) + "$$\n\n", md, flags=re.S)
    md = md.strip()
    md = md.replace("\\[", "[").replace("\\]", "]").replace("<!-- -->", "")
    md = re.sub(r"[ \t]+\n", "\n", md)
    return md


def plain(md):
    """Markdown cell -> plain CSV text."""
    t = re.sub(r"<sup>(.*?)</sup>", r"^\1", md)
    t = t.replace("**", "").replace("<br>", " ")
    t = re.sub(r"(?<![\\$])\*(.+?)\*", r"\1", t)
    t = t.replace("\u2009", " ").replace("\u202f", " ").replace("\u00a0", " ")
    return re.sub(r"\s+", " ", t).strip()


def md_cell(md):
    """Escape the pipes of a cell for a GFM table (math: \\vert, \\Vert)."""
    md = md.replace("\n", " ")
    out, inmath, k = [], False, 0
    while k < len(md):
        ch = md[k]
        if ch == "\\" and k + 1 < len(md):
            pair = md[k:k + 2]
            out.append(r"\Vert " if (inmath and pair == "\\|") else pair)
            k += 2
            continue
        if ch == "$":
            inmath = not inmath
        out.append((r"\vert " if inmath else r"\|") if ch == "|" else ch)
        k += 1
    return "".join(out).strip()


UNITS = {r"\um": r"\mu\mathrm{m}", r"\us": r"\mu\mathrm{s}", r"\degreeCelsius": r"^{\circ}\mathrm{C}"}


def units_in_math(s):
    """Expand siunitx commands inside $...$, which pandoc leaves untouched."""
    def unit(u):
        for k, v in UNITS.items():
            u = u.replace(k, v)
        return u
    parts = re.split(r"(?<!\\)\$", s)
    for i in range(1, len(parts), 2):
        parts[i] = re.sub(r"\\qty\{([^}]*)\}\{([^}]*)\}", lambda m: m.group(1) + r"\," + unit(m.group(2)), parts[i])
        parts[i] = re.sub(r"\\unit\{([^}]*)\}", lambda m: unit(m.group(1)), parts[i])
    return "$".join(parts)


# --------------------------------------------------------------------------- tables
def parse_tabular(body):
    """Rows of a tabular body: list of (kind, cells); kind in {'row', 'span'}."""
    m = re.search(r"\\begin\{tabular\*?\}", body)
    k = m.end()
    if body[m.start():m.end()].endswith("*}"):
        _, k = group(body, k)                     # width of tabular*
    spec, k = group(body, k)
    e = body.index("\\end{tabular", k)
    inner = body[k:e]
    inner = re.sub(r"\\hline", "", inner)
    rows = []
    for raw in split_top(inner, "\\\\"):
        raw = raw.strip()
        if not raw:
            continue
        cells = []
        for c in split_top(raw, "&"):
            c = c.strip()
            mm = re.match(r"\\multicolumn\{(\d+)\}", c)
            if mm:
                n = int(mm.group(1))
                _, j = group(c, c.index("{", mm.end()))       # column spec
                content, _ = group(c, j)
                cells.append(("multi", n, content.strip()))
                continue
            mm = re.match(r"\\multirow\{\d+\}\{[^}]*\}", c)
            if mm:
                content, _ = group(c, mm.end())
                c = content.strip()
            cells.append(("cell", 1, c))
        rows.append(cells)
    return rows


def expand(c):
    c = re.sub(r"\\makecell\{", r"\\mkc{", c)
    while "\\mkc{" in c:
        i = c.index("\\mkc{")
        content, e = group(c, i + 4)
        c = c[:i] + content.replace("\\\\", " ") + c[e:]
    return c


class Table:
    def __init__(self, num, caption, label, rows, notes):
        self.num, self.caption, self.label, self.rows, self.notes = num, caption, label, rows, notes


def extract_table(num, env_body, pd):
    cap, _ = group(env_body, env_body.index("\\caption{") + 8)
    lab = re.search(r"\\label\{([^}]*)\}", env_body)
    rows = parse_tabular(env_body)
    notes = []
    tn = re.search(r"\\begin\{tablenotes\}(.*?)\\end\{tablenotes\}", env_body, re.S)
    if tn:
        txt = tn.group(1).replace("\\footnotesize", "")
        for it in re.split(r"\\item", txt)[1:]:
            mm = re.match(r"\[([^\]]*)\]", it.strip())
            tag = None
            if mm:
                tag = mm.group(1)
                it = it.strip()[mm.end():]
            notes.append((tag, pd.add(it.strip())))
    ids = []
    for r in rows:
        ids.append([(kind, n, pd.add(expand(c)) if c else None) for kind, n, c in r])
    return Table(num, pd.add(cap), lab.group(1) if lab else None, ids, notes)


def render_table(t, pd, ncol_hint=None):
    R = pd.results
    rows = []
    for r in t.rows:
        width = sum(n for _, n, _ in r)
        cells = []
        for kind, n, i in r:
            txt = R[i] if i is not None else ""
            cells.append(txt)
            cells.extend([""] * (n - 1))
        rows.append((len(r) == 1 and r[0][0] == "multi" and r[0][1] > 1, cells))
    ncol = max(len(c) for _, c in rows)
    rows = [(span, c + [""] * (ncol - len(c))) for span, c in rows]
    # fill down empty first cells (multirow)
    last = ""
    for span, c in rows[1:]:
        if not span:
            if c[0] == "" and any(c[1:]):
                c[0] = last
            last = c[0]
    header = rows[0][1]
    body = rows[1:]
    md = ["| " + " | ".join(md_cell(h) for h in header) + " |",
          "|" + "|".join(["---"] * ncol) + "|"]
    for span, c in body:
        if span:
            md.append("| " + " | ".join(["*" + md_cell(c[0]) + "*"] + [""] * (ncol - 1)) + " |")
        else:
            md.append("| " + " | ".join(md_cell(x) for x in c) + " |")
    csv_rows = [[plain(h) for h in header]] + [[plain(x) for x in c] for _, c in body]
    notes = []
    for tag, i in t.notes:
        tag_txt = {"\\dag": "†"}.get(tag, tag) if tag else None
        n = R[i]
        notes.append((f"{tag_txt} " if tag_txt else "") + n.replace("\n", " "))
    return md, csv_rows, notes


# --------------------------------------------------------------------------- main
def convert(tex_path, article=None):
    src = strip_comments(open(tex_path, encoding="utf8").read())
    body = src[src.index("\\begin{document}") + 16:src.index("\\end{document}")]

    # numbering in document order
    labels, counters = {}, {"section": 0, "table": 0, "figure": 0, "algorithm": 0}
    tokens = re.finditer(r"\\setcounter\{table\}\{(\d+)\}|\\section\{|\\begin\{(table\*?|figure\*?|algorithm)\}|\\label\{([^}]*)\}", body)
    current = None
    for m in tokens:
        if m.group(1) is not None:
            counters["table"] = int(m.group(1))
        elif m.group(0).startswith("\\section{"):
            counters["section"] += 1
            current = "S-" + ROMAN[counters["section"] - 1]
        elif m.group(2):
            kind = m.group(2).rstrip("*")
            counters[kind] += 1
            current = f"S{counters[kind]}"
        elif m.group(3):
            labels[m.group(3)] = current
    body = re.sub(r"\\ref\{([^}]*)\}", lambda m: labels[m.group(1)], body)
    body = units_in_math(body)

    pd = Pandoc()
    tables, figures, algs = {}, {}, {}
    spans = env_spans(body, ["table", "table*", "figure", "figure*", "algorithm"])
    tcount = fcount = 0
    tnum = 0
    cleaned, pos = [], 0
    # recompute table numbers from setcounter values in order
    for st, en, kind, inner in spans:
        pre = body[pos:st]
        sc = re.findall(r"\\setcounter\{table\}\{(\d+)\}", pre)
        if sc:
            tnum = int(sc[-1])
        cleaned.append(pre)
        pos = en
        if kind.startswith("table"):
            tnum += 1
            tables[f"S{tnum}"] = extract_table(tnum, inner, pd)
        elif kind.startswith("figure"):
            fcount += 1
            cap, _ = group(inner, inner.index("\\caption{") + 8)
            f = re.search(r"\\includegraphics(\[[^\]]*\])?\{([^}]*)\}", inner).group(2)
            figures[f"S{fcount}"] = (pd.add(cap), os.path.splitext(os.path.basename(f))[0])
        else:
            cap, _ = group(inner, inner.index("\\caption{") + 8)
            states = [s.strip() for s in re.findall(r"\\State\s+(.*)", inner)]
            algs["S1"] = (pd.add(cap), [pd.add(s) for s in states])
    cleaned.append(body[pos:])
    body = "".join(cleaned)
    body = re.sub(r"\\setcounter\{[^}]*\}\{\d+\}", "", body)

    # nomenclature
    nom_start = body.index("\\section*{Nomenclature}")
    first_sec = body.index("\\section{")
    nom = body[nom_start:first_sec]
    nom_rows = parse_tabular(nom)
    nom_ids = [[pd.add(expand(c)) for _, _, c in r] for r in nom_rows]
    intro = body[body.index("\\maketitle") + 10:nom_start]

    # sections
    secs = []
    for m in re.finditer(r"\\section\{", body):
        title, e = group(body, m.end() - 1)
        lab = re.match(r"\s*\\label\{[^}]*\}", body[e:])
        if lab:
            e += lab.end()
        secs.append((title, e, m.start()))
    sec_text = {}
    for j, (title, e, s0) in enumerate(secs):
        end = secs[j + 1][2] if j + 1 < len(secs) else len(body)
        sec_text["S-" + ROMAN[j]] = (pd.add(title), pd.add(body[e:end]))
    intro_id = pd.add(intro)

    # article tables (optional)
    art = {}
    if article:
        a = strip_comments(open(article, encoding="utf8").read())
        a = a[a.index("\\begin{document}"):]
        a = a.replace("\\eqref{eq:adm}", "(20)")          # equation numbers of the article
        n = 0
        for st, en, kind, inner in env_spans(a, ["table", "table*"]):
            n += 1
            art[ROMAN[n - 1]] = extract_table(n, inner, pd)

    pd.run()
    R = pd.results

    os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "tables"), exist_ok=True)

    def table_block(key, t):
        md, rows, notes = render_table(t, pd)
        with open(os.path.join(ROOT, "tables", f"tableS{int(key[1:]):02d}.csv" if key.startswith("S") else f"article_table{key}.csv"),
                  "w", newline="", encoding="utf8") as fh:
            csv.writer(fh).writerows(rows)
        name = f"Table {key}" if key.startswith("S") else f"Table {key} of the article"
        out = [f"**{name}. {R[t.caption]}**", ""] + md
        if notes:
            out += [""] + [f"*{n}*" if not n.startswith("*") else n for n in notes]
        return "\n".join(out)

    index = []
    for fname, sec, tabs, figs, with_alg in LAYOUT:
        parts = []
        if sec is None:
            parts.append("# Nomenclature and Positioning\n")
            parts.append(R[intro_id] + "\n")
            parts.append("## Nomenclature\n")
            parts.append("| Symbol | Meaning |\n|---|---|")
            for r in nom_ids:
                parts.append("| " + " | ".join(md_cell(R[i]) for i in r) + " |")
            parts.append("")
            index.append((fname, "Nomenclature and positioning", tabs, figs))
        else:
            t_id, b_id = sec_text[sec]
            title = R[t_id]
            parts.append(f"# {sec}. {title}\n")
            parts.append(R[b_id] + "\n")
            index.append((fname, f"{sec}. {title}", tabs, figs))
        if with_alg:
            cap, states = algs["S1"]
            parts.append(f"**Algorithm S1. {R[cap]}**\n")
            parts += [f"{i}. {R[s]}" for i, s in enumerate(states, 1)]
            parts.append("")
        for k in tabs:
            parts.append(table_block(k, tables[k]) + "\n")
        for k in figs:
            cap, stem = figures[k]
            parts.append(f"![Fig. {k}](../figures/{stem}.png)\n")
            parts.append(f"**Fig. {k}.** {R[cap]}\n")
        with open(os.path.join(ROOT, "docs", fname), "w", encoding="utf8") as fh:
            fh.write("\n".join(parts).rstrip() + "\n")
    for key, t in art.items():
        table_block(key, t)

    placed = {k for _, _, tabs, _, _ in LAYOUT for k in tabs}
    missing = sorted(set(tables) - placed, key=lambda x: int(x[1:]))
    if missing:
        sys.exit(f"tables not placed in any document: {missing}")
    cap_path = os.path.join(ROOT, "tables", "captions.csv")
    kept = []                                   # article rows survive a run without --article
    if not art and os.path.exists(cap_path):
        with open(cap_path, newline="", encoding="utf8") as fh:
            kept = [r for r in csv.reader(fh) if r and r[0].endswith("(article)")]
    with open(cap_path, "w", newline="", encoding="utf8") as fh:
        w = csv.writer(fh)
        w.writerow(["table", "file", "caption", "notes"])
        nt = lambda t: " ".join(plain(n) for n in render_table(t, pd)[2])
        for k in sorted(tables, key=lambda x: int(x[1:])):
            w.writerow([f"Table {k}", f"tableS{int(k[1:]):02d}.csv", plain(R[tables[k].caption]), nt(tables[k])])
        for k, t in art.items():
            w.writerow([f"Table {k} (article)", f"article_table{k}.csv", plain(R[t.caption]), nt(t)])
        w.writerows(kept)
    figs_out = {k: (plain(R[c]), stem) for k, (c, stem) in figures.items()}
    return index, figs_out, labels


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--tex", default=os.path.join(ROOT, "tex", "CA-KMPC_TSMC_supplement.tex"))
    ap.add_argument("--article", default=None)
    a = ap.parse_args()
    index, figs, _ = convert(a.tex, a.article)
    for fname, title, tabs, fg in index:
        print(f"docs/{fname}: {title}; tables {', '.join(tabs) or '-'}; figures {', '.join(fg) or '-'}")
    for k, (cap, stem) in figs.items():
        print(f"Fig. {k}: figures/{stem}")
