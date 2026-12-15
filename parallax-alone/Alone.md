# What an isolated Parallax component forgets

**Parallax Compact · Mathematical working paper for Matt Scherf · 15 December 2026**

## The answer I get

Take one component out of the family. Forget how it sits in space. Keep all its points, paths, loops and branches, with their full topology. Could we deduce its entire binary construction word?

**My proposed answer is no.** The following two words give homeomorphic spaces, according to the argument below.

    010101010101010101…
    001001001001001001…

There is a stronger conclusion. The original deterministic Compact construction has **exactly countably infinitely many abstract homeomorphism types** among its uncountably many components. For almost every word chosen by independent fair coin tosses, the isolated space has the same homeomorphism type.

The proposed proof is constructive in the mathematical sense. It describes how to match successively finer pieces and proves that the match converges to a homeomorphism. No assumption is made that a map between the two isolated spaces can be extended to the surrounding space. This distinction explains how the earlier result about the full linked family and this one can coexist.

**Research status.** This is an unreviewed argument. The accompanying scripts check the finite substitutions and the routes used in the proof. The infinite conclusion rests especially on the decomposition in Sections 4–6 and the small-piece argument in Section 7. A test of finitely many graphs would not settle the question.

![The same network exposed at different stages](Same-network.png)

In the upper example the first three choices are 010. In the lower example the same three choices start at position two. Follow the route between the two x ports, in the second case inside the cell at (0,31,19). The gold portions show a four-junction network, a pair of parallel routes and a triangle. Each short side arm stands for a whole hanging piece. This finite coincidence illustrates how the matching starts. It does not by itself prove that the infinite spaces agree.

### How much memory survives?

A single isolated 1 late in an otherwise zero word can still be located by counting exceptional groups of junctions. If a feature is repeated indefinitely, its position may cease to be recoverable. In Compact the repeated patterns can be inserted in any remaining passage on either side of a proposed match. This allows their locations to slide.

Here is an explicit continuum of examples of information loss. Take arbitrary bits b₁, b₂, … . Place one or two zeros after each 1 according to the next bit. This gives uncountably many distinct words, all with the same abstract type. They remain distinct components and their original coordinates still encode their words.

## 1. Precise statement

Use the 612-digit base-39 masks in [the earlier junction study](reference/Research.md), with the original coordinates reconstructed from [bends.json](reference/bends.json) with all switches off. Let K(w) be the component for w. A run means consecutive ones. The longest run in a tail counts a run already in progress at the beginning of that tail only from that point onward.

Call a word *regular at L* in this paper if it has infinitely many zeros and satisfies one of these conditions.

* L = 0 and all bits are zero.
* L is a positive integer, no run is longer than L, and runs of length L occur infinitely often.
* L = ∞ and the finite run lengths are unbounded.

**Proposition A.** For each L, all words regular at L give homeomorphic components. More strongly, any ordered pair of distinct matched ports in one can be sent to any such pair in the other.

**Proposition B.** There are at most countably many types over all binary words. Combined with the lower bound in the preceding study, there are exactly countably many. This leaves a finer classification of the exceptional finite beginnings open.

For regular words the index L is a complete invariant. The earlier study gives supremum 2^(L+2) for the size of a set whose points are pairwise joined by three internally disjoint arcs when L is finite. The supremum is unbounded for L = ∞. For the lower bound alone the periodic words repeating a zero and L ones suffice. The new upper bound and the example of two homeomorphic periodic words do not depend on that earlier three-arc invariant.

Sections 2–7 give a proof of A. Section 8 deduces B. Section 9 specifies extensions to variable fields. The countability conclusion is for a fixed construction or a fixed realisation of a field.

## 2. Pieces with two or three terminals

