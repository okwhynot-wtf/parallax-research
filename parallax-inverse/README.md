# Parallax II · The diagonal

Open [Parallax-II.html](Parallax-II.html). It runs offline and leaves the first Parallax explorer unchanged. The Research notes button opens the complete draft. A separate copy is in [The-Diagonal.md](The-Diagonal.md).

## An experiment that takes a minute

1. Start at **Thread**. The white ring marks the single intersection with the dashed cube diagonal, at 2/7. Rotate the object. The glowing mass is a three-level rendering. The calculated marker uses the infinite rule.
2. Choose **Dust**. The point moves to 4/7. Compare X, Y and Z with Thread. Looking along any of these axes gives exactly the same projected mass. The unshaded **Diagonal** view separates the two.
3. Choose **Hidden break**. The shape agrees with Thread for four levels. The code 22224222 repeats. Its only breaking digit is at position five in each block. The position differs from Thread by just 1024/16777215 of the diagonal’s length. The infinite set is totally disconnected.
4. Choose **Inspect level 5**. The display magnifies the tail in a copy after four steps. Choose **Whole object**, then **Hold last**. The code now continues with 2 forever. The first eight steps still agree with Hidden break. The new limit has exactly 414,836,944 connected components.
5. Try **Repeat block** again. The change from finitely many components to dust is invisible even in an exact eight-generation image. The programme and the infinite limit distinguish them.

## Explore by number

Use **Position** and enter an exact fraction. **Decode** reads its base-eight digits until a remainder repeats or a forbidden digit appears.

| Fraction | Code | Result |
| --- | --- | --- |
| 2/7 | 222… | Thread |
| 3/7 | 333… | Central reflection of Dust |
| 4/7 | 444… | Dust |
| 5/7 | 555… | Central reflection of Thread |
| 1/3 | 2525… | Connected, with a different shadow |
| 20/63 | 2424… | Dust with the original shadows |
| 1/2 | 4000… | Impossible, as the second digit is forbidden |

Select **Moment M** instead to run the other inverse calculation. Try −75/511, −411/511 or −25/171. The number is fourteen times the third central moment of the projected mass in the unnormalised coordinate x + y − 2z. The on-screen brightness has been compressed. Use the analytical values for this calculation.

- Click a digit to change a rule. Click the small column number to inspect the shape starting there. The component count, position field and M always describe the whole object.
- **Match shadows** changes each 3 to 4 and each 5 to 2. This preserves the positions of all breaking levels. The eight columns show the leading digits. A decoded custom tail is retained until a block or last-digit rule is selected.
- The ruler shows the first three subdivisions of the allowed position set. Clicking chooses a nearby representable code, with the last digit held. Use the exact field to test whether a fraction itself is possible.
- The decoder stops after 2,048 steps if periodicity is still unresolved. This is a software limit. The proofs include arbitrary infinite sequences.

## Reproduce

The [finite checks](check.py) need only Python 3.10 or later, with assertions enabled. Run from this directory.

    python check.py

This regenerates certificate.json. The certificate includes the four masks, exact moment coefficients, counts for all 16 pairs, the 20 facet planes, 33 edges and 19 edge-propagation steps. The same rigidity test is also performed by rational matrix rank. The original manuscript and its linked-path verification are separate from this extension.

The self-contained HTML is ready to open. Rebuilding uses Python Markdown. The optional browser checks use Node.js, Playwright and Chromium.

    python -m pip install Markdown
    python build.py
    npm install --no-save playwright
    npx playwright install chromium
    node test.cjs

Set CAPTURE=1 to write a fresh Parallax-II.png in the browser test.

## Limits

The inference from diffraction assumes the ideal intensity at every three-dimensional frequency with fixed axes and scale. Sections 5–8 of the draft are a proposed proof of completeness, pending independent review. The elementary diagonal coding of the explicit family does not depend on that proof. The checks are internal and establish finite computations only. There is no claim of historical priority.
