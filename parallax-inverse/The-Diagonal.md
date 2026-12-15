# Parallax II · The diagonal

**A proposed classification of every positive mass distribution with the diffraction of Thread**

Research draft for Matt Scherf · 14 December 2026 · AI-assisted mathematics. The finite certificates have been computed. The analytical arguments, especially §§5–8, await independent review. No historical priority claim is made.

## The result in pictures

Fit each object into its smallest axis-aligned box. Draw a segment from the low corner to the high corner. Each object passes through that segment exactly once. The position of the hit specifies the whole object.

For Thread the hit is **2/7** of the way along. For Dust it is **4/7**. In base eight the first fraction is 0.222… and the second is 0.444… . Each digit tells the construction what to do at one depth.

There are two parts to the claim. The first is a geometric fact about a family we can construct. The second is an inverse problem. Could a completely unrelated object reproduce the same ideal diffraction? The argument below says that every such probability distribution is already in the family, up to translation.

## 1. Precise statement

Let μ be the equal-weight measure of Thread defined in §2. Keep the spatial axes, scale and frequency calibration fixed. By diffraction we mean the function |μ̂(ξ)|² for **every** frequency vector ξ in real three-space. Equivalently we know the probability law of the vector difference of two independent points. An angular average or a finite photograph supplies less information.

**Classification, subject to the proof below.** Let ν be any Borel probability on real three-space with that diffraction. Translate its support so the three coordinate minima are zero. There is exactly one sequence d₁,d₂,… over {2,3,4,5} such that ν after translation is the independent digit measure of §2. Conversely every such sequence works. We make no initial assumption of a grid, self-similarity, or equal weights for ν. The object being recovered is the mass distribution and its closed support. Arbitrarily added massless decorations are outside the question.

**Consequences for the normalised support.**

- Its box is the unit cube. Its unique body-diagonal hit is (t,t,t), with t = Σ dⱼ 8⁻ʲ.
- All solutions with the same registered coordinate shadows as Thread use only 2 and 4. Even the binary support of one axial projection suffices to impose this restriction after box registration.
- **Thread is the unique connected solution sharing those shadows and the full diffraction.** With diffraction alone the connected solutions use only 2 and 5.
- Every solution is determined by a single additional scalar third moment in one oblique view. This is an exact-data assertion with a demanding precision requirement.
- No continuous change of shape joins Thread to Dust at fixed full diffraction, even if the shadows are allowed to vary. Translations are free.

Sections 2–4 and the direct calculations in §§9–10 apply to the constructed family independently of the completeness argument.

## 2. Four choices at each depth

A three-character string denotes a coordinate triple. Form A by adjoining all cyclic coordinate permutations of the following ten triples and discarding duplicates.

    011 021 112 122 135 142 152 222 225 235

Let B = {000,022,202,220}. Write A′ = 555 − A and B′ = 222 − B, with subtraction componentwise. A has 28 points and B has four. For sets U,V write U + V for all sums of a point from each. Use the following masks.

| Digit | Mask | First face graph | Name |
| --- | --- | --- | --- |
| 2 | A + B | 112 together | Thread |
| 3 | A′ + B | 97, 5, 5, 5 | Reflected Dust |
| 4 | A + B′ | 97, 5, 5, 5 | Dust |
| 5 | A′ + B′ | 112 together | Reflected Thread |

Reflection here means central inversion in the cube. All 112 sums in each row are distinct. Write Dᵢ for the mask in row i. At depth j draw a digit vector Vⱼ uniformly from D indexed by dⱼ, independently of the other levels. The measure is the law of

    X = Σ Vⱼ / 8ʲ,    j = 1,2,…

The support K(d) consists of all such series. Every cylinder is a scaled translate of the support for the remaining tail. The constant code 222… defines μ. Periodic codes are exactly self-similar by grouping a period. General codes give level-dependent constructions. The dimension of every support is log(112)/log(8) by the disjoint grid interiors, uniform cylinder probabilities and the ball estimate from the first study.

**Why the diffraction agrees.** Each digit is the sum of two independent uniform draws. Reflecting either summand negates the difference of two copies of that summand. Interchanging the copies shows this has the same law. Add over levels. This is the easy direction of the theorem.

