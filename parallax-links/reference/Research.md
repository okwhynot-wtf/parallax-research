# What Parallax remembers after stretching

**Parallax Compact · 15 December 2026 · Research draft for Matt Scherf**

## The result in one picture

Pick two points of a component. Can you travel between them by **three simple paths that meet only at their ends**? Picture three separate bridges between the same two islands. This question still makes sense if the whole object is stretched by an arbitrary homeomorphism. It uses no grid, orientation, labels or units of length.

In the components studied here, the points that pass this test fall into groups. Every pair in a group passes. Pairs from different groups fail. The sizes and numbers of the groups reveal information about the construction.

![Four maximal networks of junctions](Junctions.png)

Each drawing shows a network of actual paths available inside a component. The drawing straightens the paths and leaves out the rest of the component. The count is the **largest size of one group**. Each component contains many groups.

| Repeating block | Largest group | Previous cyclic cut-point test |
| --- | ---: | --- |
| 0 | 4 | Empty |
| 01 | 8 | Empty |
| 011 | 16 | Empty |
| 0111 | 32 | Empty |
| 0 followed by r ones | 2^(r+2) | Empty |

The previous test comes from the supplied homeomorphism study. It looks for a cut point that lies on arbitrarily small simple closed curves. The result above separates infinitely many components on the same side of that test. It also distinguishes the all-zero and alternating components using a single graph. The alternating component contains the edge network of a triangular prism. The all-zero component cannot contain it.

There is a second, more surprising finding. Take an infinite string of zeros and change just one digit to 1.

| Position of that 1, starting at 1 | Largest group | Number of eight-point groups in original Compact |
| ---: | ---: | ---: |
| 4 | 8 | 128 |
| 5 | 8 | 91,296 |
| 6 | 8 | 57,230,992 |
| 7 | 8 | 35,167,697,392 |

The position of that digit, however late, can be recovered from the unmarked topology for every position from 4 onwards. There is a generalisation to arbitrary finite binary messages.

All these examples in a fixed construction have exactly the same three axial projected mass distributions and the same distribution of displacement vectors for two independently chosen points. Throughout this note the mass is the uniform address measure. Nothing requires a finite precision measurement to resolve an infinite pattern.

### What I would claim

* **Proposed theorem.** Within the original Compact construction there are at least countably infinitely many pairwise nonhomeomorphic connected components with these common measurements. The same conclusion holds in every fixed realisation of the coordinated bend model. It even holds using words with a single isolated 1.
* **Coding corollary.** In a specified subfamily, the topology of the entire component determines an arbitrary finite message. With the coordinate frame and coding rule known, any one exact point additionally recovers an infinite table of bend choices and an independent infinite data stream.
* **Scope.** The group theorem below is proved for words with infinitely many zeros. This includes all the displayed examples. The proof does not classify all words, establish uncountably many homeomorphism types, or claim historical priority. The information in the unknown table is deliberately repeated in the component word. It would be impossible to guess unrestricted choices away from one address without some such constraint.

The rest is a mathematical argument with a finite coordinate certificate. The steps most deserving independent scrutiny are the passage from actual paths to persistent junctions in Section 5 and the identification of the birth depth in Section 7.

## 1. The exact object

The base is 39. The file [bends.json](bends.json) specifies 153 anchor slots, the two tetrahedra and the fifteen permitted bend changes. Use the listed order. On side b take the four corners of {0,15}³ whose number of entries equal to 15 has parity b. Call this set B_b. A mask consists of every anchor plus every corner on the selected side. It has 612 distinct digits.

A binary word w chooses one side w_j at each depth j, numbered from 1. The component consists of all sums

    x = Σ (a_j + v_j) / 39^j,     v_j ∈ B_(w_j).

In original Compact the 153 possible a_j are fixed. For the coordinated model assign a 15-bit switch pattern to every finite history of anchor slots, starting with the empty history. This changes the allowed anchor positions at the next step. All corner choices and all words share this same table. The table can be arbitrary. All switches off gives original Compact. The more permissive independent leaf model in the supplied stochastic study is outside these claims.

