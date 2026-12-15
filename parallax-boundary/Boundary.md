# The boundary of memory

**Parallax 2 · Memory Prism · Research draft for Matt Scherf · 15 December 2026**

## 1. Does the memory survive random damage?

Start with one of the coded components of [Memory Prism](Memory-Prism.pdf). Break its joining points independently. A join introduced at level n gets exactly one chance of being broken. Its risk is p(n). We delete the actual point from the space, including both its addresses. Keep no coordinates, completion, labels, scale or list of missing points. Can someone given only the resulting topology recover the infinite message?

Here is my proposed answer for the basic code. Give each first-level contact risk c, with 0 < c ≤ 1. At each finer level divide the risk per new contact by the same factor a ≥ 1.

    p(n) = c / a^(n−1)     with critical factor λ ≈ 117.348615071143

| Factor a | Almost sure behaviour at infinite depth |
| --- | --- |
| 1 ≤ a < λ | All connected pieces shrink to singletons. The surviving spaces have the same abstract topology for every message. |
| λ ≤ a ≤ 688 | Broken joins are dense. Every open patch of the survivor still determines the whole message. So does every nonempty relatively open patch of any nonsingleton connected component. |
| a > 688 | Only finitely many joins break. The message survives. |

The equality at λ is intentional. The factor measures **how quickly risk falls**. A larger factor means safer fine scales. Even a tiny constant positive risk gives a = 1 and destroys the abstract record. The threshold concerns exact infinite spaces and the specified independent law. It does not predict the survival of a particular bridge or a finite experiment.

The middle regime is the surprise. Every surviving point except a set of mass zero lies in a connected piece of positive mass. Yet in the sense of Baire category a typical point is a singleton component. Every open patch contains both kinds of points. Section 10 explains how those two statements can coexist.

This is a proposed proof, with finite calculations supplied for scrutiny. It depends on the intact grouping argument in the companion paper. No claim of priority, independent verification of the infinite proof or physical phase transition is made.

---

## 2. Watching an individual crossing

![Survival of all individually essential x contacts through 400 levels](Crossings.png)

Here the message repeats 10110100 and c is one in ten thousand. Choose the two opposite x ports of the whole component. Count a contact if deleting it **alone** separates those two ports in the intact graph. The plotted probability is that none of these contacts through depth n has broken. It is an upper bound on the probability of an actual crossing. Independent losses on two alternative routes may also destroy it.

At a = 115 this bound is about 67.56% at level 50 and 0.069% at level 400. At the critical factor it is about 66.88% at level 400. The global result concerns the presence of readable groups somewhere in every patch. No particular long route is guaranteed on the side where memory survives.

[The data](crossings.csv) give the integer counts and plotted values. For each level multiply the previous probability by (1 − p(n)) raised to that level's new essential-contact count. The counts are exact. The probabilities use numerical evaluation with the critical factor rounded to floating-point precision.

---

## 3. Counting alone can give a false memory

![True record and false positive, both with ten junctions](Lookalike.png)

In the intact basic code, ten mutually three-connected junctions signal a first bit of zero. Eighteen signal a one. A junction group of size 12 can lose one edge, leaving ten junctions when the two new degree-two points are smoothed away. It still has three internally disjoint routes between every pair of junctions.

The drawings show actual reduced networks. The genuine ten contains three four-edge cycles. The damaged ten contains two. Counting edges here means counting the paths between the marked junctions in the reduced graph. An edge may in reality contain infinitely much structure.

I tested every single-edge deletion in 24 reduced networks, up to 258 vertices. Of 2,304 deletions, the scans found 238 resulting groups whose sizes could pass a message test. None matched the required graph. Sections 7-9 give the argument beyond these finite cases and explain why one-edge tests are useful even when infinitely many contacts have broken.

---

## 4. A criterion for general damage schedules

In the rest of the paper w is any fixed basic or fixed packet-mode construction word of the companion paper. All probabilities concern that one component K. Results hold for each fixed message with probability one. No simultaneous assertion over uncountably many samples is needed.

