# Parallax IV · Every point

**An exactly self-similar set in three dimensions whose components are pairwise linked, with the same diffraction and the same three axial images. Every point determines its whole component.**

Research draft for Matt Scherf · 15 December 2026. The finite checks use integers and rational arithmetic. The proofs below await independent review. This is a proposal for a particular combination of properties, with no claim of historical priority.

## 1. What “every point” means

Imagine being handed a single exact location in the unit cube. You are told it belongs to one of the objects described below, without being told which. The shapes have a common bounding box, identical axial projections and identical ideal diffraction. Two coordinates of the location would fit every object. With all three coordinates, **the whole infinite object is uniquely recoverable**.

The decoder does not require a special point, the address of a cell, a second point, a preferred diagonal or a tie-breaking choice among candidate objects. Every point works, including each point of contact between cells.

There must still be a known family and a coordinate frame. An isolated point with no registration cannot identify a shape. A translation can move a point of any nonempty set to the origin. “Holographic” here refers to the mathematical recovery property, with no claim about physical holography. Exact infinite recovery uses exact data. Section 4 gives a finite-precision guarantee.

## 2. Main statement

Let D₀ and D₁ be the two explicit sets of 3,396 spatial digits in §3. All digits lie in {0,…,90}³. For a binary sequence w = w₁w₂… define

    K(w) = { Σⱼ vⱼ 91⁻ʲ  |  vⱼ ∈ D(wⱼ),  j ≥ 1 }.
    F    = { Σⱼ vⱼ 91⁻ʲ  |  vⱼ ∈ D₀ ∪ D₁, j ≥ 1 }.

Let μ(w) be the law from independent uniform digit choices in the indicated masks. The same label applies to every location in an individual object at a given depth. The aggregate F uses all 6,792 similarities x ↦ (v + x)/91 at every step.

**Claims.**

1. F is exactly self-similar. Its connected components are precisely the K(w). Every one is path connected. There are uncountably many of them.
2. A single point of F recovers its component's entire w, bit by bit. This map from points to components is Lipschitz in Hausdorff distance. The three spatial coordinates are jointly essential.
3. Every two distinct components contain a pair of disjoint simple closed curves with absolute linking number one. Every neighbourhood of every point contains such a pair, with one curve in that point's own component.
4. All components have the same three projected probability measures and the same full vector difference law. In particular their diffraction intensities are identical at every frequency. Nevertheless no two different components are Euclidean similarities of each other.
5. There is an uncountable subfamily in which even a single point of an enlarged construction cell recovers the original component when the depth of the magnification is unknown. Section 8 gives a version using the geometry of a whole cell when its orientation is also unknown.

The family has a simple distinction between exact repetition and varying rules. The two constant components and all periodic components are exact finite self-similar sets, by grouping one period. General words give level-dependent constructions. F itself always uses a single fixed finite rule. The main statement identifies which connected fractal inside F contains the supplied point. No position is asked to specify the construction of F from scratch.

## 3. A reproducible spatial construction

Start on a 13 × 13 × 13 grid. Read each three-character group as one coordinate triple, then adjoin its two cyclic coordinate shifts, discarding duplicates.

    051 052 152 225 235 236 336 346 445 446 465 466 566 567 666

The resulting set A has 43 points. For a in A put c(a) = 7a + (3,3,3). At each centre place the 19 points of an axis cross with integer steps from −3 to 3 along each of the three axes. This gives 817 distinct points.

Make two additions. Write ∂([l,r] × [b,t]) for all integer points of the rectangle's perimeter, including its four corners. Put P = (6,6,4), Q = (6,2,3).

    H = { c(P) + (0,y,z)  | (y,z) ∈ ∂([1,5] × [−5,−1]) }.
    L = { c(Q) + (x,−4,z+7) | (x,z) ∈ ∂([−2,2] × [−7,−3]) }.