A cell means the whole retained subcontinuum for a finite spatial address. The cells at depth n are compact connected sets of diameter at most √3 / 39^n. Two cells of the same depth meet at a single prescribed point or are disjoint. Three never meet. Each adjacent pair has just one contact, which persists as one edge at every finer level. The six matched ports in a cell are distinct. These are the geometric facts in Section 1 of [the reference proof](reference/Research.md). They follow from the unique matched face pairs, the absence of digits on two boundary faces at once, and connectivity of the primitive graphs.

Number the six outward directions 0, 1, 2, 3, 4, 5 in the order −x, +x, −y, +y, −z, +z. In the local calculations 01 means two directions. Elsewhere a binary word is explicitly identified as such.

Mark two ports of the whole component, for example 0 and 1. These are bookkeeping marks only. In the graph for one replacement add a terminal stub for each specified port. A stub indicates a point of attachment, with no extra arc introduced. All internal vertices stand for whole smaller cells. Edges specify single shared points. A vertex of degree one can be treated as a two-terminal cell by marking a second unused port there as a free end. The choice is arbitrary and need not be detected intrinsically.

The possible four-way sets of directions are 0123 and 2345. Split each such cell into two compact connected parts by **one real bridge in its next replacement**, as follows. In the table b is the next label inside the cell.

| Four directions | Two pairs | Endpoints of the bridge, one on each side |
| --- | --- | --- |
| 0123 | 03 and 12 | (19+15b,26,28) and (19+15b,25,28) |
| 2345 | 25 and 34 | (25,19+15b,24) and (25,19+15b,23) |

The two sides of the cut graph contain the indicated pairs of marked ports. The closed unions on the two sides share just the bridge contact. Write s for this extra terminal on each half. The new three-terminal types are 03s, 12s, 25s, 34s. The abstract partition of the four directions is the same for either next bit. When expanding a half, use only its side of the replacement graph and retain the bridge stub. Subsequent four-way cells are split by the same rule.

This is an exact way to partition the space. It never adds a fictitious segment. Each half still has the diameter bound of the parent cell. Once that half is opened, its children belong to the next spatial level. Replacing the halves on both sides is consistent because the deleted bridge is exactly their common contact.

## 3. The finite replacement rules

After the split the replacement graph, including terminal stubs, has maximum degree three. Its cycles are vertex-disjoint rings. Temporarily shrink each ring to one node to get a finite tree. Keep the identity of every attachment and every cell on each ring. We use this tree to organise the pieces. No circle is collapsed in the actual component.

The finite verification in [pieces.py](pieces.py) and [check.py](check.py) covers 15 choices of a port pair, eight ordinary triples and four half triples in each mask. It establishes the following facts.

* The contracted tree has degrees at most three. A ring has either two or three exits, including any terminal stub. There are no rings with a single exit. Its trivalent cells are precisely its exits.
* The sets of exit types on rings are {013,135}, {245,34s} and {234,245,34s}. All cells on a ring between consecutive exits have degree two.
* For a three-terminal piece there is a unique meeting node of the three paths in the contracted tree. If it is an ordinary vertex, the next centre is another three-terminal piece. If it is a ring, all its exits are used. Denote the three exit types 234, 245 and 34s by E, F and W.

Here is the entire centre calculation. A single type means the new meeting node. A triangle means the central ring with the three marked arms. The entry in parentheses is the old arm which reaches F.

| Three terminals | Next bit 0 | Next bit 1 |
| --- | --- | --- |
| 013 | triangle (1) | 024 |
| 015 | 024 | 015 |
| 024 | 024 | 024 |
| 123 | 024 | 12s |
| 135 | 024 | 024 |
| 234 | 024 | triangle (4) |
| 245 | 015 | 024 |
| 345 | 024 | triangle (4) |
| 03s | triangle (s) | 024 |
| 12s | 024 | 12s |
| 25s | 015 | 024 |
| 34s | 024 | triangle (4) |

The table has two important consequences. A step without a triangle enters a set of states from which a triangle never occurs. After any triangle, E and W split again precisely on consecutive 1s, and F never splits. Each new E and W has its arm 4 pointing along the new ring towards F. This last incidence matters because we must preserve how the three arms attach, not just the number of vertices.

