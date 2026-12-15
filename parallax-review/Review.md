# Parallax Compact · Research assessment and three follow-up results

Prepared for Matt Scherf · 15 December 2026 · Mathematical working note

## My assessment

The strongest supplied result is the intrinsic separation of the two constant components. The original Parallax IV argument distinguished shapes up to rotations, reflections, translations and uniform scaling. A homeomorphism can stretch different parts by wildly different amounts. The new test still distinguishes the objects after that freedom is allowed. It depends only on which points separate the space and where arbitrarily small circles can pass.

The result concerns **Parallax Compact**, the base-39 construction with 612 cells in each mask. It cannot be transferred without further work to the earlier base-91 example with 3,396 cells. I checked that the two Compact archives use identical canonical coordinates. Each standalone manuscript also matches the copy in the corresponding archive.

For a component X define W(X) to consist of those x such that deleting x disconnects X and every relative neighbourhood of x contains a simple closed curve through x. The same point must do both jobs. The reported distinction is

| Binary word | W |
| --- | --- |
| Contains infinitely many zeros | Empty |
| Eventually consists of ones | Countably infinite and dense |

This establishes at least two topological types. It leaves open whether either row contains further types. The eventual-one words form a countable dense subfamily of components. The density of W **inside** each such component is a separate result. In particular no finite prefix suffices to determine the row without a rule specifying the continuation.

I reconstructed the finite transition calculation from the coordinates and obtained every one of the reported 190 transitions per mask, including the same recurrent possibilities. The continuum argument is persuasive. Its most important safeguard is that the finite test is only necessary. An infinite path in the graph need never be promoted into an actual loop. Existence is proved separately with a geometric example.

The stochastic study is careful about its claims. It allows leaf positions to vary at separate spatial nodes while keeping the attachment to the same parent. Within a fixed field of choices it preserves connectedness, linking, separation, the word decoder and the stated dimensions. The older remark about the unresolved unmarked question in the stochastic manuscript describes an earlier stage. The later theorem settles the cross-class comparison for deterministic Compact.

### A qualification about point recovery

A point in the stochastic family still gives its complete binary word. With the field specified, the word gives the component. If the field is unknown, a point generally cannot supply it. For example, retain the whole address of a given point and change a movable leaf in an unrelated retained cylinder. The point and its word stay fixed while a piece of the component changes. A random seed agreed in advance is extra information. This distinction matters for the original aim of recovering a whole object from one point.

## A. The topological distinction appears to survive every offered leaf choice

**Proposed extension.** For every allowed field in the supplied 25-leaf model, the W dichotomy and the countable-density conclusion above hold for all words. This is a draft proof, using the two manuscripts' contact arguments and the finite tests in review.py. No probabilistic exceptional set is required.

### 1. Stable geometric inputs

Each allowed mask is isomorphic as an undirected graph to its canonical mask. There is one vertex for each leaf slot even when its location changes. Each slot has the same single neighbour. All possible sites are strictly interior. The six port cells are unchanged, with degrees 1, 1, 1, 2, 1, 1 in the order −x, +x, −y, +y, −z, +z. None is a movable parent. The two inward neighbours of the +y port are still in directions −y and −z. Each cylinder has at most four contacts, since only a port cell can inherit a contact and the internal degree of such a cell is at most two. Other cells have degree at most four.

The five leaf ports remain endpoints for every suffix. Nested copies through such a port have one exit. For the +y port, at each zero level the bridge from (19,33,28) to (19,34,28) separates its 106-vertex side from the −y and −z ports. Moving leaves leaves this separation unchanged. Applying it at arbitrarily late zeros gives the one-boundary neighbourhoods in the supplied port proof. Thus all six ports are endpoints when there are infinitely many zeros.

For a suffix consisting entirely of ones, the +y port lies on arbitrarily small simple closed curves. The supplied paths of 124 and 42 vertices, and the 15-cell exterior route, all lie in the fixed core. I checked endpoints, adjacency and mutual separation of the two ray paths. At each step choose actual arcs in the current copies along these paths. The two rays proceed into the next +y copy through distinct contacts. Their pieces at successive depths meet only at the appropriate ends, and their diameters tend to zero. They converge to the same +y port. Join the two rays inside the next copy by taking their union through that port, and close them using the exterior route. Repeating inside smaller +y copies gives arbitrarily small curves through that same point. This only uses the path data at each node. Exact geometric repetition is unnecessary.

### 2. A fixed replacement for the movable witness

The deterministic witness uses the leaf (4,15,16), which the stochastic model is allowed to move. On the opposite side of the same parent there is a **fixed** interior leaf (4,17,16). Throughout the envelope its only neighbour is (4,16,16). In an all-one suffix their common point is

    x = ((4,16,16) + (1/2,1,8/19)) / 39
      = (3/26, 17/39, 8/19).

