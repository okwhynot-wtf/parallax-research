# Parallax III · The infinite point

**A line through a linked fractal selects a whole family of shapes. A single dust recovers them under magnification.**

Research draft for Matt Scherf · 15 December 2026 · AI-assisted mathematical work. The finite checks are reproducible. The arguments below await independent review. Historical priority is open.

## The experiment

On the left is Thread. Pick a point P of Thread with its first two coordinates equal to 2/7. Look at all shapes in our family that pass through P. Each has one point Q on the long diagonal of the unit cube. Keep the shape whose Q is farthest from the origin.

This operation sends one small section of Thread onto the entire family, one to one. It comes from the way the shapes overlap in space. We can also apply the operation to points elsewhere in Thread.

> Sample P from Thread with its natural mass. With probability one, the selected shape through P is a Cantor dust. Magnify the two objects together, always using the grid cell containing this same P. Thread keeps reproducing itself. The dust comes arbitrarily close to every member of the family, including Thread. At every finite step the magnified dust still has no path between distinct points.

All the full grid views have identical ideal diffraction. We can impose the additional requirement of identical projected masses along all three axes. The same result holds within the resulting two-rule family.

There are two ways for a point to encode a shape here. The diagonal point Q belongs to exactly one member. The shared point P uses a fixed geometric selection rule, since it can lie in many members. Both points lie in the selected object. Coordinates are exact, with axes, origin and scale known. A finite number of digits only gives a finite guarantee.

## 1. The four rules

Use three digits for a triple. Form the set A of 28 triples by taking all cyclic coordinate shifts of the following seeds, discarding duplicates.

    011 021 112 122 135 142 152 222 225 235

Let B = {000, 022, 202, 220}, A′ = 555 − A and B′ = 222 − B. Use componentwise operations and all possible sums.

| Label | Allowed cells D | Constant rule | Components of the face graph |
| --- | --- | --- | --- |
| 2 | A + B | Thread | 112 together |
| 3 | A′ + B | Reflected Dust | 97, 5, 5, 5 |
| 4 | A + B′ | Dust | 97, 5, 5, 5 |
| 5 | A′ + B′ | Reflected Thread | 112 together |

For an infinite word w of labels, keep the same mask D at every location at a given depth. Use the next label at the next depth. Write T for Thread. In formulae,

    K(w) = { Σⱼ vⱼ / 8ʲ   with vⱼ ∈ D(wⱼ), j ≥ 1 }.
    T = K(222…).

Write μ(w) for the distribution obtained by independent uniform choices of the vⱼ. Each mask has 112 distinct cells. Each series is a point of the support, since every finite prefix has positive probability. The sets are compact by convergence and compactness of the digit space.

**Self-similarity.** One repeated label gives 112 similarities of ratio 1/8. Repeating a block of m labels gives 112ᵐ similarities of ratio 8⁻ᵐ. In general the recursion depends on the level. The explicit universal dust below has a nonperiodic construction. Thread and the union in §7 are ordinary finite self-similar sets.

**Diffraction.** Each digit is the sum of two independent uniform draws because all 28 × 4 representations are distinct. For two independent copies of a draw, reflecting that summand negates its difference. Exchanging the two copies gives the same law. The law of the complete vector difference X − X′ is therefore independent of w. Its Fourier transform is the intensity |μ̂(w)(ξ)|² for every real frequency vector ξ. These are exact ideal measurements of the specified mass.

**Shadows.** Under any coordinate projection that drops one axis, both B and B′ give all four corners of the projected square once each. Thus all words over {2,4} have the same three projected probability measures as Thread. A reflected anchor has different transverse support. For example the pair 11 occurs in the original projection and is absent from the reflected one. A first reflected step therefore changes a projected support, as witnessed by points in the interior of a missing grid square. The two-rule subfamily is exactly the one with Thread's registered axial shadows among the four-rule words.

**Diagonal.** Every mask reaches both extremes in each coordinate. The bounding box is the unit cube. No digit has two coordinates in {0,7}. Hence no point can have two coordinates on base-eight grid boundaries, since both would need eventually extreme digits. A diagonal point has unambiguous expansions. Each mask D(i) has just one diagonal digit, iii. Consequently

    t(w) = Σⱼ wⱼ / 8ʲ,     Q(w) = (t(w), t(w), t(w))

