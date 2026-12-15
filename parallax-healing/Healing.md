# The healing of memory

**Parallax 2 · Research draft for Matt Scherf · 15 December 2026**

## 1. Can the message outlive every join?

My proposed answer is yes, provided the sites where neighbours can meet survive. A working join is a point shared by two cells. Let several independent channels at that site switch on and off. Any one active channel keeps the point in the space. When they are all off, remove the point. The observer sees only the resulting space.

Consider the basic Memory Prism code. Every channel breaks at rate one and repairs at rate one. At level n give each join 7n channels. Start with **every channel off**. Time is measured in mean lifetimes of an active channel.

| Time | Predicted topology, with probability one |
| --- | --- |
| 0 ≤ t < 2.191456… | Every connected component is a point. Different messages have homeomorphic surviving spaces. |
| t ≥ 2.191456… | The entire infinite message can be read from any nonempty open patch. This remains true at every later instant. |

Every individual join nevertheless breaks completely and returns infinitely often. For any prescribed finite duration after recovery, there are witnesses to every bit in every open region that remain intact for that whole duration. No individual connecting path is guaranteed to last forever. In fact no fixed nonconstant path lasts forever.

There are two substantial qualifications. Geometry still specifies which contacts are possible. Removing the last trace of that information would make reliable restoration impossible. And the positive result depends on the intact and damaged topology arguments in the two preceding research drafts. The stochastic calculations below do not constitute independent verification of those arguments.

[Watch the 30-second film](Healing.mp4) · [Read the preceding damage study](reference/Boundary.pdf) · [Check the calculations](results.txt)

---

## 2. A local view of the repair

![A selected join is broken while the message is readable in the infinite model](Broken.png)

The [film](Healing.mp4) uses the 688 first-level cells and all 711 contacts of mask one. It follows the exact continuous-time Markov model on that finite graph, sampled for display. No connection is forced to open at a predetermined recovery time. The lower right label gives the separate prediction for the infinite construction.

The seven numbered positions represent the local state at a single join. They are alternative ways of supporting the same contact point. Parallel geometric arcs would change the topology and would be a different model.

In the selected frame at t = 2.29 all seven channels at the highlighted join are off. That join is missing even though the infinite model predicts a readable message. A particular crossing can fail while the message survives elsewhere. The example uses the basic source repeating 10110100. The threshold is the same for all basic sources.

---

## 3. An instant with no switch

![Recorded first-level events near the predicted recovery time](Quiet-instant.png)

In this run all 711 contact states stay unchanged between 2.1826 and 2.1947. The same 702 joins work throughout. The recovery time lies strictly inside this interval. Eight eventful joins were selected for the diagram. The full record contains 25,085 individual channel flips, 1,348 changes in contact availability and 234 joins that break again after first connecting.

There is a corresponding exact statement at infinite depth. Each channel has probability zero of switching at the deterministic threshold time. There are countably many channels, so with probability one **none switches at that instant**. Every finite selection of channels is constant on some interval about it. There is no common positive length required for all those intervals.

The change is a property of the infinite tail. No detector restricted to a fixed finite list of channel states can identify the transition from a jump in those states. In particular the finite film illustrates the dynamics and cannot certify the infinite result.

---

## 4. What is allowed to survive?

Choose a component K of the [Memory Prism construction](reference/Memory-Prism.pdf) with a fixed basic word w. Denote by J the union over levels of all contacts first appearing there. A level-n contact first joins two children in one level-(n−1) parent. Each point of J has just two addresses. The space at time t is

    X(t) = (K minus J) together with the contacts active at t.

The material K minus J persists. All visible connections can turn over. Each repair mechanism uses only its location, the number of local channels and its current channel states. It never reads a message bit or copies a remote reference record.

### Where the record waits

Spatially, each X(t) is dense in K. Every cell has positive nonatomic address mass and J is countable. Thus the metric completion of X(t) gives back K with its original Euclidean metric, even during total disconnection. With the construction grid available, two occupied sibling cubes with a common face determine the candidate join as the unique point where the closures of their interior traces meet. The interior traces are dense in the respective cells by the shrinking descendants and the absence of isolated boundary pieces. In particular a face point is approached through neighbouring descendants on the inward side. The first such sibling scale gives n. No external copy of w is needed. The grid and the survival of local contact sites are real resources in the model.

