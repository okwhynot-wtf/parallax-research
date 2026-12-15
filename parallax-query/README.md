# Asking for one bit

**Parallax 2 · Research note · 15 December 2026**

Can a reader placed at an arbitrary join ask for a particular message bit? On the intact four-neighbour exchange graph of [Cooperation, Section 12](../parallax-cooperation/Cooperation.md), the answer is yes for the [basic Memory Prism code](../parallax-memory/Memory-Prism.md). It can do so in finitely many steps from each starting site, without knowing its address, orientation or depth. The answer may take arbitrarily long as the starting site varies.

The input is the unlabelled graph of **possible** exchanges, including the links at inactive joins. The reader gets a starting site and can recognise a site it has visited before. It knows the two reference masks and the coding rule. It sees no coordinates, message, current gaps, site types or construction labels. This is a read-only computation with temporary storage. The one-bit resource bound in the previous paper applies to the repair state, not to this additional reader.

## Try the question

From this folder use Python with NumPy and NetworkX installed. The test fixture in [demonstrate.py](demonstrate.py) makes a network from a repeating source. The separate reader in [query.py](query.py) uses its neighbour lists. The fixture compares the result with the known source only after the query. Repetition is convenient for generation and is unnecessary for the reasoning.

```sh
python demonstrate.py --bit 3 --budget 8
python demonstrate.py --bit 3 --budget 80
python demonstrate.py --bit 3 --source 10010100
python demonstrate.py --bit 3 --offset 15
python demonstrate.py --check
```

| Source | Bit | Starting level | Budget | Answer | Levels read |
| --- | ---: | ---: | ---: | --- | ---: |
| 10110100 | 3 | 1 | 8 | Undetermined | 8 |
| 10110100 | 3 | 1 | 80 | 1 | 20 |
| 10010100 | 3 | 1 | 80 | 0 | 19 |
| 10110100 | 3 | 16 | 80 | 1 | 16 |

## How a bit gets an answer

1. **Sort the links.** In the four-neighbour version, a site has a coarser neighbour exactly when it has degree three. Two of those three neighbours are adjacent. The remaining one is coarser. Testing both ends identifies all links between scales. The same-level components are the 711-site line graphs of the two masks. The [incidence checks](../parallax-cooperation/incidence.py) verify the hypotheses on both masks.
2. **Read one construction label.** Start every site with the same symbol. At each round replace its symbol by the ordered pair of its previous symbol and the sorted list of its same-level neighbours' previous symbols. Give equal pairs the same new symbol in both reference graphs, using exact tuple comparisons. After 45 rounds a symbol is still shared between the masks. At round 46 the two sets of symbols are disjoint. They have 555 and 658 distinct members. Thus every possible starting site identifies its mask. This is the first separating round of this particular procedure. Triangle tests to classify links are additional work.
3. **Move one level finer.** Each same-level graph has 162 sites that lead down. From every site, one is at most 17 horizontal steps away by breadth-first search. Take any such link. All finer blocks at this depth have the same next label. This works even though the exchange graph as a whole is disconnected.
4. **Wait for the requested record.** Discard the first observed label, because it could be the special first digit of the entire construction. Wait for a zero, then count the ones until the next zero. Every closing zero also opens the next record. For position j, a count of 2(j−1) returns 0 and a count of 2(j−1)+1 returns 1. Ignore all other counts. The counter can saturate above the larger target. For bit three, four ones and five ones are the two alternatives.

Each stage from j onward repeats the requested record. From any finite starting level there is a later full occurrence, so the procedure terminates with sufficient budget. An incomplete observation establishes neither value. The reader never needs to reconstruct earlier message bits.

## Why a timeout matters

Take any proposed fixed observation radius. Both of two sources differing at the requested bit contain arbitrarily long runs of construction labels equal to one. Choose starting sites well inside such runs, with the same local block addresses and the same within-block join. A graph step changes level by at most one. Choosing the matching address suffix and label window longer than the radius on both sides makes the two rooted neighbourhoods identical, including their local link types. A reader limited to that radius must give the same answer on both. No fixed radius works for all starting depths.

## What the experiment leaves open

[The recorded tests](results.txt) cover all 1,422 within-block starting positions in the template comparison and the search for exits. The stream parser is checked separately on 138,880 combinations of prefixes, positions and offsets. A smaller set of end-to-end runs uses randomly renamed sites and shuffled neighbour lists. These tests concern the exact static network for the four-neighbour construction.

The moving gaps can change freely while the reader ignores them. This shows precisely how much the permanent wiring itself remembers. The damaged space given to the topological observer is a different input. Its proposed test uses recurring maximal junction graphs and arbitrarily fine detail. Counts alone can be misleading, as [the boundary study](../parallax-boundary/Boundary.md) explains. A finite reader limited to currently working paths, or a reader facing damage to the wiring, remains an open question. A useful next test would hide a link and require a justified answer or an explicit abstention.
