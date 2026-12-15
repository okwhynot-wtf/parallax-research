# Neighbours and the cost of repair

**Parallax 2 · Working paper for Matt Scherf · 15 December 2026**

## 1. Can the fractal keep its own memory alive?

Two neighbours can exchange their states. One repairs and the other opens a gap in the same move. The main construction uses one working or broken state per join, at most seven immediate neighbours and a total update rate at most one per join. These bounds are the same at every depth.

**Four neighbours suffice.** Section 12 gives a sparser version that reads the direction of scale from a local triangle. It uses no distance measurements. Seven fair coin tosses suffice for each exchange decision between scales.

In an appropriate statistical equilibrium the abstract message remains readable at every instant, even while each particular join breaks and repairs infinitely often. At every instant there are infinitely many missing joins in every open region. There is no master copy of the message in the rule. The possible meeting sites and their local hierarchy still exist.

This is a result about **maintaining** a record. A completely broken system has nothing to exchange. There is also a firm limitation on independent external damage. Even a very small uniform independent rate of forced losses throughout the infinite hierarchy defeats this model with bounded local repair.

### What the claim assumes

* Choose a fixed message in the basic Memory Prism code. Use the initial distribution specified in Section 4 or the bounded variations in Section 8.
* The update mechanism can recognise two joins that share a cell and which one, if either, belongs to a finer scale. It never requests the depth number, the message, a global count or a connectivity calculation.
* Readability concerns exact topology at infinite resolution. It depends on the proposed marker analysis in [Memory Prism](reference/Memory-Prism.pdf) and [The boundary of memory](reference/Boundary.pdf). The proof of continuous readability below uses a stronger probability estimate than a test at individual times.

The [30-second film](Cooperation.mp4) shows a selected repair followed by a separate random experiment. Section 13 gives scripts, evidence and limitations. This paper and its predecessors are research drafts requiring independent review.

---

## 2. What one exchange can achieve

![A missing bridge and a missing loop edge](Swap.png)

Here is an exact example in the first-level graph of mask one. Of the 711 possible joins, remove the one between cells (34,34,31) and (34,34,32). The resulting connected groups contain 452 and 236 cells.

There is a 16-cell square loop in the plane x = 34. Exchange that gap with the working contact from (34,34,31) to (34,35,31). The two contacts share the first cell. The first becomes active. The second disappears. Its endpoints are still connected by the other 15 steps around the loop. All 688 cells now connect.

Both states use exactly 710 working joins. The script checks both masks. Each has 495 bridges and 48 directed swaps of a lone bridge gap with a neighbouring loop edge. The example has the largest smaller component among these 48 possibilities in its mask.

The rule also permits the reverse change. It never tests whether a proposed swap will help. The question is whether its long-term distribution can protect the much finer topological record.

---

## 3. Specifying the neighbours

Let K be one intact component. Each level-(n−1) parent has a connected graph of 688 children and 711 joins. Each of these joins represents a single shared point first introduced at level n. When a join is off, remove that point, including both addresses. No other material is removed.

Build a second graph H whose **vertices are these possible joins**. The edges of H specify the local interactions. They are never added to K as new paths. H is retained when a join is inactive.

1. Within one parent connect two joins if their edges in its child graph have a common endpoint. This is the line graph of the 711 edges.
2. A join of two children has a unique matched boundary grandchild on each side. Connect the join to each new join incident to that grandchild inside its corresponding child. These are the only interactions between successive scales.

The matched grandchild has one incident join, except on the positive y face where it has two. A coarse join thus has two or three immediate finer neighbours. The seven incidences at the six possible matched boundary digits in a mask all involve distinct edges. A finer join can therefore have at most one coarser neighbour.

[The mask calculation](cooperation.py) checks all four parent and child label combinations. There are 826 same-level interaction pairs within one parent and 1,664 pairs from its joins to the following level. The joint upper bound on the number of neighbours is seven. The bounds by individual site, including a possible coarser contact even if absent, are as follows.