### An obstruction to recovery from abstract dust alone

Suppose instead that the only input is the unmarked homeomorphism type of K minus J. This type is the same for every source, by Section 9 of Memory Prism. A rule whose output law depends only on this type and fresh independent randomness must give the same law for all sources. It cannot recover two distinct prescribed messages with certainty.

More generally, suppose a uniform k-bit prefix is lost and just M distinguishable extra states survive besides that common type. For each state, sum the decoder's probabilities of returning each prefix. The sum is at most one. Since the probability of any state conditional on a prefix is at most one, the overall success probability is at most M / 2^k. Exact recovery of arbitrary prefixes requires unbounded retained information. This explains the role of the surviving geometry.

---

## 5. The spatial facts used in this paper

The inputs below come from [The boundary of memory](reference/Boundary.pdf), Sections 4-11. The claims about an entire message are conditional on that paper's reduction from damaged spaces to finite marker graphs. Fix the source before running the random process.

There are 31 unordered nontrivial splits of six ports. For label b, v(b) counts primitive bridges by the split induced on the parent ports. Column s of T(b) counts where a single child split of type s propagates to a parent split. These integer arrays are included in [cuts.json](reference/cuts.json). Put

    z₀ = (1,…,1),     zₙ = zₙ₋₁ T(wₙ),     Lₙ = min zₙ.

The maximum entry of zₙ is at most 9 Lₙ and Lₙ ≥ 33^n. For any particular cell and any pair of its ports, the number of level-n joins whose individual loss separates the pair inside that cell is bounded above and below by positive constants times Lₙ₋₁ for all sufficiently large n. Constants may depend on the chosen cell. A finite prefix changes the comparison row by bounded factors.

For the **basic code**, λ is the spectral radius of T(1). The finite certificate gives

    117.34861507114 < λ < 117.34861507115.

The n-th root of Lₙ tends to λ. More is true. Lₙ is at most a constant times λ^n exp(−c n^(2/3)) for some c > 0. Section 11 of the preceding draft gives this extra factor because the occasional zeros contract the positive growth weights and their count has order n^(2/3). Consequently every fixed polynomial times Lₙ₋₁ λ^(−n) is summable. This is essential at equality. Packet modes may have a different growth law.

### Two spatial consequences

Independent loss probabilities pₙ with divergent sum of Lₙ₋₁ pₙ give a deleted separating join for every port pair in every cell, almost surely. This yields clopen partitions of shrinking mesh. The countable dense deletions leave a space homeomorphic to Baire space, the same for all messages. Call this condition **dust**.

The convergent case requires more than a statement about one random configuration. The next page gives the uniform version used here.

---

## 6. Keeping a whole interval readable

For a bounded interval I, mark every join that is off at **any** time in I. Write eₙ(I) for its marking probability at level n. Different joins have independent histories. Thus the marks form one ordinary independent loss sample, even when the states at different times are strongly dependent.

    If Σ Lₙ₋₁ eₙ(I) is finite, the record survives throughout I.

Here is the required uniformity argument. The previous spatial proof uses a window from depth d to m = d + ceiling(√d) + 3. It counts missing internal joins through m and deficient depth-m cells. A cell is deficient when its six ports are separated at some finite truncation, with exterior losses ignored. The following properties hold almost surely for the marked sample under the finite sum condition.

* At all sufficiently large d, every depth-d cell has at most one fault in this window.
* Along all specified port addresses and one fixed representative address in every cylinder, sufficiently late windows have no faults. The same holds for almost every address by mass.

Both statements persist if **any subset** of the marked joins is restored. Restoring contacts cannot split a connected part in a finite port test. These are the inputs to the path construction, local one-fault reduction and exclusion of false marker graphs in Sections 6-9 of the preceding draft. Hence those deterministic arguments work simultaneously for every subdeletion of the marks. Simply assuming that information grows whenever an edge is added would be unjustified.

The space consisting of the points present throughout I is itself the survivor of the marked sample. It contains arbitrarily small intact marker groups for every required record in every ambient open region meeting K. Their three-route witnesses can be chosen there and hence last throughout I. They were maximal in the undamaged K, so remain maximal at every instant. In a patch one uses the same interior accumulation test as in the earlier proof.

Cover any deterministic time range of interest by countably many bounded intervals with finite sums, including an endpoint explicitly if needed. The conclusions now hold for **every** instant of that range on one probability-one event. Fixed-time probability statements alone would give no such guarantee.

