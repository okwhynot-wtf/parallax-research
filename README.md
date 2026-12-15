# Parallax

**Spatial fractals, topological memory and random damage**  
Private research archive · Working studies after v0.1.0 · 15 December 2026

Can two spatial fractals cast identical shadows in three directions, have identical diffraction intensities, and still differ in how their parts connect? The Parallax studies start with this question. The later papers ask how a connected piece can encode a construction word, and how much of that information survives damage.

![Two components of Memory Prism viewed away from a coordinate axis](parallax-memory/Two-components.png)

## Start here

1. [Watch the Memory Prism film](parallax-memory/Memory-Prism.mp4) or compare the [matching axial views](parallax-memory/Equal-shadows.png).
2. [Memory Prism](parallax-memory/output/pdf/Memory-Prism.pdf) proposes a way to recover an infinite word from the abstract topology of an open patch in a coded family. The [editable paper](parallax-memory/Memory-Prism.md) links to the calculations.
3. [The boundary of memory](parallax-boundary/output/pdf/Boundary.pdf) studies independent failures at the points where cells join. The [editable paper](parallax-boundary/Boundary.md) explains why counting junctions alone can give false positives.
4. [The healing of memory](parallax-healing/README.md) studies independent channels that restore broken joins. [Watch the film](parallax-healing/Healing.mp4).
5. [Neighbours and the cost of repair](parallax-cooperation/README.md) studies cooperative repair at fixed resources per join. [Watch an exchange](parallax-cooperation/Cooperation.mp4) or see [the four-neighbour rule](parallax-cooperation/Triangle.png).
6. [Asking for one bit](parallax-query/README.md) demonstrates a read-only query from any site of the intact four-neighbour exchange graph. The reader can return an undetermined answer on a limited budget.

The papers are working drafts. The programs verify finite calculations. The arguments about infinite spaces and historical priority require separate review. The work was developed with AI assistance, including mathematical exploration, drafting, programming and visualisation.

## Earlier studies

| Study | Question |
| --- | --- |
| [Thread and Dust](parallax/README.md) | How different can matched projections and diffraction be in topology? |
| [II · The diagonal](parallax-inverse/The-Diagonal.md) | Which positive mass distributions have the diffraction of Thread? |
| [III · The infinite point](parallax-iii/The-Infinite-Point.md) | Which shapes can be recovered under magnification? |
| [IV · Every point](parallax-iv/Every-Point.md) | Can each point determine its entire linked component? |
| [Compact review](parallax-review/Review.md) | What carries over to the smaller masks? |
| [Junction types](parallax-types/Research.md) | Which groups of junctions survive stretching? |
| [Component addresses](parallax-links/Memory.md) | What does the surrounding space remember? |
| [Isolated components](parallax-alone/Alone.md) | What can be forgotten when a component is studied alone? |

The historical “II” paper is the diagonal study. The later “Parallax 2” series begins with Memory Prism. The study folders preserve the companion files, including local reference copies.

## Reproduce the main checks

Use Python with NumPy, SciPy and NetworkX and keep assertions enabled. See the [cooperation run log](parallax-cooperation/results.txt) for tested versions. Some commands below rewrite certificates and data in their own study directories. Run the archive check before regenerating outputs.

```sh
cd parallax-memory
python verify.py
python audit.py
python capacity.py

cd ../parallax-boundary
python verify.py
python cuts.py
python threshold.py
python forgery.py

cd ../parallax-healing
python healing.py

cd ../parallax-cooperation
python cooperation.py
python incidence.py
python four.py
python closed.py
python experiment.py

cd ../parallax-query
python demonstrate.py --check
```

The [Memory Prism notes](parallax-memory/Read-me.txt) and [damage study notes](parallax-boundary/Read-me.txt) cover optional rendering and paper builds. The earlier standalone HTML files open locally. Some optional media and browser tests use additional dependencies.

## Archive and citation

The Git tag `v0.1.0` preserves the original snapshot through The boundary of memory. Cite later working studies by commit until a new release is made. [CITATION.cff](CITATION.cff) supplies provisional citation metadata. [SHA256SUMS](SHA256SUMS) records the 226 research files with paths relative to the repository root. Run `python check_archive.py` at the root to verify them before regenerating outputs.

This is a private snapshot with no assigned DOI. Before a deposit, confirm the creator list, attribution for contributed material, access conditions and licensing. No licence for redistribution has been selected here. A versioned ZIP can be deposited separately using [Zenodo's upload form](https://help.zenodo.org/docs/deposit/create-new-upload/). Keep the tag as the record of this version.