| Maximum possible neighbours | Sites per mask |
| --- | ---: |
| 3 | 6 |
| 4 | 323 |
| 5 | 296 |
| 6 | 69 |
| 7 | 17 |

H is connected. Each parent's line graph is connected, and each child is incident to an edge of the connected mask. That edge has at least one interaction into the child's line graph. The two kinds of interaction take place in a common cell, so the spatial range goes to zero on refinement.

---

### How a join recognises the finer neighbour

No global coordinate frame or depth label is needed to choose between the two exchange rates. Keep the possible interaction links of H. A site can classify them by comparing their lengths to the shortest one it sees, even with fairly inaccurate local measurements.

Each cell has six matched contact ports. In units of its side length, port i lies in the closed grid cube indexed by the matched digit Pᵢ, of side 1/39. Let d be the absolute difference of the two digit indices on one axis. The absolute difference of actual port coordinates on that axis lies between max(0,d−1)/39 and (d+1)/39. Squaring and summing the three bounds over the 15 port pairs in both masks gives

    √481 / 39 ≤ port separation / cell side ≤ √1593 / 39.

A horizontal interaction at a level-n join spans two different ports of the same level-n cell. An interaction to a finer join spans two ports of a level-(n+1) cell, the matched boundary grandchild. An interaction to a coarser join spans two ports of a level-(n−1) cell. The same geometry holds even with the gaps open, since distances refer to the possible sites on the retained scaffold.

Take the smallest measured distance among the incident links as the local unit. Allow each distance an arbitrary multiplicative error from 5/9 through 9/5. For D = √(1593/481) × (9/5)², the measured ratio for each successive band k lies between 39^k / D and 39^k D. Indeed at least two finer neighbours exist, and even the largest possible measured finer distance is less than the smallest possible measured same-level distance. The three bands give the following rule.

| Measured ratio | Neighbour |
| --- | --- |
| Below 6 | Finer |
| Between 6 and 240 | Same level |
| Above 240 | Coarser |

The first band ends below 5.897, the second starts above 6.614 and ends below 229.957, and the last starts above 257.957. [The integer checks](cooperation.py) verify the strict bounds by squaring. Each join can use its own unit. This classifies existing links, without inferring H itself from a point cloud. The reader of the message needs none of these measurements.

---

## 4. The local rule and its equilibrium

Call a missing join a gap and assign it value 1. A working join has value 0. On each interaction pair run an independent Poisson clock of rate 1/7. If the two values agree, leave them alone. If exactly one is a gap, assign that gap to one of the two sites as follows, using a fresh independent coin.

| Pair | Assignment |
| --- | --- |
| Same level | Either site with probability 1/2 |
| Successive levels | Coarser site with probability a/(1+a), finer site otherwise |

Here a ≥ 1 is one fixed finite bias. No level-dependent probability is looked up. Each site sees proposals at total rate at most one. In a finite truncation ignore interaction edges leading outside. The number of gaps is conserved exactly. For an infinite population conservation means each move exchanges the two states, with no creation or annihilation.

The infinite system is well-defined. The influence of one site on a prescribed site across a path of length k within a bounded interval of duration D requires k ordered clock rings. Summing over at most 7^k possible paths gives a bound D^k/k! for a path reaching that far back, using ordered Poisson factorial moments even for repeated edges. This tends to zero. Thus each local history on a bounded time interval is determined by an almost surely finite region. The same argument works forward from a finite perturbation.

### Why the gradient appears

For any z > 0 consider independent initial gap indicators with odds

    rₙ = z a^(1−n),      pₙ = rₙ/(1+rₙ).

On a pair with one gap, its conditional placement probabilities are exactly the update probabilities. Across consecutive levels the ratio of the two odds is always a. The update is a conditional resampling and preserves the product law. This also gives detailed balance, equality of the two stationary probability flows across any permitted transition. Apply this in finite truncations and then use finite influence to take the limit.