---

## 7. How much local repair is enough?

Let b > 0 be the rate at which an on channel switches off, and h > 0 the rate at which an off channel switches on. All channels are independent. At level n use mₙ = ceiling(κ n) channels for some κ > 0. All channels have the same initial off probability u₀, independently, including the deterministic extremes zero and one.

The off probability u solves u′ = b(1−u) − hu. Thus

    q = b/(b+h),     u(t) = q + (u₀−q) exp(−(b+h)t).

The instantaneous loss probability for the join is u(t) raised to the power mₙ. Put u_c = λ^(−1/κ). The proposed classification is simultaneous in continuous time.

* At every t with u(t) ≤ u_c, the topology is readable in every nonempty open patch and in the open parts of every nonsingleton connected component.
* At every t with u(t) > u_c, the space is dust.

### Proof of the readable side

On an interval I of length D throughout which u ≤ u_c, a join can be off at its left endpoint or can enter the off state. Its entry rate in expectation at time t is b mₙ (1−u(t)) u(t)^(mₙ−1), since there must be precisely one active channel just before entry. Bounding the probability by the expected number of entries plus initial loss gives

    eₙ(I) ≤ (u_c)^mₙ + D b mₙ (u_c)^(mₙ−1)
              ≤ (1 + D b mₙ / u_c) λ^(−n).

This has finite weighted sum by Section 5. Apply Section 6. The good time range is an interval because u is monotone or constant. It can be exhausted by a countable set of closed intervals. This includes u = u_c, even in equilibrium.

At equilibrium the condition is h/b ≥ λ^(1/κ) − 1. With κ = 7 the required ratio is about 0.97533023. The criterion for reaching this side in finite time when starting with all channels off is strict, because u approaches q from above.

---

### Proof of the dust side

Take a compact time interval where u is strictly above u_c. Let u_min be its minimum. Choose δ > 0 so small that u_min exp(−hδ) > u_c. Cover the interval by finitely many pieces of length at most δ.

A join is off for a whole piece if all its channels start the piece off and none repairs during it. The probability is at least [u_min exp(−hδ)] raised to mₙ. These events are independent across joins and the weighted sum diverges by the n-th root growth of Lₙ. The ceiling changes this estimate by at most a constant factor. In particular each cell and pair has an individually essential join broken throughout the piece. This gives dust simultaneously, since further losses cannot reconnect the pair. The same separations and the same dense set of missing points work throughout. A countable exhaustion covers all strict times, including time zero when appropriate.

## 8. Starting from complete disconnection

Set b = h = 1 and u₀ = 1. Then u(t) = (1 + exp(−2t))/2. The minimum asymptotic slope for equilibrium readability in this linear family is log₂ λ ≈ 6.874657. The first integer slope giving finite-time recovery is seven. A level-1 join has seven channels, a level-2 join fourteen, and so on.

    T = −log(2 λ^(−1/7) − 1) / 2 ≈ 2.191456098405.

Dust holds for every 0 ≤ t < T. The message returns at T itself and remains readable at all later times. With six channels per level the starting dust persists for every finite time. If instead all 6n channels start **on**, the record is readable through time −log(1 − 2 λ^(−1/6))/2 ≈ 1.171146322127, then is lost at every later time.

For each particular join the channel count is finite and all transitions in both directions have positive rates. From every state there is a uniform positive probability for that join to visit both extremes during the next unit interval. Iteration and countability show that every join fails and repairs infinitely often almost surely. Thus the intersection over the entire future is exactly K minus J, even though each bounded closed interval after recovery has a readable intersection. Connecting paths can persist for any finite horizon by choosing them to suit that horizon.

---

## 9. Seeing the infinite tail in the data

![Expected failed single separating contacts at three times](Scales.png)

Fix the two x ports of the whole component. A row vector selecting the splits separating them, multiplied by T₁ through Tₙ₋₁ and then by vₙ, counts the new individually essential joins at depth n. Multiply by u(t) raised to 7n to obtain the plotted expectation. These are counts at each level, not cumulative probabilities of a crossing.

For the source repeating 10110100, the mean at depth 400 is about 15,700 at t = 2.0, about 0.00165 at T and about 0.00000194 at t = 2.3. A single long crossing is never promised by the recovery theorem. The point of the calculation is the direction of growth at successive depths.