Whenever the centre is an ordinary vertex, each of the three paths to it contains an ordinary degree-two cell before reaching the centre. In particular the eventual centre is separated from its three terminal points. These statements are checked on the actual graphs, including all the half pieces.

## 4. What is kept when a route is chosen

This section describes the whole space on both sides of a route. Omitting hanging branches here would invalidate the result.

### Finite trees and their end pieces

Call a compact piece with two distinct specified terminals a *connector* when it is one of the pieces described below. Its terminals are the only points through which it is attached to the rest of the current decomposition. The whole starting component is one connector with two chosen ports. We use the word to include pieces with loops and branches.

A finite tree from Section 3 with two terminal stubs has a unique route in the tree joining them. The tree can also be a portion cut out by keeping the part between two stubs, including every side branch there. Along this route keep ordinary degree-two cells, ring nodes and ordinary trivalent nodes. A degree-three node has one unused incident branch. Keep the **entire** unused finite tree as a side piece. It has a free leaf, because no contracted ring or ordinary branch node is a leaf. Choose one such leaf and mark an unused port there. This gives the side tree a second terminal. No point is discarded and the choice remains inside the piece. An ordinary degree-two cell is itself a connector to be opened by the next substitution.

The same convention applies to a finite tree with three terminals. Remove its meeting node. Each leg is a two-ended tree with all its side branches, possibly empty if the arm runs straight into the centre. If the meeting node is a ring, the three ring paths between consecutive exits give additional chains of ordinary two-terminal cells. All joins use the original contact points.

### Settling the centres

Follow a three-terminal meeting that never splits again. The successive centre pieces are nested, connected and shrink to a point. On each of its three sides there is a sequence of two-ended tree pieces leading to this point, one contribution from each generation. The successive pieces on a side meet end to end, and they converge to the centre because their tails lie in the shrinking centre cells. Their union with the centre is a compact connected arm. Two different arms meet exactly at the limiting point. This follows by separating them in the finite tree outside each later centre piece and intersecting the nested centres. Each arm is nonempty, with ordinary two-terminal cells arbitrarily close to the centre.

If the meeting splits, replace it by three meetings on a triangle, keeping all three old legs and the three paths of the ring. Follow the new meetings the same way. Each particular group of splits stops after finitely many generations since there is a later zero. From then on the preceding shrinking-centre description applies at every resulting vertex.

We have obtained a **finite graph of junction points**, whose edges and outgoing arms are connectors. Each connector is a chain of ordinary two-terminal cells or finite two-ended trees as above. A chain can accumulate at one or both ends, where its remaining tail is contained in shrinking cells. A chain with no intermediate cells in one finite step still has the nonempty final arms from the settled centres. Concatenations at a free end or along a side tree use the same description. All internal links of the graph are retained, including the two separate routes around a two-exit ring.

This construction uses finite subtrees and chains of them, with new finite trees obtained only by opening smaller cells. In particular a path through a ring never instructs us to choose just one of its two arcs.

## 5. The list of possible finite networks on a connector

We call the following local networks *events*, ordered from the first terminal to the second along the route in the contracted tree. Their arms and internal edges stand for whole connectors. In an event with a third arm the unused side tree of Section 4 is attached to that arm. Call the three positions left, right and side, abbreviated L, R, S. In subscripts L also denotes the run bound when the context is numerical.

1. **Y** is one settled junction with a side arm.
2. **B(k)** comes from a two-exit ring. It begins with two junctions joined by two parallel routes, one external arm at each. One end undergoes k rounds of splitting. In the first split it becomes a triangle, sending one of the two ring legs to F and the exterior arm to an active corner. At each further round both active corners of every new triangle split with the arm towards F becoming the new F leg. Record which end grows if k > 0.
3. **T(r)** begins with a three-exit triangle, and its E and W corners undergo r more rounds of splitting by the same rule. Record which of the three old arms meets F. This also describes an ordinary trivalent node that starts by splitting into a triangle. When r = 0, recording an F arm is harmless extra information, since a triangle is symmetric.

