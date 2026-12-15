# Parallax III · The infinite point

Open **Parallax-III.html** in a modern browser. Everything needed to explore and read the mathematics is embedded. Rotate by dragging either view. Use X, Y and Z to compare unshaded axial mass images, then Reset view to restore the original angle.

## A two-minute experiment

1. In **One point**, type a repeating height of 1, 2, 3 or 5, or mix them. On the dotted line the shared point P is white. The turquoise diamond Q uniquely identifies the shape on the right. Its three coordinates equal t. At the initial angle you are looking along the body diagonal. Rotate to see how Q moves.
2. Open **Deep zoom**. This selects an explicit nonperiodic dust. Choose **Same diffraction + shadows · 2 rules** and **Zoom at Q**. Leave the match length at six.
3. Press **Find Thread**. At depth 258 you will see eleven matching rules. The two infinite sets are within 2.02 × 10⁻¹⁰ of a cube width. The right-hand shape is still dust.
4. Press **First difference**. At depth 269 it is at least 1/28 of a cube width away. Compare X, Y and Z. The same projected masses persist. Both depths refer to the same physical point. The zoom is the native grid cube containing it, enlarged to unit size.
5. Switch to **Zoom at P** to use a single point that belongs to both objects. **Origin** returns to the full objects. **Play** advances one depth at a time. When comparing a periodic target, Jump seeks a block matching the requested number of labels. The displayed match can be longer. First difference advances the target too.
6. Visit **Shared points** to see points private to Thread, the tiny set common to all members, and the connected self-similar union.

Read **Research notes** inside the viewer or open The-Infinite-Point.md. The infinite statements rely on proofs, not the finite images. The viewer uses exact integer indexing and approximate floating-point rendering. During navigation it subsamples the clouds and blends successive geometric refinements. The upper and lower distance bounds refer to the full normalised shapes at settled depths. The wheel only changes the camera.

## Reproduction

- Run `python verify.py` with Python 3.10 or later to rebuild certificate.json. No third-party packages are required. If Parallax II is present in the adjacent project, it also checks agreement with its saved masks.
- Run `python Parallax-I/verify.py` for the earlier finite checks of the linked-curve construction. The earlier Proof.md is included for reference.
- For a clean rebuild of the viewer install Python Markdown, then run `python build.py`. It combines template.html, render.js, explore.js, the certificate and the notes.
- With Node.js, Playwright and Chromium installed, run `node test.cjs` to test the offline viewer. Set the environment variable CAPTURE to 1 to regenerate the screen captures. Run `node plate.cjs` for Eleven-levels.png.
- The verifier enumerates every word of lengths one through six in both alphabets and selected very deep cases. The browser test independently checks its indexing against literal concatenation, and tests pixel equality in all three axial projections for the example pair and a mixed two-rule zoom. These checks are finite.

Research draft prepared for Matt Scherf · 15 December 2026. Historical priority has not been established.
