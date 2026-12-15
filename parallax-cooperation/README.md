# Parallax 2 · Neighbours and the cost of repair

Research draft for Matt Scherf · 15 December 2026

## Where to start

* [The paper](output/pdf/Cooperation.pdf) has 18 pages. Pages 2, 16 and 17 give a quick route through the example, the triangle rule and the two thresholds. [The Markdown source](Cooperation.md) has working links to the files in this directory.
* [Watch the 30-second film](Cooperation.mp4). The first 12 seconds show one deliberately selected exchange. The remaining 18 seconds follow the first 70 time units of a separate seeded run on the full interaction graph. Only first-level connectivity is displayed.
* [Compare the two configurations](Swap.png) or [see how the triangle works](Triangle.png).
* [Read the verification log](results.txt). The computations check the finite constructions, numerical examples and replays. The infinite conclusions depend on the arguments in the paper and the preceding topology drafts. They await independent review.

## The two experiments

| | Four neighbours | Up to seven neighbours |
| --- | ---: | ---: |
| Paper | Section 12 | Sections 2–11 |
| First two levels used | Root exchange component | Entire system |
| Sites | 95,274 | 489,879 |
| Coarser vs finer | Local triangle | Relative distance or known geometry |
| Bias a | 127 | 137.6 |
| Gap load z | 1/24 | 1/24 |
| Gaps | 58 | 181 |
| Accepted swaps | 16,651 | 15,001 |
| Duration in model time | 1,000 | 500 |
| Initial state | [Shuffled site IDs](four-initial.txt) | [Ordered site IDs](initial.txt) |
| Events | [Four-neighbour run](four-exchanges.csv) | [Full run](exchanges.csv) |

Each log row gives a time, the old gap site that becomes active and the new gap site. The four-neighbour log also gives the acceptance probability for the selected proposal. The two experiments have separate numbering systems. Source code fixes the seeds. For the triangle test the finer links at the outer boundary are visible and inactive, preserving the local degrees.

The proposed all-time result uses the **basic** Memory Prism code, an intact network of possible exchanges and a prepared distribution of working and missing joins. The network is separate from the damaged space given to the reader. The rule conserves the number of gaps in a finite system. It cannot restart an entirely inactive system. A uniform independent rate of forced loss at each site overwhelms this kind of bounded recovery.

## Reproduce the calculations

Use a copy of the extracted directory. Commands regenerate the data files. Run with Python assertions enabled. The finite calculations need NumPy, NetworkX and SciPy. Tested versions are listed in [results.txt](results.txt).

```powershell
python cooperation.py
python incidence.py
python four.py
python closed.py
python experiment.py
```

The first program checks the full graph and writes [the level estimates](levels.csv). The second tests both the four- and five-neighbour rules. The third and fifth simulate and replay the two histories. The fourth computes [closed-system marginals](closed.csv). The plots use a different load from the closed-system conditioning example.

To regenerate the media on Windows, use Pillow, OpenCV, imageio-ffmpeg and ReportLab with Segoe UI, Segoe UI Symbol, Georgia and Consolas available in the Windows fonts folder. To run the complete check also install pypdf.

```powershell
python film.py --movie
python figures.py
python paper.py
python check.py
```

[check.py](check.py) can also be run directly on the supplied bundle. It rechecks the older geometry and threshold, regenerates both numerical histories, checks them against the saved bytes, checks all PDF pages, decodes all 720 frames and compares nine frames to fresh renders. The archive checksums describe the files as shipped. Rebuilding media can change their bytes.

## Prior drafts

[Memory Prism](reference/Memory-Prism.pdf) defines the masks and topological code. [The boundary of memory](reference/Boundary.pdf) studies damage. [The healing of memory](reference/Healing.pdf) studies independent switching channels. Selected verification sources and integer data are included in the reference directory. This is a local follow-up to the private archive.