Recall the construction. A level-d cell is a copy of the suffix starting at label w(d+1). Its 688 children have the connected contact graph G of that label with 711 edges. Six marked child digits lead to the six outside ports. Distinct neighbouring cells share just one point, with no triple meetings. Section 3 of [the companion](Memory-Prism.pdf) specifies the lattice and proves these statements. We use its Sections 4-6 for the intact three-arc groups. Both schedules have infinitely many zeros, and every run starting near depth d has length O(1 + d^(1/3)) for a fixed mode. This follows from the quadratic minimum stage lengths and the linear maximum record lengths. Raw packets have bounded length.

### Propagating a single break

A nontrivial division of six ports into two unordered sides has 31 possibilities. Use bits 0 through 5 for the directions −x,+x,−y,+y,−z,+z. The integer for the side omitting bit 5 indexes the division from 1 to 31. Compute a vector v(b) and matrix T(b) for label b.

* For each bridge of G count the induced division of the six marked ports in v(b). Ignore bridges isolating no port on one side.
* For column s of T(b), split one child vertex into two according to s. Put its incident directions and any marked port stub on their prescribed sides. Keep every other child intact. If the parent ports become separated, count the resulting division in that column. Sum over all 688 choices of vertex.

For a contact born at depth n to be a single essential break for the outer ports, it must induce such a division all the way up. A split that reconnects outside its child has no further effect. Thus the vector of counts for new single breaks is exactly

    T(w₁) T(w₂) … T(wₙ₋₁) v(wₙ).

The indices here increase from left to right, from outermost to innermost. In formulas below write Tₙ and vₙ for the matrix and vector of label wₙ.

---

## 5. The series deciding the outcome

Start with the row z₀ of 31 ones. Put zₙ = zₙ₋₁ Tₙ and Lₙ = min zₙ. Define the nonnegative series

    S = Σ over n ≥ 1 of p(n) Lₙ₋₁.

**Claim.** If S diverges, the survivor X is almost surely homeomorphic to the space of infinite sequences of natural numbers. If S converges, its abstract topology almost surely recovers the whole coded word from every open patch. We first justify the failure direction.

### Uniform finite estimates

[The generator](cuts.py) computes the matrices from the actual masks. [The integer checks](threshold.py) verify all of the following.

* Each column sum is between 33 and 221. Thus Lₙ ≥ 33 Lₙ₋₁. For each chosen pair of distinct ports the sum over rows separating that pair is at least one in every column of either matrix.
* In any two-factor product each row has maximum at most eight times its minimum, with one allowed exception. That row, indexed by split 8, then has maximum at most one.
* The vectors v have total between 1 and 711.

In particular max zₙ ≤ 9 Lₙ. The initial two rows z₀ and z₁ satisfy the bound. Apply the two-factor estimate to zₙ₋₂. The exceptional contribution is at most 9 Lₙ₋₂, whereas Lₙ ≥ 1089 Lₙ₋₂. This proves the bound by induction. All estimates apply to suffixes as well.

For any fixed cell the analogous suffix series converges or diverges with S. The fixed omitted prefix replaces the initial row of ones by a fixed strictly positive row with bounded coordinate ratios. For any particular pair of ports the count at depth n is also comparable to Lₙ₋₁ from the second level on. Replace the row of ones by the indicator of splits separating the pair. After one multiplication its entries are between 1 and 221, hence comparable with z₁, and subsequent factors preserve the inequalities.

---

### When the series diverges

By independence, every pair of ports in every cell is separated by a deleted single essential contact almost surely. Indeed the sum of the probabilities of those distinct losses diverges. The probability of avoiding them is bounded by the exponential of minus that sum. There are only countably many cells and pairs.

Such a cut is a genuine separation of the survivor inside the cell. Take the finite graph at the birth level of the broken contact and form the two corresponding finite unions of closed cells. Their only intersection was the deleted point. Intersecting with X gives disjoint relatively closed and open sets. Further deletions cannot repair the separation.

At every fixed depth refine all the finitely many pair separations in each cell to a finite partition whose pieces contain at most one surviving port. Glue pieces of neighbouring cells only at surviving shared contacts. No chain can extend beyond two cells because contacts use distinct ports. The resulting finite partition of X consists of relatively closed sets, hence clopen sets. Their diameters are at most twice the cell diameter. Thus X is zero-dimensional, a stronger conclusion than having singleton connected components.

### Why different messages become indistinguishable