The equilibrium has a gradient even though the mechanism has fixed local capacity. It favours working joins on the fine scales. The parameter z sets the overall load and never enters the dynamics. Section 9 explains how closed finite systems can realise this distribution as a limit. No convergence from arbitrary initial conditions is assumed.

---

## 5. The proposed phase diagram

Write λ for the basic code growth constant from [the preceding damage study](reference/Boundary.pdf). The verified integer bounds are

    117.34861507114 < λ < 117.34861507115.

For each fixed basic message and stationary load z > 0, the following claims are simultaneous over continuous time with probability one.

| Bias a | Behaviour |
| --- | --- |
| 1 ≤ a < λ | At every instant all connected components are singletons. The unmarked space has the same type for every message. |
| λ ≤ a ≤ 688 | Every open patch carries the record at every instant. Missing joins are dense. Every particular join opens and closes infinitely often. |
| a > 688 | Only finitely many gaps exist. Their number stays fixed, possibly zero. The record survives. |

Readability means that the exact abstract topology determines the infinite message and thus the construction word. It also applies in each relatively open patch of a nonsingleton connected component. A lone point with no coordinates contains no such record. Whole-space connectedness is unnecessary.

### Spatial estimates used below

Take the two integer transfer matrices T(0), T(1) from the earlier work. They count how a separation of six ports into two sides in one child can propagate to its parent. Let z₀ here denote the row of 31 ones, distinct from the scalar load z. Put zₙ = zₙ₋₁ T(wₙ) for construction label wₙ, and Lₙ = min zₙ. Then max zₙ ≤ 9 Lₙ and Lₙ ≥ 33^n. For each fixed cell and pair of its ports the number of level-n joins individually essential to connecting them inside the cell is comparable to Lₙ₋₁ at all sufficiently large n.

The n-th root of Lₙ tends to λ. Moreover Lₙ is bounded above by a constant times λ^n exp(−c n^(2/3)) for some c > 0. The extra factor comes from the recurring zeros of the basic code. Thus the series Σ Lₙ₋₁ pₙ converges precisely when a ≥ λ, including equality. The preceding spatial proof and integer verification are supplied for checking these inputs. The packet-mode codes need their own series tests.

---

## 6. Why there are no exceptional blackouts

At any preselected time the sites have independent states in equilibrium. Their **histories** are dependent because two sites exchange states together. Taking the union of everything that failed during an interval and treating those losses as independent would give an unjustified argument.

### A bound for simultaneous losses

Fix an interval of length D and any finite set F of k joins. Let A mean all those joins are missing simultaneously. In stationarity at any fixed time its probability is the product of their p values. While A holds, the rate at which it can end is at most k. If A occurs at any time, either it still holds at the right endpoint or at least one exit from A occurred. Expected exits are bounded by D k times its stationary probability. Hence

    P(A occurs during the interval)
        ≤ (1 + D k) × product of the k probabilities
        ≤ product over the k sites of [(1 + D) pₙ].

This needs no independence between exchanges at different times. It applies to a union of disjoint finite certificates required to hold together. It does not assert that everything ever missing in the interval has this distribution.

### Summing the ways a connection can fail

A certificate is an inclusion-minimal finite set of missing internal joins forcing a specified two-sided separation of a cell's ports in a finite truncation. Any such separation in the limiting port partition already appears in a finite truncation. Assign a weight wₙ = (1 + D) pₙ to a level-n gap and multiply the weights within each certificate. The previous inequality lets us sum the weights as upper bounds on hitting probabilities.

For clarity, here is the counting estimate adapted from [The healing of memory](reference/Healing.pdf), pages 13-15. At depth d let s(d) be the column of total certificate weights for the 31 splits, first at a common finite truncation N. Set Q(d) = z_d s(d). The total weight over all splits is at most Q(d)/L_d. A single affected child contributes at most the transfer matrix times the child column. A single lost immediate join contributes at most a fixed constant times its weight.