The distinctions here specify sufficient matching data. We do not need to prove the networks intrinsically recognisable. An event is an instruction to expose a finite graph, placing connectors on every edge and arm. Its external arms end in distinct settled junctions for a ring, or in the single junction of a Y.

**Why these are all the shapes.** On the 013–135 ring, only 013 can split, on a 0. Its leg 1 is one of the two ring legs. On the W–245 ring, only W can split, on a 1. Its leg 4 is likewise a ring leg. Thus the first split has the B form in either case, up to exchanging the initial parallel routes. All later choices of which active corner to call E or W are immaterial. Both have the same split rule, and their distinguished leg is towards F. On a three-exit ring the same observation proves the T rule. A trivalent node off a ring gives Y or T according to its first centre step. The verification checks all trivalent types and the actual cyclic adjacencies.

For a regular word with finite L the list is

    Y
    B(k) for 0 ≤ k ≤ L+1, with both growth directions when k > 0
    T(r) for 0 ≤ r ≤ L, with all three F positions.

For L = ∞ include all finite indices. There is no infinite event. For instance, a 013 exit growing on 0 followed by r ones gives B(r+1). A W exit growing on k consecutive ones gives B(k). This establishes the upper bounds.

**Exposing one event.** At a chosen occurrence split the current connector into its two flanking connectors, the internal edge connectors of the event and, when applicable, a connector on the side leading to a free end. Include the settled outward legs in the flanks and side. This creates a finite closed cover. Distinct members meet only at the designated graph vertices. Two parallel edges may have both ends in common. The old terminal points stay at the outer ends of the two flanks. If a choice is several substitutions down, the preceding and following portions of its route are included in those flanks, with their branches intact. The other nodes of a finite tree can be left unopened until needed.

Each new connector has the same description as in Section 4. In particular an internal edge has two settled arms and the intervening chain. A side connector has the outgoing arm and the unused finite subtree, with a chosen free end. This closure under taking smaller connectors is why the construction can be iterated. No positive-length undecorated graph edges have been introduced.

## 6. Every allowed event is available in every remaining passage

An ordered two-terminal cell is written xy for entry port x and exit port y. For one replacement follow the route in the contracted tree and list only ordinary degree-two cells on it, with the two directions in order. These are genuine subpassages, outside the interiors of any ring nodes. Repeat inside these cells for one more step.

For every one of the 30 ordered inputs and every pair of next labels, this yields exactly the following set in the original masks, ignoring multiplicity.

    01 02 03 05 10 12 14 20 21 23 25 30 32 34 41 43 45 50 52 54

Only 01, 10, 23 and 32 are needed. They are available at **every** later depth at least two steps away. Apply the two-step statement after first following ordinary passages for as many steps as necessary. Each one-step route has such a passage. [local.json](local.json) records the directed transitions.

Here are the other local facts used in the argument. The label b is the one used to expand the chosen ordered cell.

| Route | Occurrences guaranteed in its tree |
| --- | --- |
| 01 in either mask | A stable Y, a W–245 ring entered at W, a 013–135 ring entered at 013, and a 345 node whose leg 4 is on the right |
| 10 | The preceding route reversed |
| 23 in either mask | A 03s node whose s leg is on the side |
| 23 at b = 0 | A three-exit ring with F on the left |
| 32 at b = 0 | The same with F on the right |
| 23 at b = 1 | A three-exit ring with F on the side |

To find B(k) for 0 ≤ k ≤ L, choose a late ring birth just before exactly k leading ones and then a zero. Use W–245 in route 01 or 10. With finite L, B(L+1) is supplied by 013–135 just before a zero followed by L ones. This works for L = 0 too. With unbounded runs any finite k occurs as a final segment of a sufficiently long run.