Deletion disconnects the fixed leaf from the rest. This time the shrinking curves lie on the **parent side**, at its +y port. Both facts concern the same x. The leaf is strictly interior, so it cannot be reconnected by contacts outside the enclosing cylinder. Insert this example into any sufficiently deep cylinder of an eventual-one component. Such cylinders fit inside every nonempty relatively open region. This proves density.

### 3. Why the finite obstruction still works

A moving leaf may change which directions occur at a four-contact parent. For that reason I avoided assuming the original four-arm obstruction survives. The following argument only needs the four-contact bound.

Suppose x has a unique address and belongs to W. Let Bₘ be its containing cylinder at depth m. It contains a relative neighbourhood of x. There can be at most four components after deleting x. Indeed, if there were five, take an arc from x into each of five of them. Away from x the arcs are disjoint. At a sufficiently deep Bₘ each needs a different exit, which is impossible. Each punctured Jordan curve lies in just one component. By passing to a subsequence of shrinking curves, choose one puncture component C that carries arbitrarily small curves through x. Colour all remaining puncture components together T.

Take two fixed initial arms from a C-curve and one fixed arm into T. At all sufficiently deep levels they need distinct exits. Proper exit, re-entry and another exit by a single arm would require five contacts in total. Thus between consecutive levels there are two edge-disjoint channels of colour C in the annulus, counting an inherited contact as a direct channel. A contact is a point and cannot be shared. Two channels may pass through the same cylinder. This is why the finite test uses edge capacities. The small curves need not use the chosen arms.

The 210 states record the directions of the C and T contacts, with at least two C, at least one T and at most four altogether. Delete the selected child vertex. Each remaining connected group avoids x and has a single colour. Old contacts force some colours. Allow both choices for groups whose colour is unconstrained. The old ports, the deleted graph up to vertex renaming, and unit edge capacities do not change when leaves move.

There is just one change to the state computation. A selected movable leaf itself cannot support three exits. For a selected parent its one movable child can contribute a new **direction** to the target state. The parent has only one such leaf. Enumerate all its directions. All changes at other vertices amount to relabelling for this step. This enumerates every necessary transition even when different nodes make different choices. The union is allowed to overestimate what any one field can realise.

A renewal occurs if an annular group touches two C contacts of the child. Any sufficiently small Jordan curve through x in colour C forces a renewal at the last depth whose cylinder contains the full curve. An excursion outside the next cylinder joins two distinct contacts in the annulus. This happens at unbounded depths. The finite state walk must therefore eventually remain in a strongly connected component containing a renewal edge.

| Screen | Accepted records per mask | Recurrent blocks containing a renewal |
| --- | ---: | --- |
| Original Compact | 190 | {49}, {203} |
| All allowed leaf directions | 350 | {49}, {153,193,203} |

In the enlarged screen the first block has one internal transition and the second has nine. **All ten use label 1.** The first block forces selected digit (19,38,16) and the second forces (19,34,16), regardless of changes in direction state. Thus every unique-address W point requires eventual ones and eventually constant spatial digits. There are at most countably many such points. State numbers use the ordering of the supplied certificate.

A double-address point is a singleton contact between two same-depth cylinders. If zeros recur, the appropriate ports on both sides are endpoints. A small punctured Jordan curve is connected, so it cannot use both sides. It cannot lie on just one side either, by the endpoint property. All double-address points together are countable because there are only finitely many contacts at each depth. Combining this with the fixed witness gives the proposed extension.

## B. The 25-leaf menus have a precise measurement limitation

I tested every pair of label-0 and label-1 local configurations for equality of the three projected **multiplicities**, using an exact reduction. This is about the two finite masks at a node.

There are 73 possible non-original moves on side zero and 71 on side one. Introduce one binary variable per move, allowing at most one alternative per leaf. Record the change in every projected count in each coordinate plane. The original masks already agree. Equality requires a homogeneous integer linear system in the 144 variables.

Reducing modulo two gives rank 128, hence only 65,536 candidate vectors. Every exact solution occurs among them. Enforce one choice per leaf and recompute all three full integer histograms. The result is **480 pairs**, including the unchanged pair. A separate rational row reduction gave the same total.

For each surviving pair, write P(V) for the generating polynomial of its digits. The vector difference histogram is represented by P(V)P(V⁻¹). Unequal residues on substituting (2, 2⁷, 2²³) modulo 1,000,003 prove inequality with no numerical approximation. For equal residues the script compares complete integer difference histograms. **Only the original pair passes both tests.** The 479 altered pairs with equal projected counts all fail the displacement test.