---

### Combined failures

To justify the count for many affected children, colour the disconnected pieces of the parent by their prescribed side. Unmarked parts may take either colour. Pull these colours back to the six ports of each child. Every affected child must see both colours and its loss set must be minimal for that split. Otherwise a loss could be restored without invalidating the colouring, contradicting parent minimality. With a single affected child, identifying same-coloured ports in that child still separates the two parent sides, exactly the transfer matrix test.

Different children and immediate edges use disjoint sets of joins. The **weights** therefore multiply. There are 688 children and 711 immediate edges, so all terms with at least two affected inputs are bounded by a fixed constant times the square of their summed input weight when that sum is small. Using max z_d ≤ 9 L_d, L_(d+1) ≥ 33 L_d and absorbing the squared immediate weight yields

    Q(d) ≤ Q(d+1) + C L_d w_(d+1) + C Q(d+1)²/L_d.

Write R(d) for the sum of Lₙ₋₁ wₙ over n > d. It tends to zero on the readable side. Starting with Q(N) = 0, backward induction gives Q(d) ≤ 2 C R(d) for all sufficiently large d uniformly in N. Indeed, summing the recurrence, the linear input costs at most C R(d) and the error costs at most 4 C³ R(d)² times the tail sum of 1/L_j. The same bound makes the assumed input smallness valid for all late d. Increasing N includes every finite certificate, since refining with intact cells preserves finite connectivity.

### Protecting an entire spatial window

Set m = d + ceiling(√d) + 3. In a depth-d cell count broken internal joins through depth m and deficient depth-m cells. A cell is deficient when some split has a certificate. Distinct inputs to this count use disjoint joins. Each input has certificate weight O(33^(−d)) or less, and there are at most a constant times 688^(m−d) possible inputs. If two occur **at the same instant** their certificates can be combined. By the simultaneous loss bound, the chance that anywhere at depth d two faults ever coexist in one window is at most

    constant × (688/1089)^d × 688^(2(m−d)).

---

### Passing to the topology

This bound is summable. Along any fixed address even a single window fault at any time in the interval has summable probability over depth. The Borel-Cantelli argument gives both claims simultaneously for all sufficiently late depths, and on all of the countably many required port addresses and one representative address per cell. Finite spatial levels may be arbitrarily damaged.

These are exactly the deterministic hypotheses in Sections 6-10 of [The boundary of memory](reference/Boundary.pdf). Briefly, late simple port crossings lift to arcs, the birth window of a late junction group has at most one local fault, and a maximal marker test on the reduced cubic graph rules out imitations. Along the selected addresses arbitrarily late intact markers for every bit still occur. That proof recovers the message in every open patch. The dependence on the earlier topology argument, especially the rejection of false markers, is material.

Apply this on successive bounded intervals. Countably many probability-one events now cover **all** instants. This argument establishes readability at each instant. It does not imply that one fixed set of witnessing paths lasts for the whole interval.

## 7. What happens below the threshold?

For any fixed cell and port pair, the sum of gap probabilities over the individually essential joins diverges when a < λ. The interaction graph has maximum degree seven, so a greedy colouring with eight colours leaves at least one independent colour class on which the sum still diverges.

At the start of a unit interval, ask that a given essential join be missing and that no incident clock ring throughout the interval. This probability is at least pₙ exp(−1). Across the selected class these tests are independent, since the initial states are independent and the incident clock sets disjoint. There is almost surely such a missing separator for every cell, every pair and every integer unit interval.

Consequently all those separations persist throughout that interval. The finite clopen partitions and the dense countable deletions of the preceding proof give the same Baire-space topology for every message, simultaneously over time. In particular every component is a single point. Applying the same colour argument to **all** joins in each cylinder proves density of gaps at every time for a ≤ 688, since the expected gap counts per level then have divergent sum.

