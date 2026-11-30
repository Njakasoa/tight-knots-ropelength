# Manuscript build and visual check

The nine-page [research draft](build/main.pdf) was compiled on 30 November 2026 from [main.tex](main.tex) using Tectonic 0.17.0+20260731 on Windows. The final build used cached TeX resources. The resulting 132,719-byte PDF has SHA-256 `848fb65a51713fcc093d2312e97b9576f4b3854c57cfab08f92a709f3bd8dfa2`. The [machine-readable build record](build/latex-compile.json) records the compiler command, canonical source hash and page geometry.

From the repository root, after Tectonic has populated its standard bundle cache, run

```sh
tectonic -X compile --only-cached --untrusted --keep-logs --keep-intermediates --outdir publication/build publication/main.tex
```

The compiler completed the TeX rerun and PDF conversion with exit 0. The [retained TeX log](build/main.log) has no undefined citations or references, missing-character reports or overfull boxes. Fontconfig printed a default-configuration diagnostic during compilation. The rendered pages and extracted text contain the displayed coefficient bounds. The PDF includes clickable companion proofs and bibliographic links.

Poppler rendered all nine US-letter pages at 144 dpi. Every page has at least 140 pixels of left and right white margin. Visual checks covered the page sequence, figure, displayed inequalities, new formulas and references. The full-page renders and [contact sheet](build/visual/contact-sheet.png) accompany the manuscript.

The September compiler transcripts and pass-numbered PDFs remain historical artifacts. The [September build record](https://github.com/Njakasoa/tight-knots-ropelength/blob/13b5a3ac6a655d92bffc39d228dbac273ea207b7/publication/BUILD_STATUS.md) documents the seven-page version covering Theorems 001–003.