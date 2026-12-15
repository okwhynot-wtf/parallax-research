# The address of a component survives stretching

**Parallax Compact · Research note for Matt Scherf · 15 December 2026**

## What changed

The two-path study found a quantity that stayed stubbornly fixed at four. Even adding 59 independent cycles did not create a fifth independent link. That stability makes the quantity useful as a reference. When two words first differ, the four links occur separately in **every** cell they still share. Counting independent links reveals how many generations they shared.

A second argument uses the junction counts from [What Parallax remembers after stretching](reference/Research.md). The link count supplies an unlabelled binary tree. The junctions tell us which way to read most of its branches. A separation test on four linked rings orients its root.

**Main proposed result.** Let F be the union of all components of the original base-39 Compact construction, with its actual embedding in three-dimensional space. If a homeomorphism of the surrounding space takes F onto itself, then it takes **every component onto itself**. Thus the whole infinite binary address of the component containing a marked point can be read from the surrounding linked family even after arbitrary ambient stretching. The construction convention is fixed. No coordinates, length standard, axes, named ports or initial digit labels are given to the decoder.

This is a result about how the components sit together in space. It allows motion of points within a component. It leaves open whether an isolated component, considered solely as an abstract topological space, determines its own word. It also leaves open the case of a homeomorphism of F that need not extend to the ambient space.

| Model, with a fixed field for the full family | Shared prefix length | All digits |
| --- | --- | --- |
| Original Compact | Yes | Yes |
| Earlier coordinated 15-bend field | Yes | Yes |
| All two-path layouts, including the 67-cycle example | Yes | Open in general |
| Two-path layouts with eight cycles and the original final step of path two at every node | Yes | Yes |

The last row allows **704,718,614,097,882,075,243** local recipes. The field can choose separately at each anchor history, with all tetrahedral translates and words sharing the choice as in the supplied study. The result also respects the addresses under an ambient equivalence between any two families covered by the full decoder.

This is a proof draft with finite checks. The terms “yes” in the table refer to what the arguments below establish, subject to review. Historical priority and peer review are outstanding.

## 1. What is observed

A component K_w is specified by a binary word w. At each level use a 153-point scaffold plus the four corners of the parity tetrahedron selected by that digit. Divide by 39 per level. In a varying field the same history of anchor choices gives the same scaffold across words. A given history can equivalently be indexed by the successive slot numbers once a deterministic order of the slots has been fixed.

The proofs use the fixed port and separation facts. At every level, neighbouring cells in a component meet in a single point, face contacts only, with no triple intersections. The six matched port digits are the unique matched face pairs. Opposite-label envelopes are separated even allowing shifts by one in any coordinate modulo 39. Therefore two components that first differ at level k+1 have **disjoint unions of closed grid cubes** at level k+1. Indeed, touching cubes would force their final digit triples, reduced modulo 39, to be within one step in every coordinate.

Each primitive graph is connected because it contains a copy of the original graph with its two paths rerouted. Replacing graph vertices by connected graphs preserves connectivity. The shrinking covers thus give compact connected, locally connected cylinders, hence arcs between their points. A fixed bit separates the two possible alternatives into disjoint closed sets, so the K_w are exactly the connected components. See [the preceding proof, Section 1](reference/Research.md) for the cover argument.

The matched digit degrees remain 1, 1, 1, 2, 1, 1 in both full corridor envelopes as well as in the 15-bend envelopes. A port whose nested cells all have one exit cannot be interior to an arc in its cylinder. Two arms would need the same exit. In every contact at least one of the two sides is such an endpoint. These facts hold for every suffix, including eventual ones.

## 2. An ambient ruler for all two-path layouts

For distinct components X and Y take any two finite lists of oriented simple closed curves, one list in X and one in Y. Form their matrix of pairwise linking numbers. Define L(X,Y) as the supremum of the ranks of these matrices over the rationals.