## 3. Geometry and connectivity

Every mask reaches both extremes in all coordinates. Repeating a choice that reaches a given extreme proves the box statement, even for changing masks. No digit has two extreme coordinates in {0,7}. A point of a tail therefore never lies on an enclosing cube edge.

Each Dᵢ contains just one digit of form (a,a,a), namely (i,i,i). A point (t,t,t) with ambiguous base-eight coordinates would have all three streams eventually extreme, which is excluded. Its three unique streams must coincide. This proves the one-hit claim and identifies t. In particular different codes have different supports.

Project along x onto the yz plane. D₂ and D₄ give exactly the same 44 transverse pairs with the same multiplicities. Inverting the anchor produces their reflection for D₃ or D₅. The original pair list contains (1,1) and its reflection does not. At a first discrepancy of anchor orientation, take any accepted common transverse prefix, choose a transverse pair available only on one side and continue strictly inside its square, for example along the diagonal of the remaining tail. This point cannot belong to the other shadow. Cyclic symmetry gives the other axes. Thus matching even one registered coordinate silhouette of Thread is equivalent to using only 2 and 4. For those codes all three projected **measures** agree as well.

### How the digits decide the topology

Join neighbouring retained cells sharing a face. At every interface the next mask offers exactly two matched transverse positions. They continue indefinitely, so these are genuine contacts of the limit. Edge and corner adjacency never gives a contact.

Call 2 and 5 the connected choices, and 3 and 4 the breaking choices. At a connected step every parent is replaced by a connected face graph. At a breaking step the 97-cell group can receive up to three five-cell groups from adjacent parents. Each five-cell group can reach only one neighbour, always its 97-cell group. In D₄, the group 621, 713, 721, 722, 723 is responsible for positive x. The matched negative x digits 013 and 023 are in the large group. Cycle coordinates for the other axes. D₃ reverses all directions. These facts are checked directly in check.py.

Let e₀ = 0 and eₙ = 150 · 112ⁿ⁻¹ + 2eₙ₋₁. This counts the face joins, since every parent has 150 internal joins and each old join creates two. There are three cases.

1. **No breaking step.** Every finite face graph stays connected. The nested closed cube unions give a connected limit. Shrinking connected cylinder covers give local connectedness and hence path connectedness.
2. **Last breaking step j.** Every level-j cell has connected tail. Each old join merges one distinct five-cell group into one large group, by two edges. The number of components is exactly 4 · 112ʲ⁻¹ − eⱼ₋₁. This is 4 at j = 1 and 298 at j = 2.
3. **Infinitely many breaking steps.** At each such step every connected subset fits into one group lying in at most four neighbouring parent boxes. Their diameters tend to zero. There are no isolated points, so the result is a Cantor set.

This proves the connectedness test. In particular only 222… is both connected and compatible with the original shadows. It contains the linked curves constructed in the first Parallax study.

## 4. The precise obstacle to other solutions

The remaining issue is substantial. The finite reflection trick constructs examples. By itself it cannot rule out measures with arbitrary dependence between scales, or with a different geometry altogether.

Use complex Laplace variables z = (z₁,z₂,z₃) and the bilinear dot product. Write

    p(z) = (1/28) Σ_{a in A} exp(a · z)
    q(z) = (1/4)  Σ_{b in B} exp(b · z)
    F(z) = ∏_{j≥1} p(z/8ʲ) q(z/8ʲ).

F is the Laplace transform of μ. Let G be the transform of a proposed ν. The difference law is compactly supported. For any two support points of ν, their difference belongs to the support of that law by independence and positivity. Fixing one of the points bounds the entire support, so G is entire and of exponential type. Equality of Fourier intensities gives equality of the difference laws by uniqueness of characteristic functions. Taking the complex Laplace transforms of those compactly supported laws gives

    G(z) G(−z) = F(z) F(−z).                                      (1)

On every compact set the tail deviations of the factors from 1 are O(8⁻ʲ). The products converge normally and have no additional zeros. In any bounded region only finitely many factors have zeros.

For each j there are two pairs of factors, p(±z/8ʲ) and q(±z/8ʲ). We will show that each zero hypersurface must be taken as a whole, and the hypersurfaces in the list are all distinct. This forces exactly one choice from each pair.