[levels.csv](levels.csv) includes the underlying integer counts. [transient.csv](transient.csv) follows the channel probabilities and the factor λ u(t)^κ. The code in [healing.py](healing.py) also checks the individual-join calculation by exponentiating the finite Markov generator on the number of active channels.

---

## 10. The danger of checking only at fixed times

There is a general test for **stationary** independent contact histories, identical in law within a level. Assume contact states are right-continuous binary paths with locally finitely many jumps per contact. Let eₙ be the probability a level-n contact is ever off during one unit interval. Then

    Σ Lₙ₋₁ eₙ < ∞  gives a readable record at all times.
    Σ Lₙ₋₁ eₙ = ∞  gives dust at a dense set of times.

The first line follows by covering time with unit intervals and applying Section 6. For the second, stationarity and the union bound imply divergence on **every** open interval of positive length. A unit interval can be covered by finitely many translates of any such interval.

For a cell and a pair of ports, consider all the open interiors of times when an individually essential join for that pair is down. Their union is open and almost surely dense. For every rational open interval independence and the divergent weighted sum guarantee at least one such loss, which persists for positive time by right continuity. Intersect these dense open sets over the countably many cell and pair choices. The Baire category theorem gives a dense countable intersection of open sets, called a residual set. At every time in this set all the required separations hold simultaneously. There are also missing points in every cylinder. The result is dust.

### One channel with extremely fast repair

Use a single channel per join, unit failure rate and repair rate a^n at level n, in equilibrium. Its off probability at any fixed time is 1/(1+a^n). Its probability of being off at some point during one unit is at least 1 − exp(−1), independent of depth. A join that is initially up must avoid every failure attempt to stay up throughout.

For a ≥ λ the record therefore survives at every **preassigned** time with probability one, and for Lebesgue-almost-every time on almost every history. The latter follows by integrating the measurable sufficient tests of the static proof. Yet almost surely every open time interval contains times of complete disconnection. No countable schedule of preassigned observations catches one with positive probability.

---

## 11. A fractal in time

In the previous single-channel model, let E be the times when the connected components are all singletons. For a ≥ λ I obtain the following additional proposed result in every nonempty open time interval, almost surely.

    Hausdorff dimension of E = log λ / log a.

At a = 688 the dimension is about 0.72930871. At a = λ the set has full dimension one and zero length. These statements concern exceptional instants, not long outage intervals. The proof below is separate from the marker graph classification. The lower bound uses single-contact cuts. The upper bound must control combinations of losses at multiple levels.

### Lower bound by nested intervals

Use independent failure-attempt clocks of rate one and repair-attempt clocks of rate a^n, with attempts to enter the current state ignored. Set d_c = log λ / log a. Fix 0 < s < d_c. Write Rₙ = a^(−sn) and rₙ = a^(−n). A target is a single cell and one pair of its ports.

For this target the number of level-n individually essential contacts is λ^(n+o(n)), in the sense that its logarithm divided by n tends to log λ. Divide a fixed bounded time range into bins of width Rₙ. In the middle third of a bin request a failure attempt at such a contact, then no repair attempt for the next 2rₙ. For one contact the probability is at least c Rₙ with an absolute c > 0 at large n. Take the first failure attempt in that middle third and use independence of the repair clock. This supplies a closed down interval of length rₙ strictly inside the bin.

The probability any full bin fails to supply one is at most the bin count times exp(−c Rₙ times the number of essential contacts). This is summable in n because s < d_c. Almost surely every sufficiently fine bin works for the chosen target. This holds simultaneously for countably many targets, rational s below d_c and bounded ranges with integer endpoints. Independence across time bins is unnecessary.

---

### Intersecting the targets

Enumerate the targets. Inside an arbitrary starting interval select rapidly increasing levels nⱼ, one per target, large enough for the preceding bin property. Require the sum of all earlier n's plus j to be negligible compared with nⱼ. Inside each parent interval at level j−1 retain one length-r interval for target j in every third fully contained bin at level nⱼ. There are between constant multiples of r(previous)/R(current) such children per parent, separated by at least R(current). All limits satisfy every target and hence are dust times.

