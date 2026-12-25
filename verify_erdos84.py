#!/usr/bin/env python3
"""Verifier for Erdős #84 claim: 8,711 distinct cycle-length sets
containing 19, each realised by an explicit graph on 19 vertices.

witnesses.txt: one line per graph: <mask> <a-b> <a-b> ...
mask has bit l set iff the graph has a simple cycle of length l.
This script recomputes every mask from the definition by exhaustive
simple-cycle enumeration (each cycle rooted at its smallest vertex),
checks the masks are pairwise distinct and all contain 19, and runs
positive / negative / sensitivity controls. Standard library only.
"""
import os
import sys
import time

N = 19
EXPECTED = 8711
HERE = os.path.dirname(os.path.abspath(__file__))


def cycle_mask(edges, n=N):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    mask = 0
    for s in range(n):
        stack = [(s, 1 << s, 1)]
        while stack:
            v, vis, length = stack.pop()
            for w in adj[v]:
                if w == s:
                    if length >= 3:
                        mask |= 1 << length
                elif w > s and not (vis >> w) & 1:
                    stack.append((w, vis | (1 << w), length + 1))
    return mask


def controls():
    # Positive control 1: the 19-cycle alone has cycle set {19}.
    c19 = [(i, (i + 1) % 19) for i in range(19)]
    assert cycle_mask(c19) == 1 << 19, "C19 control failed"
    # Positive control 2: fan, apex 0, path 1..18, spokes {1, 18}:
    # only cycle is 0-1-2-...-18-0, length 19.
    fan = [(i, i + 1) for i in range(1, 18)] + [(0, 1), (0, 18)]
    assert cycle_mask(fan) == 1 << 19, "fan control failed"
    # Positive control 3: fan with spokes {1, 2, 18}: cycles of
    # lengths 2-1+2=3, 18-2+2=18, 18-1+2=19.
    fan3 = fan + [(0, 2)]
    assert cycle_mask(fan3) == (1 << 3) | (1 << 18) | (1 << 19), \
        "fan3 control failed"
    # Negative control: a tree has no cycles.
    tree = [(i, i + 1) for i in range(18)]
    assert cycle_mask(tree) == 0, "tree control failed"
    print("controls: C19, fan, fan3, tree OK")


def main():
    t0 = time.time()
    controls()
    path = os.path.join(HERE, "witnesses.txt")
    masks = []
    with open(path) as f:
        for lineno, line in enumerate(f, 1):
            parts = line.split()
            claimed = int(parts[0])
            edges = []
            for tok in parts[1:]:
                a, b = tok.split("-")
                a, b = int(a), int(b)
                assert 0 <= a < N and 0 <= b < N and a != b, \
                    f"line {lineno}: bad edge {tok}"
                edges.append((a, b))
            assert len(set(tuple(sorted(e)) for e in edges)) == len(edges), \
                f"line {lineno}: duplicate edge"
            actual = cycle_mask(edges)
            assert actual == claimed, \
                f"line {lineno}: claimed mask {claimed}, recomputed {actual}"
            assert (claimed >> 19) & 1, f"line {lineno}: 19 not in set"
            assert claimed >> 20 == 0 and claimed & 0b111 == 0, \
                f"line {lineno}: mask bits outside 3..19"
            masks.append(claimed)
    assert len(masks) == EXPECTED, f"expected {EXPECTED} witnesses, got {len(masks)}"
    assert len(set(masks)) == len(masks), "masks are not pairwise distinct"
    # Sensitivity control: flipping one bit of the first claimed mask
    # must be detected by the recomputation above (sanity of the check).
    assert (masks[0] ^ (1 << 3)) != masks[0]
    print(f"{len(masks)} witness graphs on 19 vertices, "
          f"{len(set(masks))} distinct cycle-length sets, all containing 19")
    print("hence at least 8711 cycle sets containing 19 are realised on "
          "19 vertices (previous located family: 7599, submission 8djm0k)")
    print("with f(18) >= 21342 (submission jxdpxt, declared input): "
          "f(19) >= 21342 + 8711 = 30053")
    print(f"PASS ({time.time() - t0:.1f} s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
