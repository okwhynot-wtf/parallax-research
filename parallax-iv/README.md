# Parallax IV · Every point

**Parallax-IV.html** is the self-contained offline explorer. No installation is needed to run it. **Parallax-IV.mp4** is a silent 21-second tour of the two constant components and their linking routes. The still Every-point.png shows both together. **Every-Point.md** contains the mathematical argument, also embedded in the viewer.

## Three experiments

1. **The link.** Drag to rotate the two constant components. Use **Enter the link**, then **Loops** and **Show disk**. The aqua loop crosses the gold disk once. Click **Refine routes** to see the next level of the two paths. Reset and select X, Y or Z, then switch between Gold and Aqua. The unshaded single-component projected mass images agree. In the Both setting the two masses add.
2. **Read a point.** Select **Centre** to decode (1/2, 1/2, 1/2) and then **Set z to 8/9** to switch from all zeros to all ones. Try a repeating word such as 01011 and press **Shared face**. The point has two valid spatial addresses, with exactly the same infinite sequence of component labels. Try **New point**, or click a displayed cell to sample a nearby exact point. The component is inferred from three fractions. Copy XYZ and paste the comma-separated result back into x at any time, then press **Decode point**.
3. **Lost depth.** Hide a finite initial part of a mechanical word, rescale a cell to a unit cube, then recover the original slope from the labels at an exact point in that view. Select **Read 512 digits** and **Reveal depth**. The depth is used to create the example, and is never passed to the estimator. Only the finite demonstration requires a maximum denominator of 16. The proof for real slopes uses a limit.

The visualisations are finite. The masks and centre routes are computed directly from integer geometry. The gold and aqua colours help identify the components in space. The proofs address infinite sets and explicitly state the coordinate assumptions. The term holographic describes recovery within a known mathematical family. No physical optics claim is intended.

## Reproduce

- With Python 3.10 or later, run `python verify.py` for the mathematical certificates. No external libraries are required. The source geometry is in geometry.py and weave.py. The verifier writes certificate.json.
- Install Python Markdown and run `python build.py` to regenerate the HTML from the source files and the research notes.
- With Node.js, Playwright and Chromium installed, run `node test.cjs`. Set CAPTURE to 1 in the environment to save the four screen captures. The test checks fixed samples in all 6,792 first-level cells, 6,876 face joins with alternating tails, 2,046 finite periodic blocks, 864 phase cases from the 81 reduced slopes of denominator at most 16, equality of the example X/Y/Z images, playback controls, layouts and PNG export.
- With the same Node setup and FFmpeg, run `node film.cjs` to reproduce the film and still. Set FFMPEG to a local executable, or install imageio-ffmpeg in Python. Setting STILL to 1 produces only the still.
- Optional search.py uses NumPy and Numba. It searches for small connected, separated masks before the loop additions. The selected run is `python -c "from search import solve; solve(13,5,761,22,4800)"`. The finite checks use the explicit seed independently of the optimiser. Optional cycles.py uses NetworkX to inspect the small skeleton before the link was added. Its output concerns only that intermediate skeleton.

Prepared for Matt Scherf, 15 December 2026. AI-assisted research draft. Independent review and historical priority remain open.