is the unique diagonal point of K(w). Distinct words always give distinct shapes. The proof uses only this explicit family. It is independent of the broader inverse problem proposed in Parallax II.

## 2. The entire catalogue on a line

Intersect Thread with the line x = y = 2/7. In base eight the first two coordinates are both 0.222… . The only Thread digits there are 221, 222, 223 and 225. All four heights are interior digits. Every sequence of them occurs, so the section is a Cantor set of dimension log(4)/log(8) = 2/3.

| Height digit | Spatial digit | All labels containing it | Largest label |
| --- | --- | --- | --- |
| 1 | 221 | 2, 4 | 4 |
| 2 | 222 | 2 | 2 |
| 3 | 223 | 2, 4, 5 | 5 |
| 5 | 225 | 2, 3 | 3 |

For any spatial digit v, write I(v) for the labels whose masks contain v. If a point has a unique coordinate expansion v₁v₂…, the words of the shapes containing it form exactly the product of the I(vⱼ). Choices at different depths are independent in the set-theoretic sense. The farthest Q comes from choosing the maximum in each column. Any other choice decreases t.

The final column is a permutation of the four labels. Its inverse is

    h(2) = 2,   h(3) = 5,   h(4) = 1,   h(5) = 3.
    P(w) = (2/7, 2/7, Σⱼ h(wⱼ) / 8ʲ).

Thus P(w) lies in T and K(w), and the farthest-diagonal rule applied to P(w) recovers w. It is a bijection between the section and the family. At the lower endpoint, P = (2/7, 2/7, 1/7) selects Dust. At P = (2/7, 2/7, 2/7) it selects Thread.

For the two-rule version restrict the heights to digits 1 and 2. Now there is an especially simple relation between the coordinates of the two points,

    z = 3/7 − t/2.

**Stability.** If two words first differ at digit n, their heights differ by between (3/7)8⁻ⁿ and (32/7)8⁻ⁿ, by bounding all later digits. Their shapes are at Hausdorff distance at most √3 · 8⁻⁽ⁿ⁻¹⁾ since earlier cubes agree. For a lower bound, take the diagonal point of the first shape. It lies in a depth-n cube omitted by the other shape and is at least (2/7)8⁻ⁿ from its boundary. Thus this catalogue and the family in Hausdorff distance are bi-Lipschitz. The decoder preserves scale up to fixed factors.

## 3. What one magnification means

For a point P away from grid boundaries let Cₙ(P) be its unique depth-n grid cube, of side 8⁻ⁿ, with lower corner aₙ. Let σ delete the first letter of a word. Use the following precise operation, with the bar denoting closure.

    Zₙ(K,P) = closure { 8ⁿ(x − aₙ)   for x ∈ K ∩ interior(Cₙ(P)) }.
    Pₙ = 8ⁿ(P − aₙ).

For any P in K(w) with unambiguous interior coordinates we have exactly

    Zₙ(K(w),P) = K(σⁿw).

Indeed the prefix of a point in the open cube is forced. All points of the remaining tail can be approximated by interior ones by following any finite prefix with diagonal digits. Closure therefore restores the whole selected copy, without importing stray points from neighbours on the boundary. For mass, faces are null by the face counts in §8. Restrict, normalise and rescale to obtain μ(σⁿw).

At the section point P(w), the new mark is P(σⁿw). At Q(w), it is Q(σⁿw). In particular zooming at the very point that uniquely specifies the whole shape recovers an exact suffix, and the new diagonal point identifies that suffix in turn. In both cases the possible full shapes under magnification are governed by the same shift.

At P(w), Thread is present as a second shape undergoing the identical spatial transformation. Its rescaled set is always T.

## 4. An explicit dust containing the whole family as zoom limits

In increasing order of word length concatenate all words over 2,3,4,5, in lexical order within each length. Call this nonperiodic word Ω. The spaces below are for reading only.

    2 3 4 5   22 23 24 25 32 33 34 35 42 43 44 45 52 53 54 55   222 223 …

Let K★ = K(Ω). The shared P has height 0.2513… in base eight. Its other mark Q has three coordinates equal to 0.2345… in base eight. These are two different points of one fixed dust.