The union of the crosses and the two 16-point additions is the anchor set G, of size 849. Finally use the two tetrahedra

    B₀ = {(0,0,0), (0,35,35), (35,0,35), (35,35,0)}.
    B₁ = (35,35,35) − B₀.
    D₀ = G + B₀.       D₁ = G + B₁.

Addition of sets means all componentwise sums. Both sums have 849 × 4 distinct results. The placements of H and L exploit a near encounter of opposite colours. After translation by (0,35,0), L interlocks with H. Each decoration is copied with the same anchor G so that the measurement identities in §7 survive.

### An example by hand

The seed 666 supplies the anchor (45,45,45). Adding (0,0,0) gives a digit in D₀. Adding (0,0,35) gives (45,45,80) in D₁. Repeating a triple v indefinitely gives the point v/90. Thus (1/2,1/2,1/2) identifies the all-zero component and (1/2,1/2,8/9) identifies the all-one component. More generally, take each coordinate independently from {1/2,8/9}. The eight points split into the two components according to the parity of the number of high coordinates. There is no need to use these special points for the general test.

### Finite checks

Join two cells of the same mask when their triples differ by a coordinate unit vector. This gives the face graph. The script `verify.py` enumerates the following facts.

| Test | D₀ | D₁ |
| --- | --- | --- |
| Spatial digits | 3,396 | 3,396 |
| Face edges | 3,438 | 3,438 |
| Connected groups | 1 | 1 |
| Digits with two extreme coordinates | 0 | 0 |
| Transverse pair common to x = 0 and x = 90 | (73,45) | (38,45) |

The transverse pairs on the other two axes are read cyclically. These tests are run on all axes separately. The two small loop additions need not have cyclic symmetry.

**Separation test.** For each v in D₀ check all 27 vectors v + δ modulo 91, where δ has entries −1, 0 or 1. None belongs to D₁. A check at radius two finds a match. Thus the closest opposite digits have periodic maximum-coordinate distance exactly two. The wrap at the faces is essential.

The 43-point skeleton came from a finite optimisation over cyclic anchor orbits. The two extra rectangles were placed geometrically after testing the skeleton. No conclusion depends on the search being exhaustive. The fifteen triples and formulas above suffice to reproduce the final result.

## 4. Decode any point, including every boundary case

Write ‖ ‖∞ for maximum absolute coordinate. If two words have opposite bits at position j, take **any** points x and y of their respective components. In 91ʲ(x − y), all earlier digits contribute multiples of 91. The jth digit difference has distance at least two from the lattice 91ℤ³ by the separation test. The remaining difference has maximum norm at most one. Hence

    ‖x − y‖∞ ≥ 91⁻ʲ.

This works regardless of what the earlier digits were. It rules out every shared point between different components. In particular a point with two base-91 representations cannot acquire different words from the two representations.

### A decoder with no branch choice

For a triple x, multiply by 91ʲ and reduce each coordinate modulo 91, retaining the fractional part. On this periodic cube, the result lies in a closed cell v + [0,1]³, v in the jth mask. The two unions of closed cells are separated by a gap of at least one. Test which union contains the result. Exactly one bit is possible. Repeating for all j recovers the complete word and thus its shape. The family-membership promise is needed for this direct test.

At a boundary the same colour can give two addresses. For rational inputs the explorer also validates membership. It enumerates both finite and repeating-90 expansions at a terminating coordinate, rejects invalid digit streams, and detects repetition of the exact rational remainders. No valid address has two eventually extreme coordinates. Each valid point has at most two addresses. A rational point has an eventually periodic spatial address, so the explorer can display a whole infinite code as a prefix plus a period. Its practical cycle search stops after 4,096 steps. The mathematical decoder has no such limit.

### Accuracy

If every measured coordinate has error strictly below 1/(2 · 91ᵐ), choosing the nearer closed-cell union recovers the first m bits, including points on faces. This gives a Hausdorff error at most √3 · 91⁻ᵐ for any continuation, since corresponding depth-m cubes agree. Near a boundary one should use the two separated unions, rather than round to a single digit.