To find T(r), choose a late position j so that exactly r consecutive ones follow it before a zero. This is always possible for each permitted r. The bit at j is either 0 or 1.

* At 0, use the ring in 23 or 32 at step j for F on the left or right. For F on the side use the 03s node from a 23 route at step j−1. It splits at step j with s going to F.
* At 1, use the ring on route 23 at step j for F on the side. For left and right use the 345 node from 10 or 01 at step j−1. Its arm 4 goes to F.

This gives all events arbitrarily deep along any ordinary two-ended cell. The construction works inside any nonempty connector being used in the matching. Indeed, a fresh full two-terminal cell already suffices. The flanks and internal edges of an exposed event contain ordinary two-terminal cells along the settled arms, as does its side connector. More generally any open gap along a route between previously exposed events or between finite joins contains such a cell. If the gap meets a junction, take an ordinary cell along its outward arm before reaching it. If it consists of consecutive ordinary cells, open one. The only empty cases are a repeated cut at the identical point and a zero-step leg in a finite substitution, which contributes no separate gap. This last observation will allow distinct exposed joins to be separated by an event.

## 7. Why a finite matching extends to a homeomorphism

This is the part for which a list of recurring local shapes alone would be insufficient.

### The finite refinement property

Take any current finite cover by connectors obtained as above. For every ε > 0 there is a **finite** sequence of event exposures refining it to a cover of mesh below ε. Here mesh is the largest diameter of a cover member.

To see this, temporarily use the original cell construction on this side only. Choose n so that 5√3 / 39^n < ε. Mark all contacts between distinct depth-n cells. There are finitely many. We will leave at most one such contact in each connector apart from its two terminals.

Here are details of why a marked contact can be dealt with after finitely many steps.

1. Each mark is an actual join between two smaller cells at some finite level, possibly a bridge used in splitting a four-way cell. The replacement rules retain that join. Inside a finite tree it is either on the chosen route, in a ring, or down an unused branch. Inside a ring it is on a specific ring path or is an exterior join. Inside a hanging branch one reaches it by a finite walk in the finite tree.
2. A join on the route between units stays as a separator between two consecutive closed subchains. It need not become a vertex of the matched network. A join inside a ring or down a branch can be reached by exposing the corresponding event and continuing into the relevant internal edge or side connector. Traversing an unused branch strictly reduces the remaining old finite subtree. No step requires exposing all the intervening junctions on a route.
3. For a mark lying deeper inside a cell, open that cell in the description. If the mark is in a settled arm, it belongs to a **finite** contribution to the arm, or is the join of two such contributions. It cannot be the limiting centre. A settled centre is interior to its nested three-terminal pieces away from their terminal contacts, and at sufficiently late steps is in ordinary interior cells. In particular its spatial address is unique. A fixed contact cannot remain in the shrinking centre pieces forever. In a finite cluster of splits the same argument applies separately at each final centre.

Equivalently, one can trace the mark through the replacement description before choosing any matching on the other side. Its original finite address follows only finitely many substitutions before its two incident cells are distinguished. Each finite tree on the way has only finitely many side branches. Regrouping the centre substitutions into arms places that join at a finite location in a chain, since only the noncontact centre is at the infinite end. An edge between two trivalent cells can be regrouped into an internal edge connector, but it is then the join between the arms from its two ends. This does not generate another descent through the same old cells. These observations also apply when the bridge between two normalised halves is itself the mark.

Thus finitely many event exposures suffice to bring each of our finitely many marks either to a terminal or to a serial join on a current connector. One can keep previously located serial joins during this process. An exposure to one side leaves the join in the corresponding flank. Finitely many serial joins on one connector can now be separated by exposing an event in each gap between consecutive distinct joins, using Section 6.