Split unit mass evenly among each parent's children. The maximum mass Mⱼ of a level-j interval is bounded by a constant times M(previous) R(current)/r(previous). Iterating and using the fast growth gives Mⱼ ≤ a^(−s nⱼ + o(nⱼ)). For any 0 < v < s this is bounded by a constant times r(current)^v.

For a test interval of length l between r(current) and r(previous), if l ≤ R(current) it meets at most two children. For larger l it meets at most a constant times l/R(current) children, in a bounded number of parents. Its mass is at most a constant times M(previous) l/r(previous), hence at most a constant times l^v since v < 1. Summing over any fine cover gives dimension at least v. Let v and s approach d_c.

### Upper bound strategy

When a = λ the ambient dimension already gives the upper bound. Assume a > λ. It suffices to find one nonconstant arc outside an exceptional set of dimension at most d_c. We only need the path part of the preceding paper. Fix countably many addresses of the six ports of every cell and one representative interior address. If on all these chains the immediate expansions have no faults from some point on each chain, arbitrarily deep cells have all ports joined by actual arcs. Recall that an immediate fault is a broken join between children or a child whose six ports separate at some finite truncation.

For completeness, the limiting port partition is obtained by refining finite tests until each pair stabilises. It composes from the child partitions because there are finitely many children. A finite route in the resulting graph of child parts refines into routes with successive endpoint contacts in common. The diameters shrink to zero. The next page details why the limiting paths avoid the removed points.

---

### The path test and finite certificates

Within each visit to a child join the required ports by the same recursive procedure, using simple paths in the part graph. Parameterise consecutive visits by equal subdivisions. Each nonconstant step visits at least two children because distinct ports lie in distinct children. The shrinking mesh gives a continuous path. To hit a deleted boundary point as an unselected limit, the construction would have to visit its boundary child at every later depth along a port chain. Eventually all children there are connected in the port test and all immediate joins present. Five of the six boundary children have degree one and cannot be visited in transit. The +y child would require transit between directions 2 and 4. At every zero label all simple 2-to-4 paths avoid that +y child, as verified for the original mask in the preceding paper. Infinitely many zeros exclude that last possibility. Start at an arbitrarily deep fault-free expansion on the representative chain and connect two surviving internal contacts using the child joining rule. This suffices for a nonconstant path.

To bound exceptional chains, fix d_c < v < 1. Assign an artificial weight wₖ = 2 a^(−vk) to a level-k failed join. Consider one finite, inclusion-minimal collection F of internal failures forcing a specified split of a cell's ports. This means no connected part crosses the two sides. Let n be the largest level in F. Divide a bounded time range into intervals of length a^(−n), extending a last partial interval if necessary.

For k ≤ n, the chance of a given level-k join ever being off in one interval is at most its equilibrium probability plus the chance of a failure attempt, at most 2 a^(−k). By independence, the expected sum of the interval lengths raised to v, over intervals in which every member of F is at some point off, is at most

    C a^((1−v)n) × product over F of 2 a^(−k)
        ≤ C × product over F of wₖ.

In the inequality it suffices that one member is at depth n. The cover allows the losses to occur at different times inside the interval, an overestimate. A missing immediate join itself has the same bound with a one-member certificate. We must still sum over arbitrarily many possible finite certificates. An estimate for the probability of deficiency at a single instant would not justify that step.

---

### Summing all the certificates

For a depth-d cell form a 31-entry vector s(d) summing the product weights of all minimal finite failure sets for each split. First truncate at a common depth N, where s(N) = 0. Write Q(d) = z_d s(d). The sum of the entries of s(d) is at most Q(d)/L_d.

The same single-input matrix as in Section 5 counts exactly the possible lifts of a child split when only one input fails, or overcounts them. To justify the product estimate in the presence of several failures, colour the final connected parts of the parent by the two sides of the desired split. Unassigned parts can take either colour. Pull the colours back to the six ports of each child. Within each affected child, its failed set is minimal for the induced split. Indeed, restoring a redundant loss there would leave the colouring valid and contradict parent minimality. No affected child can be entirely one colour, by the same reasoning. For a single affected child, collapsing each of its two colours to a point still separates the prescribed parent sides, exactly the calculation of T.