**Claim.** The collection of all limits along depths tending to infinity at either mark is exactly {K(w)} for all four-rule words. With the mark retained the corresponding limits are exactly (K(w), P(w)) or (K(w), Q(w)), respectively.

**Proof.** For any target w, seek the first m letters as a complete block in the length-m list. Its starting depth, counted from zero, is

    N = Σ_{j=1}^{m−1} j bʲ + m · rank(w₁…wₘ).

Here b is the alphabet size and rank starts at zero, interpreting the letters as digits 0 through b−1 in order. Depths tend to infinity with m. The two sets agree on all depth-m cubes. Pair points with the same prefix to get

    Hausdorff distance ≤ √3 / 8ᵐ.

The same bound holds for a coupling of the masses with probability one, using identical first m digit draws. The marked points converge as well. Conversely any sequence of suffixes has a subsequence stabilising on each finite prefix. Its shapes and marks converge to those of that one limiting word. This proves exhaustiveness for these grid views.

For example, at depth 6,372 the list of six-letter words begins. Six twos are followed by five more twos from the next block. The first discrepancy with Thread is at position 12. Thus the distance is at most √3 / 8¹¹, below 2.02 × 10⁻¹⁰ of the unit side. At no finite depth does the shape become Thread. Each suffix contains infinitely many breaking steps, hence gives Cantor dust by §8.

**Fixed shadows.** Replace the alphabet by 2,4 and list 2 4 22 24 42 44 … . The argument gives every two-rule target, preserves all three axial masses and diffraction at every full step, and still has Thread as a limit. This is a different fixed dust. Changing the family selector in the viewer changes which one we study.

In this version the first six-letter block starts at depth 258. Eleven consecutive twos make the same error estimate available. At depth 269 the sequence starts with 4 instead. The distance from Thread is now at least 1/28 by the diagonal lower bound in §2. The three shadows and the diffraction still agree. The control labelled **First difference** skips the matching prefix, advancing the target by the same prefix length.

**The quantifiers matter.** One fixed point and one fixed dust suffice for the whole chosen family. Different targets require different sequences of depths. The dust contains no linked curves. The linked curves belong to a limit. The explorer computes depth numbers and rule words exactly, while the pictures display finite samples of cell centres.

## 5. What survives a round window?

One might suspect the grid window creates the appearance of links. Consider the actual dust centred at its fixed shared point P = P(Ω). For each n translate by −P, magnify by 8ⁿ and intersect with a closed ball of radius R, with 0 < R < 1/7. The mark Pₙ is always at least 1/7 from the edge of the unit cube in every coordinate. This entire ball therefore sees only the selected copy. Inside it the view is exactly

    (K(σⁿΩ) − Pₙ) ∩ closed ball(0,R).

Take the depths approaching Thread in §4. Before cutting by the ball, the translated copies converge to T − P(222…). The cropped nonempty compact sets have a Hausdorff-convergent subsequence by compactness of the hyperspace of the closed ball. Its limit contains the entire part of this translated Thread strictly inside the ball, since approximants to any such point eventually belong to the ball. It is contained in the closed-ball cut of the same Thread. In particular it contains linked curves in every neighbourhood of the origin, by §8. Dividing by R gives the usual unit-ball version. At Q(Ω) the same argument works with any radius less than 2/7.

No boundary regularity of a spherical cut is needed. This proves the existence of centred limits with links. The precise list of full family members, and equality of diffraction, are statements about the complete grid copies. Cropping can change diffraction.

## 6. The effect is typical inside the original Thread

The list in §4 makes exact navigation possible. Could a point of the ordinary self-similar Thread do this without our arranging the list?

Take X with law μ(222…). Its independent spatial digits are uniform on the 112 cells of Thread. With probability one X avoids grid boundaries. Use the same farthest-diagonal rule on the shapes containing X. The chosen labels are independent with the following counts out of 112.

| Chosen label | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- |
| All four rules allowed | 40 | 18 | 36 | 18 |
| Matching shadows required | 64 | 0 | 48 | 0 |

Every allowed finite word has positive probability in a given block of its length. In disjoint blocks the events are independent. The probability of missing it in k trials is (1 − p)ᵏ, tending to zero. Apply the argument after each starting depth and intersect over the countably many finite words. With probability one each occurs infinitely often.