Each final connector is connected and contains at most three marked points counting both ends. The depth-n cells which it meets are connected via contacts in that connector. Otherwise two disjoint finite closed unions separate it. Each contact belongs to exactly two cells. Hence it meets at most four depth-n cells and its diameter is at most 4√3 / 39^n. This proves the finite refinement property. It avoids any inference of small diameter merely from the number of graph expansions.

### Alternating sides

Start with the two whole spaces regarded as connectors, matching the designated terminal points in order. Maintain a one-to-one correspondence of a finite cover on each side, including how their terminals coincide. When exposing one event on one side, find the same event in the corresponding connector on the other side by Section 6. Use the matching of arms, including the side or the direction of growth where applicable. Match the new finite covers by their graph incidence and choose the new free terminal at the end of the side branch when there is one. The incidence data agree.

For stage m first drive the mesh below 1/m in the first space, matching these finitely many operations in the second. Then drive the mesh below 1/m in the second space, matching them in the first. Subdivision never increases mesh. Each step is possible because the new pieces are again connectors with all the same events available. Neither the cell depths nor the physical lengths are required to agree.

For a formal last step, take the finite union of the products of corresponding closed pieces at each stage. These are nested compact relations projecting onto both spaces. Their intersection still projects onto both by compactness. For a given point on one side, all pieces containing it on that side either form a singleton family or share one recorded terminal. Their partners also share the corresponding terminal, so the diameter of the possible images is at most twice the other mesh. It tends to zero. The same holds for preimages. The limiting relation is therefore the closed graph of a bijection between compact metric spaces, hence a homeomorphism. This proves Proposition A.

## 8. Counting the types

Every word with infinitely many zeros has a suffix regular at some L. For unbounded run lengths take L = ∞. Otherwise discard the finitely many runs longer than the largest length occurring infinitely often. If only finitely many ones occur, take the all-zero suffix. This argument allows a cut at a run boundary.

A finite prefix presents the space as finitely many suffix pieces glued at contacts. The number of marked contacts on each such piece is at most four. Indeed only a matched port digit can inherit an older contact, at most one, and each matched digit has internal degree at most two. Other cells have degree at most four. The possible four-way cells can be split by Section 2. A one-terminal piece receives a spare port, and a piece with no terminals receives two spare ports. Two-terminal pieces have the universal matching of Proposition A. For three terminals, settle the centre as in Section 4. It gives a finite graph with connectors on its arms and edges. Each of these connectors has the same matching property, since every further suffix remains regular at the same L and Section 6 applies to every remaining passage. The same holds for the halves of a four-terminal piece.

Thus after a finite prefix the only additional data needed to give a sufficient description are a finite incidence graph and the identifications of finitely many terminals. The actual lengths, fields and choices of the connectors inside those edges need not be recorded. There are countably many finite descriptions and countably many choices of L. Words with only finitely many zeros form a countable set themselves. This proves the upper bound of Proposition B. It is a bound by sufficient descriptions, with no claim that different descriptions always give different spaces.

The distinct periodic examples in [the earlier study, Sections 4–6](reference/Research.md) supply the lower bound. In particular repeating 0, 01, 011, 0111 and so on gives strictly increasing finite maxima for the three-arc invariant. Repeating 01 and repeating 001 both have L = 1 and the same maximum of eight. Here the new result is the actual homeomorphism, which does not follow just from equality of that maximum.

For the probabilistic claim, fix a positive integer m and use disjoint blocks of length m+1. Under fair independent bits the probability of a particular block being a zero followed by m ones is 2^(−m−1). The probability of missing this pattern in the next N blocks tends to zero. With probability one it occurs arbitrarily late. Intersecting the resulting countably many probability-one events gives infinitely many zeros and unbounded runs almost surely. Proposition A puts all these words in one type. The argument works for any independent identically distributed bit law giving each symbol positive probability.

## 9. What changes when the scaffold moves?

These extensions concern the upper bound and matching proof. They use the same terminal and contact facts. Within one component the bit at a given depth is common, even when the spatial masks at that depth vary.