---

## 8. Nothing has to stay broken or working forever

In the regime λ ≤ a ≤ 688, every join switches infinitely often with probability one. Here is a proof that does not assume ergodicity.

Suppose a site eventually stops changing. If a specified neighbour disagreed with it infinitely often, each fresh occasion of disagreement would have a uniform positive chance that their mutual clock rings before any other incident clock at the two sites, and that the coin swaps them. There are boundedly many competing clocks and both assignments have strictly positive probability. At successive disagreements one can test the next incident ring, waiting for disagreement again when needed. The strong Markov property bounds the probability of surviving k trials without a swap by a geometric sequence. The conclusion also covers a disagreement that never ends. Applying this after each possible integer starting time shows that fixation forces the neighbour eventually to agree permanently.

H is connected and countable. Fixation anywhere would imply eventual agreement at every site with the same value, with different settling times permitted. For a finite set of sites, the probability of eventually remaining all working is at most its stationary probability of being all working, by taking the lower limit along integer times. The same holds for all missing. As the sets exhaust H, both products tend to zero because the sums of both pₙ and 1−pₙ over individual sites diverge in this regime. Thus no site fixates.

Every join consequently breaks again. The set of points that persist for the entire future is K with all contact points removed. It is topological dust. No fixed nonconstant path survives forever.

### A single roaming gap

For a > 688 the sum of pₙ over all sites is finite. There are almost surely only finitely many gaps. Their number is conserved since a finite collection has bounded total move rate and cannot explode. The state with zero gaps is frozen.

There is a useful opposite extreme. Condition on **one gap**. It moves by a biased random walk on H. Its stationary mass at a particular level-n site is proportional to a^(1−n). This normalises if a > 688. The chain is irreducible and positive recurrent, so the gap visits every site infinitely often, even when started at one chosen join. Equivalently, in the stationary chain sampled at integer times each site of positive mass recurs conditional on starting there, and irreducibility gives visits to all others. A single gap can therefore take every join out of service in turn, with the abstract record surviving throughout.

---

### Initial variation and additional shocks

Use the same marked clocks to update two configurations ordered by inclusion of their gap sets. The update places a lone gap at the coin's preferred endpoint. It preserves the order for all possible inputs, taking zero gaps to zero and two to two. This gives a monotone coupling.

Consequently it suffices for the initial damage to be bounded above in such a coupling by the readable equilibrium. The window conditions for all-time decoding pass to every subset of its gaps. To ensure continual turnover too, sandwich the initial gaps between two equilibria of the same a in [λ,688] with any two fixed positive finite loads. An example takes independent initial odds c(x) a^(1−n) at site x, where c(x) can vary arbitrarily between the two load values. Use one common uniform variable per site for the three initial states. At each site the lower chain supplies infinitely many missing times and the upper chain infinitely many working times. Neither equality of all loads nor exact equilibrium is needed.

Changing finitely many sites cannot change the late-window conditions. Even arbitrary extra bursts affecting finitely many sites in total on every bounded time interval preserve continuous readability. Use the same future clocks as for the unperturbed process. Finite forward influence confines the differences to finitely many sites on each bounded interval. This last argument concerns readability only. Repeated interventions could pin a chosen site.

### A limit on independent attacks

Suppose each site also has its own independent clock of rate ε > 0 that forces a gap regardless of the neighbours. On any time interval [s,t] with s > 0, require such a hit between s/2 and s and no exchange clock incident to that site between s/2 and t. Its probability has the same strictly positive lower bound at all depths. Use an independent colour class of infinitely many essential joins for each cell and pair. Almost surely some such join separates the pair for the whole interval. Countably many rational intervals give dust at every positive time, from any starting state.

