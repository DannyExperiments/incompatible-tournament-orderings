# Eleven-vertex tournament in Lean

[Tournament.lean](Tournament.lean) defines the tournament on labels 0 through 10, its directed arcs and the backedges of a vertex order. It uses Lean 4.30.0 with its standard library. Run `python3 formalization/verify.py` from the repository root with the pinned Lean toolchain installed.

| Declaration | Statement checked by the kernel |
|---|---|
| `orders`, `tournament` | Both displayed orders permute all eleven labels, and exactly one orientation occurs for each distinct pair. |
| `triangle_free`, `four_colorable`, `not_three_colorable` | The canonical order has triangle-free backedges and chromatic number four. Recoloring an original vertex of the apex color by its shadow color would two-color the original five-cycle. |
| `other_three_colorable` | The alternate order admits the displayed proper three-coloring. |
| `no_two_any_order` | For every permutation, its backedges admit no proper two-coloring. All 128 two-colorings of the induced subtournament on labels 0, 1, 2, 3, 4, 5 and 7 have a monochromatic directed triangle. Every linear order has a backward edge on that directed cycle. Together with the alternate order this gives a global chromatic optimum of three. |

The uniqueness of the triangle-free order still uses the two independent [finite order replays](../REPRODUCIBILITY.md). The universal eleven-vertex minimality statement uses the cited smaller-order bounds in the [paper](../paper/manuscript.pdf). Both steps are outside this Lean certificate. The verifier prints and checks the axioms of the seven public declarations.
