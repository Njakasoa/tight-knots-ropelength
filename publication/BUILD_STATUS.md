# Manuscript build and visual check

The current twelve-page [research draft](build/main.pdf) was compiled on 30 November 2026 from [main.tex](main.tex) using Tectonic 0.17.0+20260731 on Windows. The build used cached TeX resources and exited with code 0. The resulting 155,401-byte PDF has SHA-256 `87551ac0d9f261d3eb64f7443441de8e2d16ef12b86e37e7d309f29ebf9d7abb`. The [machine-readable build record](build/latex-compile.json) records the compiler command, canonical source hash, page geometry and raster ink rectangles.

From the repository root, after Tectonic has populated its standard bundle cache, run

```sh
tectonic -X compile --only-cached --untrusted --keep-logs --keep-intermediates --outdir publication/build publication/main.tex
```

The compiler completed the TeX rerun and PDF conversion with exit 0. The [current TeX log](build/main.log) has no undefined citations or references, missing-character reports, overfull boxes or underfull boxes; it contains only the expected fontconfig diagnostic. The PDF includes clickable companion proofs and bibliographic links. The rendered pages and extracted text contain the current coefficient bounds, the nonuniform schedule correction, the Theorems 008–011 scope statements and the instrumented endpoint-path and uniform-tube audit.

Poppler rendered all twelve current US-letter pages at 144 dpi. Every page has at least 140 pixels of left and right white margin. Visual checks covered the title and abstract, the revised endpoint paragraph on pages 7--8, displayed inequalities, figure and theorem pages, the nonuniform/equal-count section, and the references; no clipping, margin loss or broken page sequence was observed. The full-page renders and [contact sheet](build/visual/contact-sheet.png) accompany this current manuscript.

The September compiler transcripts and pass-numbered PDFs remain historical artifacts. The [September build record](https://github.com/Njakasoa/tight-knots-ropelength/blob/13b5a3ac6a655d92bffc39d228dbac273ea207b7/publication/BUILD_STATUS.md) documents the seven-page version covering Theorems 001–003.
