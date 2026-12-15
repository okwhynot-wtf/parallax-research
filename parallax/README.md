# Parallax · Thread and Dust

14 December 2026 · Private research study for Matt Scherf.

Start with [the short film](Parallax.mp4). Open [Parallax.html](Parallax.html) in a browser to explore the geometry offline. The proof and references are embedded in **Research notes** and available separately in [Proof.md](Proof.md).

## Three experiments

1. In **Twins**, choose **X**. Both pictures agree even where several cells occupy the same line of sight. Try Y and Z. Choose **Space**, then **Same ink** to remove the colour and depth cues. Drag either half to rotate both. The opening angle looks down the body diagonal of the cube. **Contacts** draws the first face graphs. Each has 150 edges.
2. In **Linked paths**, choose depth 1. Follow the small gold rectangle and watch where the blue loop passes through it. Increase depth up to 4. Each segment between adjacent cell centres is a guide to the route. At high magnification, the next refinement moves away from that line. The proof of two disjoint linked curves uses the limit of the cell routes.
3. In **Scale code**, the starting block has an odd rule at level 2 and continues with even rules. The infinite set has exactly 298 connected components. Choose **Repeat 1–8**. Its first eight levels still agree, but every component of the limit now consists of a single point. Change a letter to inspect the construction starting from that level. The arrows move between levels of the block.

The PNG button saves just the geometry. Brightness is compressed for display. Only the axis mass views and Same ink turn off depth shading. Equivalence of projected measures is an analytical result, independent of the rendering.

## Why search this way

The RSLF studies put loops into the construction. Infinite Chain and Hopf Loom explore how to keep them through successive replacements. The Fractal folder contains, among other things, work on switching the knot type while preserving intrinsic structure. Cantor Loom shows how a familiar grid mechanism can unexpectedly account for broad universality claims.

Here the first requirement was that very strong measurements should fail to detect a change in topology. A pair of tetrahedra fixes the measurements in advance. The remaining freedom lies in placing their centres so that just one choice of tetrahedron carries long paths. The linked cycles were sought after the search found the shapes.

The initial sweep used small integer grids and several tetrahedron sizes. Candidate anchor sets were unions of cyclic coordinate orbits. The search disallowed repeated sums, tried to connect one face graph and looked for matched transverse positions. For the other graph it tested paths across repeated copies of the box. A route to a translated copy of the same digit was penalised. Random orbit changes were accepted with a decreasing temperature. The selected run used base 8, corner spacing 2 and seed 28. The replay recovers the 28 anchors at step 2471 on this Python installation.

The search score was just a way to find examples. The final argument uses a much simpler certificate for the disconnected side, the three five-cell groups. The linked witness was found by looking for a cycle with nonzero linking in the graph remaining after removing another cycle. The source of truth is the list of ten triples and their cyclic shifts in §1 of Proof.md. No claim is made that this is the smallest possible pair.

## Reproduce

Run the following from this directory using Python 3.10 or later. The first three scripts use the standard library. Run with assertions enabled.

    python search.py
    python verify.py
    python thin.py

- **search.py** replays the successful annealing run. Random sampling and set iteration can vary between Python implementations. The target is used only to recognise a successful result.
- **verify.py** checks the integer data and writes **certificate.json** containing both masks, the terminal groups, the 30 ordered face routes, two cycles, a graph subdivision and sample statistics. Each triple d is a map x ↦ (x + d)/8.
- **thin.py** generates the optional variant in §7. It tests all deletions of a single frame vertex for k = 6, 7, 8, 11, 24 and 32. For example k = 24 uses 33,152 maps of ratio 1/192 and dimension about 1.97981.
- **build.py** combines the certificate, template, viewer and proof into Parallax.html. To rebuild, install the Python package Markdown and run `python build.py`.
- **browser-test.cjs** uses Node.js and Playwright Chromium. It checks matching pixels on three axes at three depths, different diagonal images in the same ink, route counts, controls, responsive layout and PNG export. Set the environment variable CAPTURE to 1 for a fresh Parallax.png.
- **film.cjs** uses the same renderer and needs the same browser installation plus FFmpeg with libx264. Supply the FFMPEG executable path in the environment or install the Python package imageio-ffmpeg. Run `node film.cjs` to render 312 frames at 24 fps.

The static viewer needs no build tools. The accompanying film is a finite rendering of 1,404,928 cell centres per twin. The rendered curves do not decide the knot types of the limiting curves. Historical priority and the mathematical arguments remain open to outside review.