For x,y in F whose codes first differ at j, the Hausdorff distance between their components is bounded above by √3 · 91⁻⁽ʲ⁻¹⁾ and below by 91⁻ʲ. In particular

    d_H(K(x), K(y)) ≤ 91√3 ‖x − y‖∞,

where K(x) denotes the component containing x in this formula. Thus the reconstruction is continuous with a uniform linear bound. This also identifies the space of components in Hausdorff distance with a Cantor set of dimension log(2)/log(91).

## 5. Why these are the actual connected components

A point of any suffix cannot lie on a cube edge. Two extreme coordinates would force two extreme entries in each of its digits. Distinct cells of the same level can therefore meet only across a face. For a neighbouring pair, choose the common transverse pair in §3 at every later depth, using the actual later mask. The normal digits are 90 on one side and 0 on the other. This constructs a contact in the limit.

The contact is unique. The two transverse streams on these faces have only interior digits, so their base expansions are unique and must agree digit by digit. At every later depth the matched pair is unique.

Inductively the finite face graphs stay connected. Each parent is replaced by a connected graph and each old join continues across a new face. The nested compact unions of closed retained cubes are connected. Their intersection is connected. The argument applies also to every suffix, so each component candidate has arbitrarily fine finite covers by connected compact subcopies. The union of all copies through a point contains a relative neighbourhood of the point, because the finitely many remaining closed copies miss it. This yields local connectedness. A compact connected locally connected metric space is arcwise connected.

Every point of F occurs in some K(w) by reading the labels of an address. The bit test in §4 is continuous on F for each fixed position, with two separated possibilities. Any connected subset therefore has constant bits at all positions. It lies in one K(w). This proves maximality and the connected-component claim.

**Dimensions.** At depth m there are kᵐ cylinders of side 91⁻ᵐ, with k = 3,396 for a component and k = 6,792 for F. The prefix weights k⁻ᵐ and a bounded count of grid boxes meeting a ball of comparable radius give the lower Hausdorff estimate. The cylinder cover gives the upper estimate. Each set has positive finite Hausdorff measure at its own dimension.

| Set | Hausdorff dimension |
| --- | --- |
| Components as a family | log(2) / log(91) ≈ 0.153662 |
| Each component | log(3,396) / log(91) ≈ 1.802396 |
| The aggregate F | log(6,792) / log(91) ≈ 1.956058 |

In particular the full aggregate has dimension below two. Within one component, same-level cylinders are translates of the same scaled suffix and contacts are at most singletons. Normalised Hausdorff measure thus gives each cylinder mass 3,396⁻ᵐ. It equals μ(w). This matters when distinguishing shapes up to similarity.

## 6. Pairwise linking in the infinite sets

Use integer cell centres for the first step, suppressing the common shift and scale. In D₀ take the perimeter H. In D₁ take L + (0,35,0). They are the following two rectangles.

    Gold    x = 45,   46 ≤ y ≤ 50,   26 ≤ z ≤ 30.
    Aqua    y = 48,   43 ≤ x ≤ 47,   24 ≤ z ≤ 28.

Their perimeters each visit 16 distinct centres with unit steps. Aqua crosses the plane x = 45 at (45,48,24) and (45,48,28). Only the second crossing lies in the gold rectangle. Both crossings are transverse. The absolute linking number of the two polygons is one.

### Passing to the limit

For any continuation of the two words, consider the 16 cells of one cycle. The entry and exit contacts of each cell are distinct, on two different faces. Its connected, locally connected suffix contains a simple arc between those contacts. The cycle is induced in the face graph, as checked directly. Nonconsecutive cells cannot meet. Consecutive cells meet only at the assigned contact, so these arcs concatenate to a Jordan curve. Repeating on the other side gives the second Jordan curve.