There are only 711 immediate edges and 688 children. For at least two affected inputs, summing over subsets and split types costs at most a fixed constant times the square of w at depth d+1 plus the sum of child split weights, with the sum taken before squaring. This estimate applies once that sum is at most one. The constant can be large. It is independent of depths d and N. Products are legitimate since inputs use disjoint sets of joins. Thus for sufficiently deep levels, using max z_d ≤ 9 L_d and absorbing the squared immediate weight,

    Q(d) ≤ Q(d+1) + C L_d w_(d+1) + C Q(d+1)² / L_d.

Let R(d) be the sum of Lₖ₋₁ wₖ over k > d. It converges since a^v > λ. As in the finite probability estimate of the preceding paper, backward induction gives Q(d) ≤ 2 C R(d) uniformly in N at all sufficiently large d. Indeed after summing the recurrence, the error is at most 4 C³ R(d)² times the tail sum of 1/L_j, less than C R(d) for large d. The induction bound also ensures the required smallness of the child sum. Increasing N counts every finite certificate, since intact refinements reproduce the preceding connectivity partition exactly.

---

### Finishing the dimension bound

For one depth-d address cell the certificate cost for any immediate fault is at most a constant times

    711 w_(d+1)  +  688 Q(d+1)/L_(d+1).

The sum over d is finite for each fixed address. All time intervals used at depth d have length at most a^(−d−1). The random total v-cost of this family of covers has finite expectation and hence is finite almost surely. The tails therefore have cost tending to zero. This proves zero v-dimensional Hausdorff measure for times with infinitely many immediate faults on that chain. Take the countable union over the required addresses. At every remaining time the path test excludes dust. Intersect probability-one events for a sequence of v decreasing to d_c. This completes the upper bound on E.

This argument finds the dimension of times of total disconnection. It does not classify every possible partially damaged configuration at exceptional times. The numerical example a = 688 uses log(λ)/log(688). Other repair multipliers give other dimensions.

## 12. Comparison with earlier work

The study of random connections refreshed over time is known as dynamical percolation. Exceptional times and their dimensions have precedents, including [Khoshnevisan on general trees](https://arxiv.org/abs/0705.0140) and [Schramm and Steif on critical percolation](https://annals.math.princeton.edu/2010/171-2/p01). Those papers concern different connection events and geometries. The argument here uses the port counts of these particular spatial masks, and the earlier decoder, to ask about recovery of an infinite record.

The proposed results need independent review. The main points to challenge are the maximal marker test in [The boundary of memory](reference/Boundary.pdf), its simultaneous use after arbitrary partial restoration, and the weighted count of combined failure certificates on the previous page. I have made no determination of historical priority.

A particularly important physical limitation is that 7n increases without bound. Each individual channel has a finite rate, but there are infinitely many sites and the number of channels per join grows with depth. The model specifies no supply of materials, metabolic process or energy budget.

---

## 13. Reproduction and further questions

Run these commands in the extracted directory. Python, NumPy, SciPy and NetworkX suffice for the main mathematical checks. Run with assertions enabled.

    python healing.py
    python film.py --movie
    python plates.py
    python paper.py

Only the first command is needed for the mathematical checks. The film and figures require Pillow, OpenCV, imageio-ffmpeg, ReportLab, Windows fonts and Poppler's pdftoppm. [Read the run log](results.txt) for the actual checks. Rendering commands replace the matching outputs.

* [healing.py](healing.py) checks the integer enclosure of λ, counts separating bridges directly for the 30 choices of mask and port pair, and compares the binomial channel law with the Markov generator for 216 cases. [outages.csv](outages.csv) distinguishes being off at a fixed time from being off at some time during a unit interval.
* [film.py](film.py) uses a seeded exact event simulation for equal rates. The wait to the next flip is exponential with rate 4,977, and its channel is chosen uniformly. [trace.csv](trace.csv) contains all flip times and zero-based indices. Join 599, between cells (33,21,29) and (34,21,29), was selected for visible turnover. The graph has rotating orthographic projection and glow for display. The first and last frames hold briefly.
* [plates.py](plates.py) replays the trace and plots the two figures. [paper.py](paper.py) typesets this text. The reference directory includes the two earlier papers, matching masks and transfer data from the v0.1.0 Parallax archive.

### The next question

Can a genuinely local interaction replace the growing number of channels? One candidate is a repair mechanism that remains more likely to act near working neighbours and less likely to act in a disconnected region. Such dependence would invalidate the independent product estimates used here. A useful first test would compare two rules with the same average contact availability and different spatial correlations. The outcome of interest is whether both keep the record continuously readable.