A cylinder is the part with a particular finite sequence of digits. Its diameter at depth m is at most √3 / 39^m. We use N_m for the graph of contacts between depth-m cylinders within one component.

### Why the graphs describe the actual contacts

The following checks are made directly on the coordinates, including the union of all permitted digit positions on each side.

1. No digit touches two faces of its parent cube. Every axis has exactly one pair of opposed face digits with identical transverse coordinates. These six matched digits, called ports here, remain fixed under all switches. Other individual face digits can occur.
2. For a contact across a face the two transverse coordinates must agree. At the next digit, a discrepancy of one transversely would require a point on two faces in the next smaller cube, which is impossible. Thus the matched pair is forced. Iterating forces a single contact point, which exists since every matched digit remains available. Edge and corner contacts are impossible for the same reason. Three equal-depth cylinders cannot meet. Each intercell edge at one stage survives as exactly one edge joining the two corresponding port cells at the next stage.
3. The two opposite-label envelopes are disjoint even after allowing any shift by −1, 0 or 1 in each coordinate modulo 39. At any depth where two words differ, a common point would force their digits to be within one step in every coordinate, allowing for carries. Consequently a point determines its word. Each bit is continuous on the union since its two alternatives are separated at that finite depth.
4. Each primitive contact graph is connected. Replacing vertices by connected copies and retaining the old edges keeps N_m connected. The shrinking finite covers show each cylinder is connected. A separation into two disjoint compact sets would disconnect the contact graph of a sufficiently fine cover. The union of all sufficiently small cells containing any given point is a connected neighbourhood, since the remaining finitely many closed cells miss the point. This gives local connectedness. The compact connected locally connected metric spaces here are arcwise connected. Constancy of each bit on connected sets makes the stated sets precisely the connected components of their union.

A matched port point with a degree-one port digit at every subsequent level cannot lie in the interior of a simple arc in its cylinder. Indeed the successive cells through the point have just one exit inside the cylinder, and their diameters shrink to zero. Two arms would have to use that same exit. The degrees of the six matched digits in order −x, +x, −y, +y, −z, +z are 1, 1, 1, 2, 1, 1 in both masks. Thus **at least one side of every contact is an endpoint**. This weaker fact suffices below.

### What stays identical

Sample independent uniform anchor slots, and independently sample uniform corners on the prescribed sides. The position is U + V_w, the sum of the anchor series and the corner series. The law of U is independent of the word for a fixed table. The corner sets have the same projections with multiplicities on all three coordinate planes. One tetrahedron is the central reflection of the other, so their differences between independent samples have the same distribution. Independence across corner levels and independence from U give the claimed projection and difference identities in the limit. This argument permits dependence between anchor levels.

The identities compare words **within** a common field. Changing the field can change the measurements. These assertions concern the uniform address measures and require no identification with Hausdorff measure.

## 2. The finite calculation

A cyclic block means a maximal vertex-biconnected subgraph containing a cycle. Call the graph of a single mask G. Each G has 612 vertices, 619 edges, eight vertex-disjoint simple cycles of length 16 and otherwise bridges. We call these eight cycles rings. Directions are numbered 0 through 5 in the order above. For example 01 means the pair −x and +x in this section.

For a vertex of an old cyclic block take the directions s used **in that block**. In its replacement G, keep the union H(s) of all simple paths joining distinct indicated ports. Add the old incident edges as external stubs at those ports when counting degrees. To reproduce H, use the incidence tree of graph vertices and blocks, counting each bridge as a block. Take the minimal subtree through the indicated ports and include all the edges of each traversed block. In a ring each edge lies on one of the two routes between distinct attachment vertices. This proves the recipe.

The certificate [certificate.json](certificate.json) records every pair of directions and the seven triples below for each mask. It checks that all degrees within a refined block are two or three and all new direction sets are on the same list. In particular it checks **all 15 pairs** even where a bend changes a pair.

For two ports the core is a chain of paths and rings. For three ports, append the external stubs to the incidence subtree. There is a unique three-way meeting in this tree. It occurs either at a vertex, giving a Y, or at a ring with three distinct attachments, giving a triangle after shortening the three ring arcs. All other rings along the arms have two attachments. This accounts for all trivalent vertices.