Replace a polygonal segment through each visited cell, from face centre to cell centre to face centre, with the chosen arc by linear interpolation in that convex closed cell. Use the same interpolated face endpoint on both neighbours. Throughout this deformation the two curves stay apart because opposite-colour closed cubes are disjoint. The linking number, defined by the degree of the unit difference map on the product of two circles, is invariant under such a deformation. This argument needs no assumption that the fractal curves are smooth or tame. It proves an absolute linking number of one, with no finer knot type asserted.

For the two constant examples the explorer also computes explicit shortest paths between the required face contacts through interior cells. Replacing each of the 16 turns once gives centre routes of 3,780 and 4,186 vertices. These are finite guides. The proof for arbitrary suffixes uses arcwise connectivity and the unique contacts.

### Any pair, at the scale of their first disagreement

If words first differ at j, choose any common spatial prefix of length j−1. Its two tail copies begin with opposite masks. The argument just given supplies a linked pair inside that prefix. There are 3,396ʲ⁻¹ choices of common prefix. This gives a link at a controlled location and scale.

Fix a point x in a particular K(w) and any neighbourhood of x. Choose a prefix of x so long that its entire closed cube lies in that neighbourhood. Use the cycle of the next bit of w there. Its actual Jordan curve can be fixed once. Every word matching the prefix labels and taking the opposite next bit supplies a loop linked with this very curve, independently of all subsequent bits. There are uncountably many such words.

In particular every neighbourhood of every point contains a loop in its own component linked with loops in uncountably many other components. The fixed point itself need not lie on a loop. For a fixed pair of distinct components, the positive gap in §4 prevents that same pair from meeting arbitrarily small neighbourhoods.

## 7. Why the three shadows and the diffraction cannot identify it

**Shadows.** Project away any coordinate. Either tetrahedron B projects onto the same four corners of a square, once each. A uniform digit in Dᵢ is the sum of a uniform anchor and an independent uniform tetrahedron vertex, since the decomposition is unique. Its projected distribution therefore agrees for both labels. This survives independent summation over all levels. Thus both the three projected probability measures and their closed supports are the same for every component.

This gives a sharp limitation on point recovery. For any point of F and any two of its coordinates, **every component contains a point with those exact two coordinates**. A third coordinate resolves an uncountable ambiguity.

**Diffraction.** For independent samples X and X′ from the same component, reflecting either tetrahedron changes the sign of its contribution to X − X′. That contribution has a symmetric law by interchange of the two draws. The anchor differences agree as well. It follows that the full vector difference law of X − X′ is common to all components. Its Fourier transform is the ideal intensity |μ̂(ξ)|². This argument applies to the specified probability measures at every real frequency and does not model all physical scattering processes.

## 8. Even the unlabelled shapes are different

Could two apparently different components simply be the same shape moved, reflected or resized? The following calculation rules that out. It also yields a second decoder for a complete unregistered component.

For the normalised Hausdorff mass let Y = X − E[X]. Set Tᵢⱼₖ = E[YᵢYⱼYₖ], the third central moment tensor. Under an orthogonal change of coordinates its squared Frobenius norm, the sum of the squares of all 27 entries, is invariant. Under scaling by s that sum scales by s⁶. Consequently

    J = (sum of the 27 squared entries) / (E[‖Y‖²])³

is invariant under all Euclidean similarities. The denominator is common to all components in the registered unit frame by their identical shadows. Of the 27 entries all but the six permutations of xyz are fixed by the shadows too. Each of the six equals the same number M. Thus J determines |M| when the construction is known.

For a uniform single digit let a and b be its central xyz moments in D₀ and D₁. The finite rational calculation gives

    a = −20728676008579 / 4895680392    ≈ −4234.074602
    b =  31746898193171 / 4895680392    ≈  6484.675398
    b − a = 35³ / 4.

Centring the independent digits separately eliminates all terms involving more than one level. Put R = 91³. Then

    M = Σⱼ c(wⱼ) / Rʲ,     c(0) = a,   c(1) = b.

If the first coefficient is c, M lies in the interval

    [(c + a/(R−1))/R,  (c + b/(R−1))/R].

