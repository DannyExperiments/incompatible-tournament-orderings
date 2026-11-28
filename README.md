# An eleven-vertex tournament with incompatible optimal orderings

[![Repository verification](https://github.com/DannyExperiments/incompatible-tournament-orderings/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/incompatible-tournament-orderings/actions/workflows/verify.yml) · [![Replay verification](https://github.com/DannyExperiments/incompatible-tournament-orderings/actions/workflows/replay.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/incompatible-tournament-orderings/actions/workflows/replay.yml) · [![PDF build](https://github.com/DannyExperiments/incompatible-tournament-orderings/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/incompatible-tournament-orderings/actions/workflows/pdf.yml)
[![Tournament Lean verification](https://github.com/DannyExperiments/incompatible-tournament-orderings/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/incompatible-tournament-orderings/actions/workflows/lean.yml)
[![DOI](visualization/version-doi.svg)](https://doi.org/10.5281/zenodo.24624852)

Can the same vertex order minimize both the largest backward clique and the number of colors needed to color all backward edges? **No.** On eleven vertices a unique order avoids backward triangles, yet its backward edges require four colors. A different order permits three. Every smaller tournament has an order that achieves both minima.

[Read the paper](paper/manuscript.pdf) · [LaTeX](paper/manuscript.tex) · [Proof and original finite certificate](proof/PROBLEM_AND_PROOF.md) · [Original question](https://arxiv.org/pdf/2609.07481v1#page=19)

## Explore the two orders

![Two rotating projections of the same tournament’s backedge graphs](visualization/construction.gif)

[Download the offline explorer](https://raw.githubusercontent.com/DannyExperiments/incompatible-tournament-orderings/v1.0.0/visualization/construction-explorer.zip). Open its index.html, change the order and rotate the display. The vertices and tournament arcs are fixed. An arc is drawn when its direction disagrees with the selected order.

## Why eleven matters

Begin with a five-cycle, add a shadow for each vertex, and join an apex to the five shadows. This is the Grötzsch graph. A three-coloring would give a two-coloring of the original five-cycle by recoloring each original that shares the apex color. This contradiction explains the fourth color on the left. On the right, the three colors identify three forward-ordered classes. The red triangle shows the price of using this order.

The certificate exhausts the triangle-free orders of this one tournament. Two published size bounds handle every tournament on at most ten vertices. [Evidence and dependencies](CLAIMS_EVIDENCE_MATRIX.md) · [Replay](REPRODUCIBILITY.md) · [Literature](audits/public_safe_reports/LITERATURE_AUDIT.md) · [AI disclosure](AI_DISCLOSURE.md)

Lean verifies that the displayed triangle-free order needs four colors, the alternative order admits three, and every order needs at least three. [Formal statements and scope](formalization/README.md)