The obstruction also applies with other bounded-rate local recovery clocks if one can suppress all those opportunities with a uniform positive probability on bounded intervals and select infinitely many disjoint clock neighbourhoods. It is not an impossibility theorem for all conceivable local rules. The proposed exchange process avoids this obstruction because each spontaneous internal loss is tied to an immediate repair.

---

## 9. Can the profile come from a closed system?

The update rule uses no absolute depth. Its equilibrium probabilities nevertheless depend on depth. Here is one way to obtain that profile as a limit without assigning individual site probabilities in a finite device.

Truncate after level N. Place exactly K gaps anywhere. Run only exchanges between included sites. The site graph is connected. Along a spanning tree, neighbouring swaps generate all permutations, and an exchange of like states can be skipped. Every unequal swap has positive rate in both directions. Thus the finite chain is irreducible at fixed K, except for the trivial one-state cases. By finite-state convergence its stationary distribution is the preceding product law conditioned on exactly K gaps. The factor z^K cancels, so that distribution is independent of z.

For the following family use a growth parameter g with 1 < g < √688 and set

    K = floor(g^N),      a = 688/g,      z = (g−1)/711.

Let S be the total gap count in the unconditioned product through level N. There are 711 times 688^(n−1) sites at level n. Replacing each pₙ by its odds gives a sum of g^N − 1. The total error is bounded independently of N by a constant times the geometric sum with ratio g²/688, since odds minus probability is bounded by squared odds. The same bound controls the sum of squared probabilities. Thus E S = K + O(1) and Var S = K + O(1).

Conditioning S to equal K changes the probability of each specified finite configuration by a factor tending to one. Indeed, if it contains j gaps, the factor is P(S remaining = K−j) / P(S = K). The remaining independent sum also has mean within O(1) of its target and variance K + O(1). The elementary local limit argument on the next page shows that the ratio tends to one.

In particular the equilibrium of an isolated finite system has the desired infinite product law locally in this limit. Finite influence gives convergence of every fixed finite observation window in space and time, by first restricting the required clock neighbourhood and then enlarging it. The all-time claim is a theorem about the resulting infinite process. This is not a uniform estimate on the equilibration times of larger devices.

---

### Local limit calculation

Let σ² be the variance of one of the independent Bernoulli sums. Centre the sum at its mean. Its characteristic function at u/σ tends to exp(−u²/2) for fixed u by Taylor expansion. The sum of third absolute centred moments is at most σ², so the cubic error tends to zero. The extra phase of evaluating a probability at an integer within O(1) of the mean also tends to one.

For |u| ≤ πσ the modulus of the product is bounded by

    exp(−2σ² sin²(u/(2σ))) ≤ exp(−2u²/π²).

This follows by squaring each factor's modulus and using 1−x ≤ exp(−x). Fourier inversion on the integer lattice followed by dominated convergence now gives probability asymptotic to 1 divided by √(2π)σ. This proves the conditioning assertion.

### Five versus six

In this family the critical growth is g = 688/λ ≈ 5.862872771. Equality is on the readable side. Fivefold growth gives a = 137.6 and sixfold growth gives a = 114.666…. The comparison changes the bias along with the budget according to the displayed rule. It is specific to that family of closed systems.

[closed.py](closed.py) computes the first site's conditional gap probability using truncated binomial convolutions. The first two depths are independently checked with exact formulas. Values for later finite depths are numerical.

| Growth | Depth 1 | Depth 3 | Depth 6 | Limit |
| --- | ---: | ---: | ---: | ---: |
| 5 | 0.00703235 | 0.00564057 | 0.00559477 | 0.00559441 |
| 6 | 0.00843882 | 0.00701691 | 0.00698340 | 0.00698324 |

Order matters. First take equilibrium at each fixed N, then increase N. If all the initially allocated gaps are packed into the coarsest sites, taking N to infinity first gives every fixed site a gap. The infinite system then starts frozen. This illustrates why local equilibrium preparation cannot be silently replaced by an arbitrary start.