Thus the selected shape is dust, and the proof in §4 recovers every target at X in the unmarked grid views. This is true simultaneously for the two choices of family. The mark X need not be on our special line.

**Even the special marks return.** For any finite target prefix prescribe its spatial digits 22h(i) in X. Each such finite block also occurs infinitely often almost surely. On the corresponding subsequence, the marked views converge to (K(w), P(w)). This holds for all infinite words on a single probability-one event, since we imposed only countably many finite tests. Applying §5 along this subsequence, with R strictly below 1/7, again gives a centred limit containing linked curves. For a general X the mark eventually has the required margin along this subsequence.

The family is chosen in advance. A typical point has many memberships. Choosing the most distant diagonal hit is part of the recovery rule.

## 7. How much of a fractal identifies it uniquely?

For each individual member K(w) call a point private if no other member of the specified family contains it. There is a big difference between the number of such points and the probability of sampling one.

| Number of eligible labels per digit | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Among all distinct spatial digits | 160 | 96 | 24 | 6 |
| Inside any one mask | 40 | 48 | 18 | 6 |

For a private point, every digit of any address in K(w) must have only its own label available. Otherwise switch one label and obtain a different shape containing the point. Conversely every such digit sequence away from grid boundaries gives a private point. There are 40 choices at each level, hence dimension log(40)/log(8) ≈ 1.773976. The possible boundary exception has dimension at most one by §8. The private set has positive finite Hausdorff measure at its own dimension. Its natural μ(w) mass is zero, since the fraction surviving n steps is (40/112)ⁿ.

Within the family with identical shadows there are 48 shared cells and 64 private choices in each mask. The private set has dimension log(64)/log(8) = **exactly two**, again with zero natural mass. These statements apply to every eligible word, including the universal dust. The displayed private layers include their boundary limits.

**How many other shapes contain a typical point?** Measure the set of their diagonal coordinates t. For a point with unique expansion, the allowed t digits at step j form I(vⱼ). If n steps have multiplicities m₁,…,mₙ then there are exactly ∏ mⱼ possible prefixes. For a fixed K(w) the multiplicities are independent and have the same distribution at every depth by the table. The strong law applied to their logarithms gives the almost sure dimension

    (48 log 2 + 18 log 3 + 6 log 4) / (112 log 8) ≈ 0.263480.

Indeed the prefix cover gives the upper bound and independent uniform choices among eligible labels give the matching ball estimate, using the limiting average of log mⱼ. In the fixed-shadow family this dimension is (48/112) log(2)/log(8) = **1/7**. A typical point of Thread therefore belongs to uncountably many other members even after fixing the three shadows. All but countably many of those two-rule words have infinitely many 4s and give dust.

**What every member has in common.** Exactly six spatial digits are available under all four rules,

    234 342 354 423 435 543.

Repeating this six-cell mask produces the whole intersection, of dimension log(6)/log(8) ≈ 0.861654. For a unique expansion this follows by choosing labels independently. At a grid ambiguity there can be only two coordinate expansions by §1. Both have an eventually extreme coordinate. No common digit has an extreme coordinate. Choose a label that excludes the first expansion at a late step, and another that excludes the second at a different late step. This word omits the point. Thus ambiguities add nothing.

**One ordinary self-similar carrier.** The union U of all members is exactly the attractor of the 286 distinct digits in the union of the masks. Any address using those digits admits at least one label choice per level. Conversely every member uses only those digits. Its dimension is log(286)/log(8) ≈ 2.719957. Its first face graph is connected with 14 matching transverse pairs on each axis. The argument of §8 gives path connectedness. Each eligible diagonal point in U belongs to exactly one member, even though a six-cell dust belongs to them all. A native zoom of U repeats U. The varying zooms in §4 are taken in the selected member.

## 8. Geometry behind the claims

**Dimension and boundaries.** For k choices per level there are kⁿ cylinders of side 8⁻ⁿ. A ball of comparable radius intersects a bounded number of these grid cubes. Give each symbolic prefix probability k⁻ⁿ. The ball estimate and the cube covers bound Hausdorff measure above and away from zero at exponent log(k)/log(8). In particular the dimension of every individual member is log(112)/log(8) ≈ 2.269118. For an individual member each coordinate face admits at most eight digit choices at every step. After a finite prefix a grid boundary forces that coordinate to stay extreme. All grid-boundary contributions together have dimension at most log(8)/log(8) = 1 by a countable union of such covers. They have zero natural mass.