## 5. The anchor cannot split

Let P(x,y,w) be the polynomial with exponents A and coefficient 1 at each exponent. We need its irreducibility over the complex numbers. The following certificate avoids relying on a numerical factorisation.

The Newton polytope H is the convex hull of A. The Newton polytope of a product is the Minkowski sum of those of its factors, by taking leading forms in each direction. This is the classical Newton-polytope method described by [Gao](https://www.math.clemson.edu/~sgao/papers/polytope_irr.pdf).

Suppose H = U + V for lattice polytopes. Each vertex h decomposes uniquely into exposed vertices u(h) + v(h). Exposing any edge [h,k] shows the corresponding summand increments are parallel to that edge, possibly zero. Thus u(k) − u(h) = λₑ(k − h) with 0 ≤ λₑ ≤ 1. Around each facet, the oriented increments sum to zero.

There are 15 vertices, 33 edges and 20 facets. Start with the primitive edge 011–021. Subtract its coefficient times the identity assignment from all increments. That edge now has zero increment. On a facet where only one unknown edge or two nonparallel unknown edges remain, closure forces those increments to vanish too. The following ordered list of outward normals propagates to every edge. Coordinates in this list are signed integers.

    (−4,0,1)  (−1,0,−1)  (−11,3,2)  (−1,−1,−1)
    (−1,−1,0)  (0,−1,−1)  (0,1,−4)  (1,−4,0)
    (2,−11,3)  (3,2,−11)  (−2,−1,1)  (−1,1,−2)
    (0,0,1)  (0,1,0)  (1,−2,−1)  (1,0,0)
    (0,3,2)  (2,0,3)  (3,2,0)

The verifier enumerates supporting planes from triples, intersects facets, checks this propagation and also finds rational rank 32 for the 60 × 33 closure matrix. Both calculations give a common λ. Since the starting edge is primitive and the summand vertices integral, λ is zero or one. The vertex graph is connected and every summand vertex occurs in a generic exposure. Therefore one summand is a point. P has no common monomial factor, since every coordinate has minimum exponent zero. It follows that P is absolutely irreducible, including up to units in the Laurent ring.

## 6. Why the zeros still hold together after exponentiation

Ordinary polynomial irreducibility does not suffice here. Passing to logarithmic coordinates can split a zero set. We check connectedness explicitly.

**Anchor.** In the torus (ℂ excluding 0)³ the regular locus of P = 0 is a nonempty smooth open subvariety of an irreducible complex variety. It is path connected, by Euclidean connectedness of irreducible complex varieties ([Mangolte, Theorem 1.4.5](https://www.i2m.univ-amu.fr/perso/frederic.mangolte/VAR-ENGLISH-2019-12-11.pdf#page=58)) and local path connectedness. The regular locus is dense.

The full inverse image of this locus under componentwise exponential is also path connected. Indeed P(0,y,w) = yw(1+y). At (0,−1,1) the y derivative is −1. With w = 1 the implicit function theorem gives a smooth branch y(x) near −1 as x circles zero on a sufficiently small circle. This loop lies in the regular torus locus and winds (1,0,0) times in the coordinate circles. Cyclic symmetry supplies the other two generators. Paths to a common basepoint do not change these winding vectors. Consequently lifted paths can be adjusted by every logarithmic period 2πi times an integer triple. This joins any two lifts. The exponential is locally biholomorphic, so the regular points are simple zeros and remain dense upstairs.

**Tetrahedron.** After the invertible linear substitution (u,v,w) = 2(z₁+z₂,z₁+z₃,z₂+z₃), the equation is

    1 + exp(u) + exp(v) + exp(w) = 0.

The underlying affine plane in the torus is smooth and irreducible. A small circle of its first coordinate around 0, with second coordinate 1 and third equal to minus 2 minus the first, gives winding (1,0,0). Permutation gives the other two. The same lifting argument works. Linear inversion preserves the result. This check is important because the original tetrahedron uses even exponents.

The two arguments give connected dense regular loci upstairs for every scaled and reflected factor.

## 7. The factors at different levels are distinct

Compare any two factors by choosing an integer r at least as large as both levels and putting Xᵢ = exp(zᵢ/8ʳ). Both become Laurent polynomials in X. For a level j their exponents have been multiplied by 8ʳ⁻ʲ, possibly negated.

Each such Laurent polynomial is irreducible up to a monomial. Otherwise the regular zero locus upstairs would split into disjoint open parts belonging to its distinct nonunit factors, or a repeated factor would give an entire component of nonsimple zeros. To spell this out, a nonunit irreducible Laurent factor has zeros in the torus, with a dense regular part outside the other factors. The exponential map is surjective and locally invertible. A repeated factor contradicts density of simple zeros there. For two distinct factors the simple locus meets both, never at their intersection, contradicting connectedness.

The coordinate widths of the exponent sets are 5 · 8ʳ⁻ʲ for the anchor and 2 · 8ʳ⁻ʲ for the tetrahedron. They distinguish types and levels. At fixed type and level neither exponent set is a translate of its negative, as is checked by comparing with its reflection in its bounding box. Thus none of these Laurent polynomials are associates. Distinct irreducible Laurent hypersurfaces have intersections of complex dimension at most one in this three-dimensional torus. Their singular sets also have dimension at most one. The same bounds hold locally upstairs.

## 8. Exhaustion of all solutions

Restrict (1) to the connected regular locus of a single factor. By the identity theorem on a connected complex manifold, either G(z) or G(−z) vanishes identically there. Both cannot do so. There are simple points off all other factors by local finiteness and §7. At each such point (1) has a simple zero. Reflecting interchanges the two sides of the choice. Therefore G takes exactly one of each opposite pair.

Form H from those choices, using the actual digit reflections 555 − A and 222 − B. These add only nonzero exponential factors to the chosen negative signs. H is the transform of one of the probability measures in §2. It has the same product identity as G.

Here is a way to avoid assuming a global division theorem at singular points. Take the union of all pairwise intersections and singular loci. A dense set of **complex** lines through zero avoids this union. Indeed the origin is outside it, and each exceptional set has complex dimension at most one. In the common exponential coordinates of §7 each is locally a lift of an algebraic curve or isolated points. The smooth curve pieces have countably many real two-dimensional charts, and their singular remainders have smaller dimension. Their images under projectivisation have measure zero in the real four-dimensional space of complex line directions. This follows by restricting the smooth maps to countably many compact chart pieces. A countable union still has measure zero.

On any avoiding line z = sw, where s is complex, G and H have precisely the same zeros with the same multiplicities. At a zero of the product only one ambient factor is present. The product has nonzero ambient gradient, so at most one of G(z) and G(−z) can vanish there. The assignment just proved tells which one, and H has the same assignment. The nonvanishing opposite factor then gives the exact order on the line via (1), even if the line is tangent. Both transforms equal 1 at the origin and have exponential type on the line. The one-variable Hadamard factorisation theorem gives

    G(sw) = exp(s c(w)) H(sw).

Differentiating at zero gives c(w) = w · (mean of ν − mean of the measure of H). The same real translation vector therefore works on all these lines. Continuity extends the identity to every complex z. Uniqueness of characteristic functions now identifies the measures up to that translation. The unit box fixes it. Section 3 gives uniqueness of the code.

This completes the proposed proof. The reasoning uses established phase-retrieval methods. See [Grohs, Koppensteiner and Rathmair, Theorems 3.7 and 4.6 and equation (26)](https://arxiv.org/pdf/1901.07911#page=30). Their compactly supported function results motivate the argument. Here we work directly with probability measures, which may be singular.

## 9. The family itself is a fractal

For two different codes let n be the first differing position. Their diagonal tails always lie in [2/7,5/7]. Consequently

    (4/7) 8⁻ⁿ ≤ |t − t′| ≤ (24/7) 8⁻ⁿ.

The common prefix implies Hausdorff distance at most √3 · 8¹⁻ⁿ. For a lower bound, the first diagonal point is in a level-n cube absent from the second object and is at least (2/7) 8⁻ⁿ from the cube boundary. Thus t ↦ K is bi-Lipschitz in the Hausdorff metric, meaning that it distorts all distances by at most constant factors in either direction.

The set of all positions t is an ordinary four-map Cantor set of dimension log(4)/log(8) = **2/3**. The space of possible supports, measured by Hausdorff distance after box registration, has that same dimension. The connected subfamily uses {2,5} and has dimension **1/3**. The subfamily matching the original shadows uses {2,4} and also has dimension **1/3**. Their intersection is the single Thread object.

The dust solutions are dense, since any finite prefix can be followed by all fours. They have full probability under independent uniform choices of the four rules. Solutions with finitely many connected components are also dense, by appending all twos. No finite prefix can decide between them without a restriction on the tail.

The Cantor parameter forbids nonconstant Hausdorff-continuous motion at fixed diffraction after registration. There is also no nontrivial weakly continuous deformation of the probability measures modulo translations. After subtracting the mean, the measures are a continuous injective image of the compact space of codes, by the uniform tail estimate and uniqueness up to translation. They are therefore homeomorphic to that Cantor space. Along a weakly continuous path of uncentred solutions the mean is continuous too. Locally a fixed bounded ball carries positive mass by weak continuity and all supports have diameter at most √3, giving a common local bound. Only the translation can vary continuously.

### A shorter independent obstruction to continuous motion

The no-motion result does not require the classification. For a weakly continuous path with the fixed difference law, subtract the continuously varying mean as above. Fix any real direction u and let gₜ(s) be the one-variable Laplace transform of the centred projection onto u. These functions vary locally uniformly in complex s by bounded support. Their product gₜ(s)gₜ(−s) is fixed and nonzero at zero.

Take a small circle isolating any one zero of this fixed product. No gₜ has a zero on the circle. By the argument principle, the number of its zeros inside, with multiplicity, is locally constant in time and therefore constant. This holds for every product zero. The functions gₜ thus have identical zeros with multiplicities. The one-variable factorisation argument in §8 leaves only an exponential of a linear function, fixed by mass one and mean zero. All projected laws are constant. Taking every u fixes the centred measure itself. This argument applies to any compactly supported probability with fixed full vector autocorrelation.

## 10. A second way to read the point

Looking down the body diagonal, measure distance down the image along the direction (1,1,−2), using the unnormalised coordinate h = x + y − 2z. This vector is perpendicular to the viewing direction. For the probability mass, compute

    M = 14 · E[(h − E[h])³].

The axis calibration matters. A unit-vector coordinate must be multiplied by √6 first. On a single unscaled mask the four possible values are

| Digit | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- |
| Coefficient c | −75 | +411 | −411 | +75 |

Independence and centring eliminate all mixed terms across levels. Hence M = Σ c(dⱼ) / 512ʲ. Multiply M by 512. Exactly one coefficient lies within 411/511 of the result. Subtract it and repeat. The smallest gap between coefficients is 150. The four infinite constant codes have moments c/511.

If the first disagreement occurs at position n, then

    (150 − 822/511) 512⁻ⁿ ≤ |M − M′| ≤ (822 + 822/511) 512⁻ⁿ.

Combined with §9, the Hausdorff distance is comparable to the cube root of the moment difference. That exponent is sharp along arbitrarily long common prefixes. The moment encodes the entire object within this diffraction class, while each extra level requires roughly nine more binary places of precision. Finite samples, a tone-mapped display and a photograph cannot supply infinite precision.

## 11. What is checked and what remains open

The companion program check.py uses only integers and rational arithmetic for its mathematical checks. It enumerates the four digit sets, their ordered displacement histograms, face graphs, matched positions, diagonal digits, axial shadow counts, 16 two-level combinations, 1,364 periodic codes and the anchor polytope certificate. It does not machine-verify the analytic continuation, lifting or completeness proof.

The direct construction of homometric self-similar measures has precedents, including [Troscheit, §8.2](https://arxiv.org/pdf/2610.16339#page=20). Reflection of a summand is classical [direct-sum homometry](https://arxiv.org/pdf/1412.7676#page=2). The research claim to examine is the exhaustive classification for this particular singular measure, its diagonal parametrisation, and the resulting uniqueness from connectivity and a shadow. A targeted search found no matching classification for this construction. It does not establish priority. The first review should focus on §§6–8, independently of the elementary geometric conclusions.