---

## 10. Same snapshot, different futures

![Pressure on essential joins at two biases](Pressure.png)

The plotted data use a common load z = 1/24 for both biases, separate from the fixed-total conditioning example. The source repeats 10110100. Count only joins introduced at each new level whose individual removal disconnects the two x ports. Multiply by the stationary gap probability at that level. The means use the 31-state matrices. They are neither crossing probabilities nor a finite test for the infinite message.

For an even closer comparison fix the **same** a and z in the readable range. Replace exchanges by independent failure clocks of rate one and independent repair clocks of rate a^(n−1)/z at each join. This gives exactly the same product distribution at every preselected time in equilibrium. No snapshot statistic can distinguish the two laws.

With the independent clocks every interval of positive duration has a uniformly positive chance per essential join of a failure. The countable dense-open argument in Section 10 of [The healing of memory](reference/Healing.pdf) gives a dense set of dust times almost surely. The exchange system has none. The temporal comparison changes both the coupling and the clock rates. In particular fine joins in the exchange model actually change state much less often. It would be misleading to attribute the difference solely to correlations.

---

## 11. A finite experiment

![A frame of the closed two-level experiment](Exchange.png)

The second part of the film follows a seeded two-level system with labels 10, a = 137.6 and z = 1/24. There are 489,879 sites and 570,778 interaction pairs. A product draw gave 31 first-level gaps and 150 second-level gaps. This run is separate from the one-gap demonstration.

The observed 500 time units contained 15,001 actual swaps. Of these, 2,671 were within the first level and 12,258 within the second. There were 34 gap moves to the finer level and 38 to the coarser one. The first-level gap count ranged from 29 to 36. The combined total remained exactly 181. [The event log](exchanges.csv) and [initial state](initial.txt) determine the trajectory.

The film shows the first 70 model time units of that run. Only the first-level graph is drawn, with group sizes computed on it alone. An active first-level join need not be accessible through a damaged second-level cell. The graph illustrates the exchanges and cannot establish the infinite theorem.

---

## 12. Four neighbours and a triangle

![Reading scale from three neighbours](Triangle.png)

Keep every same-level interaction. A block means the 711 sites within a single parent. Let h count a site's neighbours within its block. In H retain a link across scales exactly when its coarser end has h = 3 and its finer end has h = 2 with those two neighbours adjacent to one another.

In each mask just three of the seven matched port incidences qualify at the finer end, one on each axis. Each h = 3 site therefore keeps exactly one link to a finer site. It now has degree four. The h = 4 sites retain degree four. Only a site receiving a link from above can now have degree three.

At a degree-three site, two of the neighbours are linked. The third lies outside their triangle, since it has only one link to the finer level. **That third neighbour is coarser.** Both ends of a proposed exchange run this test. If neither identifies the other as coarser, they share a level. No distances or directional labels are used. The static choice of links does use the original hierarchy. The test is for the resulting infinite network, including its root. Arbitrary cuts through the wiring can invalidate it.

Run each retained clock at rate 1/4. Choose a = 127. At an unequal pair across scales place the gap at the coarser end unless seven independent fair coins all show heads. At equal scales use a fair coin. The incident proposal rate never exceeds one.

---

### Why enough cooperation survives

[The incidence check](incidence.py) exhausts the four successive mask combinations. In the four-neighbour graph each block sends 162 links to exactly **133 distinct child blocks**. An optional five-neighbour version allows h = 4 as well as h = 3 at the coarser end. The same triangle test works. That version sends 200 links to 155 distinct child blocks. Both versions leave the underlying fractal and the meaning of a missing join unchanged.

Write B = 133 or 155 respectively, and use pair clocks of rate 1/5 in the second version. Each block remains connected internally. After contracting the blocks and merging parallel links, the exchange graph is a forest. Each block has at most one parent block and exactly B children. Every component therefore has a root at a finite level r, with B^k descendant blocks k steps below it.