For c = a this interval is negative. For c = b it is positive. Their absolute-value intervals are disjoint, checked by rational comparisons. So |M| gives both the first bit and the sign of M. Replacing M by RM − c gives the signed tail, determining each subsequent bit in turn. Distinct words have different J. This proves the non-similarity statement for the sets themselves because their intrinsic normalised Hausdorff measures are preserved under similarities.

An unregistered **whole shape** supplies J. A lone point in arbitrary unregistered coordinates does not. Section 4 uses a registered point and requires no moment measurements.

## 9. An unknown zoom depth

For a general word the first m bits disappear when we enlarge a depth-m construction cell. Two different initial words may have the same tail. Here is a subfamily where that loss is reversible.

For each real number α in [0,1], take the binary sequence

    wⱼ(α) = floor(jα) − floor((j−1)α),    j = 1,2,…

These are lower mechanical words. Rational p/q in lowest terms gives a period of q and an ordinary finite self-similar component. Irrational slopes give nonperiodic examples. Use the indicated starting convention for every original object in this subfamily.

Enlarge any depth-m cylinder within K(w(α)) to its native unit cube. This means the addressed copy, equivalently the closure of the open-cell intersection. Approximating any address by a continuation with interior digits proves that equivalence. One obtains the suffix component. Any one of its points recovers its suffix labels by §4. If the first n observed labels contain r ones, then

    r = floor((m+n)α) − floor(mα),
    |r/n − α| < 1/n.

The bound is uniform in the unknown m. The limiting frequency gives α, hence the original component with its prescribed starting convention. This is an exact infinite-data statement. One need not recover m or the old point's position. It also works after errors affecting a set of digits of limiting density zero, since those leave the limiting frequency unchanged.

For a known denominator bound Q, two distinct reduced fractions differ by at least 1/Q². A strict interval of radius 1/n thus admits at most one candidate when n ≥ 2Q². The viewer uses Q = 16 and n = 512. Its test reconstructs the block from the measured point's digits, without passing the hidden depth or original slope to the estimator. For irrational slopes the limit determines the parameter, with no general finite test for exact equality to a given real.

There is also a geometric version. Given **any entire construction cylinder** of a component in this subfamily, as a set up to similarity, apply §8 to recover its suffix without knowing orientation, position, scale or depth. Then use the same frequency limit to recover the original component. This statement concerns full cylinders. Arbitrary crops need not be cylinders.

## 10. What has a precedent

[Drozdov and Tetenov, On the connected components of fractal cubes](https://arxiv.org/abs/2002.02920), already give a three-dimensional fractal cube with uncountably many nonplanar connected components indexed by infinite binary words. Their cross and frame construction is a close precedent for the component decomposition. The general mechanism by which a point determines a component code has a precedent there.

Factoring homometric sets into direct sums with reflected factors is also established. See [Averkov and Langfeld, Homometry and direct-sum decompositions of lattice-convex sets](https://arxiv.org/abs/1412.7676). The last section's frequency argument uses an elementary, classical word construction. The link calculation uses the standard degree interpretation of linking number.

The proposed contribution to investigate is the simultaneous combination of **pairwise linking at every first disagreement, separated pointwise decoding, identical projected masses, identical diffraction and pairwise non-similarity**, with an aggregate of dimension below two. The finite certificate settles the listed discrete inputs. The proofs extend them to the limits. An independent mathematical review and a broader prior-art search would be needed before making a priority claim.

### Reproduction

The files `geometry.py` and `weave.py` implement the triples and masks. Run `python verify.py` with assertions enabled. It checks all cross-colour periodic neighbours, contacts, graphs, rectangles, routes, shadow counts, differing displacement factors and the exact moment inequalities. The file `certificate.json` contains the resulting coordinates. The interactive explorer uses the same certificate. The viewer draws finite cell-centre pictures and can accept rational locations. The proofs concern the infinite sets.