Divergence also forces infinitely many deletions in each cell. The deleted set is countable and dense. X is dense in K too, because cylinders carry nonatomic uniform address mass and every relatively open part contains a cell. X is a countable intersection of open subsets of a compact metric space, hence Polish. For example add to the distance the sum of the bounded distances between reciprocal distances to each deleted point, weighted by successive powers of one half. This gives a compatible complete metric since a Cauchy sequence cannot converge to a missing point.

No compact subset of X has interior. Otherwise its closure in K would contain a nonempty open part and hence a missing point. Now use the [Alexandrov-Urysohn characterisation of Baire space](https://topologybyexample.com/lean/Theorems/PolishSpacesZeroDimChar.html). Equivalently, split each nonempty clopen piece recursively into countably infinitely many clopen pieces of arbitrarily small complete-metric diameter. Such a partition comes from disjointising a countable clopen cover at a scale admitting no finite subcover, available by noncompactness and completeness. Nested choices converge uniquely. The infinite sequence of choices gives the homeomorphism. The exact coordinate decoder still works on each remaining point in the original frame.

---

## 6. When the series converges

### Controlling combinations of breaks

Inside a depth-d cell, truncate at some N > d. Declare every depth-N subcell intact, and erase graph edges for all broken internal contacts through that level. Ignore any deletions of the six boundary ports by the outside for now. The induced connectivity partition of the six ports can only refine as N increases. Take the limit of these finite partitions. Call a cell deficient if its ports fall into more than one part.

Let s(d) be the 31-entry column of probabilities that a given two-way split is compatible with the partition, meaning that no connected part crosses the split. Several entries may occur together. Write q(d) = z_d s(d). The probability of deficiency is at most q(d)/L_d. For the moment all quantities use the same finite truncation.

At a parent there are 711 internal edges and 688 child partitions. They involve disjoint sets of random choices. With only one edge lost the contribution to s is bounded by p(d+1) times the bridge vector. With only one deficient child it is bounded by T at the next label times the child column. Indeed, given any compatible parent split, colour every connected piece on its prescribed side, colouring pieces without a prescribed side arbitrarily. Pull the colouring back to the six directions at the deficient child. Both colours must occur there because the unsplit graph connects all six outer ports. This gives a compatible child split counted in the matrix.

Two or more faulty inputs have probability bounded by a fixed constant times the square of p(d+1) plus the child deficiency probability, with the sum taken **before** squaring. Use max z_d ≤ 9 L_d, p² ≤ p and L_(d+1) ≥ 33 L_d. For a finite constant C independent of d, N and w this gives

    q(d) ≤ q(d+1) + C L_d p(d+1) + C q(d+1)² / L_d.

Let R(d) be the tail of S after depth d. For sufficiently large d, q(d) ≤ 2 C R(d) uniformly in N. To see this start with q(N) = 0. Sum backwards using the bound for the later terms. They contribute at most C R(d) plus 4 C³ R(d)² times the sum of 1/L_j over j ≥ d. This is at most 2 C R(d) for all sufficiently large d. Passing to the limit gives a deficiency probability at most a constant times 33^(−d).

---

### Localising a fault

For each depth d set m = d + ceiling(√d) + 3. Inside each depth-d cell count the broken internal contacts born through m and the deficient depth-m subcells, counting each such subcell once. These are independent events within that count. There are at most a constant times 688^(m−d) candidates. Each has probability O(33^(−d)), since convergence bounds every Lₙ₋₁ p(n).

The probability that **some** depth-d cell has two or more of these faults is at most

    constant × (688 / 33²)^d × 688^(2(m−d)).

This is summable because 688 < 1089 and m−d grows sublinearly. Consequently, almost surely all sufficiently deep cells have at most one such fault. The same conclusion holds for one-step expansions. Every sufficiently deep deficient cell therefore splits its ports into just two parts. For any finite truncation this follows inductively, since a single edge loss or splitting one connected child in two can add at most one part. Truncated deficiencies imply limiting deficiencies. Then take the limit.

For any one fixed infinite cell address, even **one** fault in its depth-d window has summable probability. Almost surely these windows eventually have none. We may use this simultaneously along all countably many port addresses and along one selected address in every cylinder. By integrating over addresses it holds also for almost every address by mass.

### Why paths in the finite calculation are real

The limiting port partitions obey the same replacement rule. Each finite set of child partitions stabilises, so composing with the surviving joins commutes with this limit. For two ports in one part choose a simple path in the graph of child parts joined by surviving contacts. Each child visit calls for the same construction on two ports in a common child part. Recursively subdivide the parameter interval among the visits. Distinct external ports are in distinct children, so there are at least two visits per nonconstant call. At each depth the undecided path pieces lie in cells of uniformly shrinking diameter. The assigned contact values agree at adjacent endpoints. This defines a continuous path by nested compactness and the shrinking mesh.

One precaution is essential. A deleted point could in principle be approached by the path without its joining edge being used. The next page rules this out for the actual masks.

---

### Avoiding a deleted point in the limit

In routing inside a cell, no unselected boundary port can be visited inadvertently. For any fixed port, follow its nested sequence of matched boundary children. Deep enough on that sequence all child parts are intact and all immediate joins present by the fixed-address observation. A path entering the unselected port's child at these levels must cross it using two internal edges. Otherwise the child is absent from the simple path or the port itself was a required endpoint. The latter is impossible along that boundary chain since no other contact equals this point.

Five matched children have degree one. The remaining one, at +y, has just the directions 2 and 4. Continuing down that chain would therefore require a crossing from port 2 to port 4 in every next cell, visiting its +y child. At a zero label the union of all simple 2-to-4 paths misses that child, as checked in [verify.py](verify.py). Zeros occur arbitrarily late. A nested sequence of visits tending to an unselected port is impossible. If a point were reached at a subdivision endpoint, it would already be a selected contact. This covers both ways in which a path can attain a point.

Every deleted contact is an unselected boundary port on either adjoining side. There are no third addresses. Thus the constructed paths avoid all internal deletions and all unselected external ports. If the requested ends survive, these are paths in X. A path contains a simple arc between its distinct ends. Conversely, failure to connect two ports in a finite truncation gives a relative clopen separation, by taking closed cell unions and removing the broken contacts. This justifies using the limiting partitions in both directions.

## 7. How a damaged group reduces to a finite graph

For a space Y and distinct points x,y use the test of three simple arcs between them meeting only at their ends. On a subset of K any pair passing this test belonged to the same intact group. We will test a finite set B by requiring a subdivision of the prescribed cubic graph in Y with branch set B, and requiring **no outside point in Y to pass the three-arc test with any member of B**. This maximality condition avoids any assumption about transitivity in arbitrary damaged spaces.

---

### Isolating the relevant edges

Fix an intact group born at depth d+1. All its members descend from one depth-d cell. The bound on run lengths ensures the group has finished splitting strictly before m at all large d. At depth m its members are in distinct stable Y cells. Keep the reduced cubic graph G of that group. The initial two-vertex case uses three parallel edges.

Here is the separation property needed in the reduction. Within the finite cyclic block of the group, each edge of G is carried by a network between its two incident branch cells. It uses a single incident edge at either end. Different networks have disjoint interiors. For a fresh prism these are the subdivided prism edges, all internal to the birth cell. For a new pair on a two-attachment ring these are the two ring arcs and the entire outside return network between the two exits. Only this last network may leave the birth cell.

The description persists under refinement. At a path vertex keep the entire two-terminal core in its edge network. At a branch keep the three legs, assigning the intervening two-attachment rings wholly to their legs. A splitting triangle has three separate ring segments. The next Y or the three attachment cells are the new branch cells. This is exactly the incidence-tree calculation of the companion paper. Refinement of a network with many internal routes stays within that network. Outside the cyclic block, the block incidence tree allows attachments at a single graph vertex only. Such a side piece can be included at that vertex. A branch cell already has three block edges and total degree at most four, so no side piece can route between two distinct extra exits there.

These statements use actual contact points as the interfaces. In particular two arcs with disjoint interiors cannot share an interface. The stable Y cell has three distinct designated contacts. Any triod joining them inside the cell has the same centre, the designated intact group member. Indeed the finite Y separates the three legs into three arms about its central child. A triod's centre must be in that child, since the route between the other two legs cannot visit a side arm across its single exit and return. Repeating at the next Y forces the nested limit. Conversely when the three ports are connected, join two by a simple arc and take an arc from the third to its first meeting with that arc. This yields that triod. The stable centres lie strictly inside, away from the three contacts.

---

### Effect of the faults

Work in an open part of X containing the entire surviving portion of this birth cell. An external return path for an ordinary pair may be absent for any reason. Record that by deleting its one edge from G. No such exception is needed for the prism.

Within the birth cell there is at most one other fault in the depth window. A missing internal join or one deficient cell internal to an edge network can destroy at most that edge's route. A deficient branch cell either keeps all three designated ports together or separates one from the other two. In the latter case erase the edge on the isolated side. The other two ports can still be joined. If that edge was already absent, erase it only once. Thus the prism suffers at most one edge loss. An ordinary group can additionally lose its outside return.

For clarity, an edge is usable when its two interfaces are joined in the network with their endpoints present. A route can use any continuous arc in that network. Parts attached at one graph vertex belong to that vertex's network, including any alternative passage through its side pieces. Unused branches cannot join different networks. A wholly internal usable route follows from Section 6, or directly from a path in the surviving network. For the outside network the test is simply existence within the chosen open space. At a branch with a missing contact the unselected-port avoidance argument ensures the remaining connections still work if its partition permits them.

Three disjoint paths between original members in this finite graph lift to three arcs in the space. Use the stable triod at the ends and join the selected ports in each intermediate branch cell. Conversely any three such arcs must leave the end cells by all three different interfaces. Between visits to branch cells their passages project to graph edges. A branch cell used in transit needs two contacts, so it cannot be used in transit twice by disjoint routes. An excursion through an edge network returning through the same interface would repeat a point. The same argument projects and lifts a cubic subdivision on specified members, using distinct incident edges. All crossings concern finitely many interfaces.

Thus for this group the three-arc tests and the test for a subdivision with a given branch set are exactly the finite graph tests. No member can acquire a new three-arc partner in another intact group. The next step is to check which smaller groups an edge loss can imitate.

---

## 8. A check against false memories

### A tree for the cubic graphs

Starting with a cubic graph, a split replaces one vertex by a triangle and puts one old edge at each corner. The first split of the two-vertex theta gives the complete graph K4. Each later split is splicing in another K4. Delete a vertex from each of two cubic graphs, matching their three dangling edges in pairs. A tree records the K4 pieces. Every tree edge uses a distinct vertex slot at each end. The three matched edges make the corresponding interface. With N tree nodes the graph has 2N+2 vertices. The empty tree represents a theta. These networks are 3-vertex-connected for N ≥ 1 by the triangle argument in the companion paper.

The abstract cubic graph determines the tree, though additional slot information can matter. Every three-edge cut other than one isolating a vertex is an interface. Induct on triangle additions. A cut splitting the new triangle has already used two edges. Moving its lone corner to the other side would leave a cut of size at most two unless that corner was alone on its entire side. A cut respecting the triangle descends to the previous graph, including the possibility of isolating the expanded vertex. This proves the assertion starting from K4. The bipartitions obtained from these cuts reconstruct the tree. More explicitly, add a leaf at every unused vertex slot. Root at one leaf and order the sides away from it by inclusion, including singleton sides. The immediate containments are the rooted tree edges. Removing the added leaves gives the K4 tree.

Let B(k) be a complete rooted binary tree of k levels, with 2^k − 1 nodes. B(0) is empty. The intact trees are as follows.

* The ordinary pairs AD, EF and FG give empty trees or B(k). EG gives two copies of B(k) joined at their roots, or the empty tree. This follows since each split supplies exactly two active children.
* A prism starts as two adjacent nodes. On an initial 1-run of length t ≥ 1 after birth, one base node grows an attached B(t). On a zero followed by r ones, **both** base nodes grow an attached B(r+1). These latter graphs P(r) are the markers. Their N equals 2^(r+2). Each has exactly two degree-two tree nodes, adjacent to each other.

---

### The effect of deleting one edge

An edge of the cubic graph traces a path in the assembly tree. When two pieces are spliced, the two half-edges of a matched pair concatenate. A trace never doubles back because each interface uses separate slots and K4 has no loops. It can consist of just one tree node.

After deleting that edge, each interface crossed by its trace becomes a two-edge cut. The graph remains connected and bridgeless since the former graph was 3-edge-connected. At each such cut separate the two sides and on each side replace the outside route by one virtual edge between its two ends. If a side is traversed by an arc it can supply at most one passage across those two contacts. A passage always exists in the intact other side of this separation because the graph is bridgeless. Thus three-route partners cannot lie across the cut, and for partners on the same side the outside can be replaced by that one edge. The argument applies also to cubic subdivisions with all branch vertices on the same side. Degree-two vertices are suppressed, with parallel edges retained.

At each trace node there is now a K4 with one edge removed. The slots on the removed edge are either degree-two vertices or crossed interfaces restored by the virtual edge, which has the same effect as suppressing that degree-two vertex. The two other slots are left. Smoothing the two missing-edge ends gives a theta between those other slots. Tree branches attached there are still spliced to those slots. Consequently the surviving piece has the following tree.

* No off-trace branch gives the empty tree.
* One off-trace branch gives exactly that subtree.
* Two off-trace branches give the two subtrees joined at their attachment nodes.

These are again 3-connected cubic graphs or the theta. A two-edge cut may have a side with a single degree-two vertex that simply disappears. The description uses the virtual edge even in that case. Inside a surviving piece the maximal group consists of all its degree-three vertices. A subdivision using all those vertices must use every incident edge, so the graph seen by the maximality test is exactly that reduced graph.

For an ordinary pair, if the outside return is absent, delete that edge first. Its trace includes the first split node, or both initial nodes for EG. This is because the return is one of the three original theta edges. The remaining branches at any trace node are full descendant binary trees, paired ones of equal height. Each resulting piece is therefore again of ordinary type. One further deletion changes at most one edge per such piece. A deletion outside a piece can only spoil one of its virtual returns because the complementary sides of its trace cuts are disjoint. The unsplit theta needs no check as it has too few vertices.

---

### Exhausting the cases

Here is the size calculation in tree nodes. The target is a power of two at least four. At a node inside a binary tree, write s = 2^j − 1 for the size of each child subtree, possibly zero. The rest towards its parent has size A = N − 1 − 2s. The possible surviving counts at this node are

    0,  s,  2s,  A,  A+s.

Neither s nor 2s is a target. The following checks cover the others.

* For B(k), A = 2^k − 2^(j+1) and A+s is odd. A is a target only when k = j+2. The remaining tree consists of the old root and one complete branch. It has no degree-two node.
* For two joined B(k), A is odd. A+s = 2^(k+1) − 2 − 2^j is a target only for k = 2 and j = 1. Indeed j ≥ 2 gives remainder two modulo four, and at j = 1 only 8 − 4 works. The resulting tree is a three-leaf star.
* For a marker with N = 2^(r+2), A is odd and A+s = N − 2^j cannot be a target since j ≤ r. At a base node the sides are a complete branch and the opposite half. Only the half can have a target size. It has no degree-two node.
* For a one-sided prism N = 2^t + 1, A is odd. A+s is odd except at j = 0, giving the tree with a single terminal leaf removed. At a base node the only candidate of target size is a complete branch with one extra end, again without degree-two nodes. For the removed binary leaf case at t ≥ 3 the existing degree-two base node and the newly degree-two parent of the leaf are not adjacent.

At t = 2 the last tree can imitate the four-node path. The actual slot assignment separates them. Start with a triangular prism, split one end of a vertical edge and then the two new corners away from that edge. Smoothing away a terminal triangle gives the right diagram on page 3, up to reflection. A triangle losing any one internal edge smooths to the same single vertex. The genuine graph has three four-cycles, this one has two. The incidence checks in [verify.py](verify.py) give the specified assignment of legs. [forgery.py](forgery.py) constructs both graphs and independently tests the cuts by binary cycle incidence. This completes the single-loss check.

---

## 9. Decoding a surviving open patch

Use a purely topological predicate on the supplied open space U. For a given r ask whether there is a point x of U such that every neighbourhood of x contains the branch set of a copy of P(r) passing the maximality test **in U**. The paths and the outside-point test use U throughout. Only the branch set must fit into the neighbourhood. Requiring accumulation at a point of U avoids records made by an arbitrary cut at its boundary.

Every intact marker that occurs in the schedule recurs at arbitrarily late depths. In any whole cylinder inside an ambient open set choose one fixed address with eventually fault-free windows. This can be done simultaneously for the countable collection of cylinders. At a late occurrence a fresh prism inside the corresponding cell has all its required internal connections. Its branch set is maximal even in the intact space. Such groups are present inside every surviving open patch. Taking smaller cylinders at a point gives the predicate.

Conversely, any successful branch set lies in one original group because all its members are three-arc related in the intact space. For a fixed size the branch sets accumulating at x must come from unbounded birth depths. Finitely many fixed finite groups cannot supply two or more distinct points in arbitrarily small neighbourhoods. The birth cells shrink, so eventually they lie inside the ambient open set defining U. Hence Section 7 applies, and Section 8 excludes all false graphs. The uninjured ordinary counts and the uninjured one-sided prism counts are not targets. Only an authentic P(r) can pass.

Thus the test returns exactly the same record lengths as the intact code. For the basic schedule the bit at position i is the unique b in {0,1} for which the length 2(i−1)+b is returned. Repeating the schedule reconstructs every construction digit. In the packet version both lengths 0 and 1 occur. The first missing length is q+1 and bit pairs begin at q+2, as in Section 8 of the companion paper.

A disconnected survivor is enough for this argument. The next section explains how to read the same record while confined to **one** of its connected pieces.

---

## 10. What is left alive?

### Every nonsingleton component carries the message

In a connected subset with two distinct points, surviving contacts are dense relative to that subset. A sufficiently small cell containing a chosen point misses some other point of the subset. To meet both the cell and its exterior the connected subset must meet a boundary contact, since the finitely many closed same-level cells cover the space. This works at arbitrarily small scales.

Take such a surviving contact x. On one of its two addresses the eventually fault-free windows of Section 6 apply simultaneously at all late levels. At every sufficiently late genuine record, the entire window graph is connected and all its terminal passages are available. One can therefore join x to the new prism and its triods inside that cell. In particular all those marker groups belong to the component of x and approach x.

For a relatively open patch of a nonsingleton component, choose an ambient open O defining it. The positive witnesses just constructed lie inside that patch for a contact in it. In the converse direction any arc in O intersected with X starting at a point of this component stays in the same component. Its three-arc relations and the maximality test at those points agree with those in the patch. This proves the claim for an isolated connected piece.

### Mass and category give opposite answers

A fixed address almost surely has no immediate faults along its sufficiently deep cells. The same holds for mass-almost-every address at once. On this good tail one can connect its point to a port of a late cell by concatenating paths to the next nested port, then the next, continuing in shrinking cells. At each step the immediate edges and all child passages work. One may choose an internal contact of the parent incident to the selected child as the next port. The limit point itself survives for almost every address. Hence almost every point is connected to some surviving contact.

In fact every surviving contact belongs to a positive-mass component. In each depth-d cylinder on its fixed address the expected conditional fraction of addresses with any immediate fault on their own chain from level d onward is O(33^(−d)). This follows by summing the one-step estimates. The chance this fraction exceeds one half is summable. Eventually at least half that cylinder's address mass joins its ports and hence the chosen contact. Countably many contacts suffice. Thus all nonsingleton components have positive mass and there are at most countably many of them.

---

### The singleton points are also everywhere in the middle regime

If Σ 688^(n−1) p(n) diverges, cut leaf contacts occur in every cylinder almost surely. There is at least one interior leaf child per mask, attached by just one contact, verified in the companion calculations. Independent deletion of that contact separates a small, nonempty clopen piece of X. In each open patch such pieces occur with arbitrarily small diameters. For every positive integer k the union of the clopen pieces of diameter less than 1/k is dense and open in X. Their intersection is a dense countable intersection of open sets, since X is completely metrisable. All its points have singleton components.

In the convergent S regime, this residual set has zero mass by the previous page. A random address and a point typical in the sense of topology therefore give opposite impressions of the same survivor. Furthermore every nonempty open subset of X has positive mass, so it meets the positive-mass components too. If instead Σ 688^(n−1) p(n) converges, the expected total number of losses is finite, since each parent has 711 joins. Almost surely only finitely many are lost.

This distinction is about connectivity within the space. A given singleton, taken away from its neighbours and stripped of coordinates, does not encode a message through its one-point topology. An open neighbourhood in X around that singleton still does.

## 11. Computing the critical factor

For the basic code let λ be the spectral radius of the matrix T(1). The exact integer checks give

    117.34861507114 < λ < 117.34861507115.

Specifically, take the row of ones times T(1) to the fifteenth power. The minimum and maximum ratios of coordinates after one more multiplication bound the spectral radius by iteration. The same matrix has a strictly positive left eigenvector u at λ. Its eight recurrent indices are 1, 2, 4, 6, 16, 24, 30, 31. Their submatrix has a positive square, and all columns receive a positive contribution from those rows. The only other nonzero row, 8, has a unit self-loop and no entries into those eight columns. Apply the [Perron theorem](https://www-fourier.ujf-grenoble.fr/sites/default/files/files/fichiers/lecturenotes_boyle1.pdf) on the eight indices, then solve for coordinate 8 and the remaining coordinates.

---

### Why the equality case survives

The second integer certificate gives the componentwise inequality

    103 u < u T(0) < 108 u,          u T(1) = λ u.

For the check let Q be the sixth power of T(1). On the eight recurrent rows each entry of 108Q − Q T(0) and of Q T(0) − 103Q is positive and exceeds eight times the largest absolute entry in row 8 of the respective difference. Other rows vanish. In the eigenvector equation for column 8, (λ−1) u₈ ≤ 221 times the largest recurrent coordinate. Hence u₈ is below eight times that maximum. Left multiplication by u proves the displayed bounds, since u Q is a positive scalar times u.

Let Z(n) count zero labels among the first n construction levels. Starting with u instead of ones changes growth only by bounded factors. Thus Lₙ lies between constant multiples of

    λ^n (103/λ)^Z(n)     and     λ^n (108/λ)^Z(n).

In the basic code stage k uses between k² and k²+k labels and adds k zeros, apart from the single initial label. Therefore Z(n) has order n^(2/3). The n-th root growth of Lₙ is λ. For a < λ the terms of S eventually grow exponentially. For a > λ they fall exponentially. At a = λ the upper bound is a constant times (108/λ)^Z(n−1), still summable. This places the equality case on the side with memory. The second boundary at 688 follows from Section 10.

Equivalently, if p(n) is proportional to the side length of a depth-(n−1) cube raised to the power α, the threshold exponent is log(λ)/log(39), approximately **1.300687577**. This is a scaling law of the chosen contact process. It is distinct from the Hausdorff dimensions of the spatial sets.

The series test works for the packet schedules too. Their label frequencies depend on the packet data. No universal value of 117.35 is claimed for those schedules, for correlated failures, or for damage that removes entire cells.

---

## 12. Reproducing the calculation

The companion is included as [Memory Prism](Memory-Prism.pdf). To run the finite checks in the extracted directory use Python with NumPy and NetworkX and leave assertions enabled.

    python verify.py
    python cuts.py
    python threshold.py
    python forgery.py

[verify.py](verify.py) repeats the finite geometry checks and also checks the crucial +y condition from Section 6. [cuts.py](cuts.py) constructs [the two matrices](cuts.json) by removing a vertex, finding the connected pieces outside it, and checking whether any piece reconnects the two sides of the proposed split. [threshold.py](threshold.py) certifies the inequalities and directly counts the port-separating bridges in four two-level graphs of 473,344 cells each using a depth-first search. The counts agree in all 31 entries per graph.

[forgery.py](forgery.py) computes the cycle-space signature of every edge in the test graphs. Three distinct edges form a cut exactly when their three columns sum to zero over the two-element field, since the cubic graphs are 3-edge-connected. After deletion of one of those edges the other two separate the surviving groups. The program splits along all such cuts, restores the outside passages and checks any candidate marker for graph isomorphism or a distinguishing invariant.

[results.txt](results.txt) records the checks. The optional [figures.py](figures.py) and [paper.py](paper.py) rebuild the illustrations and paper with ReportLab and Windows fonts. Figure export also uses Poppler. No random simulation is used to assert an infinite limit.

### Context and open checks

Fragility under a fixed nonzero failure rate has precedents in [percolation on finitely ramified fractals](https://www.mdpi.com/2504-3110/7/3/231). The specific claims to audit here are the series criterion for these masks, the treatment of deleted contacts in limiting paths, and the recovery of the marker graph after damage. The last of these is the most delicate, especially the reduction to one damaged edge and one possible missing outside return. Independent mathematical review is needed.

The result assumes independent failures. A natural next experiment is to break contacts in spatially correlated clusters, holding the expected number broken at each scale fixed. Such faults may hit both branches of the same marker together. The estimate that excludes repeated local faults would need to be replaced.