The product law still balances every retained edge. The continuous-time proof in Sections 5-7 needs only this law and the degree and rate bounds. Thus the same readability threshold λ holds. For turnover, apply the fixation argument within each component. Its expected number of gaps is

    711 × Σ over k ≥ 0 of B^k p_(r+k).

This diverges precisely for a ≤ B. The expected number of working sites always diverges. Countably many components therefore give simultaneous turnover at every site for λ ≤ a ≤ B. In particular **λ < 127 < 133**. Above B each component has finitely many gaps almost surely. Since infinitely many separate root blocks start arbitrarily deep, with expected gap counts in their components tending to zero, almost surely some components are entirely frozen. This gives a second threshold, for universal turnover.

### Preparing the smaller networks

For a = 127 one can equilibrate the full graph as in Section 9 with g = 688/127 and then switch to the four-neighbour rule in the infinite limit. Alternatively, at each finite depth fix the number of gaps in each separate component to its rounded expected count under the desired product law. Equilibrate each one independently. For each fixed root the mean grows without bound like (B/127)^(N−r) and the sum of squared probabilities stays bounded since B < 127². Section 9's conditioning argument applies to each of the finitely many components in a fixed observation. A single total count alone no longer determines the equilibrium.

### A test with shuffled labels

[four.py](four.py) shuffles the 95,274 sites in the first two levels of the root exchange component, masks 10. Finer links at the boundary remain visible with clocks disabled. The triangle test found all 162 links between levels with no false positives. With z = 1/24, the [initial draw](four-initial.txt) gave 29 gaps on each level. The [replay](four-exchanges.csv) verified 16,651 exchanges over 1,000 time units, including 12 each way between scales. All 58 gaps were conserved.

---

## 13. Checks, connections and limits

From the extracted directory, use Python with NumPy, SciPy and NetworkX and assertions enabled. [results.txt](results.txt) records a run.

    python cooperation.py
    python incidence.py
    python four.py
    python closed.py
    python experiment.py

* [cooperation.py](cooperation.py) builds both geometries, checks the neighbour bound, finds the bridge swaps and certifies the interval for λ. On a ten-site induced patch it checks 26,624 directed transitions under four biases with exact rational arithmetic.
* [incidence.py](incidence.py) tests 45,504 local decisions over both sparse versions. At the central block it allows all eight subsets of the three possible incoming links. The film uses the full seven-neighbour graph.
* [closed.py](closed.py) checks the fixed-budget probabilities. [experiment.py](experiment.py) generates the events and replays every transition against the underlying cell incidences. For efficiency each gap proposes at rate one, chooses one of seven slots and may be rejected. The off-diagonal rates are identical to the pair clocks because only one endpoint of an unequal pair is a gap.
* [film.py](film.py) and [figures.py](figures.py) draw the examples. [paper.py](paper.py) typesets this paper. The reference directory includes the three preceding drafts and matching core data. The companion sources for the spatial calculations are in the v0.1.0 Parallax archive.

### Context and scope

The stochastic mechanism is a biased simple exclusion process. Reversible product distributions for exclusion processes are established mathematics. See [Paul Jung, Extremal Reversible Measures for the Exclusion Process](https://arxiv.org/abs/math/0309235). The question studied here is how to put such a process on the actual joins of this fractal and protect the specific topological decoder over continuous time. No priority or physical interpretation is claimed.

The most valuable review would challenge the finite certificate count and the earlier exclusion of false marker graphs. The computations test finite cases. They do not establish the unbounded-depth argument independently.

There are infinitely many joins, a retained interaction graph and a prepared supply of working sites. An all-gap start is frozen. Section 12 sorts the links from incidence alone in two sparser networks. Can the system tolerate damage to the interaction graph itself, including the triangles that tell it which way is finer?