| Name | Directions | Replacement on 0 | Replacement on 1 |
| --- | --- | --- | --- |
| A | 013 | triangle E F G | Y at C |
| B | 015 | Y at C | Y at B |
| C | 024 | Y at C | Y at C |
| D | 135 | Y at C | Y at C |
| E | 234 | Y at C | triangle E F G |
| F | 245 | Y at B | Y at C |
| G | 345 | Y at C | triangle E F G |

In the table G as a state means 345. Every Y centre is strictly interior to its replacement cube. A ring with two attachments contributes one of exactly four pairs of trivalent states, **AD, EF, FG or EG**. The core for 01 in each mask supplies one AD and one FG. Each primitive mask has twenty straight 01 vertices on rings having total degree two and no port. These twenty are sufficient for the counting estimates.

The junction rules and birth bounds survive the switches. The combined envelope has 672 positions per side. At each move the original and replacement sites have exactly the same two neighbours even in the combined envelope. The changed sites and their neighbours are interior, off all rings and away from matched ports. These disjoint regions consist of degree-two vertices in the chosen graph. Thus the graph isomorphism preserves every ring, all directions at possible trivalent junctions and all external stubs. The changed pairs remain among the 15 checked pairs. This also explains why we do not assume the exact multiplicities in the original table of examples for an arbitrary bend field.

## 3. Why no cyclic blocks are missing

At depth one every cyclic block is a ring. Inductively replace each vertex of an old cyclic block by its core for that block, retaining its old edges. This piece remains biconnected. On deleting a vertex in one core, every surviving part of that core reaches a surviving terminal. Each vertex lay on a simple terminal-to-terminal path, and one side of that path avoids the deletion. The other cores and the edges corresponding to the old block with that vertex removed connect the surviving terminals.

Two older cyclic blocks can meet only at a shared vertex. The only possible new sharing is between a fresh ring and an inherited piece. That vertex needs total degree four. Matched ports reach at most three even after inheriting an edge. At every degree-four vertex on a primitive ring the ring uses 34 and the complementary pair is 25. The cores for 34 and 25 are vertex-disjoint in each mask. Consequently old shared vertices separate on the next refinement. Fresh rings within a mask are disjoint.

Here is a check that this induction misses no larger merger. For a connected graph the cycle rank is edges minus vertices plus one. Replacing all vertices adds the ranks of all the replacement graphs, eight per old vertex. For each inherited piece the same calculation adds only the rings traversed by its cores. The pieces are edge-disjoint by the separating check. Add every unused primitive ring as a separate piece. The sum of these ranks exhausts the rank of the entire new graph. Their cycle spaces over the two-element field therefore give a direct sum equal to the whole cycle space. A simple cycle cannot be a union of two nonempty edge-disjoint even subgraphs. Hence every simple cycle lies inside a listed piece. In a biconnected graph any two edges lie on a common cycle, so no larger cyclic block was missed. This completes the induction, including the direction bound used in Section 2.

## 4. Tracking junctions through refinements

In one finite cyclic block consider only the vertices of degree three **within that block**. Partition these vertices by the following rules.

* A fresh simple ring has no such vertices.
* Each newly traversed ring with exactly two attachments creates one new group containing those two vertices. Its birth depth d is the depth of this replacement. In particular d ≥ 2.
* For each old member follow the central Y vertex or all three attachment vertices of the central triangle from Section 2. These successors stay in its group. The two-attachment rings on its legs create their own new groups as usual.

Every trivalent vertex belongs to exactly one group in this construction. The incidence-tree calculation proves it locally. Vertices shared by two cyclic blocks have degree two within each.

**Separation.** Within a cyclic block any two different groups can be separated by deleting two edges. At birth the two attachments have only two outgoing edges to the rest of the block. Removing these isolates the new ring. In later refinements a separating pair of edges still separates the descendants because each old vertex has been replaced by its own connected core and each old edge gives just one joining edge. This also separates groups born together. Thus the two trivalent ends of any three internally disjoint paths belong to one group. Their union lies in a single cyclic block.