The definition works for continuous curves. Use the degree of the map from the parameter torus to the unit sphere sending a pair of points to their normalised difference. The space of ordered pairs of distinct points of three-space is homeomorphic to the product of three-space, a positive radius and a sphere. A homeomorphism of the ambient space acts by a common sign on its second homology group. Hence it preserves all these ranks, even if it reverses orientation. No smoothness is needed. The [Gauss map formulation of linking](https://math.mit.edu/documents/spur/2015zhou.pdf) provides background.

### Reduction at the first differing digit

Each curve can be replaced for linking purposes by a closed walk on the cell centres at the separation level. There are finitely many contact points, and a simple curve meets each at most once. Between successive encounters the curve stays in one cell. Straighten each piece through that cell's centre by convexity. Move used transitions to the centres of the common faces, retaining the paths within the two incident cubes. An encounter that stays on the same side gives no transition. The opposite union of cubes is disjoint throughout. Linking is additive on these walks.

Conversely, each simple graph cycle lifts to a simple closed curve. Join the two required contacts by an arc in each cell. No unused contact can cause an extra intersection since one of the two sides is an unselected endpoint. No three cells meet. Straightening gives back the graph cycle up to homotopy away from the other component. Since simple graph cycles span the cycle space, the finite linking matrix on any cycle bases has exactly the rank L(X,Y).

### The estimate

Suppose the common prefix has length k, allowing k = 0. Put N = 612^k and let P be the common depth-k contact graph, with a single vertex if k = 0. At separation each vertex of P receives two child graphs, one on each side. They have the same scaffold there. Every edge of P has exactly one joining edge in each graph.

Each local pair has linking rank four. This follows by inclusion between the fixed core and the entire envelope, both of rank four. For cycles in different parent cells the rank contribution is zero because their straightened polygons lie in disjoint parent interiors. Thus the part of the full matrix pairing local cycles against local cycles has rank exactly 4N.

On each side, additional cycle dimensions equal the cycle rank β(P) of the common parent graph. This follows either by contracting each connected child graph or by subtracting local cycle ranks from edges minus vertices plus one. Appending those rows and columns can add at most 2β(P) to the rank. As P is a connected grid graph of degree at most six, β(P) ≤ 2N+1. We have proved

    4N ≤ L(X,Y) ≤ 4N + 2β(P) ≤ 8N + 2.

The next interval begins at 4 × 612N. The intervals are disjoint, giving an exact decoder for k without knowing β(P) or the precise extra rank.

| Shared digits | Guaranteed lower bound | Upper bound |
| ---: | ---: | ---: |
| 0 | 4 | 4 |
| 1 | 2,448 | 2,582 using the supplied maximum of 67 cycles |
| 2 | 1,498,176 | 2,996,354 using only the grid bound |
| 3 | 916,883,712 | 1,833,767,426 using only the grid bound |

The upper bound in the second row can be replaced by the coarser 4,898 without using the supplied census. The proof requires no assertion that all linking comes from local cycles.

For each j, grouping components whose common prefix length is at least j recovers exactly the depth-j cylinders **of words**, without orienting their binary branches. These classes are sets of components. They are distinct from spatial cells inside a component.

### Computational check

[linking.py](linking.py) uses signed edge incidences of fundamental cycles of a spanning forest, with exact sparse elimination over the rationals. It checks the entire matrix from three cyclic projection axes and both signs of a quarter-cell displacement. The displacement avoids projected vertices while preserving disjointness by the separation margin. With a fixed viewing direction the signed crossings at which one colour is above the other give the linking number up to a common sign. The check gives the following results.

| Pair | Number of cycles in each basis | Rank |
| --- | ---: | ---: |
| Fixed two-path core | 8 | 4 |
| Original Compact | 8 | 4 |
| Entire two-path envelope | 7,118 | 4 |
| Fixed part of the 15-bend model | 8 | 4 |
| Entire 15-bend envelope | 68 | 4 |

The finite core and envelope strategy belongs to the supplied two-path study. The passage to the limiting curves and the rank interval across arbitrary common prefixes are the steps used here to recover the tree.

## 3. Which layouts admit the junction argument?

We now restrict to the three rows of the first table with a full decoder. This section describes exactly what we need from the earlier [junction argument, Sections 2–6](reference/Research.md), and checks what changes for the new paths.

For distinct points x,y in a component X, write x ~ y if there are three simple arcs joining them whose interiors are pairwise disjoint. Include equality. Call a component bounded for this test when the sizes of finite sets whose points are pairwise related have a finite upper bound. Both definitions use only the topology of X.

For words with infinitely many zeros, the preceding argument shows that the nonsingleton classes of ~ are exactly the stabilised groups of junctions. Write C₆ and C₈ for the numbers of classes of sizes six and eight. They may be infinite. Here is the key mechanism.

* A primitive graph is a cactus with eight vertex-disjoint rings. In refining a cyclic block, keep within each replacement graph all simple paths between the required ports. A two-attachment ring creates a new pair of junctions. A trivalent meeting either continues at a Y or splits into a triangle of three junctions. A pair at birth is separated from other groups by a two-edge cut which persists at later levels.
* For a fixed birth, growth stops after a finite time on every word with infinitely many zeros. Its successive Y centres define the limiting junctions. The finite cubic networks lift by routing through smaller and smaller Y cells. Conversely a triple of arcs can be detected by a subdivision in sufficiently fine contact graphs with its two branch cells arbitrarily close to the desired ends. Since the ends have positive distance, a common birth for them must have bounded depth. A subsequence fixes that birth and then the two stabilised members. This gives the intrinsic classes. These are the two directions proved in Section 5 of the preceding note.
* If a word ends in ones forever, it fails the boundedness test. An FG birth followed by as many consecutive ones as desired gives arbitrarily large finite cubic networks. They can be lifted without waiting for a stable Y. Inside any degree-three cell join two selected ports by an arc and join the third to its first meeting with that arc. If the third lies on the arc, use it as the centre. Only an interior port of the arc can have a zero-length leg. At least one side of each contact is an endpoint, so neighbouring centres cannot coincide and unused contacts cannot create intersections. These networks have three independent routes between any two branch points. This also explains why the eventual-one case needs no hypothesis about the older cut-point test.

### A large class of permissible reroutings

Use just those layouts with **eight cycles per mask** and with the second path ending in the original step from (19,15,19) to (19,16,19). There are always 612 vertices. The old fixed graph plus the consecutive edges in each translated replacement path supplies a connected spanning copy of the old graph by matching path steps. The eight-cycle condition leaves no additional edge. All rings are fixed and the two paths are off the rings. Their interiors have degree two. The matched ports and the degree-four ring sites are unaffected.

A change at a path endpoint can alter an incident direction. We therefore check the complete list of trivalent transitions. Use digits 0 through 5 for −x, +x, −y, +y, −z, +z. The seven original trivalent sets A through G were 013, 015, 024, 135, 234, 245, 345. The new possibilities are H = 125, I = 145 and J = 123.

In the original coordinate graph the only Y centres at a path endpoint, over this enlarged list, are B at the final vertex of path one and J at the final vertex of path two, in a suitable translate. J is fixed. A B output can acquire directions 015, 125 or 145 by the three possible incoming directions of path one. No Y uses the starting endpoints. Every triangle and two-attachment ring has its junctions off these changes. [address.py](address.py) checks the input sets, locations and outputs by extending the core calculation in the reference package. The only new input rows are

| Input | Following 0 | Following 1 |
| --- | --- | --- |
| H | B, H or I | J |
| I | J | C |
| J | C | J |

The output alternatives B, H or I also apply anywhere the original table gave B. Each of B, H, I, J and C can only lead to another nonsplitting state. All Y centres are still strictly interior. Thus a given group's size obeys exactly the original rule. The 15-bend version already had its own envelope check and needs no extra states.

For clarity, a *birth at d* means a pair first created at the d-th replacement, with d ≥ 2. The following bits begin at d+1. The possible pairs and final sizes are

| Pair | Bits immediately after birth | Size |
| --- | --- | ---: |
| AD | starts with 1 | 2 |
| AD | 0, followed by exactly r ones | 2^(r+2) |
| EF or FG | exactly r leading ones | 2^(r+1) |
| EG | exactly r leading ones | 2^(r+2) − 2 |

At depth d there are at least 20 × 612^(d−2) births of each of AD and FG, because twenty protected straight ring vertices in each preceding primitive copy have directions 01 and each 01 core supplies both pairs. All births combined number at most 8 × 612^(d−1). These are simultaneous bounds even for different layouts at different histories.

### Counting layouts

[routes.py](routes.py) reconstructs the two greedy corridors from the original paths and the reference anchors. It recovers 584 and 564 sites and the two supplied route counts. Their product is 17,139,158,536,006,615,612,998. The original indices and the two masks of the 67-cycle example are checked using the supplied path indices.

For the eight-cycle count it suffices to forbid all additional edges. Check the four translates on side zero. The full counts of displacement vectors agree on the two sides by reflection of the tetrahedra, so the edge total on the other side follows. A translated interior site touching the fixed core anywhere except a consecutive endpoint is forbidden. Record an incompatibility for any two interior sites that would create an edge other than a consecutive path step. On one monotone path incomparable sites cannot both occur. For a single translate a unit step between selected sites of that path is automatically consecutive.

Count paths by dynamic programming over the directed acyclic graph of increasing unit steps. Remember the current site and the subset of conflict sites visited. Reject internal conflicts. Join the two terminal histograms only across compatible subsets. One extra filter fixes the last step of the second path. The resulting exact counts are

| Test | Number of route pairs |
| --- | ---: |
| Eight cycles, reproduced from the study | 827,709,793,791,258,711,012 |
| Eight cycles and the specified last step of path two | 704,718,614,097,882,075,243 |

The filter is a sufficient condition for the proof. The remaining layouts might also admit a decoder. The counts concern local recipes, with no implication that each recipe is a different topological type.

## 4. Reading every position from the fourth onwards

The observation we need is about **the last 1**, wherever it occurs. No initial zeros are required.

Retain as probes just the components that pass the boundedness test and have finite C₈. They are exactly the words with finitely many ones. Indeed eventual ones are excluded by unboundedness. With infinitely many zeros, every maximal run of ones ending at position e ≥ 4 yields eight-point groups. There is just one possible birth depth for each such end,

    d = e − 2.

For a run of length one, AD is born before the zero preceding that run. For a longer run, EF or FG can use the final two ones. These cases exhaust size eight. Thus infinitely many finite runs give infinitely many such groups. Words with finitely many ones have bounded group sizes and only finitely many qualifying births.

If C₈ = 0 on a probe, there is no 1 in any position from four on. Otherwise let e be the latest end. By the supply estimates for its d and summing over possible earlier births,

    20 × 612^(d−2) ≤ C₈ < 9 × 612^(d−1).

Different d give disjoint intervals. The count therefore determines e. Put E = e in this case and E = 3 when C₈ = 0.

Now take the component whose label is sought and its depth-j class in the unlabelled tree, for any j ≥ 4. Its j-th digit is zero **if and only if** that class contains a probe with E < j. In one direction extend the given j digits by zeros forever. In the other direction every probe with a 1 in position j has E ≥ j. This determines all later bits even for a target that is itself unbounded or eventually all ones. In particular every depth-three class has a unique probe with all bits zero from position four on.

## 5. Orienting the next two branches

Work inside either of the still unlabelled first-digit halves. It contains four depth-three classes. Denote the second and third bits by b and c. They can be discovered without knowing the first bit.

First consider the unique probe in each class whose tail from position four is all zero. Only an EG birth at depth two followed by exactly one 1 can give a six-point group. The initial ring incidences give 28 EG births on input 1 and none on input 0. Consequently exactly one of the four probes has C₆ = 28. This identifies class 11, and the other class sharing its depth-two prefix must be 10.

In the remaining two classes, b = 0. Use the unique probe whose tail from position four is 1000… . Any six-point group must come from EG at depth three, since b = 0 precludes the depth-two EG birth. Here are uniform bounds distinguishing c.

* For c = 0, only direction pair 03 supplies EG among the states present at depth two. No fresh ring has that pair. The eight inherited blocks together have 18,064 vertices counted by block incidence and 18,320 edges. Those numbers come from substituting the original direction pairs at depth one. They are unchanged under the permitted graph isomorphisms. Two 03 vertices cannot be adjacent within their block because neither has a direction opposite to the other's. They therefore use two different edges apiece, without sharing any. The upper bound is **9,160**.
* For c = 1, consider only the primitive rings in the yz planes. At least 4 × 612 − 256 of them are fresh, since exactly 256 rings of all kinds are absorbed at depth two when b = 0. Each fresh yz ring has six 23 vertices and each supplies an EG birth. The lower bound is **13,152**.

The two intervals lie on opposite sides of 10,000. This identifies 00 and 01. For comparison, the original masks give the following exact numbers.

| Bits two and three | C₆ with tail 000… | C₆ with tail 1000… |
| --- | ---: | ---: |
| 00 | 0 | 568 |
| 01 | 0 | 22,064 |
| 10 | 0 | 568 |
| 11 | 28 | 22,232 |

This leaves just the global interchange of the two first-digit halves.

## 6. The first digit is recorded in the arrangement of links

Take the unique probe whose bits from position two on are zero in each of the two halves. Call them X and Y, without an ordering. This step uses the way the curves sit in the surrounding space.

![The ring separation test](Separation.png)

The diagram condenses the connections relevant to deletion of one linked ring. The highlighted rings are examples. The test on X asks whether there exist three disjoint simple closed curves A, B, C in X with both properties below.

1. Their linking functionals on curves of Y are linearly independent. Equivalently three test curves in Y give a nonsingular three-by-three linking matrix.
2. B and C lie in different connected components of X with A removed.

**Only the probe beginning with 1 passes.** Here is the finite-to-infinite justification.

At the top level each simple curve crosses a contact point at most once. Ignoring encounters that stay in one cell, its projection is an edge-simple closed trail, or is confined to one cell. In a cactus with vertex-disjoint rings the only nonempty possibility is one complete ring. A bridge cannot occur in such a trail. The cycle pairing from Section 2 has four independent linked ring pairs and all other entries zero in the basis of the eight actual rings on each side. All rings belong to the fixed core. Hence independent linking functionals require distinct linked rings. Extra edges from rerouting are excluded in this part of the proof.

On side 1, the linked ring with least vertex (32,21,25) has two attachments to the rest, at distinct vertices. The other linked rings lie in two branches, one on one side and two on the other. Lift this ring to a simple closed curve A. It contains every intercell contact along the ring. After those contacts are removed, the ring's cells cannot pass between one another along the ring, and the two branches have no bypass. Formally the graph with the ring edges deleted separates the two branches. The corresponding finite unions of closed cells, restricted to X without A, are relatively closed and disjoint across that separation. Lift one linked ring from each branch to obtain B and C. Their first-level ring cells are disjoint from A's cells and each other's in the sense that there is no common cell and no edge directly joining the selected different rings. The four independent pairings provide the required three test curves in Y.

On side 0, one vertex needs care. In the graph the linked ring through (19,19,16) uses directions 3 and 4 at that vertex. Two other edges use directions 2 and 5. Merely deleting the entire vertex would falsely suggest separation. Inside the vertex's replacement, with the next digit 0, the bridge from (16,16,19) to (17,16,19) separates the ports into 0134 and 25. Split this one cell into the unions on the two sides of that bridge, joined at its unique contact. Both pieces are arcwise connected. The split keeps the original ring on one side and the two external edges together on the other. The bridge and this incidence partition persist under all the permitted graph isomorphisms.

In this slightly refined cover the four linked rings are still vertex-disjoint. Deleting all the vertices of **any one** of them leaves the other three in a single connected graph component. These four deletion checks are in [address-check.json](address-check.json). A curve A carrying that ring's functional stays in the ring pieces, since a closed trail cannot use a bridge. The other two independent curves lie in the other rings. Join them through the remaining pieces. For precision, choose a simple graph path between pieces of their rings and use arcs to the prescribed contacts, starting and ending on the two curves at noncontact points. Should A touch a piece of this path at an unused contact, at least one side of the contact is an unselected endpoint and its arc avoids that point. The newly split bridge is in the x direction and has endpoints on both sides. Inherited endpoint ports remain endpoints in any smaller piece containing them. Thus the joining path misses A. Separation is impossible on side 0.

This orients the last ambiguity. Every branch of the component tree is now labelled by tests preserved by ambient homeomorphisms. The nested sequence of labels determines exactly one component. This proves the proposed result.

## 7. What the result gives us

The point selects its connected component. The other components supply comparisons using linking, and the internal routes in selected components orient the comparisons. No change of axes, scale or ambient stretching affects that information.

For original Compact, once the word is known, the original digit rule regenerates the canonical component. It does not reproduce an arbitrary external deformation. In a varying field the word alone generally leaves the unknown table undetermined. If one selects a component whose word also carries a copy of the field, as in [Section 8 of the preceding study](reference/Research.md), the ambient decoder recovers those bits too, provided the full surrounding family is retained. Keeping only the encoded subfamily could remove the probes needed in this proof.

The result implies uncountably many distinguishable choices of **marked component in the same embedded family**. It does not imply uncountably many abstract homeomorphism types of isolated components. The exact class counts and existence tests here are mathematical observables. We have no algorithm for measuring them from a finite-resolution scan.

### Where the argument first needs new work

I tested the supplied nine-cycle representative, with route indices 0 and 6,609,636,754. On side 0 the one extra edge joins (20,16,18) to (20,16,19). On side 1 both z coordinates increase by 15. Each new edge completes a 14-cycle. It meets an existing linked 16-cycle at a single vertex, (19,19,16) on side 0 and (19,19,31) on side 1. Thus already the first additional cycle violates the hypothesis of disjoint primitive rings. The rank interval still works.

The next question is whether, upon further refinement, every new shared vertex separates into two independent routes, or can give a larger cyclic block. This is where I would start testing the extension of the junction argument. Failure of the current proof at nine cycles is not a counterexample to recoverability.

### Reproduction and provenance

The supplied archive was Parallax-two-paths.zip with SHA-256

    3505dda84b24490a4b64a4bc58e95771b69f369706502573a0587121c34c35f1

Its canonical geometry has the same SHA-256 as the preceding Compact source. The route coordinates and two pairs of indices in routes.json are extracted data. The supplied research originated the corridor definition, census and finite linking-rank bound. The accompanying new programs recompute the relevant results from coordinates. They use the previous core and group calculation included in the reference directory. Nothing in the supplied ZIP needs to be executed.

Use Python 3.10 or later with NetworkX, with assertions enabled. Pillow is needed only for the optional schematic.

    python routes.py
    python linking.py
    python address.py
    python separation.py

See [recorded checks](results.txt), [linking certificate](link-check.json) and [address certificate](address-check.json). The short-prefix runs exercise the arithmetic. The infinite claims depend on the proofs in this note and the preceding one. The most valuable independent audit would target the approximation of three arcs by a common finite birth, the direction changes at path endpoints, and the separation argument after splitting the one exceptional cell.
