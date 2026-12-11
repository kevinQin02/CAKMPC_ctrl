#!/usr/bin/env bash
# Build the supplementary PDF from tex/ and figures/, and refresh the PNG
# previews of the figures that docs/ displays.
#   requires: pdflatex with IEEEtran, pdftoppm (poppler), python3, pandoc
set -euo pipefail
cd "$(dirname "$0")/.."

FIGS=(TSMCfigs1 TSMCfigs2 TSMCfigs0 TSMCfigs3 TSMCfigs4 TSMCfig06)   # Figs. S1-S6
missing=0
for f in "${FIGS[@]}"; do
  if [[ ! -f "figures/$f.pdf" ]]; then echo "missing figures/$f.pdf"; missing=1; fi
done
[[ $missing -eq 0 ]] || { echo "add the missing figure files, then rerun"; exit 1; }

# previews for docs/
for f in "${FIGS[@]}"; do
  pdftoppm -r 200 -png -singlefile "figures/$f.pdf" "figures/$f"
done

# documents and tables from the LaTeX source
python3 scripts/tex_to_docs.py

# PDF
mkdir -p build
cp tex/CA-KMPC_TSMC_supplement.tex build/
for f in "${FIGS[@]}"; do cp "figures/$f.pdf" build/; done
(cd build && pdflatex -interaction=nonstopmode CA-KMPC_TSMC_supplement.tex >/dev/null && \
             pdflatex -interaction=nonstopmode CA-KMPC_TSMC_supplement.tex >/dev/null)
if grep -q -E "multiply defined|undefined references" build/CA-KMPC_TSMC_supplement.log; then
  echo "LaTeX reports undefined or multiply defined references"; exit 1
fi
cp build/CA-KMPC_TSMC_supplement.pdf CA-KMPC_supplementary.pdf
echo "wrote CA-KMPC_supplementary.pdf"