**Existence.** Each group is the set of branch vertices of a subdivision of a particular cubic graph in the block. At birth take both ring arcs and an outside route between the attachments. The outside route exists by biconnectivity. For example, an outgoing edge lies on a cycle which must return through the other attachment. This starts a graph of two vertices with three parallel edges, also called a theta graph. Under refinement route each degree-two path vertex through a simple path joining its two ports. At a degree-three vertex take the three arms to the central Y or the three arms and the whole central ring. Along a two-attachment ring on an arm choose one route. Distinct old cells use distinct replacement graphs. This is a subdivision of the previous graph with each splitting vertex replaced by a triangle and its three legs assigned to different corners.

The first such split gives the complete graph on four vertices, even if the other end splits in the same step and is treated second. Further splits preserve simplicity and 3-vertex-connectivity. If zero or one of two deleted vertices belongs to the new triangle, either contract the intact triangle or use connectivity of the old graph with the old vertex and at most one other removed. A surviving pair of triangle vertices has at least one surviving exit. If two deleted vertices belong to the triangle, its remaining vertex still has an exit to the connected old remainder. This proves the assertion including deletions of fewer than two vertices. In particular any two members are joined by three internally disjoint paths, by the vertex form of [Menger's theorem](https://mathworld.wolfram.com/Mengersn-ArcTheorem.html), or directly by routing three paths through the triangles.

## 5. Passing to the infinite component

Write x ~ y for equality or for the existence of three simple arcs in the component with endpoints x and y and pairwise disjoint interiors. A priori this need not give useful finite groups. Here is why it does.

**Stabilisation.** Assume w contains infinitely many zeros. Fix any one finite group at birth. From the transition table, A can split only on the very next bit, a 0. E and G can split only on an uninterrupted string of 1s. B, C, D and F never split. A failed split never reactivates. Every group therefore has a finite last split if it splits at all. This is a separate statement for each birth, with no common bound assumed.

After stabilisation follow the unique central Y cells for each member. These are nested cylinders of diameter tending to zero and specify a single limiting point. Each next Y cell is strictly interior. Thus this point lies strictly inside its cell at every sufficiently late stage and has a unique address. Different members and different groups give distinct points. Indeed they already have distinct trivalent cells at a common late depth and remain interior. Call the resulting finite sets the limit groups.

**Each limit group is realised by actual arcs.** Start with the subdivision of Section 4 at a stable depth. Each path cell with two selected incident edges can route between its two ports by an arc. In a trivalent cell build three arms to the specified limiting point. At the next level choose the Y and the three legs from the finite core, making a single choice through each intervening ring. Keep the centre cell for the next stage. Join the consecutive contacts in each of the other path cells by simple arcs. Continue inside the successive Y cells.

Here are the intersection and convergence details. A simple arc joining two selected ports cannot pass through an unselected endpoint port. At any unused contact one of the two sides is such an endpoint, so unwanted meetings between routed path cells are excluded. The same applies to the unfinished centre cell once its legs are routed. More explicitly, an unused endpoint port on the boundary of a centre cell lies in its corresponding degree-one child. This child cannot lie on the chosen Y with its three selected external stubs. The new centre child is interior. The only selected meetings are consecutive contacts, with no triple contacts. One may parametrise the successive pieces of each arm on intervals of lengths 1/2, 1/4, 1/8 and so forth. The remaining piece lies in a cell of diameter tending to zero, giving continuity at the prescribed limit. The centre is interior at every later stage. Hence the arms are simple and meet only there. Applying the same contact argument to the original stable subdivision produces the required embedded graph with exactly the designated branch points.

**Every actual triple of arcs is accounted for.** Suppose x and y are distinct and x ~ y. Mark one interior point of each arc. The resulting embedded simple graph is K₂,₃. It can be detected in all sufficiently fine contact graphs, with branch vertices arbitrarily close to x and y, as follows.

Choose small disjoint compact initial stars at the five marked vertices, with the stars at x and y inside arbitrarily small prescribed balls. The remaining closed middle arcs of the six edges are pairwise disjoint and avoid every nonincident star. All these required disjoint pairs have strictly positive separation. Once the mesh is smaller than that separation, cells meeting different stars form disjoint families, as do cells meeting distinct middle arcs. Cells meeting a connected compact set induce a connected graph, since a disconnection would separate that set by two disjoint finite closed unions. Thus each middle family supplies a path which we trim between its incident star families. Within each star family take a minimal tree joining the at most three incident ends. Its median, allowing repeated ends, supplies the branch vertex in a three-arm star. This gives a subdivision with the two branch cells as close to x and y as desired.

Take such subdivisions with errors and mesh tending to zero. In each, the two branch cells belong to a common group by Section 4. Every group born at depth d has all its members, including all later successors, inside **one** depth-(d−1) cylinder, namely the cell in which the two-attachment ring arose. Since x and y have positive distance, the birth depths are bounded. There are only finitely many births up to that bound. Pass to a subsequence with one fixed group, and then to fixed members after its stabilisation. The shrinking cells identify x and y with their two limiting points.

Together the two directions show that the nonsingleton classes of ~ are precisely the limit groups. In particular ~ is an equivalence relation here. Group sizes and the number of groups of each size are intrinsic to the unmarked space. A count of shapes in one drawing or finite graph on its own would not give this conclusion.

## 6. The growth law

A group starts with two vertices. A triangle replaces one by three and so adds two. Each split produces exactly two vertices which can split on the next 1. From the table the final sizes are as follows. All run lengths refer to the digits **after** the birth.

| Pair at birth | Subsequent digits | Final size |
| --- | --- | ---: |
| AD | 1 first | 2 |
| AD | 0 then exactly r consecutive ones | 2^(r+2) |
| EF or FG | exactly r leading ones | 2^(r+1) |
| EG | exactly r leading ones | 2^(r+2) − 2 |

For instance, the second row has 1 + 2 + ⋯ + 2^r splits. The next 0 ends growth permanently.

**Supply of new groups.** At depth d−1 there are 612^(d−2) copies of a primitive graph. Each has twenty protected straight ring vertices from Section 2. Every such vertex has degree two in the whole contact graph and lies on a cycle, even if the ring was absorbed into a larger block. Its two directions in its unique cyclic block are 01. Consequently, for every d ≥ 2, at least 20 × 612^(d−2) AD groups and at least that many FG groups are born at d. The number of all new groups at d is bounded above by the number of primitive rings there, 8 × 612^(d−1).

For w repeating 0 followed by r ones, the table gives an upper bound 2^(r+2). Choose any 0 in position at least three and an AD group born one step earlier. It attains the bound. In particular r = 0 and r = 1 separate the two components requested for comparison. A word with arbitrarily long finite runs of ones and infinitely many zeros has unbounded group sizes.

**The drawings.** After the first split the AD network is a tetrahedron. Draw the old D successor and the two active E and G vertices on the outer triangle with F inside. In each central ring the direction numbered 4 at E and G leads along the ring toward F. In the next split of either E or G its old leg 4 goes to the new F. These additional attachment checks are in verify.py. Hence each active outer vertex is replaced by two consecutive outer vertices and an interior parent. The result is a tree with its leaves joined in cyclic order, a familiar Halin graph. At size eight one of the last two triangles can be reduced to a single branching centre using just two edges of that triangle, giving a subdivision of the triangular prism. Its six vertices are pairwise joined by three independent routes. Size four therefore rules it out in the all-zero case.

**Optional formula for the start of an arbitrary word.** For all occurrences of 0 in positions j ≥ 3 take the supremum of 2^(r+2) with r the length of the immediately following run of ones. Also consider the initial run of t ones starting at position 3. If t > 0, include the candidate 2^(t+1) when the second digit is 0 and 2^(t+2) − 2 when it is 1. The largest candidate is the supremum of group sizes. Indeed an initial run can only use seeds born at depth two or later. At depth two EG is available exactly when the second digit is 1, by the primitive direction check in the certificate. Later seeds have a shorter remaining run. On any run preceded by a zero at position at least three the available AD group dominates every other possible size. The first digit has no effect on this particular maximum.

## 7. Recovering a position from a count

Suppose the word begins 000 and has infinitely many zeros. For q ≥ 1 let N(q) be the number of groups of size 2^(q+2). Consider maximal runs of at least q ones, and let e be the last position of such a run, with positions starting at 1.

For each qualifying run ending at e the table gives a unique possible birth depth for that size,

    d = e − q − 1.

If the run length equals q, the birth is AD, immediately before the preceding zero. If the run is longer, EF or FG can use its final q+1 ones. An EG size is never a power of two as large as eight. These cases exhaust the table. Each relevant depth supplies at least the protected AD or FG count, so every qualifying run really contributes.

If there is no such run, N(q) is zero. If there are infinitely many, it is countably infinite. Otherwise use the **last** such run and its d. All earlier contributions have smaller birth depths. Section 6 gives

    20 × 612^(d−2)  ≤  N(q)  ≤  8 × Σ_{j=2}^d 612^(j−1)  <  9 × 612^(d−1).

The intervals for different d are disjoint. The next interval begins at 20 × 612^(d−1). Thus this one finite count recovers d and then e. The large growth factor 612 makes the result robust to every allowed choice of bends.

For a single 1 in position p ≥ 4 take q = 1. Then d = p−2. The exact counts on the first page use the original masks. As a second check for p = 4, [audit.py](audit.py) builds the refinements of all eight original rings from unit grid adjacency, obtaining four inherited blocks of order 2,242 and four of order 2,274. It finds three-edge-connected pairs by edge cuts, and independently follows the centres by adjoining an exterior vertex to triples of ports. There are 128 pairs of type AD, 32 of type EF and 96 of type FG at depth two. Only the 128 AD pairs reach size eight. Newer births cannot reach eight in this word.

**One can also distinguish two components with the same largest group and the same infinite tail.** For instance 0001000… and 00001000… both have largest group eight and agree from position six onwards. Their counts 128 and 91,296 differ. Even forgetting any finite initial stretch as a matter of principle would lose topological information here.

## 8. Two ways to read a message

Choose a nonempty finite binary message b₁…bₙ. Begin with 000. For i from 1 through n append

    bᵢ extra zeros, then n + 2 − i ones, then a single zero.

After this header only isolated ones are allowed. The maximal runs of lengths n+1 down to 2 record the message in their spacing. For example 101 gives the following, with spaces for reading only.

    000  011110  1110  0110

**Reading the whole space without its coordinates.** Query the group counts for sizes 16, 32, 64 and so on until the first zero. The largest q with N(q) positive is n+1. For each q from n+1 down to 2, recover the end position e_q from Section 7. The strictly descending lengths ensure that the last qualifying run has length exactly q. Put e_(n+2) = 2. Then the message bit belonging to length q is

    e_q − e_(q+1) − q − 1.

For 101 the ends are 8, 12 and 16. The counts for sizes 64, 32 and 16 are respectively 91,296, 8,274,234,133,828,844,624 and 701,674,999,635,405,085,551,701,584,432,992 in the original construction. The counts are mathematically intrinsic. Extracting them from a photograph or a finite point cloud is a separate problem.

**Reading a whole field from one point.** List all finite histories of anchor slots in order of length, then lexicographically, using slots 0 through 152. The empty history comes first. The rank of a child of rank k in slot i is 153k+1+i. Write the 15 switch bits at each history in the order of bends.json and concatenate them into an infinite stream t. Choose another arbitrary infinite binary stream u. Append to the header the successive blocks

    t₁ 0 u₁ 0    t₂ 0 u₂ 0    t₃ 0 u₃ 0    …

This still has only isolated ones in the tail, preserving the topology decoder. It allows every field and, in each field, uncountably many different component words for each header.

For any point x in this coded family, recover bit j of its word by considering all closed depth-j grid cells containing x. In each coordinate their integer indices are the floor of 39^j x and, only at an exact boundary, also the preceding index. Reduce the indices modulo 39. At least one candidate triple belongs to a mask envelope. All hits give the same label by the separation check in Section 1. This procedure needs neither the table nor a choice of address. One may equally use enclosing coordinate intervals narrower than a depth-j cell, testing all closed cells they meet. There are still at most two consecutive possibilities per coordinate.

The first run gives n and the gaps give the message. The remaining digits give both streams. To reconstruct to any finite depth, read enough table bits for the required finite histories, recover the requisite prefix of w, and generate all corresponding digits. Taking the nested limit determines the entire component. The table also specifies the rest of the family for that field. There is no circular definition. Choose a table, encode its bits in the word, then construct that component. At decoding time even the initial bit tests work without the table.

**What this buys and what it costs.** Every point suffices in a known coordinate frame with the coding convention fixed. The topology of the entire component already suffices for the finite message, even after arbitrary stretching. A single unmarked point has no coordinate information. A finite-precision sample cannot in general recover an infinite field. The coding introduces real redundancy, and an exhaustive reconstruction through depth m can require table information on the order of 153^(m−1) histories. The original unrestricted stochastic model still admits alterations away from a chosen address. The present device explicitly couples the field and the allowed component words.

## 9. Reproduction and open questions

Python 3.10 or later and NetworkX are sufficient for the research checks. Pillow is used only by the optional diagram generator. Run in the extracted folder.

    python verify.py
    python audit.py
    python decode.py
    python figure.py

The first script regenerates certificate.json from bends.json. To check the reconstructed masks against the original data, give verify.py the path to Stochastic-Parallax-Study.zip as an optional argument. The two supplied Compact archives contain identical canonical JSON. The SHA-256 hash of those source bytes is recorded in the certificate. The scripts do not execute code from either archive. See [results.txt](results.txt) for a recorded run.

The exact deterministic recurrence counts incidences in cyclic blocks. At each replacement it propagates their direction counts, counts new pairs, evolves old groups, and adds the directions of the unused rings after subtracting each traversed ring by identity. A shared vertex is counted once in each incident cyclic block, as required by the disjoint cores at the next generation. It also checks the cycle-rank identity at every step. The finite-prefix histograms refer to groups **at that depth**. For the single-1 and message tests all groups capable of reaching the queried sizes have stabilised, and later births are too small.

The prefix test covers all 510 nonempty binary words of length at most eight. A further 25 examples change the common bend pattern between levels. The general claim for arbitrary histories uses the combined-envelope argument. The decoder tests cover all 62 nonempty messages of length at most five and every seven-bit continuation of 000 followed by zeros. The coordinate tests use two exact rational points with periodic tails, including one constructed from both sides of a contact. They verify 1,319 digits for each. The counts and examples check the algorithms. The proofs above carry the infinite assertions.

### What remains open

1. Can two words with exactly the same group counts still give nonhomeomorphic components? Compare (01) repeated with (001) repeated. Both have recurrent isolated ones. The next natural test is how groups are arranged along common cycles, including their order relative to separating pairs.
2. Can a single Compact family have uncountably many different homeomorphism types? The results here supply a countable lower bound. Arbitrarily long finite messages do not settle the infinite question.
3. Can any part of the infinite field be read intrinsically after the coordinates disappear? A useful stronger target would be an infinite sequence of independent topological distinctions recoverable from within arbitrarily small neighbourhoods. The present table decoder uses coordinates.

### Provenance and related work

The original Compact masks and cyclic cut-point distinction come from the supplied Parallax handover and homeomorphism manuscript. The supplied notes CYCLIC-BLOCK-RECURRENCE.md, finite_detection.md and subcubic_lifting.md are important antecedents to Sections 2–5. The fifteen coordinated changes and the common anchor-history table come from the preceding Parallax review. This report develops the junction dynamics, the intrinsic group argument, the counting bounds and the coded subfamily. It concerns the 612-digit base-39 model throughout.

The broader setting has precedents. [Drozdov and Tetenov](https://arxiv.org/abs/2002.02920) study fractal cubes with uncountably many connected components. [Averkov and Langfeld](https://arxiv.org/abs/1412.7676) discuss homometry from direct sums. The finite separation idea is related to [Tutte decomposition](https://arxiv.org/abs/2508.06212). The diagrams are examples of [Halin graphs](https://link.springer.com/article/10.1007/s00453-024-01230-7). The research question is how to recognise and count the surviving structures in the unmarked limit. A search for precedents is incomplete and the proof has not been independently peer reviewed.