**Contacts.** A face neighbour is a pair of grid cubes differing by one in one index. For contact, on the next level one side needs the digit 7 and the other 0 in that direction, with matching transverse digits. Each mask gives two matching pairs per axis. Continuing such matches gives a genuine limit contact. The transverse digits on these faces are interior, hence matching is necessary as well. No limit contacts occur across corners or edges by §1.

**Connected cases.** When every finite face graph of the repeated substitution is connected, the nested unions of closed cubes are connected, hence so is their intersection. This applies to Thread and U, by replacing vertices with their connected graphs and continuing every old join. They have finite covers by connected copies of arbitrarily small diameter. The union of all copies through a point contains a relative neighbourhood, since the other finitely many compact copies miss the point. This yields local connectedness and hence path connectedness of these compact connected metric spaces.

**Breaking cases.** In rule 4 the five-cell group 621, 713, 721, 722, 723 contains the two positive x matching digits. Their negative counterparts lie in the 97-cell group. Cyclic shifts account for the other directions. Rule 3 reverses the directions. Consequently at each breaking step a small group can attach only to one large group in a neighbouring parent. No two large groups can be joined. Every connected subset is confined to at most four adjacent parent boxes, with diameter at most 2√3 times the parent side. Infinitely many breaks force diameter zero. There are no isolated points because every address admits distinct nearby continuations. This is Cantor dust.

**Why Thread contains links.** The following is the geometric argument from Parallax I, §5. In the first face graph close each row into a cycle.

    323 223 222 221 321 421 521 522 523 423
    212 112 122 123 124 134 234 233 232 332 322 312

The first polygon of cell centres bounds a rectangle at y = 2 in integer centre coordinates. The second crosses its interior once at 322 and misses its boundary, giving absolute linking number one.

Inside each cube use designated face points with both transverse coordinates 3/7. For the two x faces use the chains 033 → 043 → 143 and 733 → 723 → 623. Cycle coordinates to get the other four. Join the inner ends by a simple shortest route in the connected group of 73 strictly interior cells. Reverse the exit chain. Recursively substitute this construction inside each visited cube, matching the shared face points. Subdivide a parameter interval according to each chain. Piecewise linear approximants converge uniformly since the containing cells shrink.

Only the first child can continue indefinitely on the entry face. The second uses a sideways and an inward face and its next chain avoids the entry face. The same holds at the exit. Other outside faces are avoided. Each limiting arc therefore meets its containing boundary just at the prescribed endpoints. Distinct child arcs can meet only at consecutive assigned endpoints, and the parameter intervals shrink. This gives simple arcs and two disjoint Jordan curves. The centre polygons can be deformed to these curves by interpolating inside their respective cells, moving the shared face points consistently. The components stay disjoint throughout, preserving linking number. Every relative neighbourhood in Thread contains a small copy of Thread, hence contains links.

## 9. Scope and related mathematics

Different shapes as limits of magnification have a substantial history. [Chen and Rossi, Locally rich compact sets](https://arxiv.org/abs/1406.7643), construct sets with very broad tangent collections. [Bandt and Käenmäki, Local structure of self-affine sets](https://arxiv.org/abs/1104.0088), study disconnected sets with interval fibres in magnified limits. Listing all finite words is also a familiar device in symbolic dynamics.

The particular result proposed here combines an explicit line section of a linked self-similar fractal, extremal selection by membership, exact equality of every full grid diffraction pattern, an optional constraint on all axial shadows, and linked curves in centred limits of dust. These precedents make it important to describe the combination precisely. A limited search cannot establish priority.

The file `verify.py` constructs the masks directly and checks the finite inputs, including the incidence table, point counts, face groups, displacement histograms, projections and zoom indexing. The earlier Parallax I proof and its finite verifier are included in the research archive for the linking argument. The infinite conclusions depend on the reasoning above. No image, measurement of finite precision or finite enumeration by itself proves them.
