# Counting all boards in an m-level rook class. An answer to Barrese, Loehr, Remmel and Sagan

**Authors:** Haobo Ma, Wenlin Zhang

We answer the problem of counting all boards in a rook class posed by Barrese, Loehr, Remmel and Sagan (arXiv:1508.05944v1, §6.2, p. 21) by summing counts of Ferrers boards with prescribed level totals. Each distinct order of the factorization roots contributes a Gaussian recurrence that counts the boards realizing that order. For area s and level size m, the sum needs only ⌈s/m⌉ roots and can count the members inside any rectangle.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25486908](https://doi.org/10.5281/zenodo.25486908)
- Concept DOI: [https://doi.org/10.5281/zenodo.25486907](https://doi.org/10.5281/zenodo.25486907)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [barrese-m-level-rook-equivalence-class](https://mathesis-omega-research.apps.chrono-ai.fun/papers/barrese-m-level-rook-equivalence-class?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Counting all boards in an m-level rook class. An answer to Barrese, Loehr, Remmel and Sagan. Mathesis, version 2. https://doi.org/10.5281/zenodo.25486908

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/dc44a77dcd06fef386d395ef43e4d94a8f7b7788/D5/S3/Combinatorics/Partitions/RookClassCandidate.lean#L326) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/dc44a77dcd06fef386d395ef43e4d94a8f7b7788/D5/S3/Combinatorics/Partitions/RookClassCandidate.lean#L326) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/dc44a77dcd06fef386d395ef43e4d94a8f7b7788/D5/S3/Combinatorics/Partitions/RookClassCandidate.lean#L326) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
