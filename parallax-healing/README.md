# The healing of memory

Parallax 2 · 15 December 2026 · Working paper following the private v0.1.0 snapshot

[Watch the half-minute film](Healing.mp4) and [read the illustrated paper](output/pdf/Healing.pdf). Pages 1-4 explain the proposal and what survives a blackout. The recovery argument is on pages 5-9. Pages 10-15 study the exceptional times of a different repair rule.

The film uses a sampled first-level graph. Its label for the infinite system follows the analytical prediction. The geometry and possible meeting sites are retained throughout. The paper distinguishes this from reconstructing an erased message out of unmarked topological dust.

## Reproduce

Use Python with assertions enabled. Run `python healing.py` with NumPy, SciPy and NetworkX for the main finite checks. [results.txt](results.txt) records the study environment and the verification run.

The following optional commands rebuild the figures and reading copy. The three drawing scripts use Windows fonts. Install the corresponding libraries listed on page 16 and put Poppler's pdftoppm on PATH.

    python film.py --movie
    python plates.py
    python paper.py

To check the spatial inputs from the earlier work, run these scripts in this directory.

    python reference/verify.py
    python reference/cuts.py
    python reference/threshold.py
    python reference/forgery.py
    python reference/audit.py
    python reference/capacity.py

These commands can regenerate certificates and output files. The earlier [Memory Prism](reference/Memory-Prism.pdf) and [damage](reference/Boundary.pdf) papers describe the spatial hypotheses. The original collection, including all earlier illustrations and text sources, is preserved separately at v0.1.0. This folder is a new research draft and has no assigned DOI.

## Included data

- [Level counts](levels.csv) contain exact single-join cut counts and logarithms of selected expected loss counts. Use a big-integer reader for the long count columns.
- [Transient probabilities](transient.csv) and [stationary outages](outages.csv) cover the independent channel models.
- [The recorded trajectory](trace.csv) holds all channel flips, in time order, with zero-based indices. The simulation starts with everything off.
- [The paper source](Healing.md) contains links to scripts and data. The proofs involving infinite limits need independent mathematical review.
