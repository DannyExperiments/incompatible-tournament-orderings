# Q2566: An order cannot always minimize both tournament parameters

**Result.** No. There is an 11-vertex tournament for which the minimum clique number of a backedge graph is 2 and the minimum chromatic number is 3, but the only order attaining clique number 2 has chromatic number 4. Eleven vertices is minimum possible. The finite uniqueness check is computer-assisted and replayable.

## Exact question and setup

Guillaume Aubian and Samuel Coulomb, *Clique Number of Tournaments II*, [arXiv:2609.07481v1](https://arxiv.org/abs/2609.07481v1), 7 September 2026, [Problem 7.11, printed and PDF p. 19](https://arxiv.org/pdf/2609.07481v1#page=19), attributed there to Aboulker, Aubian, Charbit, and Lopes:

> Does every tournament T have an ordering ≺ such that ω⃗(T) = ω(T^≺) and χ⃗(T) = χ(T^≺)?

The same question is Question 5 on [printed/PDF p. 6 of Aboulker et al.'s published paper](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i3p56/pdf/#page=6), *Electronic Journal of Combinatorics* 33(3), #P3.56, 11 September 2026, DOI 10.37236/12557. [Pinned catalog Q2566](https://github.com/10m-u/open-problems-catalog/blob/ca8d4d44ba3db527f19f28928c240168f545ecfe/problems/mathematics/combinatorics-graph-theory-part-2.md#q2566).

A tournament orients every pair of distinct vertices in exactly one direction. For an order P of those vertices, its undirected backedge graph T^P contains the pairs whose arcs go from later to earlier. Write ω⃗(T) for the minimum of ω(T^P) over orders. Write χ⃗(T) for the minimum number of acyclic vertex classes. An independent set in T^P is acyclic in T. Conversely, concatenate forward arc orders on the classes of any acyclic partition: that order has a backedge graph colored by the same classes. Thus χ⃗(T) equals the minimum of χ(T^P) over orders.

## Construction

Let G be the Grötzsch graph with originals 0 through 4, shadows 5 through 9, and apex 10. For i=0,...,4 and j=i+1 modulo 5, insert the unordered edges {i,j}, {i,j+5}, {i+5,j}, and {i+5,10}. Put

    P = (0,2,10,3,1,4,6,9,5,7,8).

Orient every pair forward in P, except the 20 edges of G, which point backward. This specifies all 55 arcs. The graph T^P is G.

The originals induce a five-cycle; the shadows are independent; and the two original neighbors of any shadow are nonadjacent. The apex is adjacent only to shadows, so G contains no triangle. The tournament has the directed 3-cycle 10→4→9→10. It is not transitive and no order has an edgeless backedge graph. Consequently ω⃗(T)=2.

The chromatic number of G is 4: a 3-coloring of the originals extends with each shadow inheriting its original's color and the apex receiving a fourth. Conversely, in a proposed 3-coloring relabel the apex's color as 3. Each shadow then uses color 1 or 2. Recolor each original of color 3 with the color of its shadow. No edge joins two originals that were both color 3, and the shadow of each recolored original is adjacent to both of its original neighbors. This would 2-color the five-cycle, a contradiction.

## Exact uniqueness check

For an order with no backedge triangle, take a suffix s and prepend an unused vertex v. A new backedge triangle exists exactly when there are x before y in s with x→v, y→v, and y→x: the new triangle must include v, and these are precisely the three edges directed backward on v,x,y. Starting at the empty suffix, try every unused v and discard exactly these invalid extensions. Every triangle-free order occurs once: its suffixes are triangle-free, and its next vertex is never discarded. The counts of surviving suffixes of lengths 0 through 11 are

    1, 11, 110, 872, 5146, 21188, 56870, 91923, 80754, 32814, 4511, 1.

The sole complete order is P. Run verify.py to reproduce the counts and survivor directly from the construction. Independently, exhaustive.cpp uses the explicit arc table, enumerates all 39,916,800 permutations without pruning its order generator, and reports the same unique survivor by checking all candidate triangles.

## Dichromatic number and failure of simultaneous attainment

The classes (1,0,2), (6,9,5,7,8,10), and (4,3), displayed in forward arc order, give χ⃗(T)≤3. The arc formula or the verifier checks each pair in each class. If χ⃗(T)≤2, concatenating forward arc orders for a partition into at most two acyclic classes gives a bipartite, hence triangle-free, backedge graph. Its order would have to be P, where the chromatic number is 4. So χ⃗(T)=3, and P, the unique clique-minimizer, does not minimize χ.

## Minimum order

All tournaments on at most ten vertices have dichromatic number at most 3, by [Neumann-Lara, *The 3 and 4-dichromatic tournaments of minimum order*](https://www.sciencedirect.com/science/article/pii/0012365X93E0113I); see also [Bellitto et al., arXiv:2210.09936v2](https://arxiv.org/abs/2210.09936v2). Every triangle-free graph on at most ten vertices is 3-colorable, by [Chvátal, *The minimality of the Mycielski graph*, pp. 243–246](https://link.springer.com/chapter/10.1007/BFb0066446). If ω⃗=χ⃗, any chromatic-minimizing order minimizes ω because ω≤χ holds in every backedge graph. If ω⃗=1, the tournament is transitive and χ⃗=1. Thus for a tournament on at most ten vertices the only strict pair to check is (ω⃗,χ⃗)=(2,3). Its clique-minimizing order gives a triangle-free graph, which needs at most three colors by the second bound and at least three by the dichromatic minimum. So the displayed eleven-vertex example is of minimum order.

## Source and overlap audit (28 November 2026)

The arXiv version history and [Coulomb's publication list](https://sites.google.com/view/samuel-coulomb/home) give v1 as the latest identified *II* source; no separate published edition was found. The earlier paper's journal PDF, not just its preprint, was checked. Searches for the numbered question, its exact terminology, and an eleven-vertex Grötzsch/Mycielski backedge construction located no exact resolution. [Aubian's earlier counterexample, §4](https://arxiv.org/html/2401.07776#S4), addresses the tournament version of Gyárfás–Sumner, not simultaneous minimization. [Chen–Wang](https://arxiv.org/html/2609.08658) proves simultaneous criticality under vertex deletions, not simultaneous attainment on an order. Theorem 3 and Property 4 of the published precursor only give a multiplicative upper bound on the chromatic number in a clique-optimal order. A triangle-free 4-chromatic graph alone is not a counterexample: after choosing it as one backedge graph, some other order might also be triangle-free and need only three colors, or the oriented tournament might require four acyclic classes. The exact order certificate and the three explicit classes close those gaps. This audit does not establish priority or peer review.
