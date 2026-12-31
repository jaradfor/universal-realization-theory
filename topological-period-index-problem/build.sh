#!/bin/sh
set -eu
cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=1798588800 FORCE_SOURCE_DATE=1 TZ=UTC
name=Sharp-Topological-Period-Index
texpass() {
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error "$name.tex" > pass.log || { tail -40 pass.log; exit 1; }
}
texpass
if command -v bibtex >/dev/null; then
    bibtex "$name"
elif command -v bibtex.original >/dev/null; then
    bibtex.original "$name"
elif [ ! -s "$name.bbl" ]; then
    echo "Install BibTeX or provide the included bibliography." >&2
    exit 1
fi
texpass
texpass
texpass
if grep -E 'Warning|Overfull|Missing character|^!' "$name.log"; then exit 1; fi
grep 'Output written' "$name.log"