This is a useful stopping point for this particular local design. It rules out a nontrivial simultaneous local match using the supplied menus. It does not rule out cancellation across multiple levels in a more general spatially dependent model. Nor does it rule out changing which groups of cells may move.

## C. A prototype that restores the measurement identities

**Try moving a bend instead of a leaf.** Compact is built as Dᵢ = G + Bᵢ. Here G has 153 anchors and the two Bᵢ are the alternate tetrahedra in the cube with coordinates 0 and 15. Some anchors are right angles in a chain. For example the two neighbours

    (1,16,6) and (2,16,7)

can be joined through either (1,16,7) or (2,16,6). Both routes have two unit edges. The same change is made at every tetrahedral translate on both sides.

I found 15 such bends that can switch independently. The complete coordinate list is in bends.json. This gives 2¹⁵ = **32,768 possible local anchor patterns**, each retaining 153 anchors and 612 digits per label. All choices off recovers the supplied Compact pair.

The script bends.py checks the combined envelopes of 672 possible positions per label. An old and a replacement bend have exactly the same two neighbours, even with every other possible position present. Their two adjacent vertices have degree two, the affected neighbourhoods are disjoint, all are interior, and the ports, linked cycles and fixed witness remain. The opposite-label envelopes pass the 27-offset separation test modulo 39. Thus the geometric arguments about contacts and linking carry over. All altered directions occur at non-port degree-two cells that cannot be the selected three-exit child in the state screen. The transition data are therefore the original 190 records per label. The parent-side witness and the port arguments apply with the paths renamed through each bend.

### How to keep the measurements equal at infinite depth

Synchronising the eight translates in one mask pair is only the first step. The random choices below those translates must also be coupled.

Number the 153 anchor slots permanently. At each **history of anchor slots**, assign a 15-bit pattern. This can be an independent random choice for each history, frozen before sampling the component. All words and all tetrahedron translates use the same table. Ignore the tetrahedron choices when indexing the table. Different anchor histories can use different patterns at the same depth.

For a fixed table, sample independent uniform anchor slots Iⱼ. The selected anchor Aⱼ depends on I₁,…,Iⱼ through the table. Independently draw the tetrahedral corners Vⱼ uniformly from B indexed by the word bit at level j. The natural equal-address mass in component w is the law of

    X = U + V(w),
    U = Σ Aⱼ / 39ʲ,     V(w) = Σ Vⱼ / 39ʲ.

U need not have independent levels. It is independent of V(w), and its distribution is the same for every word in this table. Each tetrahedron projects to the same four corners once each along every axis. The two tetrahedra are central reflections, so differences of two independent samples also agree in law. Consequently the three projected masses of X and its full vector difference distribution agree for every word. This proves the proposed measurement identity at all depths for the equal-address masses. It does not require agreement between two different tables.

A retained spatial history determines its anchor slots unambiguously given the table and the chosen address. All sums are distinct and opposite-label cells are separated. Therefore this specifies an actual recursive spatial construction. It has correlated descendants across tetrahedral translates. It is a different stochastic process from the independent spatial-node model in the study. I make no identification of the equal-address mass with normalised Hausdorff measure for arbitrary tables.

### What I would do next

1. Have someone independent audit the passage from actual arms to the enlarged finite screen, the fixed witness and the distinction between anchor histories and spatial histories. This is the highest-value check on the new arguments.
2. Decide which kind of point recovery the project wants. A fixed, published table or deterministic generator gives reconstruction from one point with the model known. Recovering a genuinely unknown field from a single point is a new information problem. Independent choices off the point's address make that impossible in the current unrestricted model.
3. For the original Compact classification, compare the all-zero component to the alternating 01 component. Both have empty W. A good first target is the arrangement of cut points within maximal connected pieces without internal cut points, tested by a property independent of named ports or a chosen depth. A difference in finite cell graphs alone would not settle the comparison.

## Scope and reproduction

The scripts read the supplied ZIPs as data and make no changes to them. Run the three commands in this folder using Python 3.10 or later with NetworkX. They default to the user's Downloads folder. An optional directory argument to each script overrides that location.

    python review.py
    python shadows.py
    python bends.py

The checks compare the canonical transition records to the handover, use both flow and bridge tests for edge channels, verify the alternate witness and path inputs, enumerate the local measurement problem, and export the prototype coordinates. The file results.txt records a run. Claims about infinite sets still rely on the mathematical arguments. This is an internal research follow-up with no external peer review or claim of historical priority.

The component decomposition has a relevant precedent in [Drozdov and Tetenov, On the connected components of fractal cubes](https://arxiv.org/abs/2002.02920). The reflected-summand principle occurs in [Averkov and Langfeld, Homometry and direct-sum decompositions of lattice-convex sets](https://arxiv.org/abs/1412.7676). Neither citation establishes priority for the specific combination studied here.
