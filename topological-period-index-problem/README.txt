Sharp Topological Period–Index Bounds in Every Dimension
Jarad Forristal

The main file is Sharp-Topological-Period-Index.tex. Keep all files
in a single directory. Use a current pdfLaTeX with amsart, amssymb,
geometry and hyperref. A standard TeX Live installation with BibTeX
and amsplain.bst suffices. No external data or graphics are needed.

On a system with a POSIX shell, run

    sh build.sh

Alternatively run pdfLaTeX on the main file, BibTeX on the job name
without its extension, and pdfLaTeX three more times. The compiled
bibliography is included, so BibTeX may be skipped if the bibliography
and citations are unchanged. The build script uses a fixed clock for
repeatable builds with the same TeX distribution.

The main file contains the statements and introduction. The other
sources contain the cone argument (cone.tex), the universal filtration
(ranks.tex), the eight-dimensional comparison (comparison.tex), the
cell bound (cells.tex), the homology calculation (bar.tex), and the
related-work note (disclosure.tex).