**Coordinated 15-bend model.** A bend transports a degree-two site to another site with the same neighbours. Its neighbours also have degree two. These changes are away from rings, matched ports and branching sites. Transport the four-way cuts by that graph isomorphism, including changes at a cut endpoint. The adjacent cells there still have two directions. The centres, their arm attachments and the activated ring positions are unchanged. In the oriented passage calculation discard every ordinary degree-two cell whose directions could have changed. Even with this omission, 01, 10, 23 and 32 are present after every two substitutions. The check uses the full combined envelope, so the choices may vary from one occurrence to the next.

**Restricted two-path model.** Consider the previously studied eight-cycle layouts whose second path retains its last step from (19,15,19) to (19,16,19). There are 704,718,614,097,882,075,243 such local layouts. Consecutive path steps plus the fixed core already give a connected copy of the old graph of rank eight. Equality of ranks leaves no extra edges. Transport the cuts via the path-step identification. All rings are fixed and the four-way pairings are unchanged.

The first start can have 015 or 013, the first end can have 015, 125 or 145, and the second start can have 123 or 235. The second end has 0123. Extra input 125 has outputs 015 and 12s on 0 and 1 respectively. The corresponding outputs for 145 are 12s and 024, and for 235 they are 015 and 024. A centre at the first end with nominal output 015 may actually give 125 or 145. All these outputs remain in the nonsplitting set. A new off-ring 013 can initiate a T event under exactly the same rule as before. It adds no new shape. The original witnesses for Y, the 345 and 03s positions and the ring positions required in Section 6 are fixed. Removing both variable paths from the search for unchanged directed passages still gives 01, 10, 23 and 32 after any **three** substitutions. This suffices for arbitrarily late availability.

The `corridors.py` check verifies these additional facts. For the wider two-path family with extra edges, the tree calculation above has no such general justification. There is no conclusion here for that whole family or for the independent leaf menus.

## 10. Reproduction, context and questions for a reviewer

The executable checks use Python 3.10 or later with NetworkX. The illustration alone also uses Pillow. Run with assertions enabled in the extracted folder.

    python check.py
    python corridors.py
    python example.py

* [pieces.py](pieces.py) builds the complete replacement graph for each terminal configuration, resolves fours and constructs the temporary trees.
* [check.py](check.py) checks the centre table, adjacency of the active corners, the protected directed passages and the positions of the marked arms. [local.json](local.json) contains the finite tables.
* [corridors.py](corridors.py) checks the corridor extension using the earlier coordinate and path data. [results.txt](results.txt) records a run.
* [example.py](example.py) verifies the illustrated common fragment. It provides a finite illustration of the construction.
* [The earlier paper](reference/Research.md) and its supporting files are bundled for the geometry and lower bound. The two-path coordinates are taken from the supplied Parallax-two-paths study. The changes, computations and proofs in this note are local research.

The matching strategy has relatives in the uniqueness of [densely coloured rational orders](https://oro.open.ac.uk/6113/1/download.pdf) and of [generalised Ważewski dendrites](https://arxiv.org/pdf/1610.08488). Neither result covers these looped pieces directly. The shape and availability checks and the proof about contacts are needed here. No historical priority or independent peer review is claimed.

The most useful attempt to disprove the argument would target a specific failure of the finite refinement property. Could some positive-diameter part stay hidden inside one connector after all its finitely prescribed contacts have been exposed? Could a side piece have an unrecorded second attachment? The tree, contact and shrinking-centre arguments address these issues. They deserve independent checking. A separate open question is the simplest complete invariant of the countably many exceptional types.

For the original ambition, the distinction is useful. A genuinely infinite record in the topology of an isolated component would need some feature that the matching cannot reproduce in every remaining passage. One direction is to give different branches different permanently bounded sets of possible junction sizes, with their order recognisable using only separation. Such a change would require fresh proofs of the projection and linking identities.
