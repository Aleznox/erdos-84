# Erdős #84 — 8,711 cycle-length sets containing 19 on 19 vertices

One small, fully re-checkable claim. For a graph `G`, its cycle set is
the set of lengths of its simple cycles; `f(n)` counts the distinct
cycle sets of graphs on `n` vertices.

## Claim

`witnesses.txt` lists **8,711 graphs on 19 vertices whose cycle sets
are pairwise distinct and all contain 19**. Hence at least 8,711
cycle sets containing 19 are realised on 19 vertices.

Combined with the declared input `f(18) ≥ 21,342` (submission
`jxdpxt`, 23 December 2026, whose lower bound was verified by
recomputation in its review; not reproved here), and since a set
containing 19 cannot come from an 18-vertex graph:

**`f(19) ≥ 21,342 + 8,711 = 30,053`.**

## Novelty / scope

The previous located bound was `f(19) ≥ 28,941 = 21,342 + 7,599`
(submission `8djm0k`, reviewed 24 December 2026), from a family of
7,599 sets containing 19. This family has 8,711 such sets, raising
the total by 1,112. No larger family was located in the December 2026
submissions or in web search on 25 December 2026; no claim of
absolute bibliographic novelty. This is a finite lower bound only:
nothing about `f(n)/2^(n/2) → ∞` or any asymptotic question, and the
true `f(19)` is presumably much larger.

## How the witnesses were found

Heuristic search, in three layers (only the witnesses are claimed):

1. All fan graphs (apex + path on 18 vertices, spokes containing both
   ends): 1,536 distinct sets, by the difference-set formula.
2. Exhaustive subdivided cores: a 19-cycle with up to 3 chords in all
   positions (equivalently subdivided `C_c` + ≤3 chords, `c ≤ 12`,
   plus `K_c`, `c ≤ 7`): 4,663 sets cumulative with the fans.
3. Random 19-cycles with 3–12 chords (1.6M samples, fixed seeds),
   cycle sets computed by a compressed arc/chord DFS: 8,711 total.

## Verification

`python3 verify_erdos84.py` — standard library only, about 5 s. It
recomputes every witness's cycle set from the definition by
exhaustive simple-cycle enumeration (each cycle rooted at its
smallest vertex), checks all 8,711 masks match, are pairwise
distinct and contain 19, and runs positive controls (19-cycle, two
fans with known cycle sets), a negative control (a tree) and a
sensitivity check. Ends PASS/FAIL.

## Disclosure

Prepared with AI assistance (Mega, Muse Spark 1.3 by Meta), directed
and approved by Aleznox. MIT license.
